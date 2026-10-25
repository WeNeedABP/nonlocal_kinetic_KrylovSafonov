# Whole review of the cutoff inverse-deficit entropy

Reviewer: `/root`, 2026-10-25. Frozen source:
`cutoff_core_deficit_entropy_20261025.md`, Git blob
`8f3bad2bbed49fe68ed4bad5b4ed115dac23068b`.

**Verdict: NO_GAP_FOUND for CDE1–5 in the stated finite-moment,
canonical-branch, weak-chain-rule scope.** The zero-spatial-smoothing
trace remains unproved. This is a written mathematical check, not formal
verification or outside expert certification.

## Provenance

The reviewer read the entire frozen proof and reconstructed the complete
GCE source at `26c53c81431ba9b09a13c18b4e917b8da093953d`. A separate GCE
whole audit by `/root/backward_coupling` is recorded at
`64ad14e093429f5d4e624ade690bb93a3138feeb`. Root proposed the singular
entropy and high-moment tail interpolation to the author; the author
supplied the canonical cutoff, exact killing refinements and final proof.
This is therefore an overlapping-derivation whole review, not a blind
independent discovery.

## Entropy and branch checks

For each positive regularization kappa, eta is C1 with locally bounded
second derivative and is convex. Both eta and eta-prime vanish at and
below the chosen high-core threshold. The integrated power bound is
uniform because epsilon<1. Smooth convex approximation gives the same
weak entropy identities; no root is selected where the cutoff is zero.
The high-core canonical branch is unique and nondegenerate, as required
in GCE. The Gaussian heat defect has the negative sign

`E_a = - integral [eta' D b_x^2/2 + m eta'' q_x^2/2]`.

The inverse-deficit quantity F is distinct from this bounded entropy.
Uniform boundedness of eta supplies no pointwise bound for F.

## Moment interpolation and Young bounds

The profile deficit controls the posterior second moment inside radius r
and the probability outside that radius. Holder on the latter gives

`E|V-b|^2 <= C r^2 d + C (E|V-b|^P)^(2/P) d^(1-2/P)`.

A fixed majority core bounds the center's P-th power by the posterior
P-th moment plus r^P. Multiplying by
`eta'' d <= epsilon d^(-epsilon)` is harmless precisely when
`1-2/P-epsilon>0`. Jensen against the unnormalized spatial mass, which
is at most one, then gives the claimed global moment bound. At d=0
the conditional law is a point mass and the variance is zero; the
regularized inequality has its zero interpretation there.

The root-gradient remainder is also uniform:
`eta' K^2/D <= C r^2 m d^2(d+kappa)^(-epsilon) <= C r^2 m`.
Applying Young separately to the root-gradient and covariance terms
therefore yields exactly the positive theta times heat dissipation plus
the theta-inverse moment cost. This check does not use a bounded
Gaussian logarithmic gradient. Moments of a law killed at its first
large jump follow from bounded-jump Lyapunov estimates and do not
include the killing overshoot in the surviving law.

## Killing signs and physical inequality

For a full generator with an additional bounded killing potential, the
perspective entropy source is exactly

`-eta a_0 - eta' m Cov(k,psi)`.

Since psi lies in [0,1], its mean absolute deviation from q is at most
`2q(1-q)`. Thus the potentially positive part is bounded by
`2Q eta' m qd`, uniformly in kappa. The negative collision term is
`-c lambda r^(-sigma) integral m eta'`; writing eta-prime as the
inverse power minus its threshold constant proves CDE3.3 with the
displayed finite additive term.

For first-large-jump killing, the retained generator plus killing equals
the full generator minus a nonnegative receiving gain on the profile.
The separate normalization term is then bounded by QF, not by the
ordinary bounded-killing covariance formula without further work.
CDE4 retains exactly that cost and absorbs it only after making the
fixed bump radius sufficiently small. No loss is counted twice.

## Trace limitation

The sign of the auxiliary transport is positive: characteristics have
`a'(t)=theta>0`. The entropy estimate therefore controls increasing
Gaussian variances, or an auxiliary-variance average. It does not reach
the zero-variance trace from positive smoothing. Sending theta to zero
retains a genuine theta-inverse moment cost.

The scalar check in CDE5 preserves the relation between the bounded
entropy and its deficit: with q=1-a, one has F=a^(-epsilon) and
`E_a=-a^(-epsilon)+d_core^(-epsilon)`. It satisfies the stated
stationary inequality for sufficiently large theta while F diverges at
zero. The source correctly labels this as an obstruction to a formal
trace inference, not as an actual kinetic law or a target counterexample.

The fixed-radius inverse-deficit inequality is valid. A favorable
physical or scale mechanism controlling its zero-smoothing trace is
still necessary before any projected uniform integrability or Holder
claim can be made.
