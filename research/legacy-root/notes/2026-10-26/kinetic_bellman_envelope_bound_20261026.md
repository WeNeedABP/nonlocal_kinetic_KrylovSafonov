# A certified global bracket for the coarse fixed-data finite problem

Date: 26 October 2026. This is an exact statement about a **finite grid with
explicit rational inputs**, not about the continuum research target.

The long global MILP's loose relaxation can be bypassed by pointwise Bellman
envelopes. Exact rational residual certificates give

\[
 \boxed{0.49905276131305
       <\sup J
       <0.51035031609384.} \tag{BEB1}
\]

The displayed decimals are outward rounded. The exact lower and upper fractions
are respectively

\[
 \frac{5060996259392407981335619499533}
      {10141204801825835211973625643008},\qquad
 \frac{20702268304736571088377539914337}
      {40564819207303340847894502572032}. \tag{BEB2}
\]

The exact relative bracket width is approximately 2.2638%. This rules out a
large unseen improvement on this particular coarse grid and with these fixed
data. It does not rule out finer-grid or genuinely different mechanisms.

## BEB1. Precisely specified finite supremum

Use the model of `kinetic_spacetime_probe_20261026.md`, with nx=9, vm=2, nt=6,
σ=1, λ=1/4, Λ=4, horizon3/4. Thus Δx=1/4, Δv=1/2, Δt=1/8.
All initial, spatial, velocity-exterior and far-reservoir values are fixed to
the stored binary64 evaluations of `(1+tanh(4x_i))/2`. Every stored positive
quadrature weight is interpreted as its **exact dyadic rational value**, as
are every grid coordinate and boundary value. The weights are explicitly
listed as fractions in `kinetic_bellman_certificate_20261026.json`.

Take the supremum of
`J=f[6,5,4]−f[6,4,4]` over all arrays in [0,1] with these prescribed data and
all coefficient arrays a[n,i,j,r]∈[1/4,4] satisfying the exact finite equations
`TΔf=Σ_r w_r a_r D_r f` at every interior base. Coefficients can be arbitrary
real numbers and vary independently with time, base position, velocity and
increment radius. Equivalently impose the two exact finite Pucci inequalities.
No time-independence or radial-independence restriction is used in (BEB1).

This is a separately explicit finite problem. Rounded entries in a solver's
assembled MILP matrix are not taken as the definition of its operator, and no
floating-point solver dual bound enters (BEB2).

## BEB2. Exact comparison and residual barriers

For any fixed admissible policy a, the implicit upwind collision matrix at a
time slice has positive diagonal, nonpositive off-diagonal entries, and strict
row diagonal dominance after excluding the previous time slice. Its inverse
is nonnegative. Induction over time gives the finite comparison principle:
if `TΔu−L_a u≥0` at every interior base and u dominates f on all prescribed
data, then u≥f at every node for any solution f of `TΔf=L_a f`.

Let U,L be any arrays having exactly the prescribed boundary/initial data. Put

\[
 e_U=\max\{0,\max(M^+_\Delta U-T_\Delta U)\},\qquad
 e_L=\max\{0,\max(T_\Delta L-M^-_\Delta L)\}. \tag{BEB3}
\]

Define the comparison arrays `Ubar=U+e_U t_n` and `Lbar=L−e_L t_n` on
**all** nodes, including all receiving/exterior and far-reservoir nodes.
Spatial transport and every velocity second difference annihilate this
constant-in-(x,v) addition; its backward time difference is exactly e_U or
−e_L. Hence for every coefficient policy a,

\[
 T_\Delta\overline U-L_a\overline U
 \ge T_\Delta U-M^+_\Delta U+e_U\ge0,
 \quad
 T_\Delta\underline L-L_a\underline L
 \le T_\Delta L-M^-_\Delta L-e_L\le0.
\]

The shifted arrays dominate the appropriate prescribed data, and agree with
them at t=0. Comparison gives `Lbar≤f≤Ubar` for **every** feasible f, even
though its realizing policy depends on f. Therefore, with H=3/4,

\[
 J(f)\le U[6,5,4]-L[6,4,4]+(e_U+e_L)H. \tag{BEB4}
\]

No assertion of global optimization or exact Bellman convergence is needed
for this residual certificate. In the computation, U and L were found quickly
by pointwise Howard iterations, selecting Λ or λ according to the signs of
their velocity second differences. Their numerical residuals happened to be
tiny; the exact arithmetic below pays them completely.

## BEB3. Existence of a feasible lower witness

Take the saved incumbent array F and its saved admissible coefficient policy
a. Check the coefficient bounds and all prescribed data exactly as rationals.
Let

\[
 e_F=\max|T_\Delta F-L_aF|. \tag{BEB5}
\]

The fixed-policy finite linear system has a unique exact solution f*. Its
M-matrix maximum principle gives 0≤f*≤1 because all prescribed data are in that
range. Applying the same time barriers to F gives
`F−e_F t_n≤f*≤F+e_F t_n`. Consequently an actual feasible finite solution exists
with

\[
 J(f^*)\ge J(F)-2e_FH. \tag{BEB6}
\]

Thus the lower bound does not presume that the floating-point linear solve
was exact. Nor does it require an exact dense rational solve: existence and
the residual comparison suffice.

## BEB4. Reproducible exact arithmetic

Run `python kinetic_bellman_certificate_20261026.py`. It computes provisional
envelopes, then performs an independent rowwise calculation with Python
`fractions.Fraction` on the exact rational representations of the saved floats.
It recomputes time differences, signed upwind transport, every symmetric
receiving difference, positive/negative parts and collision sums. It checks
every boundary equality and every witness coefficient interval exactly.

The resulting slopes are

- e_U≈6.78218×10⁻¹⁵;
- e_L≈1.51383×10⁻¹⁴;
- e_F≈1.83924×10⁻¹⁴.

Their exact fractions and the resulting bounds (BEB2) are saved in
`kinetic_bellman_certificate_20261026.json`, together with SHA256 hashes of the
model, certificate source, envelope NPZ and incumbent NPZ. The envelope data
are `kinetic_bellman_envelope_m2_c16_20261026.npz`. The lower witness is
`kinetic_global_fixed_m2_c16_run2_20261026_incumbent_0001.npz`.

Independent audit `kinetic_bellman_certificate_audit_20261026.md` reports
**NO_GAP_FOUND**. Its separate Fraction verifier imports neither the model nor
the certificate source, checks all 504 prescribed values and 126 interior
rows, reproduces every reported numerator and denominator, and reviews both
comparison arguments. The verifier and its output are retained separately.

## BEB5. Relation to the long MILP and the research target

The long deterministic MILP began at 11:58:40Z with a 7200-second solver limit.
Its generic big-M relaxation initially allowed objectives near1, despite the
incumbent near.499. After the independent exact-rational certificate was
verified, the search was gracefully stopped at 12:09:47.588Z, after 667.59
seconds of wall time and 9061 nodes. It found no better incumbent; its own
floating-point dual upper bound was still .9245641608. The stronger envelope
argument made spending the full two hours unnecessary.

The prefix `kinetic_global_fixed_m2_c16_run2_20261026` retains the MPS model,
deterministic options, full log, progress JSONL, checkpoint/final JSON, solver
solution and reconstructed incumbent. The checkpoint's `solver_seconds` is
the last periodic callback time; final solver time 667.54 seconds appears in
the log, and final wall time667.59 seconds in the final JSON. A preliminary
launch with prefix lacking `run2` stopped immediately on a callback pointer
API mismatch; that failed record is retained, and run2 had no callback errors.

This certificate only resolves a numerical global-gap question on the specified
coarse fixed-input model. It neither establishes a uniform modulus under mesh
refinement nor produces a classical solution of the full stable kinetic
equation. The original mathematical problem remains unresolved.

## BEB6. Short radial-independence comparison

The optional local search `kinetic_radial_independent_probe_20261026.py` restricts
each coefficient a(t,x,v,r) to be independent of r, summing the adjoint gradient
over all increment radii before its update. It still permits arbitrary base
dependence and compares static/dynamic time policies. All data remain the same
fixed g_i. The actual radius spread of every saved restricted policy is zero.

| model | radius-independent dynamic J | full-radius dynamic J |
|---|---:|---:|
| m=2, contrast16 | .461718649 | .499052761 |
| m=6, contrast16 | .225019013 | .257368760 |
| m=6, contrast4 | .110253585 | .116639787 |

The finer restricted solutions still amplify the initial increment by4.067
and1.993 respectively. Thus radius dependence strengthens the observed front,
but does not account for most of its amplification. These comparisons are
local-search findings, not certified restricted global optima. Reports and
arrays are retained under `kinetic_radial_fixed_m{2,6}_c16_20261026_*` and
`kinetic_radial_fixed_m6_c4_20261026_*`; `kinetic_global_milp_audit_20261026.md`
also includes an independent restricted-policy check.
