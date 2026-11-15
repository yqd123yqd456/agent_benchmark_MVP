"""Behavior checks for runtime v2. Run with Python on Linux; no model API calls."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import Mock, patch

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH))
spec = importlib.util.spec_from_file_location("bench_round", BENCH / "round.py")
round_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(round_module)


@unittest.skipUnless(sys.platform == "linux", "supervisor requires Linux process groups")
class SupervisorTests(unittest.TestCase):
    def run_command(self, command, timeout=2):
        return subprocess.run([sys.executable, str(BENCH / "command_supervisor.py"),
                               json.dumps({"command": command, "timeout": timeout})],
                              capture_output=True, text=True, timeout=timeout + 5)

    def test_preserves_output_and_exit_code(self):
        result = self.run_command("printf 'a b\\n'; printf 'err\\n' >&2; exit 7")
        self.assertEqual(result.returncode, 7)
        self.assertEqual(result.stdout, "a b\nerr\n")

    def test_submission_marker_preserved(self):
        result = self.run_command("echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT; printf 'diff-content'")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT\ndiff-content")

    def test_timeout_kills_descendants(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / "leaked"
            result = self.run_command(f"(sleep 0.6; touch '{marker}') & wait", timeout=0.15)
            self.assertEqual(result.returncode, 124)
            self.assertIn("process group terminated", result.stdout)
            time.sleep(0.7)
            self.assertFalse(marker.exists())

    def test_normal_exit_also_cleans_background(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / "leaked"
            result = self.run_command(f"(sleep 0.6; touch '{marker}') & echo finished")
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "finished\n")
            time.sleep(0.7)
            self.assertFalse(marker.exists())


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root_patch = patch.object(round_module, "ROOT", Path(self.temp.name))
        self.root_patch.start()
        args = argparse.Namespace(run_id="test", condition=["a=scripted"], eval_jobs=2,
                                  eval_workers=1, eval_timeout=5, eval_cpus="1", eval_memory="3g")
        self.round = round_module.Round(args)
        self.ids = ["one", "two", "three"]
        self.proc = Mock()
        self.proc.poll.return_value = 0
        self.round.attempts["a"] = [{"n": 1, "instances": self.ids, "proc": self.proc}]
        directory = self.round.attempt_dir("a", 1)
        directory.mkdir(parents=True)
        (directory / "preds.json").write_text(json.dumps({i: {"model_patch": "patch"} for i in self.ids}))
        for iid in self.ids:
            (directory / iid).mkdir()
            (directory / iid / f"{iid}.traj.json").write_text("{}")
        self.release = threading.Event()

    def tearDown(self):
        self.release.set()
        self.round.grade_pool.shutdown(wait=True)
        self.root_patch.stop()
        self.temp.cleanup()

    def test_nonblocking_bounded_no_duplicate_grades(self):
        calls = []
        def grade(run_dir, iid, preds, res_dir, hidden, **kwargs):
            calls.append(iid)
            self.assertEqual(kwargs["cpus"], "1")
            self.release.wait(5)
            out = res_dir / iid
            out.mkdir(parents=True)
            (out / "score.json").write_text('{"category":"resolved"}')
            return {"category": "resolved", "eval_seconds": 0}
        with patch.object(round_module.sr, "grade_instance", side_effect=grade):
            start = time.monotonic()
            self.assertEqual(self.round.grade_pending(), 2)
            self.assertLess(time.monotonic() - start, 1)
            self.assertEqual(self.round.grade_pending(), 0)
            self.assertEqual(len(self.round.grading), 2)
            self.release.set()
            for future in list(self.round.grading.values()):
                future.result(timeout=3)
            self.assertEqual(self.round.grade_pending(), 1)
            for future in list(self.round.grading.values()):
                future.result(timeout=3)
            self.assertEqual(self.round.grade_pending(), 0)
            self.assertCountEqual(calls, self.ids)
            self.assertFalse(self.round.grading)

    def test_grader_exception_is_infrastructure_error(self):
        with patch.object(round_module.sr, "grade_instance", side_effect=RuntimeError("test failure")):
            self.round.grade_pending()
            for future in list(self.round.grading.values()):
                self.assertIsInstance(future.exception(timeout=3), RuntimeError)
            self.round.grade_pending(schedule=False)
        for iid in self.ids[:2]:
            score = json.loads((self.round.result_dir("a", 1) / iid / "score.json").read_text())
            self.assertEqual(score["category"], "infra_error")
            self.assertFalse(score["is_model_failure"])

    def test_waits_for_final_trajectory_before_scoring(self):
        directory = self.round.attempt_dir("a", 1)
        for iid in self.ids:
            (directory / iid / f"{iid}.traj.json").unlink()
        self.proc.poll.return_value = None
        self.assertEqual(self.round.grade_pending(), 0)
        self.assertFalse(self.round.grading)


class GraderResourceTests(unittest.TestCase):
    def test_resource_limits_reach_docker(self):
        with tempfile.TemporaryDirectory() as directory:
            hidden = Path(directory) / "hidden"
            hidden.mkdir()
            (hidden / "tests.tar").write_bytes(b"")
            (hidden / "deleted.txt").write_text("")
            with patch.object(round_module.ev, "docker", return_value=Mock(returncode=0, stderr="")) as docker:
                record = round_module.ev.run_tests_in_container(
                    "image", "patch", hidden, Path(directory) / "out", workers=1, cpus="2", memory="6g")
            run = next(c.args for c in docker.call_args_list if c.args[0] == "run")
            self.assertEqual(run[run.index("--cpus") + 1], "2")
            self.assertEqual(run[run.index("--memory") + 1], "6g")
            self.assertEqual(record["resources"], {"cpus": "2", "memory": "6g", "pytest_workers": 1})


@unittest.skipUnless(os.getenv("RUN_DOCKER_TESTS") == "1", "set RUN_DOCKER_TESTS=1 for real Docker checks")
class DockerCommandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from minisweagent.environments.docker import DockerEnvironment
        cls.env = DockerEnvironment(image="sqlglot-bench:pr9088", cwd="/testbed",
                                    run_args=["--rm", "--network", "none", "--cpus", "1", "--memory", "3g"])

    @classmethod
    def tearDownClass(cls):
        subprocess.run(["docker", "rm", "-f", cls.env.container_id], check=True, capture_output=True)
        cls.env.container_id = None

    def execute(self, command, timeout=2):
        from mini_swebench_live import supervised_command
        return self.env.execute({"command": supervised_command(command, timeout)}, timeout=timeout + 15)

    def test_timeout_does_not_leave_background_work(self):
        result = self.execute("(sleep 1; touch /tmp/runtime-leak-timeout) & wait", timeout=0.2)
        self.assertEqual(result["returncode"], 124)
        result = self.execute("sleep 1.2; test ! -e /tmp/runtime-leak-timeout")
        self.assertEqual(result["returncode"], 0)

    def test_success_does_not_leave_background_work(self):
        result = self.execute("(sleep 1; touch /tmp/runtime-leak-success) & echo ok")
        self.assertEqual(result["returncode"], 0)
        result = self.execute("sleep 1.2; test ! -e /tmp/runtime-leak-success")
        self.assertEqual(result["returncode"], 0)

    def test_upstream_submission_detection(self):
        from minisweagent.exceptions import Submitted
        with self.assertRaises(Submitted):
            self.execute("echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT; echo patch-text")


if __name__ == "__main__":
    unittest.main()
