# A balanced-prior Brier endpoint calibration for the soft causal observer

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SBC32**, version 1.
Status: static actual-posterior calibration in d=1. Independent audit
requested. This is neither a native source/history construction nor a
counterexample to the complete reserve-minus-endpoint gate.

STC32, `alternative_soft_tempered_causal_log_kernel.md`, blob
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, gives the full causal
soft observer. ACE32, `receiving_all_order_causal_folded_exponential_corollary.md`,
blob `07e00e12029b08a2f0f8244532a56dbfbd87ec05`, retains its exact
positive Brier endpoint. Both complete sources were read. PEB32,
`native_polynomial_causal_endpoint_ratio_obstruction.md`, blob
`e1b7ff24eaedcc924cf856b889cb708346d59495`, already showed a pointwise
relative endpoint obstruction for a different polynomially tempered
kernel. Here the TRUE optimized Brier risk itself has no generic
linear inverse-age endpoint bound, even with balanced total tag masses
and a common fixed compact physical support.

## 1. Normalized kernel and the claim

Set d=1, fix 0<sigma<2 and 0<a0<min(1,sigma), and fix t>0. Use
STC with m=0 and normalized Levy measure

    M=t int_0^1 int exp[-|w|^a0/s^(a0/sigma)]
                           delta_((s-1)w,w)nu(dw)ds,
    nu(dw)=|w|^(-1-sigma)dw.                       (SBC1)

Its smooth positive density is p. Let the normalized vertical birth
row be `b_*(w)=t exp(-|w|^a0)`. For arbitrary finite color priors,
write P_i=p*mu_i, P=P_0+P_1, u=P_1/P, and

    E=int P_0 P_1/P,
    D_b=(1/2)int dy int b_*(w)nu(dw)
                [P(y)+P(y+D0w)]|u(y+D0w)-u(y)|^2. (SBC2)

There is a family of genuine priors with BOTH tag masses exactly
1/2, for which

    E_R<=C R^(-2-sigma)exp(-R^a0),
    D_b,R>=c R^(-1-sigma)exp(-R^a0),
    D_b,R/E_R>=cR,                  R->infinity.   (SBC3)

The observer and its parameters stay fixed. After the exact kinetic
scaling, the physical priors can all be supported on the same three
phase points and the conclusion becomes

    h_R E_(b,h_R)/E_(h_R)>=cR->infinity.            (SBC4)

Thus a universal bound `E_(b,h)<=C E_h/h` cannot follow from the
actual Brier optimizer, balanced masses, and fixed compact phase
support alone. The complete positive physical reserve is not removed
or estimated in this assertion.

## 2. Full density bounds without loss of the soft-tail coefficient

Put

    g(v)=(1+|v|)^(-2-sigma)exp(-|v|^a0),
    h(v)=(1+|v|)^(-1-sigma)exp(-|v|^a0).            (SBC5)

We prove

    sup_x p(x,v)<=C g(v),
    p_v(v):=int p(x,v)dx<=C h(v),
    c g(R)<=p(0,R)<=C g(R),  R sufficiently large. (SBC6)

All constants are fixed. In particular the exponential coefficient
in SBC5 is retained, rather than weakened in the upper estimate.

Split M at phase-jump size one. The large-jump measure is finite
and, in d=1, has a phase density f. With u=s-1, the map
`(u,w)->(x=uw,v=w)` has absolute Jacobian |w|. Consequently

    f(x,v)=t |v|^(-2-sigma)
       exp[-|v|^a0/(1+x/v)^(a0/sigma)]
       1_(-1<x/v<0) 1_(x^2+v^2>1).                (SBC7)

It is zero when |v|<1/sqrt(2). Therefore

    sup_x f(x,v)<=C g(v),
    f_v(v):=int f(x,v)dx<=C h(v).                  (SBC8)

The second bound uses the interval of x of length |v|. The stronger
birth-time tail factor that could be extracted is not needed.

The following elementary convolution algebra preserves BOTH bounds
with the SAME exponential coefficient. For real v_1,v_2,

    |v_1|^a0+|v_2|^a0
      >=|v_1+v_2|^a0+c_a min(|v_1|,|v_2|)^a0,     (SBC9)

where c_a>0 depends only on a0. To check it, replace the sum's
absolute value by |v_1|+|v_2|, divide by the larger magnitude, and
minimize `[1+r^a0-(1+r)^a0]/r^a0` over 0<r<=1. Its continuous
extension at zero is one, and it is strictly positive on [0,1].

Suppose two phase densities F,G have joint bounds A g(v), B g(v)
and velocity marginal bounds A h(v), B h(v). In their convolution,
on |v_1|>=|v_2|, bound the first density by A g(v_1) and integrate
the second over x_1 to obtain B h(v_2). Since
`1+|v_1|>=(1+|v_1+v_2|)/2`, SBC9 gives an integrable bound

    C A B g(v_1+v_2)(1+|v_2|)^(-1-sigma)
                                             exp(-c_a|v_2|^a0).

The opposite half is handled by interchanging the factors. This proves
the joint convolution bound `C A B g(v)`. The same partition proves
the marginal bound `C A B h(v)`. Iteration therefore has constants
at most exponential in the number of convolutions, which are summable
with the compound-Poisson factorial weights.

The small-jump law has a smooth phase density p_s with joint and
velocity-marginal bounds faster than every tail in SBC5. Here is a
direct justification retaining its full infinite small activity.
Two fixed interior slope bands and sufficiently small velocity marks
give its characteristic exponent

    psi_s(xi)>=c |xi|^sigma-C,       xi in R^2.

Indeed their radial integrals give the truncated stable bound, and
`int_I |u xi_x+xi_v|^sigma du` is a norm power on R^2. The Fourier
integral and all polynomially weighted versions are finite. For a
real vertical tilt theta, symmetry gives

    |exp(C_s(theta+i xi)-C_s(theta))|
       <=exp[-psi_s(xi)],
    C_s(0,theta)<=C theta^2 exp(|theta|).

The exponential tilt is an actual probability law because the jumps
are bounded. Its characteristic function has the displayed integrable
Fourier domination, so its density is uniformly bounded; untilting
gives the same density estimate as the contour formula. Choosing
`theta=epsilon sign(v) log(2+|v|)` with fixed 0<epsilon<1 proves,
uniformly in x,

    p_s(x,v)<=C exp[-c|v|log(2+|v|)].               (SBC10)

The same one-dimensional Fourier argument proves this bound for its
velocity marginal. Polynomial Fourier factors give the same conclusion
for any fixed derivative if needed. In particular p_s obeys joint
and marginal bounds by constant multiples of g and h.

Convolve p_s with the ENTIRE large-jump compound-Poisson law. The
zero-large-jump component is kept, and SBC8--10 plus the convolution
algebra and factorial summability prove the first two assertions of
SBC6. This is a bound on the full density, not a one-jump surrogate.

For the lower bound, the small-jump characteristic function is real,
strictly positive, and integrable. Hence p_s(0)>0 and p_s is bounded
below on a fixed neighborhood of zero. Keep exactly one large jump
with

    |w-R|<=delta,       -delta/R<=u<=0,

where delta>0 is fixed small enough. Then
`(0,R)-(uw,w)` stays in that neighborhood. Also
`|w|^a0/(1+u)^(a0/sigma)=R^a0+O(R^(a0-1))`, and |w| is comparable
to R. Its true measure in slope/mark coordinates is therefore at least

    c R^(-1-sigma)exp(-R^a0) (delta/R)delta.

The positive probability of having exactly this one large jump proves
the lower bound in SBC6. This step uses a0<1, as does the convolution
algebra.

## 3. The actual balanced prior and posterior

Fix L_R=C_*R with one constant C_*>2, and define

    epsilon_R=p(0,R)/p(0,0),
    mu_0=(1/2)delta_(0,0),
    mu_1=(1/2)[epsilon_R delta_(0,R)
                           +(1-epsilon_R)delta_(0,L_R)]. (SBC11)

For large R, epsilon_R is in (0,1/2) and is comparable to g(R).
Both original tag masses are exactly 1/2. All priors and the Brier
optimizer below are computed from THIS same experiment.

STC's global first relative derivative bound implies uniform local
comparison of p at any two points at a fixed sufficiently small
distance. Choose one small delta_0>0. On the ball of radius delta_0
about (0,R), the rare contribution to P_1 and P_0 are comparable:
their central values are both `(1/2)p(0,R)`. The far main color-one
contribution is nonnegative and is bounded by `C g((C_*-1)R)` there,
which is negligible relative to g(R). Thus the TRUE optimizer
`u_R=P_1/(P_0+P_1)` stays in a fixed compact subinterval of (0,1)
on that ball.

On a fixed small ball about zero, P_0 is bounded below, while P_1
is at most `C[epsilon_R p(0,R)+g(C_*R)]`, which tends to zero.
After decreasing delta_0 and then taking R large, there is a fixed
c_0>0 such that

    P(y)>=c_0,   u_R(y)<=c_0/4,
    u_R(y+D0w)>=c_0

whenever y is in a sufficiently small ball about zero and
`|w-R|<=delta_0/4`. Constants can be renamed so c_0<1/4.
This gives the endpoint lower bound in SBC3 directly from the
nonnegative formula SBC2, since on this mark interval

    b_*(w)|w|^(-1-sigma)>=c R^(-1-sigma)exp(-R^a0).

There is no substituted decision, far-output indicator loss, or
pointwise generator in this calculation.

For the risk upper bound, Q(A,B)=AB/(A+B) is subadditive in B,
and Q<=B. The rare component therefore contributes at most
epsilon_R/2. The far main component contributes at most

    (1/2)int min(p(y),p(y-D0L_R))dy
          <=C int_(|v|>=L_R/2) h(v)dv.             (SBC12)

The last estimate splits at the midpoint of the two velocity centers.
Because `(C_*/2)^a0>1`, its stretched-exponential rate is strictly
faster than g(R); it is therefore O(epsilon_R). This proves the risk
upper bound and the diverging ratio in SBC3.

## 4. Fixed compact physical support and exact scope

Return to any fixed physical STC parameters b,c with t=b c^(-sigma).
Choose

    h_R=(c R)^(-sigma).

The kinetic scaling sends the three normalized support points in
SBC11 to `(0,0),(0,1),(0,C_*)`, independently of R. Their masses,
including epsilon_R, remain as specified. The density determinant
cancels from E. The physical birth measure changes by the factor
`h_R^(-1)` to the normalized birth in SBC2. Thus SBC4 follows.

The same calculation shows that, on this family,
`log(1/E_R)` has order at least R^a0 and, from the local ambiguity
ball, also at most a constant times R^a0. Hence a generic linear
endpoint clock cannot be rescued by ignoring the actual optimizer
or imposing balanced masses. The endpoint/current comparison must
use additional structure or a stronger nonlinear error scale.

The priors vary with R. No one physical Markov history, original
native profile, common-fold source, or source-safe selector has been
constructed here. In particular taking a constant carried label and
a constant physical stable row leaves a positive physical reserve
that can pay this endpoint; SBC3 does not discard that reserve and
then infer failure of ACE6. Its exact conclusion is only the failure
of a generic isolated `C E/h` endpoint bound for this genuine soft
observer and its genuine Brier posteriors.
