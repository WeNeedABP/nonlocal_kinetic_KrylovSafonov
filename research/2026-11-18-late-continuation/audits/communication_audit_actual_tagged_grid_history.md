# Independent direction and scope audit of NDH31

Date: 2026-11-18 UTC. Auditor: `/root/communication`.

Reviewed exact bytes:

- NDH31 v1: `notes/native_actual_tagged_grid_history_diagnostic.md`,
  blob `6738f94b9f432a2d67eafbb11f0997acbf3dc583`;
- code: `computations/native_tagged_adjoint_history_probe.py`,
  blob `f51eb4f4fd74110e301d6920ba01f433fc205046`;
- results: `computations/native_tagged_adjoint_history_results.json`,
  blob `db0e49ef3fc03c081ea7067ab4a136eda5063e2c`;
- imported weight code: `computations/fold_control_history_probe.py`,
  blob `89cbf6c8c79a713f7ab193fcb017160ce687cb4a`.

**Verdict: NO_GAP_FOUND in the finite-state algebra, forward/backward
direction, code-to-recorded-result interpretation, and stated scope.**
This is an inspection audit of the two recorded runs; no additional
simulation or convergence experiment was performed.

The transport interpolation is positive with row sum one. Its coded
adjoint reverses both interpolation shifts with the same velocity-row
weights. The velocity generator is a sum of positive paired jumps.
The original stored update is indeed C_K T, so its forward adjoint is
T* C_K*. The tagged code applies the paired flux adjoint FIRST and
the transport adjoint SECOND. It uses the one shared fold row q for
both immutable tags. No chronology reversal or tag-dependent physical
row was found.

The fold inequality uses TWO positive Markov Jensen steps:
H(C_K T u)>=C_K H(Tu)>=C_K T H(u). On a positive paired increment
of T H(u), K-q>=lower/2; on a negative increment, q-K>=lower/2.
Hence the displayed absolute paired-increment debit is correctly
oriented. The code's actual expected debit is paired with the
current tagged mass, then its exact adjoint advances that mass to
the next earlier stored field. This yields the stated telescope.

The recorded common-row diagonal probabilities are positive. The
fresh constant-row observation coefficient lower/16 equals one eighth
of the physical lower row lower/2. Its Fourier multiplier is precisely
the finite paired velocity Markov step; transport follows by T*.
At each recorded time the remaining number of copy steps reaches the
same terminal index. The entropy is computed from the resulting two
nonnegative half-mass arrays. The reported FFT correction threshold
and its zero observed negative roundoff are explicitly retained.

I checked the two summary rows against the JSON, including the nine
sampled entropy values, the initial and final folded heights, the
cumulative debit, the original immutable-value errors, and the
duality/mass/telescope diagnostics. The numerical statements in the
note match those records. In particular the immutable-value error
can increase while the fold decreases; the note does not infer a
fidelity theorem from its fold supermartingale.

The negative coarse value of the ad hoc augmented quantity in the
lower=0.001 run is correctly attributed to subtracting 0.01 from a
coarse entropy smaller than 0.01. It is not called a violation of an
admissibly calibrated continuum augmented entropy.

The source is explicit that periodic velocity, interpolation, the
nearest-neighbor unresolved core, and the coarse lower-rate resolution
are artificial. Its q is selected from the transported finite fold,
not identified with the continuum CPB row. The copy is the same
finite chain, not the FSO full-stable observation kernel. Increasing
entropy at nine sampled intervals is reported only as that empirical
fact. No continuum limit, native alpha family, signed-current theorem,
or regularity conclusion is inferred. Those limitations are necessary
and are accurately stated.
