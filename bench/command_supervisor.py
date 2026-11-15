"""Linux command supervisor, sent into the task container (standard library only).

Each command gets its own process group. Kill that group on timeout AND normal
completion, so background tests cannot leak into subsequent commands. This is
resource hygiene for ordinary shell children, not a security boundary against
processes deliberately escaping their session.
"""
import json
import os
import signal
import subprocess
import sys
import tempfile


def run(command: str, timeout: float) -> int:
    timed_out = False
    # A file avoids pipe EOF hangs when background children inherit stdout.
    with tempfile.TemporaryFile() as output:
        process = subprocess.Popen(["bash", "-c", command], start_new_session=True,
                                   stdout=output, stderr=subprocess.STDOUT)
        try:
            code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out, code = True, 124
        finally:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
        output.seek(0)
        while chunk := output.read(65536):
            sys.stdout.buffer.write(chunk)
        sys.stdout.buffer.flush()
    if timed_out:
        print(f"\n[command deadline: {timeout:g}s; process group terminated. "
              "Use a smaller foreground test selection; this test did not pass.]", flush=True)
    return code if code >= 0 else 128 - code


if __name__ == "__main__":
    payload = json.loads(sys.argv[1])
    sys.exit(run(payload["command"], payload["timeout"]))
