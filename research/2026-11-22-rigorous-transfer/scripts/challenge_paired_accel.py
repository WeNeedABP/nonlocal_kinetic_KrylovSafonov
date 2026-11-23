"""Optional reproducible C++ loop acceleration; the NumPy implementation remains.

Build products are placed beside the repository by default, not among research
deliverables. KINETIC_PROBE_BUILD_DIR can choose another writable build folder.
The generated library is keyed by its exact C++ source and compiler flags.
"""
from __future__ import annotations

import ctypes
import hashlib
import os
from pathlib import Path
import subprocess
import numpy as np


class Accelerator:
    def __init__(self):
        source=Path(__file__).with_suffix(".cpp")
        flags=["-O3","-std=c++17","-shared","-fPIC","-ffp-contract=off"]
        self.source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()
        self.wrapper_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        build_key=hashlib.sha256(source.read_bytes()+repr(flags).encode()).hexdigest()[:16]
        build=Path(os.environ.get("KINETIC_PROBE_BUILD_DIR",str(Path.cwd().parent/"kinetic_probe_build")))
        build.mkdir(parents=True,exist_ok=True)
        library=build/f"paired_{build_key}.so"
        if not library.exists():
            temporary=library.with_suffix(f".{os.getpid()}.so")
            subprocess.run(["g++",*flags,str(source),"-o",str(temporary)],check=True,timeout=60)
            temporary.replace(library)
        self.lib=ctypes.CDLL(str(library))
        array=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
        signature=[array,array,array,array,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double]
        for name in ("paired_forward","paired_adjoint","paired_gradient"):
            function=getattr(self.lib,name)
            function.argtypes=signature
            function.restype=None

    def forward(self,f,q,w,ds):
        f=np.ascontiguousarray(f)
        out=np.empty_like(f)
        self.lib.paired_forward(f,q,w,out,f.shape[0],f.shape[1],len(w),ds)
        return out

    def adjoint(self,rho,q,w,ds):
        rho=np.ascontiguousarray(rho)
        out=np.empty_like(rho)
        self.lib.paired_adjoint(rho,q,w,out,rho.shape[0],rho.shape[1],len(w),ds)
        return out

    def gradient(self,grad,f,rho,w,ds):
        f=np.ascontiguousarray(f)
        rho=np.ascontiguousarray(rho)
        self.lib.paired_gradient(grad,f,rho,w,f.shape[0],f.shape[1],len(w),ds)
