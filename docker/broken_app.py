#!/usr/bin/env python3

"""
Simple "broken" app for Docker training.

Behavior:
- On start prints "Service started".
- Works for 30 seconds, writing some INFO logs.
- After 30 seconds prints an ERROR and then "hangs" on a long sleep.

The idea is to observe it with `docker logs`, notice the ERROR, and
then "fix" the situation by restarting the container.
"""

import os
import sys
import time


def log(message: str) -> None:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    sys.stdout.write(f"{timestamp} {message}\n")
    sys.stdout.flush()


def main() -> None:
    pid = os.getpid()
    log(f"[INFO] Service started, pid={pid}")

    start = time.time()
    while True:
        elapsed = time.time() - start

        if elapsed < 30:
            log("[INFO] Service is running normally")
            time.sleep(5)
        elif 30 <= elapsed < 31:
            log("[ERROR] Something went wrong, entering hang state")
            # fall through to the hang after logging the error
            time.sleep(1)
        else:
            # "Hang" for a very long time. From the outside,
            # container is up but not doing useful work.
            time.sleep(10_000)


if __name__ == "__main__":
    main()

