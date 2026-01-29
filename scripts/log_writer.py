#!/usr/bin/env python3

"""
Simple training script that writes logs to /var/log/training.log.

Behavior:
- Every 5 seconds writes an INFO line.
- Sometimes writes an ERROR line.
- Sometimes "hangs" on a very long sleep to simulate a stuck process.

This script is intentionally simple and not production-ready.
"""

import os
import random
import sys
import time


LOG_PATH = "/var/log/training.log"


def ensure_log_dir_exists(path: str) -> None:
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory, exist_ok=True)
        except PermissionError:
            # For training on systems where /var/log is not writable by the user,
            # fall back to a local file in the current directory.
            fallback = os.path.join(os.getcwd(), "training.log")
            print(
                f"Permission denied for {path}, falling back to {fallback}",
                file=sys.stderr,
            )
            global LOG_PATH  # noqa: PLW0603 (this is a simple training script)
            LOG_PATH = fallback


def write_log_line(message: str) -> None:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"{timestamp} {message}\n"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line)
        # Flush to ensure the data really reaches the file so it is visible
        # in tools like tail, cat, lsof etc.
        f.flush()
        os.fsync(f.fileno())


def main() -> None:
    ensure_log_dir_exists(LOG_PATH)

    pid = os.getpid()
    write_log_line(f"[INFO] log_writer started, pid={pid}")

    while True:
        # Random behaviour: small chance to write an ERROR,
        # small chance to "hang" with a very long sleep.
        roll = random.random()

        if roll < 0.1:
            # 10% chance to log an ERROR
            write_log_line("[ERROR] Something went wrong in log_writer")
        elif roll < 0.15:
            # 5% chance to simulate a "hang" with a long sleep.
            write_log_line("[INFO] Simulating hang with a long sleep")
            # Very long sleep. From the outside it will look like
            # the process is alive but doing nothing.
            time.sleep(10_000)
        else:
            write_log_line("[INFO] log_writer is working normally")

        time.sleep(5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        write_log_line("[INFO] log_writer stopped by KeyboardInterrupt")
