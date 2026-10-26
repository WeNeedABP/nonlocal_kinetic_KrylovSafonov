# Sign-selective coupling of the whole quantile remainder

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary instantaneous control and actual finite-proposal
implementation; self-checked, separate audit requested. No global
kinetic contracting profile or target theorem is claimed.

Inputs read completely: WRC, UBA, KP6/KP13/KP15, VCB, FHC, CT1--3,
IF1--4, and SCC1--4. Quantile inversion is WRC's existing construction;
selective reflection of a common identical density is already in KP.
The present addition chooses signs at each rank of the WHOLE possibly
unequal remainder, preserving its exact marginals while combining
WRC's small difference marks with reflection's negative curvature.
It is not an additional intensity budget on top of that remainder.

## QSR1. Exact two choices at every rank

At two arbitrary source states let the even residual densities satisfy

    a |w|^(-1-sigma)<=k_i(w)<=A |w|^(-1-sigma),
    0<a<=A, 0<sigma<2.

Use WRC's positive tail inverses x_i(q), q>0, and put

    d(q)=x_0(q)-x_1(q),  s(q)=x_0(q)+x_1(q).

For each rank, either of the two joint pairs

    synchronous signs: (x_0,x_1), (-x_0,-x_1),
    opposite signs:    (x_0,-x_1),(-x_0,x_1)

with each listed mark carrying dq, has exactly the same two marginal
intensities at that rank. Any measurable choice between the alternatives
therefore preserves BOTH complete residual marginals. Each alternative
is centrally symmetric, so the resulting joint measure and difference
measure are centrally symmetric as well. Coordinate symmetric
compensation introduces no drift. Joint Levy integrability follows
from the sum of the marginal Levy integrals, exactly as in WRC.

For a scalar receiving cost phi and a pre-jump difference W, define

    Delta_h phi(W)=phi(W+h)+phi(W-h)-2phi(W).

Choose the synchronous signs when Delta_d phi<=Delta_s phi, and the
opposite signs otherwise (a fixed tie rule is harmless). The resulting
exact difference action is

    R_sel phi(W)=int_0^infinity
       min{Delta_(d(q)) phi(W),Delta_(s(q)) phi(W)}dq. (QSR1.1)

Thus R_sel is no larger than the signed WRC action, not just its
positive-envelope upper bound. The choice is measurable in all source
parameters whenever phi is continuous, by WRC's measurable inversion.
The test may include a fixed current position parameter Y. Transport
Y'=W or Y'=-W is unchanged and must still be included separately.

For bounded C2 tests the integral is absolutely convergent. More
generally the same is true for tests smooth locally at W with growth
O(1+|v|^beta), beta<sigma, as in the kinetic-cost applications.

## QSR2. A kernel-uniform upper bound retaining negative reflection

Put l=a^(1/sigma), h=A^(1/sigma), D=h-l, and use
r=(sigma q)^(-1/sigma), so |dq|=r^(-1-sigma)dr. The rank bounds give

    |d(q)|<=D r,
    2l r+|d(q)|<=s(q)<=2h r-|d(q)|.                  (QSR2.1)

Consequently the following FULL signed upper envelope is valid:

    B_phi(W,r)=sup_{0<=d<=D r,
                   2l r+d<=s<=2h r-d}
                    min{Delta_d phi(W),Delta_s phi(W)},

    R_sel phi(W)<=int_0^infinity
                        B_phi(W,r) r^(-1-sigma)dr.   (QSR2.2)

It allows each rank its own worst admissible two quantiles, so it may
overestimate an adversary whose quantiles must be jointly monotone.
No independent attainability of these rankwise worst values is claimed.

A simpler upper bound separates difference and sum. Define

    Omega_phi(W,R)=sup_(0<=d<=R)[Delta_d phi(W)]_+,
    H_phi(W,r)=sup_(2l r<=s<=2h r)Delta_s phi(W).

Then

    B_phi(W,r)<=min{Omega_phi(W,D r),H_phi(W,r)},     (QSR2.3)

and therefore

    R_sel phi(W)
      <=D^sigma int_0^infinity Omega_phi(W,R)R^(-1-sigma)dR
        -int_0^infinity[-H_phi(W,r)]_+ r^(-1-sigma)dr. (QSR2.4)

For D=0 the first term is interpreted as zero; direct use of QSR2.3
then gives the same conclusion. Indeed min(Omega,H)<=Omega-(-H)_+
because Omega>=0. The second term is a guaranteed negative curvature
credit from the same remainder that supplied WRC's small positive cost.
It does not spend another common floor. All integrals converge under
the preceding test hypotheses: second differences are O(r^2) near
zero, and their growth is at most O(1+r^beta) at infinity.

For example, if phi''<=-m<0 on [W-L,W+L], then for 0<r<=L/(2h),

    H_phi(W,r)<=-4m l^2 r^2.

This part alone supplies a negative credit at least

    [4m l^2/(2-sigma)] [L/(2h)]^(2-sigma).           (QSR2.5)

This example quantifies a real improvement over merely dropping all
negative remainder contributions. It supplies no sign at an angular
minimum, where every second difference is nonnegative.

## QSR3. Combining capture and finite actual implementation

Reserve b,c>0 with b+c<lambda. As in WRC4, leave additive shared stable
intensity b, use the c floor for a finite annular FAC/UBA capture control
(or another separately justified finite capture control), synchronize
its unused intensity, and let

    k_i=K_i-(b+c)|w|^(-1-sigma),
    a=lambda-b-c, A=Lambda-b-c.

Apply QSR1 to this WHOLE remaining even kernel. Capture and sign-selective
remainder are disjoint budgets. In particular, one must not subsequently
selectively reflect the same remainder a second time.

At an individual microscopic cutoff eta (below the inner endpoint when
the chosen capture control uses a fixed annulus),
use WRC4's x_i^eta(q), which equals x_i(q) below its cutoff mass and
zero above it. Use QSR1's full-rank sign selector, or the selector
computed from the cutoff marks, with the corresponding finite paired
marks. The proposal rate is bounded by 2A eta^(-sigma)/sigma. Add the
shared small stable part a|w|^(-1-sigma)1_(|w|<=eta). Each full marginal
is exactly lambda|w|^(-1-sigma) below eta and the original K_i above.
Thus its original evenness and ellipticity bounds are unchanged.

For the full-rank selector, the cutoff and full selected generators
agree below min(F_0(eta),F_1(eta)). On all remaining ranks both full
marks, their sum/difference, and the cutoff marks are O(eta), with
their squared integrals O(eta^(2-sigma)). Hence locally

    |R_sel^eta phi(W)-R_sel phi(W)|
           <=C(a,A,sigma)||phi''|| eta^(2-sigma).    (QSR3.1)

The same estimate holds when recomputing the minimizing selector from
the cutoff marks: the minimum of two real numbers changes by no more
than the maximum change of the two numbers. The shared small noise
has zero difference action; its omission from the full selected
remainder is already included in the estimate.

The construction therefore uses only shared additive infinite activity
plus finite measurable proposals, within the existing actual SCI
framework. State-dependent capture rates are localized as in their
source construction. No raw rough infinite-activity existence or limit
through an unbounded capture rate is asserted.

## Remaining concrete test

Evaluate the signed envelope QSR2.2, or the simpler certified QSR2.3,
against a kinetic angular profile while retaining transport, the exact
finite capture action, all increment tails, and a positive exponent.
WRC's D^sigma contrast gain and QSR's negative reflection credit are
available simultaneously. Their availability does not establish that
one global profile can have negative action at every angle. KP15 and
FHC still constrain any proposed angular well.
