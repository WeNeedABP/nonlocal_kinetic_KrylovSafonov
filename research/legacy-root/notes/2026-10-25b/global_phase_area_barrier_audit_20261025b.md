# Whole auxiliary review: global terminal phase-area barrier

Date: 2026-10-25. Reviewer: `/root`.
Candidate: global_phase_area_barrier_20261025b.md.
Frozen Git blob: 1aaa2706ac10b9120878b42fcd16ebc6d07c99fb.
Verdict: NO_GAP_FOUND in GPA1--5's stated auxiliary scope.

Provenance: root read the entire candidate, the scalar LTB construction,
the all-dimensional actual construction, and the companion directional
collision argument. The author communicated the idea before review. This
is a separate mathematical reconstruction with that disclosed overlap, not
formal verification or a fresh-context blind audit. Root reran the exact
rational script; every recorded check passed. The script checks selected
algebraic cases and does not replace the proof below.

## Regularizer and transport

Direct integration of the backward shear of e_v against kappa r^(a0-1)
gives the three displayed entries of C_h. The determinant simplifies to
kappa^2 h^(2a0+2)/(a0(a0+1)^2(a0+2)), and division of its xx entry gives
2(a0+1)/(kappa h^a0) for the vv inverse. Both signs of physical transport
are covered by changing the off-diagonal sign. In
(T-partial_h)(S+C_h), the J commutator has zero trace against the inverse,
leaving exactly -g eta for log det. Multiplication by -beta/2 produces
the positive remainder stated in GPA1.5. This sign is not a favorable
transport assertion by itself.

## Full collision estimate

Expanding W=V-(e/c)X verifies
Z=(A+c)W^T(P-XX^T/(A+c))W+(A+c)(d0-e^2/c).
The matrix Q is nonnegative, zero on the common-mean subspace, and bounded
by the identity. For frozen theta the covariance has only N scalar noise
directions. Nevertheless tr(QD)>=ell^2 q(N-2), because the removed X
component costs at most one additional directional trace. The radial
Hessian contribution is at most L^2 q W^T QW. Differentiating Z^(-beta/2)
therefore gives exactly the bracket ell^2(N-2)-(beta+2)L^2 and the factor
-beta q(A+c)/2. The stated N condition supplies a strictly negative
multiple of N.

The martingale mean-square increment increases E Z by at most
(A+c)NL^2 q. Jensen applies in the required direction to the negative
power Z^(-(beta+2)/2). On q in [Z/(N(A+c)),2Z/(N(A+c))] the expected
regularized determinant is at most a fixed multiple of its initial value.
Integrating the negative q increment against q^(-1-sigma/2)dq consequently
gives N^(sigma/2)((A+c)/Z)^(sigma/2) Z^(-beta/2), with a structural positive
constant. Every omitted scale is nonpositive. The actual all-q baseline
is essential here and is present; no finite-clock no-jump atom is ignored.
The sphere factor is inherited from the verified half-surface normalization.

## Absorption, bounded tests, and terminal limit

Using eta<=C/(kappa h^a0), the identity a0 sigma/2=1 cancels all h powers in
g eta/eta^(sigma/2). The remaining coefficient is C kappa^(sigma/2), so
a structural small kappa absorbs it into the collision term.
For h bounded below, F and its h derivative are bounded because S+C_h>=C_h.
The transport derivative is bounded by the exact transport identity.
The velocity Hessian bound follows from (A+c)/Z=eta<= (C_h^-1)vv and
|QW|^2<=W^TQW; thus the stable generator is bounded as required.
These observations justify localization without a velocity moment.
At a deterministic positive terminal time the explicit process has no jump
almost surely. Fatou therefore applies to F_delta(S_(t-delta)) and gives
the claimed extended inverse-area moment even from a fully coincident start.
The initial determinant bound gives exactly t^(-beta(1+2/sigma)).

## Product-law transfer and exact scope

For integer m>=2, ordinary m independent two-dimensional Gaussian integrals
yield det(M)^(-m/2). The subsequent phase-center completion contributes
(N/pi)^d(det Q0)^(d/2), as stated. The resulting positive mixture of
mass^(1-N)Q^N is convex and homogeneous. Conditional iid for the actual
own-state LTA process and Jensen thus compare independent samples of its
unconditional marginal to the simultaneous coupled samples. Keeping h>0
before Jensen is legitimate; F_h<=Delta^(-m/2) supplies domination on the
coupled side, and Fatou supplies the independent side. C_h need not be
monotone in positive-semidefinite order. Real beta follows by a larger
integer and ordinary power interpolation, with the stated larger N.

The marginal in GPA5 is the actual approximant's one-coordinate marginal.
It is not an asserted law of a limiting raw Borel martingale problem.
The estimate is for fixed populations; arbitrary spatially selected groups
are not substituted. Its small-ball power is limited by beta/N and does
not establish projected uniform integrability, a positive occupation overlap,
or the target Holder estimate. No gap was found in precisely this scope.
