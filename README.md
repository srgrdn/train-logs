## Training lab: Linux logs and troubleshooting

This repository is a small **training playground for junior / intern Linux / DevOps engineers**.
It is **not** production code – everything here is intentionally simple and sometimes broken.

### What you will practice

- **Working with text logs**
  - `cat`, `tail`, `less`
  - `grep` and simple filters
- **Working with systemd and journal**
  - `systemctl status`
  - `journalctl -u ...`
- **Working with processes**
  - `ps`, `htop`, `top`
  - `lsof` to see which process writes to a file
- **Working with Docker logs**
  - `docker ps`, `docker logs`
  - diagnosing a "hung" container

### Repository structure

- `scripts/log_writer.py` – simple Python script that:
  - writes logs into `/var/log/training.log` (or local `training.log` if `/var/log` is not writable);
  - sometimes writes lines with `ERROR`;
  - sometimes "hangs" on a very long sleep (process is alive but does nothing).
- `systemd/log-writer.service` – example systemd unit that runs `log_writer.py`:
  - output goes to the systemd journal;
  - the service may fail and is restarted on failure.
- `docker/Dockerfile`, `docker/broken_app.py` – simple "broken" Docker app:
  - on start prints "Service started";
  - after ~30 seconds prints an `ERROR` and then hangs on a long sleep.
- `lab/tasks.md` – **practical tasks** for the trainee.

### How to use this repository

- Clone it to a Linux VM or to your local machine.
- Use it together with a mentor, or as a self-study lab.
- Run through the tasks from `lab/tasks.md`, trying to solve them only with:
  - standard Linux tools (`cat`, `grep`, `ps`, `lsof`, `htop`, `journalctl`, etc.);
  - basic Docker commands (`docker ps`, `docker logs`, `docker restart`).

Feel free to extend this lab with your own scripts, extra systemd units, or more "broken" containers.
