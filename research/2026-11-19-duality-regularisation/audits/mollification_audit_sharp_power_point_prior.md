# Independent audit: sharp power point-prior collision diagnostic

Date: 19 November 2026 UTC.

CANDIDATE_VERSION: `notes/duality_sharp_power_point_prior_collision_test.md`,
Git blob `67cec2e7f8a88c7f4d733191304df49202d98bbf` (locally verified).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent mathematical reconstruction
by `/root/kinetic_mollification`, a separate live agent from the author.
The complete candidate was read. Its Gaussian/Gamma facts, convexity
argument, first variation and all mark integrals were recalculated.
This is a written review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the unit original point prior, fixed Bessel
scale m, every original increment-even stable row at that point, every
dimension, and the critical reaction comparison. A general-prior
physical coercivity statement and a kinetic regularity conclusion are
not included.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Most fragile step reconstructed

The Gaussian conditional velocity variance for Q_p is

    h^p-(h^(p+1))^2/(2h^(p+2))=h^p/2=epsilon^2,

and the conditional mean is `-x/(2h)`. This proves the exact factorization
P2. Vertical Bessel convolution changes only the conditional velocity
factor, so the x Gaussian integrates out of both the perspective and
its original velocity-jump first variation.

The Gaussian small-ball probability at variance s is bounded above
and below by dimensional constants times
`(1+s/epsilon^2)^(-d/2)`. Its Gamma mixture is therefore comparable to
M(epsilon), and k_epsilon(0) is exactly a dimensional constant times
epsilon^(-d) times the same comparison factor.

The restriction to Gamma variances s>=epsilon^2 retains a structural
fraction of k_epsilon(0). Indeed the omitted integral over
`0<s<epsilon^2` is at most `C m^b epsilon^(2b-d)`, and the subinterval
`epsilon^2<s<2epsilon^2` is at least a fixed multiple of the same
quantity whenever `m epsilon^2<=1`. This comparison is valid also
in the logarithmic and bounded-kernel dimensional cases. On the
retained variances the total Gaussian variance is at least
2epsilon^2, giving the lower Gaussian tail in P4. The upper bound is
radial monotonicity of a centered Gaussian mixture.

It follows that

    r_epsilon(y)<=C M(epsilon)^(-1)
                              exp(-|y|^2/(4epsilon^2)),

and `r_epsilon>=c/M(epsilon)` on the epsilon ball. Raising these
bounds to q-1 in (0,1] gives P6 with constants uniform for 1<q<=2.
The sharp normalization W thus leaves the point-prior face between
two strictly positive fixed constants in all dimensional regimes.

The functional is jointly convex in its two linear observations,
positively homogeneous in the original prior, and invariant under
phase translations. Consequently a mixture of delta_0 and a translated
delta has functional value at most its value at delta_0. This proves
the sign for EVERY original mark before any tail restriction is made.
At fixed h the first variation is a bounded Gaussian-smoothed test;
its velocity section is even. The O(|w|^2) small-mark difference
therefore has a finite full stable integral for sigma<2.

Differentiation of both observation components gives exactly

    D F_h[delta_(0,w)-delta_0]
      =W[q A(w)-(q-1)B(w)-P_q].

The coefficient of P_q is minus one, because the two unshifted
derivatives contribute `-q P_q+(q-1)P_q`. Both A and B are
nonnegative and equal P_q at w=0.

Using the ratio tail and integrating the translated Gaussian gives

    int phi_epsilon(y-w)
               exp(-(q-1)|y|^2/(4epsilon^2))dy
      =[2/(q+1)]^(d/2)
         exp(-(q-1)|w|^2/[2(q+1)epsilon^2]).

After division by the lower P_q bound, this is P10 with a q-uniform
constant. The displayed R_q makes qA/P_q<=1/2. Dropping only the
nonpositive term `-(q-1)B` therefore gives a fixed negative decrement
for every `|w|>=R_q epsilon`. The full-row lower bound then contributes
`-c lambda(R_q epsilon)^(-sigma)`, while every complementary mark is
nonpositive by the previously proved convexity sign. This yields the
claimed `(q-1)^(sigma/2)epsilon^(-sigma)` scale, with no unpaid
positive interior or exterior marks.

## Reaction and limiting-order check

The derivative `epsilon'=p epsilon/(2h)` gives P14 exactly.
Radial monotonicity of Psi_m implies

    M(epsilon)>=|S^(d-1)|epsilon^d Psi_m(epsilon)/d,

so `0<=epsilon M'/M<=d`. Combining with the normalized face bound
gives the positive reaction upper bound `C p d(q-1)/h`.

At p=2/sigma, epsilon^(-sigma)=2^(sigma/2)/h. Because sigma/2<1,
the collision coefficient `(q-1)^(sigma/2)` exceeds an arbitrary
fixed multiple of q-1 when q is chosen sufficiently close to one.
The candidate fixes that q before the small-h limit and retains
`m epsilon^2<=1`. There is no discarded critical boundary face.

The Gamma integral also gives the three small-ball regimes in P7:
power 2b below dimension, power d with a logarithm at equality, and
power d when the velocity Bessel kernel is bounded at zero. This
justifies the stated correction to a coarser epsilon^(2b(q-1)) weight.

## Scope and unresolved interface

Convexity and translation invariance prove the sign at the point
prior; they do not prove it for arbitrary priors under a source-
dependent physical coefficient. The candidate explicitly retains
that limitation and asks for a general conditional-concentration
estimate with the positive row-adaptation part paid separately.

ISSUES: no material issue found in the frozen point-prior diagnostic.
This review does not endorse a general-prior absorption or target
theorem that the source does not state.
