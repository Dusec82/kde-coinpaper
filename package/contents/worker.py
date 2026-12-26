"""A short-lived Plasma data source. Never access the desktop user's plugin settings."""
import fcntl
import json
import os
from pathlib import Path
import sys
import time
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent / "core"))
from scripts import quotes, cities


def poll(directory, symbol, period, read_only=False):
    target = quotes.cache_path(directory, symbol, period)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    if read_only:
        return dict(snapshot=quotes.read_cache(target, symbol, period), failed=False)
    with target.with_suffix(".poll").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        cached = quotes.read_cache(target, symbol, period)
        # Plasma may open multiple views of a pair at slightly different times.
        age = time.time() - os.fstat(lock.fileno()).st_mtime
        lock.seek(0)
        state = lock.read()
        if 0 <= age < 50 and state == "clock":
            return dict(snapshot=cached, failed=True, clockSkew=True)
        if 0 <= age < 50 and (state == "failed" or (state == "ok" and cached)):
            return dict(snapshot=cached, failed=state == "failed")
        try:
            result = dict(snapshot=quotes.refresh(directory, symbol, period), failed=False)
        except quotes.ClockSkewError:
            result = dict(snapshot=cached, failed=True, clockSkew=True)
        except (ValueError, OSError):
            result = dict(snapshot=cached, failed=True)
        lock.truncate(0)
        lock.write("clock" if result.get("clockSkew") else "failed" if result["failed"] else "ok")
        lock.flush()
        return result


if __name__ == "__main__":
    action, *args = sys.argv[1:]
    if action == "city":
        result = cities.search(unquote(args[0]))
    elif action in ("poll", "cache"):
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home()/".cache")
        result = poll(base/"kde-coinpaper", *args, read_only=action == "cache")
    else:
        sys.exit(2)
    print(json.dumps(result, separators=(",", ":"), allow_nan=False))
