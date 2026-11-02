# Independent audit of the transport-adapted angular crossing barrier

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `root_angular_critical_crossing_barrier.md`, complete ACB1--5,
blob `be81c77cc49a19bdc871382c798c26f9bbe045f9`.
Outcome: **NO_GAP_FOUND** in the stated scalar-row perturbative scope.
The arbitrary-contrast and source-domination gaps remain explicit.

## AAC1. Critical scalar positivity and openness below it

The revised ACB1 verification is elementary and absolutely justified.
In the cosine representation of |y|^q, Gaussian convolution inserts
exp(-xi^2/2). The symmetric jump difference has absolute double
integral bounded by a constant times
integral_0^infinity exp(-xi^2/2)xi^(sigma-q-1)dxi, finite because
q<sigma. At q_*=sigma-1 the remaining cosine integral is the positive
Gaussian transform. Thus ACB1 follows without passing an unregularized
endpoint power formula through a convolution. The equivalent stated
positive-delta distributional identity has the same sign.

The Gaussian tail expansions and their derivatives give

    T_q E_q(u)=(qa/k)|u|^q+O(|u|^(q-1)),
    T_q O_q(u)=(qa/k)sgn(u)|u|^q+O(|u|^(q-1)).

The first leading sign is positive at BOTH tails. The adverse set is
compact; the Gaussian source has a positive minimum on its closure.
Choosing b small therefore makes A L_0 E+b T E positive for every
A in the compact amplitude interval. Its growing tails and compact
positivity yield the asserted lower bound c(1+|u|)^q.

For q near q_* the Gaussian-smoothed profiles have uniform C2 bounds
on compact sets and common integrable stable growth. Their generator
integrals vary continuously. The favorable transport tails persist
uniformly, while the absolute jump integral has size at most
C(1+|u|)^(q-sigma). Therefore the strict inequality persists for some
q<q_*, q>0, and then for a sufficiently small signed even row
perturbation. No fundamental-solution identity is asserted below q_*;
it is ordinary openness of a strict kinetic inequality. The odd term
is bounded by the same positive angular weight, so a fixed large M
pays it.

## AAC2. Exact kinetic scaling and interface sign

With r=(b|D|)^(1/k), u=sgn(D)Y/r, direct differentiation on BOTH
half-planes gives

    Y partial_D [r^q F(u)]=b r^(q-sigma)T_q F(u).

The two sign changes on D<0 cancel. The rescaled row is
r^(1+sigma)K(rw), with reflection when D<0; evenness removes that
reflection. Its amplitude interval and perturbation bound are
unchanged. Hence ACB6 has the correct factor b, with no missing power
or implicit coefficient regularity.

At D=0 the one-sided limits are
(M+sgn(Y))|Y|^q and (M-sgn(Y))|Y|^q. Their difference, multiplied by
the transport velocity Y, is 2|Y|^(q+1), with the correct positive sign.

## AAC3. The origin is paid by D-only smoothing

For the shifted smoothed power profiles,
|F''(u)|<=C(1+|u|)^(q-2). Thus

    |U_YY(D,Y)|<=C(|Y|+(b|D|)^(1/k))^(q-2).

At Y=0 the singularity in D has exponent (q-2)/k>-1, since
k=1+sigma>2 and q>0. This bound is locally integrable and dominates
the same derivative at all nearby Y. It proves continuity of the
second Y derivative after D convolution, including at Y=0. No
additional radial regularization is needed, and none is inserted that
could alter the angular inequality.

For completeness, the transport remainder admits the direct bound

    |Y U_D|<=C[r^(q-sigma)+r^(-sigma)|Y|^q]

away from the jump interface. Both powers are locally integrable in
D: their exponents are (q-sigma)/k>-1 and -sigma/k>-1. The generator
has the independently integrable bound in ACB4. Therefore the
distributional interface calculation and its convolution are valid.

Holding the actual current row fixed under D convolution is legal
because the angular inequality holds for every row in the stated
class. The coefficient is not convolved and the future law is not
frozen. The test's q-Holder bound in Y is uniform in D, so the error
from arbitrary large marks outside r_* is a finite constant.

## AAC4. Actual-law transfer and conclusion

The nonnegative test has growth at most
C(1+|Y|^q+|D|^(q/k)), uniformly in the D mollifier. An upper-row
maximal estimate of order q' with q<q'<sigma supplies the needed
endpoint uniform integrability on a finite conditional horizon.
Stopped Ito, then Fatou, therefore pays the tube term. No moment of
order q+1 and no future-dependent compensation are used.

The one-sided mollifier captures an initial right-moving visit using
its outgoing segment. The already audited BPT/CPT first-hit and
coarea arguments then give the bounded-velocity, buffered time-Frostman
trace for p>=1+q. Since q was chosen below sigma-1, this really crosses
the stable trace exponent: p_0<sigma for 1<sigma<2 in the stated
perturbative row class.

The proof does not provide such a q for arbitrary ellipticity
contrast, a uniform choice as sigma approaches 1, or domination of
mixed graph/complement traces by ordinary source occupation. Those
limitations are mathematically material and correctly retained.
