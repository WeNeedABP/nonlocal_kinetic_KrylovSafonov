# The actual pair trace at the critical quadratic power

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete sharpening candidate; independent audit requested.
This improves PCT/PTF to power p=2 and time exponent beta for every
0<sigma<2. Arbitrary-source occupation domination is still unproved.

## CPT1. Bounded transformed velocity and an exact product identity

Use the actual law and independent copies from PCT. Set

    D=X-X',   W=V-V',
    Y=psi_(2B)(V)-psi_(2B)(V'),

where psi_(2B) is smooth, bounded, strictly increasing and equal to
the identity on [-2B,2B]. As proved in PCT2,

    dY=dN+b_t dt,   |Y|<=M_B,   |b_t|<=C_B,

with N a square-integrable martingale with bounded bracket rate.
These facts use evenness and the stable upper bound, not any moment
of the original velocities. Globally YW>=0; on the B velocity patch,
Y=W.

For a real level z and delta>0, let F_(z,delta) be the continuous
nondecreasing ramp which is zero below z, one above z+delta, and
linear between them. Since D is pathwise absolutely continuous,
the Lipschitz chain rule gives

    dF_(z,delta)(D_t)
         =delta^(-1)1_(z<D_t<z+delta)W_t dt.

At the two ramp corners D'=0 for almost every time on that level
set, so their arbitrary derivative convention is immaterial. This
continuous finite-variation process has zero quadratic covariation
with Y. Product Ito therefore gives, between bounded stopping times
S<=U<=T,

    E[delta^(-1) integral_S^U
          1_(z<D_t<z+delta)Y_t W_t dt | F_S]
       =E[Y_U F_(z,delta)(D_U)-Y_S F_(z,delta)(D_S)
              -integral_S^U F_(z,delta)(D_t)b_t dt | F_S]
       <=2M_B+C_B T.                                (CPT1)

The martingale integrand is bounded and predictable. The left-hand
integrand is nonnegative; its integrability follows from the product
identity and the integrable right-hand terms. Alternatively, stop
the path variation first and apply Fatou to obtain the same bound.

Consequently, uniformly over z and delta,

    delta^(-1) E integral_0^T
      1_(z<D_t<z+delta)1_(|V_t|,|V'_t|<=B) W_t^2 dt
                                                    <=2M_B+C_B T. (CPT2)

In particular PCT's finite-mass conclusion holds at p=2, in either
orientation, and for every p>=2 by W_+^p<=(2B)^(p-2)W^2 on the patch.

## CPT2. Conditional control of actual right-moving level visits

Call t a right-moving visit of level z if D_t=z and W_t>0. Cadlag
velocities give a strictly increasing outgoing D segment immediately
after each such visit. This definition includes possible visits at
velocity jumps; it needs no two-sided differentiability at the visit.

For a visit with |V_t|,|V'_t|<=B and speed u=W_t, right continuity
and psi_(2B)'s identity neighborhood imply

    lim_(delta->0) delta^(-1) integral_(the outgoing segment)
       1_(z<D_r<z+delta)Y_r W_r dr = u.              (CPT3)

One may see this by changing variable from r to D_r on that segment:
the integral is the average of Y at levels from z to z+delta, and
Y tends to u as the levels decrease to z.

For any finite collection of distinct visits before U, choose disjoint
outgoing segments. They give a lower bound for the nonnegative
integral in CPT1 once delta is sufficiently small. Taking its liminf,
then the supremum over finite collections, proves the pathwise Fatou
bound for the sum of their speeds. The visit sets with speed at least
c>0 are finite on a compact time interval: repeated visits require
returns from positive to nonpositive W, while a cadlag path has only
finitely many oscillations of any fixed positive size. The union over
c=1/n is therefore countable, and the nonnegative sums are measurable
by successive hitting-time enumeration.

Conditional Fatou applied to CPT1 now gives

    E[ sum_(t in [S,U): D_t=z, W_t>0,
                          |V_t|,|V'_t|<=B) W_t | F_S]
                                              <=2M_B+C_B T.  (CPT4)

It includes a right-moving visit at S itself if present; its outgoing
segment is available whenever S<U. The endpoint U is excluded.
Ordinary positive transverse crossings in the area formula are a
subset of these right-moving visits.

## CPT3. Stop at the first visit and retain the source label

Now assume the stable lower floor and work on an interval I=[a,a+h]
with a>=a0>0. Fix c>0 and let tau_c be the first time in [a,a+h)
such that

    D_t=z,    W_t>=c,    |V_t|,|V'_t|<=B.

This is the debut of a closed state set for a cadlag adapted process,
hence a stopping time in the usual completed filtration. If finite
before a+h, it is attained: a sequence of hits decreasing to its
infimum and right continuity give a hit at the infimum. Every hit
has a right-moving outgoing segment because W_t>=c>0.

The sum of bounded-patch crossing speeds at visits with W>=c is
zero before tau_c and is bounded by the sum in CPT4 after tau_c.
Condition at tau_c and keep its complete actual source history.
There is no Markov assumption and no future event inserted into
a compensator. We obtain

    E sum_(visits in I with W>=c) W
                <=(2M_B+C_B T) P(tau_c<a+h).         (CPT5)

The first-visit probability is exactly controlled as in PTF3.
Outside an event of probability C_B h, neither original velocity
changes by more than B during I. A visit in the B patch then forces
both initial velocities to be at most 2B, all velocities in I to be
at most 3B, and

    |D_a-z|<=6Bh.

The independent copies and buffered one-copy PTC concentration bound
give, uniformly in z and c,

    P(tau_c<a+h)<=C_B(h^beta+h),       0<beta<1.     (CPT6)

Let c decrease to zero in CPT5 and use monotone convergence. For
every level z the expected sum of all bounded-patch right-moving
visit speeds in I is at most C h^beta.

## CPT4. Coarea gives the sharp range currently available

At ordinary differentiable crossings, the area formula identifies
the level weight for the p=2 tube integral as the crossing speed W.
Those crossings are included in CPT3's visit sum. Therefore, for
every real z and delta>0,

    delta^(-1) E integral_I
      1_(z<D_t<z+delta)1_(|V_t|,|V'_t|<=B) W_+^2 dt
                                                     <=C h^beta. (CPT7)

This is uniform in the spatial level, tube width, and buffered time
interval. The same estimate holds for p>=2 after multiplying by
(2B)^(p-2). When sigma<1, PCT4a already gives the complementary
range p>1+sigma, with the same first-visit estimate and hence the
same time exponent beta.

Thus the currently proved ranges are p>=2 for all 0<sigma<2, and
p>1+sigma when sigma<1. The corresponding time-measure limits have
the stated beta-Frostman and lower-energy consequences. Neither the
critical product identity nor stopping at the first visit controls
an arbitrary Borel source weight by its ordinary occupation. FCS
shows why the upper-activity and marginal-concentration parts alone
cannot supply that additional assertion.

