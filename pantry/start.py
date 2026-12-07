"""Giv pantry-brugeren adgang til Supervisorens datamappe, og drop root før opstart."""

import os
import pwd
import sys
from pathlib import Path

pantry = pwd.getpwnam("pantry")
data = Path("/data")

# Supervisor monterer /data som root, også ved gendannelse fra backup.
os.chown(data, pantry.pw_uid, pantry.pw_gid)
for path in data.iterdir():
    if path.is_file() and not path.is_symlink() and path.name in {"pantry.db", "pantry.db-wal", "pantry.db-shm"}:
        os.chown(path, pantry.pw_uid, pantry.pw_gid, follow_symlinks=False)

os.setgroups([])
os.setgid(pantry.pw_gid)
os.setuid(pantry.pw_uid)
os.execvp(sys.argv[1], sys.argv[1:])
