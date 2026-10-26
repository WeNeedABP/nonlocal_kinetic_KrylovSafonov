# Independent audit of the zero-data bounded-source experiment

Date: 2026-10-26. Reviewer: `/root/clock_variance`.
**NO_GAP_FOUND in the source optimization and checked finite arrays.**
No global kernel optimization or continuum conclusion is certified.

Complete source inspected: `kinetic_source_driven_probe_20261026.py`,
SHA1 `3c7fa9a9939ca79540c00f067c97aa40e3934cd2`.
It imports the previously audited finite model at
`6addbaaf5a844b4d2b5e635627fcdf59df250ecd`.
The frozen m6, nt36, contrast16 outputs checked are:

- static NPZ: `0e37b13648bad8a4ad4bf6dd3198f2a4686302b6`;
- dynamic NPZ: `152829564c455446b4af8a3fbf93758c3e298151`.

The independent array checker and its output are
`kinetic_source_driven_array_audit_20261026.py` and `.json`.
It calls the earlier independent raw finite-difference reader, not the
optimization model. It subtracts the SAVED source from T f-L_a f.

## Source sign and normalization

For a fixed policy, the zero-data system is A_a f=h. If the minimized
objective is c^T f and p=A_a^(-T)c, then its value is p^T h.
The exact optimum over independent |h_r|<=1 is therefore
h_r=-sign(p_r), with value -sum_r |p_r|. This is exactly the implemented
right-hand side. There is no additional dt factor: A_a already contains
the time difference divided by dt, so h is a source RATE. As a separate
algebra check, setting the collision coefficient to zero gives the
v=0 objective 2*.75=1.5, which the implementation reproduces exactly.
This zero-collision sanity check is outside the elliptic model class.

Dropping the old [0,1] state constraint is essential and is done here:
the solver reads its stored bounds only at prescribed nodes. Interior
states may be negative. With zero initial/boundary data, the M-matrix
comparison against +/-t gives |f_n|<=t_n, since T(t)=1 and collision
and spatial differences of a time-only function vanish. Thus source
optimization creates no hidden state-box violation. The original CLI's
nonzero-forcing guard addressed a different, state-constrained problem.

At a policy where the active source signs do not switch, the optimized
objective derivative is p_r w_k D_(r,k). Terms differentiating h vanish
because h is locally constant. When an adjoint component is zero, the
value need not be differentiable; the chosen active source gives an
active-policy direction, and the implemented line search verifies an
actual improvement after reoptimizing h. No unconditional differentiability
or convergence theorem is needed or asserted. Summing these derivatives
over time is correct for the time-independent kernel restriction.

## Independent m6, nt36 checks

| Quantity | Static kernel | Dynamic kernel |
| --- | ---: | ---: |
| Adjacent increment at .75 | .7870956515875076 | .7880444726473042 |
| Maximum equation residual | 1.193e-13 | 1.046e-13 |
| Maximum absolute source | 1 | 1 |
| Maximum absolute solution | .5787320627712599 | .5790017056837047 |

All initial, spatial-boundary, velocity-exterior and far data are
EXACTLY zero in both files. The two source representations agree exactly.
No |f_n|<=t_n violation occurs. Every coefficient lies in [.25,4].
The static selected kernel is exactly independent of time; the dynamic
one is allowed to vary. Both runs optimize a time-dependent source, so
this is a kernel time-dependence comparison, not a static-source comparison.

The saved continuation joins the .75 state exactly, uses zero source
and the constant lambda kernel to time1, and retains zero boundary data.
Independent continuation residuals are below 5.11e-14 and 6.31e-14.
Its maximum absolute value never exceeds that of the joining slice.

These checks establish the displayed finite solutions to floating-point
accuracy. A growing finite adjacent increment, even normalized by
1+||f||_infinity, is not a continuum Holder counterexample without the
missing consistency and compactness arguments.
