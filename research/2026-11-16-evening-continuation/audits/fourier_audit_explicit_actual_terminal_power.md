# Independent audit of the explicit actual terminal power barriers

Date: 2026-11-16 UTC. Auditor: `/root/fourier_contrast`.
Verdict: **NO_GAP_FOUND at the stated actual-law concentration scope.**

Target: TPD26 version 1,
`notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
exact blob `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`.

I read the complete target and independently reconstructed both barriers,
their full-row signs, the bounded actual supermartingale argument and the
kinetic projection/time change. I also read SVS1--13 at exact blob
`9dce9829c633bccbe2fe62fb62fa0976eafd9fa4` and its matching complete
audit `0478ad626db295076017c92cd858bc13bb349dac`. CPC/PTC's inherited
positive-power scope was already recovered in this run; no claim of a
new all-contrast target regime is inferred from TPD.

## 1. The Student barrier has the required sign for every actual row

For `F(y)=(1+|y|^2)^(-theta)`, its Hessian is

    D2F=-2theta(1+|y|^2)^(-theta-1)I
        +4theta(theta+1)(1+|y|^2)^(-theta-2)y tensor y.

Its radial eigenvalue is proportional to
`(2theta+1)|y|^2-1`. At `theta<=1/8`, this is negative throughout
the ball of radius `3/8`. Thus when `|y|<=r0=1/8` and
`|w|<=2r0`, the whole Taylor segment is in a concavity ball, giving
`delta_w^2 F(y)<=0`. If instead `|w|>2r0`, both translated radii
are at least `|y|`, so radial decrease gives the same sign. This
checks every physical mark, not just a selected annulus.

On `1<|w|<2`, the difference between the two fixed squared radii
in TPD4 is bounded below by a positive constant times theta. Every
paired increment is nonpositive, so the lower ellipticity rho can
be used in the correct direction. The annulus gives

    L_k F(y)<=-c rho theta<=-c rho theta F(y)

on the central ball. Angular and radial dependence of the actual
row do not affect this pointwise conclusion.

For the global absolute estimate, the relative Hessian bound handles
`|w|<=1`. For larger marks,

    [2(1+|w|^2)]^(-1)
      <=(1+|y+w|^2)/(1+|y|^2)<=2(1+|w|^2).

The mean value formula for the negative theta power gives exactly the
displayed relative bound with factor
`theta log(2+|w|)(1+|w|)^(2theta)`. Its stable tail integral is finite
uniformly for the chosen theta, because `2theta<=sigma/4`. Hence
`|L_k F|<=C theta F` holds for all rows in `[rho,1]`, without a
velocity first moment or a truncated tail.

## 2. Rescaling and the positive all-contrast exponent

In the self-similar variables the differential expression is

    -beta F/sigma -(y.grad F)/sigma-R^(-sigma)L_k F.

Inside the central ball, the last term is at least
`c0 rho theta R^(-sigma)F`, while the first costs
`theta c2 rho F`. The stated choice of c2 leaves a positive margin.
Outside that ball,

    -(y.grad F)/sigma
      =(2theta/sigma)|y|^2/(1+|y|^2)F>=theta d0 F.

The global generator bound costs at most `theta d0 F/2` and the
beta term at most `theta d0 F/4`. Thus TPD5 has the claimed
nonnegative sign at every y. All rescaled rows retain evenness and
the same interval; no averaged or comparison row replaces them.

For `tau=s+r^sigma`, the space rescaling in W_r is
`R tau^(1/sigma)`. Applying the stable generator consequently
produces exactly the factor `R^(-sigma)/tau`, while differentiating
the prefactor and the argument produces the two other terms above.
This verifies TPD6, including its sign and scaling.

The normalization at s=0 is independent of r, and W_r is bounded
by a structural constant. Its derivatives and full jump generator
are bounded on each fixed-r finite time interval. Applying the
actual jump formula to `W_r(t-s,Z_s-a)` therefore gives a bounded
supermartingale. The upper bound on its initial expectation proves
TPD7. The absence of an initial moment assumption is legitimate:
the test is bounded and its stable jump integral is controlled.

Returning from the normalized row `[lambda/Lambda,1]` multiplies
physical time by Lambda. The resulting exponent is indeed

    beta=c(m,sigma)lambda/Lambda,

with a positive c independent of the contrast ratio. The separate
choice of c2 ensures `beta<min(1,sigma)`. The trivial probability
bound one gives the stated minimum in TPD1.

## 3. The exact stable kernel yields the near-constant exponent

SVS supplies the constant isotropic density with precisely TPD's
unscaled Levy convention, its scaling, a positive two-sided tail
bound and the displayed Hessian estimate. No variable-coefficient
heat kernel is being assumed.

I checked the extra absolute-curvature estimate TPD8 directly. On a
fixed ball, bounded Hessian and bounded density control the small and
large marks, and compact positivity supplies the relative lower bound.
For `|y|>2`, marks below `|y|/2` have Taylor segments staying a fixed
fraction of |y| away from zero. They contribute

    C |y|^(-m-sigma-2)|y|^(2-sigma)
       =C |y|^(-m-2sigma).

On the complementary marks, the incoming density is integrated
against a kernel bounded by `C |y|^(-m-sigma)` and has total mass
one. The outgoing density is multiplied by at most
`C |y|^(-sigma)`. The lower stable tail bound pays both pieces.
Scaling then gives `J_s<=B p_s/s` for every s>0. In particular the
large incoming term has not been treated as an outgoing relative
derivative bound.

For the second barrier, differentiation of

    r^beta (s+r^sigma)^((m-beta)/sigma)p_(s+r^sigma)

and use of the exact stable equation cancels L0. At the actual sender,
the perturbation satisfies

    |L_e p_(s+r^sigma)|<=epsilon J_(s+r^sigma).

This leaves precisely

    [(m-beta)/sigma-epsilon B]V_r/(s+r^sigma).

Thus every positive beta at most `m-sigma B epsilon` is valid. There
is no need to differentiate the physical coefficient or its time
dependence. The assertion is vacuous if that upper endpoint is not
positive, as it should be; the first barrier remains available there.

At s=0 the terminal majorant is `C3 p_1(y/r)`, independently of
beta. At later times the stable tail gives the claimed weighted
bound, with prefactor `r^beta/(a0 t+r^sigma)^(beta/sigma)`. Both
the barrier and its fixed-r derivatives are bounded. The same actual
supermartingale argument proves TPD10. At epsilon=0 the endpoint
beta=m is allowed and has the expected stable density-scale power.

## 4. Conditional scope and exact kinetic clocks

The proof does not use the Markov property. A predictable row
depending on the complete past still satisfies the pointwise barrier
inequality at each actual sender. After a stopping base time, the
bounded jump-formula argument works conditionally for a fixed
elapsed duration and a center measurable at that base time. It does
not allow an anticipating center or a terminal endpoint chosen from
the later path. The target states that distinction correctly.

For the vector kinetic focus

    Y_s=X_s+(t-s)V_s,

the finite-variation product rule cancels transport and leaves
`dY_s=(t-s)dV_s`. Its transformed jump measure is the original even
row multiplied by `(t-s)^sigma`, with its argument rescaled. Passing
to the deterministic clock `int_0^s(t-u)^sigma du` restores the same
stable comparison interval. A change of symmetric truncation radius
creates no compensating drift because the row is even on every
finite annulus. The original absence of a continuous martingale
part is also preserved.

The clock is strictly increasing before the single terminal zero of
its rate. There is no loss from that endpoint: V has a finite cadlag
path on the compact interval, X is continuous, and `(t-s)V_s` tends
to zero. Thus the terminal focal value is exactly X_t. The spatial
scale is `A_t^(1/sigma)` with
`A_t=t^(1+sigma)/(1+sigma)`, as in TPD11.

For a scalar affine phase, integrating orthogonal mark hyperplanes
multiplies both ellipticity endpoints by one common positive constant
and multiplies operational time by the indicated `|b+(t-s)a|^sigma`
factor. It preserves the relative contrast. Degenerate zero phase is
excluded, and an isolated zero of the affine vector is harmless.

## 5. Native application and exact verdict

In one spatial dimension the near-constant choice may be made strictly
above `sigma/(1+sigma)` under the stated strict inequality on epsilon.
A buffered positive parent age then gives a uniform concentration
constant. Domination by a fixed multiple of an original cohort law
and finite mixtures preserve the unnormalized upper bound; no uniform
constant on arbitrarily small normalized birth fibers follows for
free. The target invokes only the former, unconditional statement.

The note correctly keeps DPF's post-source constant reference and the
actual source/current gate separate. It also credits the inherited
all-contrast positive-power theorem and the already complete
small-contrast target. The new direct barriers provide an explicit
linear all-contrast exponent and a near-constant exponent approaching
the ambient dimension. They do not imply density, common overlap,
or the unrestricted Hölder estimate. No gap was found within those
precise boundaries.
