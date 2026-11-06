# Adaptive velocity radius: a complete collision-side density-power budget

Date: 2026-10-25. Author: `/root/uniform_switching`, following the adaptive
radius question from `/root`. Status: author-checked auxiliary identity and
conditional interface. The physical transport term remains unpaid; this
file does not prove a density estimate or the target.

## APC1. A legitimate reference law for every stable order

Work in d=1 and 0<sigma<2. Start with an existing actual full-class process
from bounded velocity. Kill it at its first velocity jump of size greater
than one, sending it to a cemetery state at that jump. Before killing the
velocity generator has all increments |w|<=1 with the original increment-
even stable bounds, and the killing rate Q(t,x,v) is bounded structurally.
The cemetery value of every tested observable is zero. This is not the
stopped full-process convention retaining a large overshoot; no large-jump
velocity moment is silently required.

Let mu_t be its surviving law. Its global second moment satisfies

    int v^2 dmu_t <= C(R_0^2+T),  0<=t<=T,            (APC1.1)

because the small-jump martingale has bounded quadratic variation rate and
killing only subtracts a nonnegative v^2 contribution. The mass is at most
one. Spatially convolve with NDP's positive rho_delta and denote the
resulting velocity measure by f_delta(x,dv), mass by m, and conditional
variance by S. Then, uniformly in delta,

    int_0^T int (m+m^2)S dxdt <= C(T,R_0).            (APC1.2)

The mS part follows from APC1.1. For the m^2S part, take two independent
copies of the killed process, with D=X-Y, A=V-W. Let
phi_delta=rho_delta*rho_delta (rho_delta is even), and let Theta_delta be
its bounded primitive. The pair test Theta_delta(D)A has transport
phi_delta(D)A^2 and zero small-jump collision term by increment evenness.
Pair killing contributes -(Q_1+Q_2)Theta_delta A, whose absolute expected
integral is bounded by APC1.1 and Cauchy--Schwarz. The terminal and initial
terms have the same first-moment bound. Velocity localization followed by
the bounded-jump second-moment estimate justifies the unbounded linear test.
This proves the pair bound, and

    int m(x)^2 S(x)dx
      =(1/2)int int phi_delta(x-y)|v-w|^2
                              dmu_t(x,v)dmu_t(y,w)

identifies it with APC1.2. The argument works for every sigma in (0,2),
because the big-jump killing removes the otherwise infinite endpoint first
moment when sigma<=1. No physical-boundary killing source is inserted.

## APC2. Bounded adaptive coherence has a superlinear collision source

Choose the plateau bump psi from NDP2 and fix small structural r_*>0 so
the collision annulus at every r<=r_* lies inside the retained jump range.
Fix

    0<theta<=1/(sigma+2),
    r(m)=r_*(1+m)^(-theta),
    J_r(x)=E_(pi_x tensor pi_x) psi((V-W)/r),
    E_delta(t)=int m(x)J_(r(m))(x)dx.

Then 0<=E_delta<=1. Collisions in v preserve m, so r(m) is held fixed
under the collision derivative. The same pointwise two-copy bump bound
as NDP2 gives

    (dE_delta/dt)_collision
      <=-c int m r(m)^(-sigma)dx
          +C int m r(m)^(-sigma) E chi((V-W)/r(m))dx.

Since chi is supported away from zero,

    E chi((V-W)/r)<=C r^(-2) E|V-W|^2=C r^(-2)2S.

The choice of theta therefore proves

    (dE_delta/dt)_collision
       <=-c_* int m(1+m)^(theta sigma)dx
                    +C_* int (m+m^2)S dx.           (APC2.1)

Indeed m r^(-sigma-2)=C m(1+m)^(theta(sigma+2))<=C(m+m^2).
This pays the entire broad-posterior term by the actual pressure budget,
without requiring it to be small or imposing a velocity core assumption.

Bounded killing contributes at most a structural constant times mass.
To see this explicitly, write kbar=E_pi Q, 0<=kbar<=Q_*. Killing has
m_t=-m kbar, decreases the unnormalized pair numerator B, and changes
r at rate theta r m kbar/(1+m). Consequently its upper contribution to
mJ_r=B/m is at most

    Q_* m J_r+theta Q_* m [m/(1+m)] r partial_r J_r
       <=C Q_* m.                                  (APC2.2)

The last inequality uses the bounded smooth function -z psi'(z), since
r partial_r J_r=E[-(V-W)/r psi'((V-W)/r)]. Thus neither the density
normalization nor the adaptive radius creates an unbounded killing source.

Combining APC1.2, the bounded entropy endpoints, and these identities gives
the exact conditional estimate

    int_0^T int m(1+m)^(theta sigma) dxdt
       <=C(T,R_0)+C int_0^T T_delta(t)dt,             (APC2.3)

where T_delta is the physical transport contribution to dE_delta/dt.
The sign of the last integral is not known. In particular, a uniform upper
bound for that **signed** transport integral would yield a uniform spatial
L^(1+theta sigma) estimate for these actual killed laws.

## APC3. Exact transport obligation and the Gaussian caveat

Write b=j/m and retain partial_r J at fixed posterior. Since
r_m=-theta r/(1+m), the calculation of ARE4, with the harmless factor
m/(1+m), gives

    T_delta
      =int m[2J_r+theta (m/(1+m)) r partial_r J_r] b_x dx
        -2 int m^(-1) int int psi((v-w)/r(m))(v-b)
                                      (partial_x f)(dv)f(dw) dx.  (APC3.1)

All spatial radius-derivative terms cancel in the integration by parts.
With zeta=1-psi the equivalent formula is

    T_delta
      =int m[-2E zeta+theta (m/(1+m))E(-z psi'(z))] b_x dx
        +2 int m^(-1) int int zeta((v-w)/r(m))(v-b)
                                      (partial_x f)(dv)f(dw) dx.  (APC3.2)

Thus the pure mass contribution cancels exactly. The new radius term is
confined to the velocity transition collar. Nevertheless the crude
absolute bound contains spatial derivatives and is not controlled by
APC1.2 uniformly as delta tends to zero.

The Gaussian convexity route also needs a repair. Even at a fixed velocity
posterior pi, the ratio E_density(m pi)/m=J_(r(m))(pi) decreases as m grows
for a decreasing bump and a spread pi. A convex functional vanishing at zero
would have a nondecreasing ratio along such rays. This is the mass-ray
obstruction established more generally in
`adaptive_radius_entropy_20261025.md`, blob
`9fa2ccf7a63180d10a200312993c53dfab7128fa`.
Consequently one cannot simply reuse the fixed-radius positive Gaussian
Fisher identity with r replaced by r(m).

APC2 is the complete positive collision-side certificate. APC3 identifies
the remaining signed interaction or convexification obligation. Neither
its favorable endpoint nor its paid broad-posterior source supplies that
missing step automatically.

## APC4. Exact conditional route from the signed transport bound to PO

The following is an explicitly unproved additional premise:

    For every normalized actual reference law in APC1, every starting point
    with bounded velocity, every time offset, every horizon T<=1 and every
    delta>0, int_0^T T_delta(t)dt<=C,

with C depending only on the structural parameters and the fixed initial
velocity bound. For the chosen theta call this premise AT_theta (or AT
when theta is fixed). It is a bound for the signed time
integral, not its absolute value or its value at each time.

It suffices that AT_theta hold for **any one** structural
theta in (0,1/(sigma+2)], allowed to depend on lambda and Lambda. APC2 then
gives a uniform L^q bound with q=1+theta sigma>1, and the resulting
occupation exponent is theta sigma/(1+theta sigma). Thus the maximum
admissible theta, or an ellipticity-independent fixed q>1, is not required
for the target route. A small-exponent perturbative proof remains possible.

For the illustrative choice theta=1/(sigma+2), APC2 and AT_theta imply,
uniformly in delta,

    int_0^T int m_delta^(q_*) dxdt<=C,
    q_*=1+sigma/(sigma+2)>1.                          (APC4.1)

Weak compactness in L^(q_*) and the weak convergence of spatial convolutions
identify the projected killed occupation measure with an L^(q_*) density.
For every Borel spacetime set B, Holder's inequality then gives

    E int_0^(T wedge tau_big) 1_B(t_0+t,X_t)dt
       <=C |B|^(sigma/(2+2sigma)).                   (APC4.2)

The same bound holds after any additional comparison-domain stopping,
because its occupation is smaller. This avoids differentiating a
hard-boundary reference law.

For the full process stopped when position or velocity exits a fixed
comparison box, decompose its path at successive jumps larger than one.
Each surviving new segment starts at bounded velocity inside that box.
Conditional restart and AT give the same bound for its killed continuation,
uniformly in its random initial time and position. The rate of such jumps
is at most the structural Q_*, so the expected number of segments is at
most 1+Q_*T. Summing APC4.2 therefore proves the same projected occupation
power, with a changed constant, for the full stopped process. Jumps causing
exit create no subsequent segment and are not incorrectly retained.

For the actual finite-perturbation evolutions used in CB7, construction and
conditional restart are already available. Thus AT would prove their PO
premise and hence the d=1 target through the audited conditional bridge.
No limiting martingale-problem existence theorem for every raw measurable
kernel is added to this statement. AT itself remains open; NTS shows why
its stronger pointwise-in-time variant cannot replace it.
