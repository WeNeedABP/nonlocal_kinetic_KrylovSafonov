"""Reproduce one synthetic saved configuration without reading any NPZ input."""
from pathlib import Path
import datetime
import json
import os
import sys
import time

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "source"))
config_path = Path(sys.argv[1]).resolve()
output_path = Path(sys.argv[2]).resolve()
assert config_path.is_relative_to(ROOT)
assert output_path.is_relative_to(ROOT)
npz_opens = []


def guard(event, args):
    if event != "open" or not args:
        return
    name = args[0]
    if not isinstance(name, (str, bytes, os.PathLike)):
        return
    name = os.fsdecode(name)
    if not name.endswith(".npz"):
        return
    mode = args[1] if len(args) > 1 else None
    flags = args[2] if len(args) > 2 else 0
    writing = bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC)) or any(c in str(mode) for c in ["w", "a", "x"])
    npz_opens.append({"path": str(Path(name).resolve()), "mode": str(mode), "flags": flags, "writing": writing})
    if not writing:
        raise RuntimeError("A deterministic simulator must not read an NPZ input: " + name)
    if not Path(name).resolve().is_relative_to(ROOT):
        raise RuntimeError("Outputs must stay in the isolated reproduction directory: " + name)


sys.addaudithook(guard)
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
t0 = time.monotonic()
success = False
try:
    from shared_kernel_overlap_probe_20261027a import PairConfig, run
    config = json.loads(config_path.read_text())
    run(PairConfig(**config), output_path)
    success = True
finally:
    record = {
        "started_utc": started,
        "ended_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "elapsed_seconds": time.monotonic() - t0,
        "success": success,
        "npz_opens": npz_opens,
        "config_path": str(config_path),
        "output_path": str(output_path),
    }
    (ROOT / "execution_and_npz_access_audit.json").write_text(json.dumps(record, indent=2) + "\n")
