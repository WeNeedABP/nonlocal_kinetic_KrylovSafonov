# Time-averaged reset loss for oriented correlated Riesz codes

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete specified-architecture extension; independent audit requested.
It removes JRC's axial Fourier-support restriction for fixed strongly
lacunary orientations and a controlled number of orientation refreshes.

Input read in full: `correlated_joint_riesz_code_reset_obstruction_20261026b.md`,
frozen `d857d21084d4e31646cac5f35e153e2a8e6352ae` (JRC1--6).
Retain its GLOBAL UNSTOPPED actual phase Markov process on ONE fixed
epsilon torus, its original uniform-annulus reset R_r, and constant
reset rate gamma. All original microscopic jumps remain. Physical
lift-cell information and local target exits are not identified with
this torus projection.

## MRR1. A universal integrated reset-TV loss ledger

Let two probability laws evolve under one common Markov family which
is the superposition of a residual Markov family and a state-independent
rate-gamma reset kernel R_r. Put

    D(r)=TV(mu_0(r),mu_1(r)),
    D_R(r)=TV(mu_0(r)R_r,mu_1(r)R_r).

Then for s<t,

    D(s)-D(t)>=gamma integral_s^t [D(r)-D_R(r)]dr.    (MRR1.1)

Proof without differentiating a TV norm: apply JRC's exact last-reset
formula on an interval [a,b] of length at most h. It gives

    D(a)-D(b)
       >=integral_a^b gamma exp[-gamma(b-r)]
                                           [D(a)-D_R(r)]dr.

The full common Markov evolution makes D nonincreasing, and reset
contraction gives `D_R(r)<=D(r)`. Therefore the right side is at least

    gamma exp(-gamma h) integral_a^b [D(r)-D_R(r)]dr.

Sum over a partition of [s,t], telescope the left side, and send its
mesh to zero. The integrand is nonnegative, measurable and bounded;
this proves (MRR1.1). Only the finite reset component is singled out;
there is no approximation of the residual infinite activity.

In particular, if `D(t)>=1-e` and the average reset distance is at most q,

    e>=gamma(t-s)(1-e-q).                           (MRR1.2)

Thus `e+q<=1/2` implies `gamma(t-s)<=2e`. This is stronger than using
only the last reset near the terminal age when low-reset-loss phases
could be concentrated near that endpoint.

## MRR2. The moving resonance has a small time-averaged multiplier

For the JRC reset and theta=r/T, let

    M_theta(k,l)=sinc(pi[theta k-(1-theta)l]).

For every nonzero integer vector z=(k,l),

    integral_(1/3)^(2/3) |M_theta(k,l)|^2 dtheta
                                       <=C/|z|.    (MRR2.1)

Indeed put a=k+l. If `|a|>=|z|/10`, change variables
`u=theta a-l` and use the finite integral of sinc squared on the real
line, obtaining `C/|a|<=C/|z|`. If `|a|<|z|/10`, then `|k|>=|z|/2`:
otherwise `|l|>sqrt(3)|z|/2` would force |k+l|>|z|/10. Hence throughout
the central interval

    |theta a-l|=|k-(1-theta)a|>=|z|/2-(2/3)|z|/10,

so the integral is at most `C/|z|^2<=C/|z|`, since |z|>=1.
The bound permits the mode to cross the resonance exactly; it does not
assert pointwise nonresonance.

In physical time this gives a bound `CT/|z|` on the full central interval.
On any of its subintervals the same upper bound holds, along with the
trivial subinterval length bound.

## MRR3. General vector Riesz products, not just axial digits

Let q_j be nonzero integer vectors in Z^2 satisfying

    |q_j|>4 sum_(i<j)|q_i|,  j>=2,
    |q_1|>=n_*>0.

Fix eta in (0,1/4], and define paired densities relative to torus Haar:

    p_±(r,z)=product_(j=1)^N
                      [1±eta cos(q_j dot z+phi_j(r))].              (MRR3.1)

The phases may change measurably with time. The orientation vectors
are FIXED for now. Positivity, normalization and unique Fourier
representations follow from strong norm lacunarity. If j is the largest
active digit of a Fourier mode k, then

    |k|>=|q_j|-sum_(i<j)|q_i|>=3|q_j|/4.

Its total squared coefficient mass, summed over all modes with largest
digit j, is exactly

    (eta^2/2)(1+eta^2/2)^(j-1).                    (MRR3.2)

The time-dependent phases change magnitudes by no factor. Apply Parseval
and (MRR2.1) to every fixed support mode; then sum the positive terms.
Because `|q_j|>=4^(j-1)n_*`,

    (1/T) integral_(T/3)^(2T/3) ||R_r p_±(r)-1||_2^2 dr
       <=C sum_j (eta^2/2)(1+eta^2/2)^(j-1)/|q_j|
       <=C eta^2/n_*.                             (MRR3.3)

Thus arbitrary fixed orientations, including ones aimed at an interior
resonance, have small TIME-AVERAGED reset distance. This conclusion
does not require a uniform-in-time spectral denominator.

Suppose now that on J deterministic subintervals of the central window
the vectors may be replaced by different strongly lacunary arrays,
still with first norm at least n_*. Digit counts may vary and remain
finite. The same phase torus, target T, and reset component are kept.
Applying the full-integral upper bound to each segment gives

    (1/T) integral_central ||R_r p_±(r)-1||_2^2 dr
                                          <=C J eta^2/n_*.         (MRR3.4)

This is a sufficient upper bound; no optimality in J is asserted.
Time-dependent phases within each segment require no additional count.

## MRR4. Consequence for an actual approximately coded process

Assume the actual torus laws satisfy `TV(mu_±(r),p_±(r)H)<=delta`
for almost every central age, with the same paired approximation at
the final central age. Assume every digit count is at least N_*.
The common kernel remains periodic on the original fixed torus and
admits the actual Markov/reset decomposition through all parameter changes.

By L2-to-L1, time Cauchy--Schwarz, and reset contraction,

    average_central D_R(r)
                        <=q:=2delta+C eta sqrt(J/n_*).             (MRR4.1)

For each paired vector product, the statistic `sum_j cos(q_j dot z+phi_j)`
has means plus/minus eta N/2 and variance `N(1/2-eta^2/4)`. The same
finite Fourier calculation as JRC2 gives its classification error at
most `2/(eta^2 N)`. Hence the terminal actual laws have

    D(2T/3)>=1-e,
    e:=4/(eta^2 N_*)+2delta.                       (MRR4.2)

If `e+q<=1/2`, apply (MRR1.2) over the central third to obtain

    T^(1+sigma) epsilon^(-sigma)
                            <=C[1/(eta^2 N_*)+delta].               (MRR4.3)

The constant includes the JRC original reset rate. This rules out a
near-perfect fixed-orientation correlated product code in the intrinsic
small-phase regime, even if its modes cross the moving resonance. It
also rules out the specified finite orientation-refresh architecture
whenever `J/n_*` is sufficiently small (for fixed eta and small delta).
The number of phase shifts alone does not avoid the bound.

No uninterrupted residence or independent-coordinate law is assumed.
The priors are allowed to be highly concentrated and have large L2
norms before the reset. What is controlled is their reset image after
averaging through the central physical window.

## MRR5. The remaining escape is narrower, but still open

A relay based on these vector products would need enough genuinely
new orientations to violate the small J/n_* condition, a different
correlated family with uncontrolled weighted Fourier mass, a changing
base torus that preserves real lift information, or an explicit use of
nonperiodic physical cell information. None is ruled out here.

In particular, this theorem does NOT prove a minimum physical duration
for an orientation refresh, or establish that a large number of such
refreshes is impossible under the original source/energy constraints.
It does not address arbitrary time-dependent mixture weights selecting
different resonant arrays at each instant, unless they are covered by
the stated finite schedule. The unrestricted fixed-horizon correlated
relay and the exact Holder target remain unresolved.

Provenance: the author derived the time-averaged multiplier bound and
the partition proof of the integrated reset-TV ledger. The child
`/root/clock_hessian/general_prior_passive` independently reconstructed
both and the vector-Riesz Fourier-energy summation before this writeup.
