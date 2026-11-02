# A universal power bound for the actual weighted source crossing clock

Date: 2026-11-02. Author: `/root`.
Status: new auxiliary theorem, self-checked; independent audit requested.
This is a WEIGHTED clock. It neither proves BV rank paths nor replaces
FRC's linear-age unweighted estimate on its proper coefficient class.

## WSC1. Actual scope and conclusion

Consider the scalar actual pure-jump kinetic martingale law of WCP/PWM:
X is continuous, X'=V, velocity jumps have size at most M, and the
predictable velocity bracket density is at most B. Retain a global
small-mark stable lower floor, so PTC applies after FTC's independent
finite-tail completion. Work on a buffered time interval I contained
in [t_0,T-H], t_0>0, with future horizon H>0. In particular the spatial
laws are nonatomic and satisfy, for some 0<beta<1,

    sup_(t in I,x) P(|X_t-x|<=r) <= C min(1,r^beta).    (WSC1)

Here PTC and FTC are used in their actual predictable-row scope. No
continuity of the row or CIE contrast condition is added.

Let a genuine finite source category have predictable intensity at
most Gamma and marks bounded in magnitude by M_s. Retain sources tau
with |V_(tau-)|<=B_0. The source may be an actual predictable thinning;
all its future continuation uses the original law. Fix 0<eta<beta and
assume the uniform ordinary velocity moment

    sup_(t in I) E(1+|V_t|)^(3 beta/(beta-eta)) < infinity. (WSC2)

Bounded initial velocity and the displayed bounded-jump/bracket
assumptions imply all these finite moments on a fixed horizon.

For an independent actual partner, let

    K_pair((tau,tau+h])
       = sum_(transverse meetings in (tau,tau+h]) |V_r-V'_r|,

and define the full-path conditional clock

    K(tau,h)=E'[K_pair((tau,tau+h]) | full first path].

Then for every integer p>=1 and 0<h<=min(H,1),

    E sum_(source tau in I) 1_(|V_(tau-)|<=B_0)
                         K(tau,h)^p
                   <= C_(p,eta,B_0) Gamma |I| h^(eta p). (WSC3)

All constants retain the fixed horizon, jump, bracket, source-mark and
PTC/moment data. The theorem is valid for arbitrary admissible rows in
this bounded-jump scope. The source-mark density is not used: bounded
marks and a bounded actual source intensity suffice.

## WSC2. Conditional weighted-clock moments from the actual martingale

For two actual paths write D=X-X', W=V-V'. Let g_e be a nonnegative
smooth approximate identity and G_e its primitive with 0<=G_e<=1.
For any post-source stopping base S, integration by parts gives

    A_e=integral_S^(S+h) g_e(D_r) W_r^2 dr
       =W_(S+h)G_e(D_(S+h))-W_S G_e(D_S)
                         -integral_S^(S+h) G_e(D_r)dW_r. (WSC4)

The integrand is predictable and bounded by one. The relative
martingale and its displayed transform have bounded jumps and bounded
bracket density, uniformly in e and in the actual past. The jump
exponential estimate, or its finite-moment consequence, therefore gives
for every finite q>=1

    E[A_e^q | F_S] <= C_(q,H)(1+|W_S|)^q.            (WSC5)

For completeness, for fixed theta the compensator cumulant of a
bounded-jump martingale N obeys

    integral [exp(theta z)-1-theta z] nu_N(dz)
                   <= C B theta^2 exp(C M |theta|).

Stopping the exponential supermartingale and then removing the stop
controls both signs and the future increment supremum. Applying this
also to the bounded predictable transform in WSC4 proves WSC5.
It additionally gives a conditional exponential bound for A_e with a
factor depending exponentially on |W_S|.

Every finite family of transverse meetings after S contributes its
sum of |W| to liminf A_e. Indeed at each such meeting D has nonzero
continuous derivative W and the ordinary one-dimensional change of
variables applies in a small disjoint neighborhood. Actual velocity
jumps at meetings have probability zero by the diffuse compensator
and nonatomic relative spatial law. Taking increasing finite families
and conditional Fatou yields

    E[K_pair((S,S+h])^q | F_S]
                           <= C_(q,H)(1+|W_S|)^q.    (WSC6)

This UPPER bound does not need an identification of every tangential
tube contribution. WCP supplies the full pressure identity separately.
In particular WSC6 does not assert a finite unweighted crossing count.

## WSC3. A weighted Frostman bound for the pre-source partners

Set

    nu_t(dy)=E[(1+|V_t|)^3 delta_(X_t)(dy)].

Holder with exponent r=beta/(beta-eta), WSC1 and WSC2 gives

    nu_t([x-rho,x+rho]) <= L rho^eta                 (WSC7)

uniformly in t in I and x, for rho>0 after enlarging L for rho>=1.
The same symbol r is not used for a time variable in this calculation.

Consequently, for k>=0 and 0<h<=1,

    integral 1_(|x-y|<=C h(1+|v|+2^k))
                           (1+|v|) f_t(dy,dv)
                              <= C L h^eta 2^(k eta). (WSC8)

To verify this, split 1+|v| into dyadic ranges comparable to 2^j.
The weighted measure on that range is at most C 2^(-2j) nu_t,
and the radius is at most C h(2^j+2^k). Apply WSC7 and sum

    C L h^eta sum_(j>=0) 2^(-2j)(2^(j eta)+2^(k eta)).

Both series converge because eta<1. No density with respect to spatial
Lebesgue measure is assumed or concluded.

## WSC4. Actual source compensation and replicated partners

For an integer p, introduce p independent actual partners. Conditional
on the entire first path their weighted clocks K_i are independent,
so K(tau,h)^p is their conditional product expectation. At an actual
source tau first condition on all pre-source states and the ONE true
source mark w. Let Z be the largest future velocity-increment supremum
of the first path and all p partners over [tau,tau+H]. The bounded
bracket/jump estimate gives, uniformly in all current velocities,

    P(Z>2^(k-1) | post-source past) <= C_(p,N) 2^(-2kN)

for every N and k>=1. The bound remains valid for the actual
history-dependent continuation after that one source mark.

On the bin Z<=1 for k=0, or 2^(k-1)<Z<=2^k for k>=1, positivity of
K_i forces the PRE-SOURCE cone

    |X_tau-X'_tau,i|<= C_(B_0,M_s) h(1+|v_i|+2^k).  (WSC9)

Positions do not jump at the source. Conditional Cauchy--Schwarz,
Holder over the p partners, and WSC6 with exponent 2p give

    E[product_i K_i 1_(bin k) | post-source past]
       <= C_(p,N) 2^(-kN)
                 product_i [(1+|v_i|)1_(cone i,k)]. (WSC10)

The factor 2^(-kN) is read as one at k=0. A future-event bound is used
under the ORIGINAL conditional law; no future-conditioned martingale
identity is invoked. The incoming first velocity and true source mark
are bounded, so their contribution is in the fixed constant.

The right side now contains only pre-source states. Integrate the true
source mark and compensate its actual intensity, at most Gamma. At a
deterministic compensated time the partner states are independent and
have the original law f_t. WSC8 therefore bounds the bin contribution by

    C_(p,N) Gamma |I| (L h^eta)^p 2^(-k(N-p eta)).

Choose N>p eta and sum k. This proves WSC3. The actual source mark has
not been independently resampled for different partners.

## WSC5. Recent-source pressure consequence and exact limitation

In WCP's weighted-crossing pressure measure, tag one particle by the
number of retained source births in the preceding h time units. Tonelli
and WSC3 at p=1 give

    E sum_(pair meetings r) |V_r-V'_r|
         sum_(source tau in I) 1_(r in (tau,tau+h])
                              1_(|V_(tau-)|<=B_0)
                         <= C Gamma |I| h^eta.       (WSC11)

Thus the pressure carried by these actual recently born cohorts tends
to zero at a quantitative positive power, for every eta below the PTC
exponent paid by the available moments. The factor one half in the
definition of Lambda may be added on both sides as appropriate.

This does not give O(h), an unweighted rank clock, or a receiving Borel
graph trace. Since eta<1, division by h can diverge. In particular it
does not contradict QSL's unbounded normalized rank response on q=0.
It is a genuine arbitrary-row source-sensitive pressure estimate at
that still-open interface.

## WSC6. Consequence for the actual logarithmic-age pressure weight

Let Xi be the positive joint measure that records a retained source
birth and a later weighted pair crossing, as in WSC11, and let F(a)
be its mass with source age at most a. On the fixed horizon WSC11
says F(a)<=C a^eta. There is no atom at age zero. For

    k_h(a)=(exp(-a)-exp(-a/h))/(a log(1/h)),
    0<h<=1/2,

with its continuous value at a=0, the actual age-weighted pressure
satisfies

    integral k_h(age) dXi
                          <= C h^(eta-1)/log(1/h).   (WSC12)

Indeed k_h is decreasing and, on the fixed horizon,

    k_h(a)<=C/[log(1/h)(a+h)],
    -k_h'(a)<=C/[log(1/h)(a+h)^2].

The derivative bound follows also by writing
log(1/h) k_h(a)=integral_1^(1/h) exp(-ba)db.
Stieltjes integration by parts, including the upper endpoint, bounds
the left side by a constant times

    1/log(1/h) [1+integral_0^H a^eta/(a+h)^2 da]
                          <=C h^(eta-1)/log(1/h).

This is o(1/h). It concerns exactly the actual birth--crossing measure,
not a conjectural expression for the Student covariance-shear current.
To use it for that current one still needs a legal representation or
comparison without a negative power of the spatial observation scale.

## Sources

- This window: WCP, PWM, FTC and FRC (the last only as comparison).
- `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- `../2026-10-28-continuation/source_spacetime_and_crossing_capacity.md`,
  blob `1cff9d0396746aaf247d60ac28aa324ca99ccecb`, for the buffered
  projected small-ball corollary and its no-density qualification.
