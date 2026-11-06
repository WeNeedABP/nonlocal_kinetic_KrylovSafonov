# Independent audit of the singular-law phase-area obstruction

Date: 2026-10-25.

## Audit identification and verdict

CANDIDATE_VERSION: `phase_area_singular_law_obstruction_20261025c.md`, frozen
Git blob `00d8f4661742e5c27f02e355af19486ea23452dc`; independently verified by
`git hash-object` on the complete local source. Its SHA-256 is
`c7a1a52a0c6e9734c1414c20e29e6ce046c83a9791104d435c1861d541fe1ebf`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent LLM reviewer
`/root/phase_selection/audit_pas`, started from a fresh task context containing
the target-file locator, exact frozen-source locator/hash, requested scope,
and no previous review verdict. Read the complete marked target in
`launch_message.txt`, the complete research procedure, and every section of
the frozen candidate. Read `global_phase_area_barrier_20261025b.md` to check
the cited population restriction and time power; its inspected Git blob is
`eefdc951c532756b695d1a0b4af9084f35e8cee2`. A further fresh-context worker,
`/root/phase_selection/audit_pas/audit_cantor`, independently reconstructed
the variable-ratio Cantor ball estimate and ensuing spatial inverse moments
from a mathematical statement alone and found them valid. No numerical or
formal proof certificate is claimed. This review is separate from authorship,
but is additional LLM scrutiny, not independent human expertise.

SCOPE_CHECKED_AND_NOT_CHECKED: the complete self-contained one-dimensional
static-law auxiliary result PAS1--PAS6, including all endpoint restrictions,
constants displayed in the probability estimates, bounded velocities, the
all-population finiteness table, exact time scaling, and inference scope.
The kinetic PDE estimate in the launch message remains unresolved by this
auxiliary result. The actual-process construction and the full GPA proof are
not certified by this audit; only GPA2.4 and the stated time exponent are
compared with the self-contained calculation.

VERDICT: **NO_GAP_FOUND** in that auxiliary scope.

ISSUES: no material mathematical gap found. The phrase “smooth spatial law”
in the last paragraph of PAS4 should preferably be “absolutely continuous
spatial law”: uniform probability on [0,1] has a density, but its extension
by zero is not globally smooth. This wording does not affect the result.
If global smoothness is desired, a smooth compactly supported bounded
probability density gives the same phase-area finiteness table by the same
argument. The conclusion must retain its explicit limitation to moment
finiteness / unspecified structural bounds. It does not refute an implication
that also uses the particular numerical GPA constants, stronger conditional
information, or actual kinetic dynamics.

## 1. Exact Gaussian factorization, including divergence

Write `u=X-Xbar*1` and let P be the orthogonal projection onto `1^perp` in
R^N. Nonatomicity and independence imply A=|u|^2>0 almost surely: the only
zero configurations have all X_i equal. Conditional on any such nonconstant
configuration,

    Q_X=P-u u^T/A

is an orthogonal projection of rank k=N-2. Directly,

    A V^T Q_X V=A V^T P V-(u dot V)^2=AB-C^2=Delta.

An orthogonal change of coordinates in a standard Gaussian vector gives
`V^T Q_X V` the chi-square law with k degrees of freedom. For beta>0,

    E[(chi-square_k)^(-beta/2)]
      =2^(-beta/2) Gamma((k-beta)/2)/Gamma(k/2)

if beta<k; the integral at zero diverges for beta>=k. Tonelli therefore
gives exactly PAS1.2, including its extended-value interpretation. No
uniformity or independence assertion about a randomly chosen rotation is
needed: the conditional law is fixed for every nonconstant X. For beta>=k,
the conditional inverse moment is infinite for almost every X, because
0<A<infinity.

## 2. Constant-ratio Cantor bounds and sharp spatial threshold

The Ahlfors estimate can be proved without any delicate gap count. Let
0<a<1 and choose k with r^k<=a<r^(k-1). A level-k cylinder containing a
support point x lies entirely in [x-a,x+a], so its mass 2^(-k)=r^(k delta)
is at least `(1/2)a^delta`. Any interval of length 2a meets at most
`2a/r^k+2 <= 2/r+2` disjoint level-k intervals: except possibly the first
and last, every intersecting interval is fully contained. Thus

    (1/2)a^delta <= rho([x-a,x+a]) <= (2/r+2)a^delta

for x in the support. The upper estimate holds for all centers x. Radius
a=1 follows directly, and upper bounds can be enlarged trivially for
larger a. This verifies PAS2.1 with concrete constants, and also verifies
nonatomicity and singularity by cylinder masses and total cover length.

Set D=delta(N-1). The deterministic estimate

    |X_i-X_1|^2 <= 2 sum_j |X_j-Xbar|^2=2A

and conditional independence imply

    P(A<=a^2) <= min(1,C^(N-1)(sqrt(2)a)^D)
               =min(1,(Ka)^D),
    K=sqrt(2) C^(1/delta).

This remains valid at large radii: C>=1, and whenever the ball estimate
would have radius greater than 1 its proposed upper bound is already at
least 1. The precise layer-cake computation for 0<beta<D is

    E A^(-beta/2)
      = beta integral_0^infinity a^(-beta-1) P(A<a^2) da
      <= beta K^D integral_0^(1/K) a^(D-beta-1) da
          + beta integral_(1/K)^infinity a^(-beta-1) da
      = K^beta D/(D-beta).

Using <= instead of < inside this integral makes no difference, by
Tonelli; it does not impose an unproved continuity assumption on A.

For the converse, if all i>=2 lie within a/sqrt(N) of X_1, then

    A <= sum_i |X_i-X_1|^2 <= ((N-1)/N)a^2 < a^2.

For 0<a<=1, the lower Ahlfors estimate gives

    P(A<a^2) >= c^(N-1) N^(-D/2) a^D.

The same integral now diverges for beta>=D, logarithmically at beta=D.
This proves PAS2.4 exactly. Combining with the Gaussian factor proves
PAS2.5, including both possible endpoint obstructions.

## 3. Bounded Gaussian velocities and population slopes

For p=P(|G|<=1), the truncated-Gaussian product law has density

    p^(-N) 1_{[-1,1]^N}(v) (2 pi)^(-N/2) exp(-|v|^2/2).

It is bounded above by p^(-N) times the full Gaussian density. Thus the
constant p^(-N), gamma factor, K^beta, and ratio D/(D-beta) in PAS3.1 are
all correct. The bound is for each N,beta in the strict stated range;
it gives no uniform bound near either divergent endpoint.

The bounded-velocity endpoint divergence used in PAS4 also admits a
uniform geometric reconstruction. On the Euclidean unit ball the above
product density is at least

    c_N=p^(-N)(2 pi)^(-N/2) exp(-1/2)>0.

For any nonconstant X, use orthogonal coordinates V=y+z, with y in the
two-dimensional span of 1 and u, and z in its k=N-2 dimensional
orthogonal complement. The region |y|<1/2, |z|<1/2 lies inside the unit
ball. Its contribution to the conditional inverse moment is bounded
below by a positive multiple of

    A^(-beta/2) integral_(|y|<1/2)dy
                    integral_0^(1/2) r^(k-beta-1)dr.

This is infinite exactly for beta>=k. Conversely, for beta<k that local
radial singularity is integrable; global finiteness follows from PAS3.1
when the spatial threshold holds. For the constant-ratio Cantor law one
can also see the sharp spatial divergence with bounded velocities:
B<=N and Delta<=AB<=NA, so

    E Delta^(-beta/2) >= N^(-beta/2) E A^(-beta/2).

Consequently its bounded-velocity phase-area threshold is the same exact
`min(delta(N-1),N-2)` threshold as the unconditioned Gaussian example.

For any L>1 and delta>1/L, the offset N_0=2 already suffices in PAS3:
N>=2+L beta implies

    N-2-beta >= (L-1)beta>0,
    delta(N-1)-beta >= delta+(delta L-1)beta>0.

Thus the integer population is automatically at least 3. GPA2.4 has
L=2 L_tail^2/ell^2>=2 and requires
N>=2+L(beta+2), a subset of this sufficient range. The comparison is
valid. It does not compare numerical moment constants across the two
different constructions.

## 4. Variable-ratio Cantor measure: fragile counting step reconstructed

For r_k=k/[2(k+1)], the cylinder length telescopes to
ell_n=2^(-n)/(n+1). Every gap is positive, so assigning mass 2^(-n)
consistently to each of the 2^n level-n intervals defines a nonatomic
probability on their compact intersection E. Its Lebesgue measure is
zero since the cover length is 1/(n+1).

Select n with ell_n<=a<ell_(n-1). A length-2a interval I meets at most
`2a/ell_n+2` level-n intervals. This counting statement remains true
despite the nonuniform gaps: intervals entirely contained in I have
total length at most 2a, and at most two further intervals cross its
boundary. Therefore a slightly stronger version of the source bound is

    rho_*(I) <= (2a/ell_n+2)2^(-n)
              =2(n+1)(a+ell_n) <=4(n+1)a.

Since a<ell_(n-1)<=2^(-(n-1)),

    n+1 < 2+log_2(1/a).

This proves the uniform-in-center estimate `C a log(e/a)` in PAS4.1.
The source's constant 10 is also valid, using
ell_(n-1)/ell_n=2(n+1)/n<=4. For every fixed 0<delta<1,
`a^(1-delta)log(e/a)` is bounded on (0,1/4], and large radii are harmless;
thus a uniform upper bound C_delta a^delta follows. (The intended delta
range is 0<delta<1, as in PAS2.)

Given beta<N-1, choose beta/(N-1)<delta<1 and apply the proved upper
spatial estimate to get PAS4.2. For beta<N-2, both the spatial and
velocity requirements hold, giving PAS4.3. For beta>=N-2, the preceding
radial calculation gives divergence. No assertion about the endpoint
beta=N-1 for the spatial moment alone is needed.

Uniform spatial probability on [0,1] has the upper ball bound 2a, which
proves the same finiteness for beta<N-1; the common velocity obstruction
again forces the exact phase-area threshold N-2. Thus the table of
which moments are finite, for every integer N>=3 and every beta>0,
really is identical for the singular and the absolutely continuous
examples. Moment values, growth rates, and conditional estimates need
not be identical.

## 5. Time scaling and projected occupation

Put a_t=t^(1+1/sigma) and b_t=t^(1/sigma). Under the indicated pushforward,

    A_t=a_t^2 A_1, B_t=b_t^2 B_1, C_t=a_t b_t C_1,
    Delta_t=a_t^2 b_t^2 Delta_1=t^(2+4/sigma)Delta_1.

This gives PAS5.1 exactly, for finite moments and in the extended-value
sense as well. Its exponent is the exponent displayed in GPA4.2 and
GPA5.3. On t in [1/2,1], the set

    E_time={(t,a_t x): t in [1/2,1], x in E}

is compact, as a continuous image of a compact set. Each spatial
section is a dilate of the null set E, so Tonelli gives zero spacetime
Lebesgue measure. Every scaled spatial marginal is supported there;
their time integral is therefore a nonzero singular projected
spacetime measure. The same statement holds for either Cantor choice.

For completeness, the inference obstruction also has a version with
actual spatial densities and bounds uniform in a regularization
parameter. This makes the uniform-integrability statement in PAS6
explicit; it is an additional short reconstruction, not an assertion
that the source constructed kinetic-process approximants.

Take a nonnegative smooth probability mollifier eta supported in [-1,1],
and let rho_epsilon=rho_* * eta_epsilon, 0<epsilon<=1. The uniform ball
estimate is preserved with exactly the same upper function:

    rho_epsilon([x-a,x+a])
      =integral rho_*([x-y-a,x-y+a]) eta_epsilon(y)dy
      <= C a log(e/a)       (0<a<=1/4).

The proof above therefore gives, for every fixed N>=3 and beta<N-2,
an inverse phase-area bound for rho_epsilon tensor nu uniform in
epsilon. Applying the same time dilation gives the exact time factor
with these uniform constants. All spatial densities are supported in
E+[-epsilon,epsilon], and the corresponding spacetime densities are
supported in

    E_time,epsilon={(t,a_t x): t in [1/2,1],
                                      x in E+[-epsilon,epsilon]}.

The Lebesgue measures of these sets tend to zero: by Tonelli they equal
`integral_(1/2)^1 a_t dt` times the length of
`E+[-epsilon,epsilon]`, which decreases to the length of E, namely zero.
Every time-integrated spatial law assigns them the fixed total mass
1/2. Hence these densities cannot be uniformly integrable with respect
to spacetime Lebesgue measure. This establishes the claimed failure of
that inference even for uniformly supported density approximations
satisfying uniform fixed-(N,beta) moment bounds throughout the complete
Gaussian-admissible range. It still says nothing about the numerical
GPA constants or admissible kinetic dynamics.

## 6. Source and hypothesis checks; resulting permitted use

The construction needs no non-elementary external theorem: cylinder
probabilities, orthogonal Gaussian invariance, radial integration,
Tonelli, and the elementary layer-cake identity supply all steps. The
candidate correctly restricts to N>=3 and beta>0, keeps strict
finiteness thresholds, and handles the limiting threshold by
divergence rather than an extrapolated bound. The laws are iid products
of independent spatial and velocity samples. Their velocity support
is compact after truncation; their spatial support is compact and
Lebesgue null. The scaled family is not asserted to satisfy x'=v or
any collision law.

The exact permitted conclusion is that the specified terminal moment
information, considered without further information about dynamics,
cannot by itself force spatial absolute continuity or projected
occupation-density uniform integrability. Even the complete table
of finite moments and the exact kinetic time power do not force this.
A prospective proof using quantitative GPA inequalities may still
use their particular constants, additional conditional control,
transport/collision evolution, or solution-specific information.
Nothing in this audit proves or disproves the launch-message Holder
estimate, nor refutes the validity or usefulness of GPA.
