# Audit of the exact Student scale/pressure ledger

Date: 2026-11-17 UTC. Reviewer: `/root`.

```text
CANDIDATE_VERSION: SSC27 v1, Git blob 7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root review of a separate worker's
 complete source; source identities were reconstructed. Root had
 discussed retaining the localized score production before the freeze.
 This is collaborative scrutiny, not a blind or formal audit.
SCOPE_CHECKED_AND_NOT_CHECKED: Exact fixed-profile Student scale envelope,
 affine score localization, projected pressure and moving-width ledger,
 product-birth sharpness, and the limitation of the stated tail-bound
 combination. No payment of projected pressure, native communication,
 or target-level regularity is asserted.
VERDICT: NO_GAP_FOUND
```

## 1. Scale envelope and current optimizer

For b>d and beta=b-d, write
k_epsilon(r)=c epsilon^beta(epsilon^2+|r|^2)^(-b/2).
At z=-log epsilon,

    partial_z log k=-beta+b chi,
    chi=epsilon^2/(epsilon^2+|r|^2).

This score and its derivative are bounded uniformly in r on a fixed
profile. The same affine subspace is closed in the equivalent weighted
L2 norms on a compact z interval. If F_h,F_0 minimize the two risks,
testing the new normal equation on F_h-F_0 and subtracting the old one
gives ||F_h-F_0||<=C|h|sqrt(R_0). Hence the first-order variation of the
minimum is exactly its current squared error times the density score.
The implicit optimizer derivative vanishes. This verifies

    partial_z R=-beta R+b E[e^2 chi]

and the exponential comparison. In particular this is not an estimate
obtained by holding a stale predictor fixed.

## 2. Score and pressure algebra

The affine residual is orthogonal to 1 and V. Therefore the conditional
projection formula for partial_y F is unchanged if the centered kernel
score is replaced by its uncentered score. The latter has exact square

    |grad log k|^2=(b^2/epsilon^2)chi(1-chi).

Conditional Bessel and integration prove SSC5 with both L and L2 retained.
For each coordinate j, E_y(e A_j)=0 and the linear coefficient of e A_j
is Sigma^(-1)E_y(e A_j A). Its exact squared projection norm is the
j-th summand of tr(H Sigma^(-1)H^T). Thus SSC7 follows, and covariance-
metric Cauchy gives |T|<=2sqrt(P G_b). Combining with SSC5 proves SSC8.

The source explicitly retains either the actual fourth moment to pay
the larger M_e, or a separate finiteness argument for P. The current
itself keeps the inherited third-moment legality. No nonexistent
fourth conditional-moment bound is inserted.

## 3. Physical and observation signs

Adding a physical schedule z'(t) to the exact ordinary reverse ledger
adds beta z' R-b z' L. For immutable original I its collision term is
at most 2 C_L R-J/2. When z'>0, Young gives exactly

    (2b/epsilon)sqrt(P(L-L2))
       <=b z'(L-L2)+bP/(epsilon^2 z').

After subtracting b z'L, the remainder is -b z'L2. Thus all coefficients
and signs in SSC12 check. The source uses SSC10 where z'=0, and does
not divide by a vanishing or negative speed. An additional renewal
source still has its own incoming prior and nonnegative refit term.
It is not contained in the moving-observation term.

## 4. Sharpness and changing tail margin

For two equally weighted spatial atoms and an independent common velocity
receiver, the slope is zero and the risk density is k_0k_1/[2(k_0+k_1)].
Dividing by epsilon^beta gives exactly the integral in SSC14. At either
atom the other atom keeps the denominator uniformly positive; at infinity
the integrand is O(|y|^(-b)). Its epsilon=0 limit is a positive integrable
majorant. Dominated convergence proves the positive finite asymptotic
constant, so a uniformly smaller bare comparison exponent is impossible
for this product class.

For 0<beta<=beta_0, normalization of <z>^(-d-beta) is comparable to beta
and its radius-R tail is comparable to R^(-beta), uniformly for R>=2.
At PFF's noise threshold R comparable to exp((1-gamma)z), the tail bound
has order exp[-beta(1-gamma)z]. Multiplication by the bare propagation
cost exp(beta z) cannot tend to zero if beta z tends to infinity.
The source properly calls this a limitation of the supplied estimates;
it does not infer a lower bound on every actual classifier error.

## Sources and exact remaining obligation

The full SSC27 source and the complete ZAF26 v2
`d2c5c15fb8a85feff665ae64adb598835bb55ad9`, ARS26 v2
`1d6a1b228045c2575974a15936762c43e79e1c7d`, and PFF26 v1
`de00abb3341dcbd4479ec8f2f1173e73bf87e4e5` were read. Their relevant
same-law, fixed-profile, original-color and limiting-order scopes match.
No new external theorem is needed for this audit.

The surviving mathematical task is to pay the SAME-law projected pressure
P or exploit the joint T-J/2-b z'L without throwing away useful negative
terms, and then connect to a nonvanishing compatible coarse observation.
Neither the larger-M_e obstruction nor the exact scale identity settles
that task. CHECKED here means written internal reconstruction only.
