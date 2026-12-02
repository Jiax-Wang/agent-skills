"""Run with Python; uses disposable directories in cwd and only the standard library."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("update_handoffs.py")
spec = importlib.util.spec_from_file_location("writer", SCRIPT)
writer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(writer)


class WriteChecks(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="handoff-check-", dir=Path.cwd())
        self.addCleanup(self.temporary.cleanup)
        self.root = (Path(self.temporary.name) / "handoffs").resolve()
        self.root.mkdir()
        for name in ["direction-handoff.md", "index.md"]:
            (self.root / name).write_bytes(b"old\r\n")

    def plan(self, text="new"):
        return {"updates": [dict(path=name, expected_sha256=writer.digest(self.root / name),
                                 content=text) for name in ["direction-handoff.md", "index.md"]]}

    def command(self, plan=None, recover=False):
        args = [sys.executable, "-X", "utf8", "-B", str(SCRIPT), "--root", str(self.root)]
        if recover:
            return args + ["--recover"]
        path = Path(self.temporary.name) / ("plan-" + str(len(list(Path(self.temporary.name).glob('plan-*')))) + ".json")
        path.write_text(json.dumps(plan), encoding="utf-8")
        return args + ["--plan", str(path)]

    def test_write_and_stale_plan(self):
        plan = self.plan("已核验")
        self.assertEqual(writer.apply_plan(self.root, plan), 2)
        with self.assertRaisesRegex(RuntimeError, "Input changed"):
            writer.apply_plan(self.root, plan)
        self.assertEqual((self.root / "index.md").read_text(encoding="utf-8"), "已核验")
        self.assertFalse((self.root / ".handoff-write.pending.json").exists())

    def test_process_lock_and_release(self):
        command = self.command(self.plan())
        with writer.write_lock(self.root):
            blocked = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("busy", blocked.stderr)
        self.assertEqual((self.root / "index.md").read_bytes(), b"old\r\n")
        self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)

    def test_two_processes_never_mix_or_overwrite(self):
        commands = [self.command(self.plan(text)) for text in ["writer-A", "writer-B"]]
        processes = [subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for command in commands]
        for process in processes:
            process.communicate(timeout=15)
        self.assertEqual(sorted(p.returncode for p in processes), [0, 1])
        self.assertEqual((self.root / "index.md").read_bytes(), (self.root / "direction-handoff.md").read_bytes())

    def test_changed_read_only_source_blocks_whole_batch(self):
        other = self.root / "other-handoff.md"
        other.write_text("source", encoding="utf-8")
        plan = self.plan()
        plan["checks"] = [dict(path=other.name, expected_sha256=writer.digest(other))]
        other.write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Input changed"):
            writer.apply_plan(self.root, plan)
        self.assertEqual((self.root / "index.md").read_bytes(), b"old\r\n")

    def test_invalid_paths_and_duplicate_targets(self):
        for name in ["../outside.md", "other.txt", str(self.root / "absolute.md")]:
            plan = self.plan()
            plan["updates"][0]["path"] = name
            with self.assertRaises(ValueError):
                writer.apply_plan(self.root, plan)
        plan = self.plan()
        plan["updates"].append(plan["updates"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            writer.apply_plan(self.root, plan)
        self.assertEqual((self.root / "index.md").read_bytes(), b"old\r\n")

    def test_crash_blocks_new_writes_and_can_recover(self):
        plan = self.plan()
        plan["updates"].insert(1, dict(path="new-handoff.md", expected_sha256=None, content="new file"))
        plan_file = Path(self.temporary.name) / "crash-plan.json"
        plan_file.write_text(json.dumps(plan), encoding="utf-8")
        crash_code = '''import importlib.util,json,os,sys
from pathlib import Path
spec=importlib.util.spec_from_file_location("writer",sys.argv[1]);w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
replace=os.replace
count=0
def crash_after_second_document(a,b):
 global count
 replace(a,b)
 if str(b).endswith(".md"):
  count+=1
  if count==2:os._exit(23)
os.replace=crash_after_second_document
w.apply_plan(Path(sys.argv[2]),json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")))
'''
        crashed = subprocess.run([sys.executable, "-X", "utf8", "-B", "-c", crash_code,
                                  str(SCRIPT), str(self.root), str(plan_file)], capture_output=True)
        self.assertEqual(crashed.returncode, 23)
        pending = self.root / ".handoff-write.pending.json"
        self.assertTrue(pending.exists())
        with self.assertRaisesRegex(RuntimeError, "incomplete write"):
            writer.apply_plan(self.root, self.plan())
        (self.root / "direction-handoff.md").write_text("third-party change", encoding="utf-8")
        refused = subprocess.run(self.command(recover=True), capture_output=True)
        self.assertNotEqual(refused.returncode, 0)
        self.assertTrue(pending.exists())
        (self.root / "direction-handoff.md").write_text("new", encoding="utf-8")
        recovered = subprocess.run(self.command(recover=True), capture_output=True)
        self.assertEqual(recovered.returncode, 0, recovered.stderr)
        self.assertEqual((self.root / "direction-handoff.md").read_bytes(), b"old\r\n")
        self.assertEqual((self.root / "index.md").read_bytes(), b"old\r\n")
        self.assertFalse((self.root / "new-handoff.md").exists())
        self.assertFalse(pending.exists())
        self.assertEqual(subprocess.run(self.command(self.plan()), capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
