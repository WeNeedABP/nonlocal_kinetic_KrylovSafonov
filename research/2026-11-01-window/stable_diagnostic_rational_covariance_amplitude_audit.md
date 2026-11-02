# Independent audit of rational covariance amplitude costs

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `lower_activity_rational_covariance_amplitude.md`, Git blob
`4662f009084f4ec2541c271d4868bb07ff3d275d`.

**Verdict: NO_GAP_FOUND for RCA1--9 and RCA6's temperature-label
calibration in the stated actual finite-cap scope.** In particular the
additive cost is proportional to recent mass N, not to the possibly
large relative entropy. This does not bound a spatial transport current.

## A. Covariance derivative and signed compensated kernel

Write b=(xi^T A xi)^(1/2). Differentiating log[(1+b)exp(-b)] in
direction H gives -xi^T H xi/[2(1+b)]. This verifies RCA1, including
the factor 1/2 and sign of its second-order differential notation.
After the linear coordinate change, the tangent is
H'=A^(-1/2)H A^(-1/2).

The Poisson Hessian bound in RCA2 follows by differentiating
a(a^2+|z|^2)^(-(d+1)/2). Its exponential-mixture integral is bounded
by C|z|^(-d-1) near zero (substitute a=|z|b) and by
C|z|^(-d-3) at infinity. Multiplication by ||H'|| gives the asserted
signed kernel bound.

The even second-difference integral with this kernel has order at
most one and agrees with the distributional kernel away from zero.
Their difference is supported at zero. Second or higher delta
derivatives are excluded by the order-one symbol growth; first
delta derivatives are excluded by evenness. The remaining delta
coefficient is fixed by annihilation of constants. This supplies
the parity detail implicit in the source's representation argument.
Equivalently, smooth tests and symmetric small-ball exclusion have
error O(radius), because their second difference is O(|z|^2).
No Markov sign is assumed for a general anisotropic tangent.

## B. The entropy pairing is absolutely paid by N

Rational kernel scores and second relative derivatives are bounded
in normalized coordinates. These bounds pass to every positive
mixture and hence to log m and log(m+n). The latter choice also
handles a zero recent population without introducing log n. Kernel
moderation gives each logarithmic shift a bound
(d+3)log(1+|z|); their difference gives exactly RCA3's factor two.

The small-shift Hessian bound integrates against the signed kernel
because its radial integral is int_0^1 dr. The large-shift logarithmic
bound integrates because its radial bound is int_1^infinity
r^(-4)log(1+r)dr. Thus ||L ell||_infinity<=C_d||H'||, independently
of the ratio cap. Direct differentiation also gives

    partial_H log p_A(u)
       =-(1/2)tr(A^(-1)H)
         +((d+3)/2) [u^T A^(-1)H A^(-1)u]/[1+u^T A^(-1)u],

whose absolute value is at most C_d||H'||. This verifies RCA5 after
convolution.

For the actual finite cap, the entropy derivative is legitimate and
ell is bounded. To justify moving L from n to ell, first exclude a
small kernel ball. The resulting bounded-jump integral is symmetric
and Fubini applies. Its error on n is bounded in L1 by
C radius ||D_v^2 n||_1, and its error on ell is bounded uniformly by
C radius ||D_v^2 ell||_infinity. Both vanish. Therefore
int ell L n=int n L ell. The first term costs C N||H'||. The old
term costs the same amount since |partial_H m|<=C||H'||m and
|ell-r|<=r. RCA6 follows, with no factor F or log K.

An exact spatial label causes no extra derivative: disintegrate over
a common spatial marginal and apply this one-velocity calculation
on its fibers. The actual cap supplies domination and removes empty
old fibers. Alternatively positive spatial blur followed by its
measure-level entropy limit gives the same conclusion.

## C. Geodesic comparison and the isotropic sign

For the displayed A_t, define
Q_t=A_t^(-1/2) A_0^(1/2) exp(tL/2). It is orthogonal, and

    A_t^(-1/2)A'_t A_t^(-1/2)=Q_t L Q_t^T.

Its operator norm is exactly ||L||. Integrating RCA6 proves RCA7.
The logarithmic covariance distance and its additive mass coefficient
are therefore correct. The comparison is interpreted for the finite
entropies guaranteed by the actual cap; no infinity-minus-infinity
claim for arbitrary uncapped finite measures is needed.

For isotropic A=R^2 I, the symbol is -R|xi|^2/(1+R|xi|).
The decomposition -|D|+(I-(I+R|D|)^(-1))/R gives precisely RCA8.
Its integrand is nonnegative because R^2 a^2+|w|^2>=|w|^2.
The near/far comparisons follow by restricting a to [1,2] for lower
bounds and using 1-(1+x)^(-p)<=min(1,px) for upper bounds.
This is an even Levy density with the required integrability.
Integrating these generators in R gives a positive convolution
transition, so the data-processing sign in RCA9 is correct. It is
not claimed for a general anisotropic positive tangent.

## D. Temperature labels are a different observation

The degree-three Student marginal preserves degree three under
coordinate projection, so RCA5's fixed-subspace statement is correct.
Revealing its Gaussian mixing temperature changes the information
channel. In RCA6's two-atom example, the old Student density is at
least (1/2)p, so ordinary relative entropy of the shifted new density
is at most log2+(d+3)log(1+|a|). The regularized psi perspective
differs from ordinary new-versus-old KL by a bounded quantity at
these fixed unit masses.

After revealing a fixed temperature interval, letting epsilon->0
gives a Gaussian mean-shift KL lower bound c a^2 by lower
semicontinuity and Fatou. For the psi perspective it is c a^2-O(1),
which yields the stated c' a^2 bound for sufficiently large a after
reducing the constant. Thus the excess labeled entropy is unbounded
at fixed masses. No free temperature-label transfer of RCA7 is
available. This is an auxiliary observation example, not an actual
cohort or a target counterexample.

## E. The appended normalized near-log power estimate

The audited source also includes RCA7a. Writing ell=log(1+r), its
new test is g(ell)=p(exp(b ell)-1)/b, so
g'=p exp(b ell) and g''=pb exp(b ell). The rational first/second
derivative bounds for ell therefore give a Hessian bound
C_d p(1+K)^b, since 0<b<1. The global shift difference has the
same factor by the mean-value theorem and RCA3. Its old perspective
test is nonpositive, with absolute value

    int_0^r p u(1+u)^(b-1)du<=p r(1+K)^b.

The same signed-kernel pairing and geodesic integration prove RCA7a
with precisely the stated factor p(1+K)^b and no 1/b. In the
capped near-log regime this is a uniform additive mass cost. This
extension is correct and remains an observation-parameter estimate,
not a physical or spatial-current estimate.

## F. Full-phase shear identity and its singular-limit qualification

Extended source receipt through RCA7: Git blob
`247a8aca1de410d055ee3a44460062c1b2366f02`.
The first term of I_ij becomes -int R_A n partial_ij ell after one
integration by parts. In the second, r partial_j ell is exactly
partial_j[r-log(1+r)], so it becomes a symmetric mixed-derivative
pairing as well. Thus I is symmetric. At a fixed nonsingular A and
finite cap, derivatives may be placed on the Student-smoothed densities
before the probability resolvent R_A; their L1 norms are finite.
The ratio tests and required second derivatives are bounded at this
fixed cap, which justifies the integrations and cutoff removal.

Differentiating p_hat_A gives the exact first-noise-moment multiplier
-i A xi exp(-sqrt(xi^T A xi)). This is -A grad R_A f. Therefore
P_A=int (A U)_v.grad_x ell. Symmetry of I implies
P_A=(JA+AJ^T):I/2, and integration by parts in RCA1 gives
partial_H F=-H:I/2. Both signs in RCA10 are correct.

For A=diag(epsilon^2 I,R^2 I), the normalized shear matrix has
off-diagonal blocks (R/epsilon)I and norm R/epsilon. RCA11 is
therefore not uniform in spatial blur. The strengthened RCA5 warning
correctly distinguishes weak convergence of the noise marginal from
entropy convergence: a spatial atom makes epsilon W_x disclose W_x
for every epsilon>0, and W_x is correlated with the velocity noise
through the common Student mixing temperature.

Finally, on symmetric n-by-n matrices the determinant of congruence
A->SAS^T is (det S)^(n+1). With S=exp(tJ) and tr J=0 this is one,
so the shear vector field has zero Lebesgue divergence. Its covariance
domain boundary fluxes still have to be retained. The appended
identity and qualification have no gap and do not supply a signed
physical rectangle or an entropy limit for the degenerate family.
