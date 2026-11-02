# Universal weighted crossings identify the actual quantile pressure

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary theorem; independently reconstructed in
`current_audit_universal_weighted_crossings.md` (with the explicit pure-jump
scope below).
This uses the universal subquadratic BPT bound, not a finite unweighted
crossing count or polarity of the pair phase origin.

## WCP1. Scope and conclusions

Let (X,V) be an actual scalar kinetic law on a buffered finite strip
[s,T]. Assume X'=V, continuous X, and cadlag pure-jump V with no
continuous martingale part and zero drift in the symmetric truncation
convention. Its actual jump compensator has the increment-even stable
upper row and a positive stable lower floor at least on all sufficiently
small marks. The row may depend on the full actual past. Assume also

    E|X_s|<infinity,
    V is a true H^p martingale for some p>1:
                       E sup_[s,T]|V_t|^p<infinity.  (WCP1)

The intended bounded-jump auxiliary laws with finite initial second
moments satisfy WCP1. The original full-tail law at 1<sigma<2 satisfies
it for 1<p<sigma under the usual bounded initial data, as recorded in
MAP8. No unmodified full-tail moment assertion is made at sigma<=1.

Spatial PTC gives nonatomic mu_t=Law(X_t) on this strip. Let independent
copies define D=X-X', W=V-V'. Define the nonnegative weighted meeting
measure

    C(phi)=E sum_(tau in (s,T): D_tau=0, W_tau!=0)
                         |W_tau| phi(tau,X_tau).      (WCP2)

The theorem is the exact measure identity

    MA[U]=(1/2) C,       U(t,x)=E[(x-X_t)_+].         (WCP3)

It is local in interior time and uses the canonical Monge--Ampere
measure of MAP. The sum need not have finitely many terms, but its
weighted expectation is finite locally. Tangent meetings carry no
additional critical quadratic defect.

If F_t is the spatial CDF, Q_t its quantile, and
H(t,m)=integral_0^m Q_t(r)dr, then the actual positive pressure

    Pi=-partial_tt H

satisfies

    Pi=(t,F_t(x))_# MA[U]
       =(1/2) E sum_tau |W_tau| delta_(tau,R_tau).    (WCP4)

Consequently, under a WHOLE ordinary graph and with q the precise
finite ordinary derivative of Q in m, set to zero elsewhere,

    Pi({q>0})=0.                                    (WCP5)

This extends FDC's pressure critical-set conclusion to the arbitrary-row
class in WCP1. It does not extend its BV rank-variation conclusion or
the complete PRC entropy equation without their separate hypotheses.

## WCP2. Global uniform integrability of the critical tube

Let g_e be a centered Gaussian probability density of width e and
G_e its CDF. Set

    A_e=integral_s^T g_e(D_t) W_t^2 dt.

Since G_e(D) is bounded continuous finite variation, product Ito gives

    A_e=W_T G_e(D_T)-W_s G_e(D_s)
                         -integral_s^T G_e(D_t)dW_t.  (WCP6)

The last integrand is bounded and predictable. The martingale-transform
BDG inequality gives its H^p norm bounded by C_p times the H^p norm of W.
The two endpoints have the same bound. Therefore

    sup_(0<e<=1) E A_e^p<infinity.                   (WCP7)

The nonnegative integral is pathwise finite for each e, since velocity
paths are bounded on the compact horizon; WCP6 then proves its claimed
integrability. No second moment of a full stable tail was used.

In particular all bounded-test versions of the critical tube are
uniformly integrable. If an additional global velocity cutoff is desired,
Holder also gives uniformly in e

    E[A_e 1_(sup|V|+sup|V'|>B)] ->0 as B->infinity.  (WCP8)

This supplies a direct tail payment, instead of treating a bounded-speed
subpopulation as a new martingale law.

## WCP3. The universal subquadratic bound removes tangent defects

BPT chooses one structural q_+ with

    0<q_+<min(1,sigma),       p_0=1+q_+<2.

Its global positive-profile estimate BPT12 gives in the present moment
scope

    sup_(0<e<=1) E integral_s^T g_e(D_t)|W_t|^p_0 dt
                                                       <infinity. (WCP9)

For clarity, the Gaussian kernel here is a harmless permitted extension
of BPT's stated compact one-sided D convolution. Convolve the entire
BPT profile U_a(D,Y) against g_e in D. Its distributional positive
Dirac term becomes 2g_e(D); the universal row inequality is still applied
at the current row before integrating the D shifts. Gaussian D shifts
have uniformly bounded q_+/(1+sigma) moment for e<=1, so BPT11--12's
endpoint growth and actual Ito argument are unchanged. A local lower
floor retains only BPT's finite horizon error. Let a decrease to zero
exactly as in BPT12.

All endpoint moments used here are finite: q_+<1<p and
q_+/(1+sigma)<1. WCP1 and X'=V pay them. Hence, uniformly in e,

    E integral_s^T g_e(D_t)W_t^2 1_(|W_t|<=epsilon)dt
                     <=C epsilon^(2-p_0) ->0.       (WCP10)

This is the exact use of the strict subquadratic gain. It remains valid
when the pair phase origin can be hit; no polarity assumption has entered.

## WCP4. Transverse pathwise convergence and absence of meeting jumps

Almost surely neither velocity jumps at a spatial meeting on this
buffered strip. Indeed, for any finite annulus of first-particle marks,
D is continuous and its zero indicator is predictable. Compensation
and the annular rate bound give

    E sum_(first jumps in annulus) 1_(D_tau=0)
       <=C_ann integral_s^T P(D_t=0)dt=0,

because the copies are independent and mu_t is nonatomic. Exhaust
annuli and repeat for the second particle. Thus W has no jump at D=0.

For a continuous cutoff chi_epsilon which vanishes on |W|<=epsilon
and equals one on |W|>=2epsilon, and a continuous bounded base test phi
compactly supported in interior time, deterministic change of variable
around each transverse crossing gives pathwise

    integral g_e(D_t)W_t^2 chi_epsilon(W_t)phi(t,X_t)dt
       ->sum_(tau:D_tau=0)
                |W_tau|chi_epsilon(W_tau)phi(tau,X_tau). (WCP11)

For each fixed epsilon the relevant crossings are finite on a compact
time interval. Repeated crossings with speed at least epsilon require
fixed-size oscillations of the cadlag W. Outside neighborhoods of these
crossings, |D| is bounded away from zero where chi_epsilon is nonzero:
otherwise a subsequence would converge to a meeting with nonzero
left or right velocity, and absence of a velocity jump there gives
another transverse crossing. Gaussian tails then vanish away from
those neighborhoods. Position is continuous, and W is continuous at
each meeting, so the local change-of-variable weight is exactly |W_tau|.

Uniform integrability WCP7 passes WCP11 to expectation. Now remove
chi_epsilon. WCP10 pays the omitted low-speed tube uniformly in e;
monotone exhaustion of the nonnegative weighted sums pays the other
side. Thus the full critical quadratic tube converges to C, with no
extra tangent or meeting-accumulation measure.

## WCP5. Identification with the canonical MAP curvature

Use Gaussian spatial convolution eta_e in MAP5; its autocorrelation
kernel k_e=eta_e*check(eta_e) is another Gaussian of comparable width.
For a smooth compactly supported base test phi, MAP5 is

    integral phi det(D^2 U_e) dt dx
       =(1/2) E integral W_t^2
          [integral phi(t,x)eta_e(x-X_t)eta_e(x-X'_t)dx]dt.

The inner bracket differs from phi(t,X_t)k_e(D_t) by an error bounded
by C_phi (e+|D_t|)k_e(D_t). Gaussian comparison gives

    |D|k_e(D)<=C e k_(c e)(D).

WCP7 therefore makes the expected integrated error O(e). WCP11--10
identify the limit of the remaining term with (1/2)C(phi).
MAP6 and its H^p extension MAP8 identify the same limit with MA[U].
This proves WCP3. Density extends the identity from smooth tests to
continuous compact tests and hence to Radon measures.

## WCP6. The quantile pushforward is exact

Gaussian spatial convolution makes mu_e strictly positive. The smooth
partial Legendre identity from MAP17 gives

    Pi_e=(t,F_(e),t(x))_#
                  [mu_e P_e-J_e^2]dt dx.             (WCP12)

In WCP1's weaker H^p scope, use MAP8's additional interior time smoothing
before this identity. For fixed e, mu_e and J_e are continuous and locally
bounded, mu_e has a positive lower bound on compact rectangles, and P_e
is locally L1 by MAP8's bounded-hinge product argument. Removing the
time smoothing therefore gives WCP12 in distributions and as positive
measures. No C2 time regularity is asserted without this step.

Since U is 1-Lipschitz in x,

    sup_(t,x)|U_e(t,x)-U(t,x)|<=C e.

The same uniform bound holds for their partial spatial conjugates on
0<m<1, so H_e converges locally uniformly to H. Positivity gives
Pi_e=-H_(e),tt weakly convergent to Pi. The nonatomic spatial laws and
their continuous time dependence make F jointly continuous on compact
sets; hence F_e converges locally uniformly to F.

A compact interior mass strip has a uniformly bounded quantile preimage,
by the uniform first position moment. Thus testing WCP12 on that strip
uses only a fixed compact spatial set. MAP curvature convergence and
the preceding uniform CDF convergence prove the first equality in WCP4.
The second follows from WCP3, because at a meeting both actual ranks
equal F_tau(X_tau). Endpoint mass conventions are irrelevant on an
interior mass strip.

## WCP7. Critical support and the precise surviving limitations

FDC1--5 used only actual upper activity, right-continuous velocity, and
ordinary nonatomic graph occupation where needed. They show that every
bounded-speed weighted crossing measure under a whole graph gives zero
mass to finite spatial upper-density points.

FDC9's deterministic inverse argument shows that q(t,m)>0, at a point
x in supp(mu_t) with F_t(x)=m, implies finite upper spatial density
there. Actual continuous paths lie in their fixed-time marginal supports
simultaneously, by the path-space support argument in FDC6. Exhaust the
global speed restrictions in FDC and apply WCP4. This proves WCP5 for
arbitrary rows satisfying WCP1.

One may also define the positive interval measure

    M(dt,dm,dv)=(1/2) E sum_tau delta_(tau,R_tau)
                       1_(min(V_tau,V'_tau)<v<max(V_tau,V'_tau))dv.

Its base projection is Pi, so it is finite on compact mass/time strips
and carried by q=0 under the whole graph. In the general row class,
however, the unweighted meeting count may be infinite. The derivative
- partial_v M need not be a finite signed measure, and no complete
BV-rank kinetic or entropy chain rule is inferred. Those were distinct
PRC conclusions in the stronger count-integrability scope.

The new universal conclusion is exact WEIGHTED crossing/pressure
identification and its critical-set support. The source-sensitive
entropy/graph closure remains unresolved.

## Exact sources read and used

- ../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md,
  28148ced4a1c2442c0434694431d5f1527fc4dad, BPT1--5 and BPT12.
- ../2026-11-01-window/carrier_packing_monge_ampere_pair_trace.md,
  2acce745b980370034d923ebca8f18879fa3b87d, MAP2--3 and MAP7--8.
- ../2026-11-01-window/carrier_packing_pair_trace_critical_power.md,
  cdbcd4881298f109696a9eb5c22033c47f103713, checked for the actual
  conditional visit conventions and the bounded-transform comparison.
- rank_crossing_finite_density_support.md,
  2646cdc87ad4dd4ccd56cd5d85a4139da340dae5, FDC1--6.

