# Killed velocity martingales give phase-test time compactness

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **KVC34**.
Status: exact finite-stage estimate, uniform in the enlarged upper
row on a fixed live phase compact. It upgrades SPT's spatial-test
time estimate to the actual phase posterior at fixed positive age.
It does not assert Aldous/J1 path tightness, a common-row control
when cohorts differ, or receiving contact.

Complete inputs read: DCC34 **813ea29d621ab081a8ae44ffb27cabaed1ffaf48**,
OHC34 **e38bb658a7c8500fd45cbc5ada16245785c23a00**, SPT34
**7c8ee5e27f5de05fdfca4a1d5bf7dc3017af0320** and its audit,
FHC34 **4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**, TDP34,
and DMC34 **cfc4389ba53194cf308f75f9b524cd23f92099f4**.
The velocity argument below uses only evenness and literal killing,
not a source-conditioned Gaussian representation or a density bound.

## K1. Exact bounded killed-velocity decomposition

Consider one actual finite-upper-row kinetic law, with predictable
even q(t,w) in [ell,U]. Stop it at an actual exit time tau such that
every live source satisfies |V_(t-)|<=V_* and |X_(t-)|<=X_*.
This includes FHC's fixed height core or OHC/DCC's fixed native box.
True receiving velocities at tau may be arbitrarily large. Put

    Vbar_t=V_t 1_(t<tau),   Xbar_t=X_t 1_(t<tau),

with both zero in the cemetery. Work first at a finite annulus or
the finite-upper-row interlacing realization, then pass through the
usual compensated small-mark localization. No first velocity
moment of the un-stopped stable process is required.

Let E(t,w) be the predictable event that a mark w at the live
source causes the actual exit. A mark with |w|>2V_* necessarily
exits. The killed velocity increment at a physical mark is

    a(t,w)=w 1_(E^c)-V_(t-)1_E.

The compensated jump integral M of a is a local square-integrable
martingale. Its finite-variation drift is

    beta_t=int a(t,w)q(t,w)nu(dw)
       =-int_(E intersect {|w|<=2V_*}) (V_(t-)+w)q nu
         -int_(|w|>2V_*) V_(t-)q nu.              (K1)

The identity follows by subtracting the COMPLETE centered mark
ball, whose w integral is zero by evenness in the paired convention.
At each live interior source the exit set stays away from mark zero;
along the stopped path its integrated exit rate is integrable by
the true exit-count compensator. In particular

    |beta_t|<=3V_* lambda_exit(t),
    E int_live lambda_exit dt=P(jump exit before T)<=1. (K2)

The last equality counts the actual first jump exit, not a future
event inserted into a source identity. Large receiving velocities
are replaced by zero only in this auxiliary killed observable;
all height/source ledgers still retain their actual receiving values.

If killing occurs continuously, add the single jump
C_t=-V_tau 1_(tau<=t, killing continuous). Its total variation is
at most V_*. There is no simultaneous jump of M on that event.
Thus, exactly,

    Vbar=Vbar_0+M+A,
    A=int_live beta_t dt+C,
    E TV(A)<=4V_*.                                (K3)

The same argument works for a predictable history-dependent row;
no Markov property is used.

## K2. The martingale bracket is bounded independently of U

The killed velocity is bounded by V_* at every time. Ito's identity
for |Vbar|^2, stopped to justify the martingale expectation, gives

    E[M]_T<=V_*^2+2V_* E TV(A)<=9V_*^2.            (K4)

The extra continuous-killing jump square is nonnegative and may
be discarded on the left. Its cross bracket with M vanishes;
the absolutely continuous drift has zero quadratic variation.
Localization followed by Fatou first gives the bracket bound,
which then makes M a genuine square-integrable martingale.
Hence no uniform upper-row jump-activity estimate was presumed.

For 0<h<T, Doob on each deterministic time interval and Fubini
give

    int_0^(T-h) E sup_(t<=s<=t+h)|M_s-M_t|dt
       <=2 sqrt{T int_0^(T-h) E([M]_(t+h)-[M]_t)dt}
       <=6V_* sqrt(T h).                          (K5)

The drift window variations integrate to at most h E TV(A).
Consequently

    int_0^(T-h) E sup_(t<=s<=t+h)|Vbar_s-Vbar_t|dt
                          <=C V_*[sqrt(T h)+h].   (K6)

Position is simpler. It is continuous before killing and has live
drift V; its only cemetery jump has size at most X_*. Therefore

    int_0^(T-h) E sup_(t<=s<=t+h)|Xbar_s-Xbar_t|dt
                              <=h(V_*T+X_*).      (K7)

These are averaged deterministic-time window estimates. A burst
at a fixed or adapted exceptional time is compatible with them;
no uniform modulus at arbitrary stopping times is asserted.

## K3. Compact source shifts transfer this to phase outputs

Let mu_i(t) be a live pair from such laws, possibly with different
rows. Suppose each live mass is at least m_*>0 on [0,T]. In FHC
this follows by choosing the fixed height core before construction;
in OHC/DCC it follows at a sufficiently large FIXED native box
from their source-controlled exit estimate. The constants below
may depend on that box, and do not claim uniformity in its radius.

Fix a positive observer age a in [e,H]. Assume its common positive
convolution kernel K_a has the compact-shift and relative-derivative
bounds supplied by TDP (or use a fixed positive polynomial kernel):
for all source phases z in the fixed compact D,

    c_e K_a(y)<=K_a(y-z)<=C_e K_a(y),
    |grad_z K_a(y-z)|<=C_e K_a(y).                 (K8)

One may enlarge D to its convex hull when applying the derivative
bound along a segment. For the native triangular family, e>0 and
H fixed make all displayed constants finite. Its precise kinetic
source chart is absorbed into these fixed-age linear maps.

Put a_i(t,y)=int K_a(y-z)mu_i(t,dz). Coupling the two time slices
by their actual paths gives

    |a_i(s,y)-a_i(t,y)|
       <=C_e K_a(y){E[1_(both live)|Z_s-Z_t|]
                                      +P(t<tau_i<=s)}.     (K9)

For all s in a window use the corresponding path supremum and
window exit event. Meanwhile a_i(t,y)>=c_e m_* K_a(y). The
quadratic posterior tests T_i(a(t,y)) therefore obey

    sup_y sup_(t<=s<=t+h)|T_i(s,y)-T_i(t,y)|
       <=C_(e,D,m_*) sum_j {E sup_(t<=s<=t+h)|Zbar_s-Zbar_t|
                                      +P(t<tau_j<=t+h)}.   (K10)

To verify K10, write the derivatives of T_i in the logarithmic
densities, or integrate its ordinary derivative between the two
positive density pairs; the same mass/shift lower bound holds
along that interpolation. The actual changing posterior is used
throughout. Exit atoms are paid as finite changes.

Convolution/backprojection is a contraction in the uniform norm.
Using K6--7 and the exit-count Fubini bound yields for
phi_(i,a)(t,z)=K_a^*T_i(t)(z)

    int_0^(T-h) sup_(t<=s<=t+h)
          ||phi_(i,a)(s)-phi_(i,a)(t)||_infinity dt
                              <=C_(e,D,m_*,T) sqrt(h).     (K11)

For h in a fixed bounded range the linear h terms have been
absorbed into the constant. The estimate is uniform over U and
over a in [e,H]. The full wedge test

    Phi_i(t)=int_e^(H-zeta t) phi_(i,a)(t) da

has the same estimate: integrate K11 over the common age interval
and pay the changing upper-age strip by zeta h, since 0<=phi<=1.
All spatial/velocity derivatives of these fixed-age backprojections
are also uniformly bounded by the kernel's L1 derivatives.

## K4. An exact short-operation consequence

Let potential initiating marks form any actual predictable marked
channel whose TOTAL intensity is bounded by a fixed rho_0. The
time functions in K11 are deterministic after the actual marginal
flow is frozen. Compensation therefore gives

    E sum_(initiations t<=T-h) sup_(t<=s<=t+h)
                   ||Phi_i(s)-Phi_i(t)||_infinity
                                    <=C rho_0 sqrt(h).    (K12)

This permits a finite operation with a random completion time
inside [t,t+h] to freeze its actual phase test at its initiating
time, after summing over such a bounded-rate starting channel.
Its separate spatial excursion, finite-tree far branch, true exits,
and source costs must still be paid by the respective exact ledgers.
No bound is obtained by replacing rho_0 with an uncontrolled U-rate
clock and calling the product small.

On OHC/DCC at one fixed classical box and positive e, K12 is uniform
as a proposed finite tree becomes fast. Thus the phase-posterior
time obstruction is milder than a generic lack of temporal
regularity: a bounded-rate initiated experiment can pay it directly.
This does not manufacture global variational optimality, nor does
it turn unweighted source contact into a receiving-node condition.
Those are the separate GOC/FPV interfaces still to be completed.
