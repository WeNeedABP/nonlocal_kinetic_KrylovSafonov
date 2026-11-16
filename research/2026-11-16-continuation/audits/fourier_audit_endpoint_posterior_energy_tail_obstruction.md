# Independent audit of the endpoint posterior-energy obstruction

Date: 2026-11-16 UTC. Auditor: `/root/fourier_extension`.
Verdict: **CHECKED / NO_GAP_FOUND in the auxiliary estimate obstruction
and the positive small-mark comparison**.

## 1. Exact binding and provenance

This audit binds FEP26 v1,
`../notes/fractional_endpoint_posterior_energy_and_kinetic_tail_obstruction.md`,
blob **56770ab6352df8429c2868113c60a2321cec7b04**, read in full. The
auditor did not derive the rare-prior construction, the conditional-
variance proof, or the two-direction estimate. The parent supplied the
frozen candidate and requested a fresh reconstruction.

I separately opened the primary source, Hou and Zhang, *Heat kernel
estimates for nonlocal kinetic operators*, arXiv:2410.18614v2,
4 December 2024, at
<https://arxiv.org/html/2410.18614v2> and
<https://arxiv.org/pdf/2410.18614v2>. The checked inputs are Theorem 1.1,
equations (1.12)--(1.14), and Remark 1.3. The coefficient in that theorem
depends on the physical increment, not on the kinetic base state. The
constant symmetric stable measure used here satisfies its assumptions.
Its profile gives compact positivity, the bound
`p_1(z)<=C(1+|z|)^(-2-sigma)` in d=1, and a bounded logarithmic phase
gradient. No heat-kernel theorem for arbitrary measurable kinetic rows
is imported.

This is an obstruction to the precisely written weighted posterior
energy comparison. It is not a target counterexample, an actual
native-source family, or a refutation of every fractional variance
method. The positive-label variation described below concerns the
centered or changing variance potential; retaining its constant mass
term would change the assertion being disproved.

## 2. The auxiliary semigroup and kernel scales

The phase-space Levy measure is

    M=int_0^1 (w -> (r w,w))_* nu_sigma dr.

It is symmetric, has finite integral of min(1,|y|^2), and has symbol
`int_0^1 |eta+r xi|^sigma dr`. Thus the amplitude parameter theta
defines a genuine convolution semigroup on the full phase space.
At theta=1, the characteristic function agrees with that of
`(int_0^1 L_s ds,L_1)` after the substitution r=1-s in the stochastic
integral for the position.

The symbol is homogeneous of degree sigma in the pair (xi,eta).
Consequently amplitude scaling gives

    p_theta(z)=theta^(-2/sigma)p_1(theta^(-1/sigma)z)

in d=1. Both coordinates scale by theta^(1/sigma). This is not
the anisotropic physical-time scaling of the kinetic process. The
candidate explicitly keeps those two parameters distinct.

The primary kernel bounds are therefore uniform for theta in [1,2].
The lower bound on each fixed compact square is positive uniformly
on that interval. Bounded log gradients also give a uniform local
translation ratio for every positive mixture of translates of p_theta.

## 3. Rare-prior posterior and endpoint lower bound

For a_R=R^(-2-sigma), the two-atom prior is a probability when R is
large. Its binary label produces exactly

    h_theta=a_R p_theta(.-z_R),
    g_theta=(1-a_R)p_theta+h_theta,
    Q_theta=h_theta/g_theta, z_R=(0,R).

Both g and h are positive smooth densities, except that h has total
mass a_R. Hence 0<=Q<=1 and
`V(theta)=int h_theta^2/g_theta<=int h_theta=a_R`.

On a fixed square about zero, the unshifted kernel has a positive
lower bound while the shifted kernel is at most C R^(-2-sigma).
Thus g_theta>=c and Q_theta<=C a_R^2 there. On the translate of
that square by z_R, the shifted kernel is bounded below and the
unshifted kernel is at most C a_R. Therefore Q_theta>=c_*>0 there.
Every constant is uniform in theta and R. Only an upper tail bound
and compact positivity are needed; no asymptotic equivalence has
been silently substituted.

For senders in a smaller square about zero, a fixed-length interval
of w around R-v takes (x,v) to the rare square by the endpoint jump
(0,w). Its stable mass is bounded below by c R^(-1-sigma). The
posterior difference is uniformly positive for large R, and the
sender mass of that square is bounded below. This proves FEP10.
The retained marks are all of order R, so the lower bound genuinely
uses the large tail.

These energies can be taken as finite ordinary integrals. The
log-gradient bound for h and g implies a uniform bound for grad Q;
small differences are then O(|w|), and large differences are bounded
by one. Integrating against the probability weight g proves finiteness.
The later argument would also be valid with extended nonnegative
energies before obtaining their integral bound.

## 4. Exact conditional variance and the small-amplitude passage

Couple the prior atom/label, its amplitude-theta smoothing Z, and an
independent amplitude-h increment Y. The conditional means satisfy

    E[I|Z]=Q_theta(Z),
    E[I|Z+Y]=Q_(theta+h)(Z+Y)
            =E[Q_theta(Z)|Z+Y].

Orthogonality of conditional expectation in L2 gives exactly

    V(theta)-V(theta+h)
      =E[(Q_theta(Z)-Q_(theta+h)(Z+Y))^2].

This is FEP12, including its orientation and absence of an extra
factor two. It uses one fixed prior and a genuine Markov smoothing
chain. In particular V is nonincreasing without differentiating an
amplitude score of the kernel.

For clarity, the vague convergence h^(-1)p_h -> M away from zero
can be proved with the following double-limit argument. Split M at
a fixed radius epsilon into large jumps and a symmetric small-jump
process. The large-jump count is Poisson with finite rate. Its one-
jump term, divided by h, converges against a continuous compact test
away from zero to the integral against M restricted to |y|>epsilon.
The probability of two large jumps is O(h^2) at this fixed epsilon.
The independent small-jump component converges in probability to
zero, so it does not change the one-jump limit. Its contribution
with no large jump, to a test supported at distance at least a>0
from zero, is bounded after division by h by

    C a^(-2) int_(|y|<=epsilon)|y|^2 M(dy)
        <=C a^(-2) epsilon^(2-sigma).

Letting epsilon decrease to zero proves the required vague limit.
This fills in the order of the elementary small-time argument and
does not require a velocity moment of the large tail.

For fixed theta>0, the Fourier exponent is bounded below by
`c_theta(|xi|^sigma+|eta|^sigma)`. Fourier inversion therefore gives
locally uniform convergence of p_(theta+h) to p_theta, and the same
holds for the translated mixtures. Positivity of g on each compact
set gives locally uniform convergence of Q_(theta+h) to Q_theta.

Insert continuous nonnegative cutoffs in a compact z set and a
compact y set away from zero in FEP12. Uniform convergence of the
integrand there and the vague limit prove the corresponding localized
energy lower bound. Exhausting those sets by nonnegative cutoffs
gives FEP14. This step does not interchange two uncontrolled signed
integrals or assume differentiability of V.

Finally, direct translation of the theta integral gives FEP15.
Its numerator is at most h a_R and its integrand is nonnegative.
Extend the difference quotient by zero on (2-h,2) and apply Fatou.
For every fixed theta<2 the cutoff disappears for small h. The result
is exactly

    int_1^2 E_kin(g_theta,Q_theta)dtheta<=a_R.

The proof is valid for the full phase Levy measure, including both
small and large kinetic marks.

## 5. Failure of the proposed full comparison and its label scope

The amplitude-integrated endpoint energy is at least
`c R^(-1-sigma)`, whereas the sum of the integrated kinetic energy
and V is at most 2 a_R. Their ratio is bounded below by a constant
times R and diverges. Thus FEP4 fails, and a stronger uniform
pointwise-in-theta comparison would fail as well.

For B=1+epsilon I, the posterior is 1+epsilon Q. All jump energies
are multiplied by epsilon squared. Its second moment equals

    1+2 epsilon a_R+epsilon^2 V(theta).

The first two terms are constant in theta. After removing them, or
using the ordinary centered posterior variance, the same separation
holds for every fixed epsilon>0. The rare-prior construction does
not disprove a different inequality whose right side includes the
unsubtracted order-one mass term. The candidate's stated qualifier
is essential and correct. Nor does a bounded label itself construct
an admissible native selector or a kinetic target solution.

## 6. The positive small-mark comparison in all dimensions

For r in [1/4,1/3] and s in [2/3,3/4], set c=s/(s-r). Direct
calculation gives

    (0,w)=(r c w,c w)+(s(1-c)w,(1-c)w).

Both |c| and |1-c| are bounded above and away from zero uniformly
in these two intervals. Split the endpoint difference at its first
increment and square using the factor-two inequality. The first
term is bounded by C E_r after u=cw.

For the second term translate the sender by b_r(cw). Choose r_*
so this translation has length at most one whenever |w|<=r_*.
The assumed local ratio gives
`rho(z'-b_r(cw))<=C_loc rho(z')`. The mark change
u=(1-c)w then gives C E_s. The scalar stable homogeneity factors are
|c|^sigma and |1-c|^sigma, respectively. The restricted receiving
domains may be enlarged because the integrands are nonnegative.
Average over r and s to obtain FEP17. No derivative of Q, global
weight ratio, or moment assumption is involved, and infinite energies
cause no problem for the positive argument.

The example's g_theta inherits this local ratio from the primary
kernel log-gradient bound, uniformly in R and theta. Its integrated
small-mark endpoint energy is therefore O(a_R). This confirms that
the obstruction belongs to the full tail rather than to the local
directional decomposition.

## Outcome

The genuine posterior construction disproves the proposed full-tail
endpoint-to-kinetic energy domination, even after amplitude averaging
and an added changing-variance remainder. The small-mark comparison
survives. A future fractional variance proof would need a separate
large-mark payment using additional native structure or a different
potential. The unrestricted mathematical target remains unresolved.
