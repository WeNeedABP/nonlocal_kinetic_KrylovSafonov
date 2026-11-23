# Audit of the critical Gaussian two-atom power current

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.

Exact source: `../notes/challenge_critical_gaussian_two_atom_power_current.md`,
Git blob **0c60e49057b164edae5dbefe9799bc3ee3378dc4** (CGT37).

Verdict: **NO_GAP_FOUND in the stated fixed-data, equal-height, two-atom
critical-scale asymptotic and literal-copy scope**. This audit does not
extend the result to unequal heights, a general prior, an annealed random
covariance, or a native selected history.

I read the complete source and independently reconstructed the all-shift
colored estimate, all-branch negative-part domination, limiting minimum,
and full variance-copy passage. I authored PRL37, which CGT distinguishes
from its critical scaling, and PFT37, whose unequal-height warning is
consistent with the explicit restriction here. Those contributions are
disclosed; they are not an independent origin of the present result.

## 1. The exact posterior floor and the base term

For `alpha=1-p`, concavity gives

    0 <= 1+t^alpha-(1+t)^alpha <= min(1,t^alpha) <= t^(alpha/2).

For a normal log odds with variance A/p, its half exponential moment is
the square root of its full exponential moment multiplied by
`exp(-alpha^2 A/(8p))`. Dividing by `1+z` and using
`sqrt(z)/(1+z)<=1/2` proves G4 uniformly in the shifted mean. In
particular, the literal `B_p>=p` floor is present on every mark, including
the large receiving tail. It is not replaceable by a pure exponential.

Multiplying the log odds by p gives a normal random variable with
variance Ap. The scalar scaled logistic powers converge uniformly to
`1+exp(-|x|)`, up to an O(p) error. Its Lipschitz constant and the normal
first moment give the O(sqrt(p)) uniform convergence in G5. On the
neighborhood `|b.w|<A/4`, the mean stays a positive distance from the
transition. A smooth split away from that transition gives uniform first
and second derivatives; differentiated Gaussian tails cost only powers
of 1/p against `exp(-c_A/p)`.

## 2. Full-mark lower domination does not assume the central branch

Gaussian averaging preserves log-convexity of the colored function by
Holder, and differentiating its logarithm bounds its slope by
`alpha |b|/p`. At a fixed receiver mean m, the exact pure-power minimum is

    2 m^k sqrt(B_+ B_-) cosh(zeta/(k-1))^(-(k-1)).

Log-convexity and `log cosh x<=x^2/2` give the displayed effective
coefficient in G7. Minimizing the residual tangent over every m>=0 gives
exactly

    -2(k-1)B_p(0)[exp(zeta^2/(2(k-1)^2))-1].

Since `(k-1)B_p(0)` and `|zeta|/(k-1)` are uniformly bounded at fixed
Gaussian data, with the latter O(|w|), this is O(-|w|^2) near zero.
Dropping the true cap for this lower comparison is in the correct
direction. No mean-preserving restriction has been introduced.

On the actual compact receiver interval [0,U], the r-power Bregman
remainder at 1 controls `(s-1)^2`. The base increments therefore cost
only a constant times their squared first increments and their paired
second increment. G5 controls both by O(|w|^2). Away from zero all
receiving terms are nonnegative, while the sending price and receivers
are bounded. This proves the uniform full-stable negative majorant G8,
including every source-reserve ratio in its stated compact interval.

## 3. The hard thresholds retain both source price and cap

G4 gives the exact limiting thresholds 1 and `exp(-|b.w|/ell)`. At the
threshold endpoints the colored terms still tend to zero; above them
they diverge. Compactness of the true receiver interval gives the
limiting minimum, uniformly in the source-reserve ratio. Because U>=1,
the physical cap introduces no additional restriction on this limiting
rectangle. It remains essential in the prelimit domination.

The full sending price tends to `rD+c(1+E)`. The condition
`D>=2/eta` makes the limiting objective decreasing in each receiver,
which justifies the boundary minimizer in G10. In particular, the
positive paired source of the added `M_r U_r` has been included;
adding only its convex birth would give a different formula.

For y in [0,1], the D terms are nonnegative after
`y^r-1>=-r(1-y)`. The remaining non-E terms leave ell(1-y), and
the E terms use

    y^ell+y^c-2 >= -(ell+c)(1-y).

This gives exactly G11. The negative majorant from section 2 allows
Fatou with any measurable varying row in the fixed box. Multiplication
by the row changes `eta` into the fixed delta in the retained positive
term. Integrating the annulus `ell<=|b.w|<=2ell` has stable mass
`C_sigma ell^(-sigma)|b|^sigma`, proving G12. The zero-b case is
correctly separated.

## 4. The whole capped copy includes its changed decision

For the receiving covariance `p[Gamma_0+2vLL^T]`, the same critical
posterior limit gives G13. The source power factor is exactly u^c.
The substitution s=pv in the complete variance measure cancels the
observer intensity factor p^(sigma/2). This is the literal finite-copy
functional difference, so adaptation is already counted once.

For clarity, the derivative bound used at v=0 is the exact concave
two-slot heat identity. Its entropy prefactor is p(1-p), and
`d Gamma/dv=2pLL^T` supplies a second factor p. The remaining weighted
log-posterior gradient square is bounded by C/p^2 on 0<=v<=1, since
the two-atom logarithmic derivative is a posterior number in [0,1]
times the fixed separation acted on by the inverse covariance. The
entropy weights integrate to at most 2. Thus the derivative is O(1),
uniformly in p. This proves the required `C min(v,1)` domination;
a mere pointwise limit would not have sufficed at the variance origin.

For a fixed physical cap the tail beyond B/p has vanishing variance
measure. For an exactly scaled cap, the entire tail remains at its
literal capped receiving covariance, as stated in G14. Neither tail
is discarded at finite p. The matrix rank-update identity bounds
`A-A(v)` by `2v|b|^2`; stable integration of the resulting minimum
with 1 gives the claimed `C_sigma |b|^sigma` copy bound. Since
u^c<=u^r, a sufficiently small fixed copy coefficient is compatible
with the positive physical limit G12.

## 5. Scope retained

The constants in the negative majorant may depend on the fixed source
height and Gaussian data. No uniform random-covariance or unequal-height
conclusion follows from this audit. The paid baseline ledger is an
available native-history resource, but the static two-atom construction
does not itself produce such a history or a new optimizing law. The
complete native current problem therefore remains open. No correction
is requested within the declared scope.
