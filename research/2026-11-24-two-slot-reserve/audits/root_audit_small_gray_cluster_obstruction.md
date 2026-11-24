# Independent audit of the small-gray static obstruction

Date: 24 November 2026 UTC. Auditor: `/root`.

CANDIDATE_VERSION: GSO38, `../notes/challenge_small_gray_isolated_cluster_obstruction.md`,
Git blob `b12788ed9342dc4823b4641268c6d3404b469340`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction by the root
of a collaborating agent's complete written argument. The root requested
that both colored cohorts and full stable tails be retained, but did not
author the resulting proof. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: checked the static finite-prior counterexample
to a uniform two-slot W7 inequality, its smooth true receiving fields,
decoupling, whole-kernel bounds and all-order parameter selection. No
realization on the native optimized history, source-feasible global cap
construction, classical PDE counterexample, or target refutation is checked
or claimed.

VERDICT: NO_GAP_FOUND in the stated static scope.

## Most fragile step reconstructed: full-current block decoupling

For fixed p,k,delta and collar R, source decisions lie in a compact finite
box. Concavity and one-homogeneity of x^(1-p)y^p yield the block lower
bound; separate subadditivity yields the cross-block upper bound. Each
cross term is bounded by a finite sum of Gaussian affinities. With
Gamma=pI their exponent is -(1-p)|z_j-z_l|^2/2, so it tends to zero
as transverse separation T tends to infinity. Strict convexity of the
quadratic term, with positive fixed atom weights, forces convergence of
the unique optimizing source vector. The weights may depend on p; this
step fixes p first and needs no uniform-in-p optimizer convergence rate.

All active colored atoms have first coordinate zero, whereas only the
gray atom has first coordinate a_1. Thus differentiation of the actual
Gaussian sums gives exactly D log R_i=-a_1 theta_g/p. This identity
does not depend on transverse separation or on colored amplitudes.
It supplies uniform-in-T logarithmic first and second derivative bounds
for B_i on physical lines. At an active flat source the scalar implicit
equation has the derivative

    D log s=-(1-s)/(s+(m-1)(1-s)) D log B.

The fraction is at most 1/(m-1). Its derivative in s is the negative
reciprocal square of the denominator; maximizing
s(1-s)/(s+(m-1)(1-s))^3 gives a bound C/m. These facts reproduce
|Ds|<=C and |D^2s|<=C/p, hence a paired completed-current bound
C_(p,k,R) min(h^2,1), integrable for every fixed 0<sigma<2.

For local convergence of B, at an active source use its positive local
colored Gaussian contribution as a lower bound for A_i. Since the
power p-1 is negative, this gives an upper domination by the block
integrand plus terms whose Gaussian integral is a cross affinity times
a bounded-on-compact-h factor. Physical-coordinate differences of remote
atoms are bounded independently of T. The cross terms vanish. On an
inactive receiving tube the canonical s_i is zero, so B_i is not needed
in the matched Euler expression. Boundedness of R_i^p deals with J_i.
This establishes convergence on compact physical-mark sets. The preceding
uniform integrable majorant then establishes convergence of the absolute
paired-current difference on the FULL stable measure, and therefore
uniform convergence after multiplication by any bounded even row.

The singular origin and infinite receiving tails are thus covered by
different explicit parts of the same argument; neither is omitted.

## Rare block, Fisher and parameters

The scalar source optimum is s_*=1/(1+A_p) because k epsilon=1.
The exact Gaussian affinity bounds give A_p -> D=exp(-|a|^2/2)>0.
Near the gray output Gaussian, the tilted mass tends to s_*^2 D and
theta_g tends to one. The global tilted mass upper bound closes that
limit, yielding p V_Q -> a_1^2 D/(1+D)^2. The same bounded score identity
proves Fisher decoupling at fixed p as T tends to infinity.

The rare source weight 1/k cancels the k in the matched Euler bounds.
The gray source contributes only bounded J. Pairing the true marks gives
the min(h^2/p,|h|,1) bound and its integrated orders
1, log(e/p), p^(1-sigma), respectively. Compact collars cost at most
C k R^(-sigma) for the full four-atom current and the allowed native
energy. R is chosen before T, so dominated convergence constants are
allowed to depend on that finite R.

For beta=sigma/2, a>max(0,2-2/sigma) and
a<b<1-beta+a beta, the proposed reserve is comparable to
delta k^beta=p^(b-a beta). The current/reserve ratio is
I_sigma(p)/k^beta ->0, including the logarithmic sigma=1 case.
The permitted Cp error/reserve ratio is
p^(1-beta+a beta-b) ->0. Such a,b exist for every sigma<2.
The successive finite choices of R and T make the physical tails and
decoupling errors smaller still. Both colored masses remain >=1/4.

Under uniform phase rescaling by rho, current, native energy and both
terms on the right of W7 scale by rho^(-sigma). The bounded-support
variant therefore has exactly the same violation. The rescaling does
not manufacture a native temporal history, and the source explicitly
does not claim one.

## Consequence and retained limits

The blanket static W7 inequality is refuted even after imposing small
gray mass, two positive colored cohorts and the stated conditional
parameter range. This removes one possible algebraic route to the
native-history premise. It does not refute that narrower premise or
the target Hölder estimate. The next useful question is an estimate
retaining an actual complementary gray feature, or a proved native
history mechanism that rules out/pays the isolated gray configuration.
