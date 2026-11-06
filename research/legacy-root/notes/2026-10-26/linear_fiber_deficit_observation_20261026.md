# A full original observation channel gives linear weighted fiber deficits

Date: 2026-10-26. Author: `/root/independent_route`.
Status: complete written auxiliary candidate; author checked, independent
audit requested. The negative contact transport budget and target spatial
comparison remain unresolved.

This modifies the shared ORIGINAL observation channel of SOR by removing
its excluded receiving balls. The resulting finite small-increment drift
is paid explicitly. Its first-event compensator then controls the complete
receiving fiber mean linearly in the near-extremal gap. No square-root
energy estimate or missing microscopic receiving ball enters that bound.

## LFD1. A common full-ball channel and an explicit additive baseline

Use the same source geometry as OCG/FWP/SOR: alive velocities are in
B_(3/4), receiving velocities will be in B=B_(1/2), and the observation
window is [G,G+H_*] within [0,T_star]. Write

    H_U(u)=1_B(u)/|B|,       D=5/4,
    kappa=lambda D^(-d-sigma),
    q=min{kappa |B|/8, 1/(16 T_star)}>0.            (LFD1.1)

During the observation window and before the common comparison stop,
reserve the simultaneous ORIGINAL channel

    j_c(u)=q H_U(u),     (V_0',V_1')=(u,u).         (LFD1.2)

Its marginal receiving density is at most K_i/8 at every alive source.
Unlike SOR's earlier channel, it can have arbitrarily small increments
in either coordinate. Its total rate q is constant while active, and
its receiver U is uniform on the entire fixed ball independently of
the pre-event state.

For the actual original-kernel approximation, use SCI's K_epsilon:
it equals lambda nu below epsilon and retains the exact original stable
bounds, with nu(dw)=|w|^(-d-sigma)dw. Define the state-independent even
finite density

    p(w)=(q/|B|)1_{|w|<=D},
    a(w)=lambda |w|^(-d-sigma)-p(w).                (LFD1.3)

For 0<|w|<=D, the choice of q gives p(w)<=lambda nu(w)/8.
Consequently a>=7lambda nu/8 globally. The two independent additive
velocity processes with density a have no drift under symmetric
compensation and have positive-time kinetic densities.

Indeed their velocity characteristic exponent is at least

    lambda c_(d,sigma)|eta|^sigma-2 int p(w)dw.

Integrating this bound along the kinetic affine Fourier trajectory
and using finite-dimensional compactness yields an integrable joint
characteristic function at every positive elapsed time, as in SCI.

At an alive pair source, j_c(v_i+w)<=p(w). Therefore the independent
first-only and second-only remainders after subtracting the additive
baseline are the NONNEGATIVE finite densities

    K_epsilon,i(w)-a(w)-j_c(v_i+w)
      =[K_epsilon,i(w)-lambda nu(w)]
                                    +p(w)-j_c(v_i+w).        (LFD1.4)

The first bracket vanishes below epsilon and is dominated by
(Lambda-lambda)1_{|w|>=epsilon}nu. The second term is bounded by p.
Thus finite independent proposal clocks dominate the remainders. Add
the independent rate-q common clock and its shared uniform receiver.
This constructs an actual coupled original law P^c explicitly by
interlacing the independent additive processes with finitely many
measurable updates. Turn j_c off outside the comparison source region;
then (LFD1.4) remains nonnegative under a global admissible extension.

Each marginal jump kernel is exactly K_epsilon,i: the additive baseline,
its independent remainder, and the common channel add to that kernel.
The common event changes both velocities and is included in both
original marginal test generators. Neither independence of the physical
marginals nor a conditional-entire-second-path identity is asserted.

Conditioning on complete finite proposal schedules and their independent
input marks leaves an independent positive-time additive kinetic interval
after the last proposal. This proves occupation absolute continuity for
an unrestricted continuation; pre-stop occupation is dominated by it.
The same exact exterior-value and essential-source conventions as SCI
therefore apply. Realized acceptance decisions or state-dependent
receivers are not included in this conditioning.

## LFD2. Accelerated steering and the full-ball residual drift

Attach RCA's reserved preliminary/maintenance channels to coordinate 0
by thinning its first-only original jump measure. They have densities
b_k H_k<=K_0/4, while the full-ball common channel is at most K_0/8.
Thus they fit in the first-only original kernel K_0-j_c. Accelerate
their first intended events as in RCA; either original or added origin
disables the stage. The actual law Q_l has a pointwise likelihood

    0<R<=A_l,
    log A_l<=C[1+l^(-1)(1+log(1/l))].              (LFD2.1)

Only the genuinely added steering density changes the original marginal
generator, and it acts only on coordinate 0. The common observation
channel remains original. This is the same labeled likelihood proof
as RCA1--2 on the actual coupled reference of LFD1.

For the geometric calculation omit the common clock through the whole
window, retaining the residual kernels and intended steering events.
This no-common auxiliary law is used only for geometry. In the ordinary
noise before an intended reset, the source-0 kernel is
K_0-j_c-b_kH_k; the source-1 kernel is K_1-j_c. After an intended reset,
the reserved b_kH_k returns to ordinary noise.

Fix any small cutoff a<=e appearing in OCG/FWP. The finite removed-channel
drifts satisfy

    |D_0^a(t)-D_0^a(s)|
       <=a[qT_star+int_0^(T_star)1_active b_k dr]<=a/8,
    |D_1^a(t)-D_1^a(s)|<=a qT_star<=a/16.          (LFD2.2)

This uses RCA's deterministic bound on the disjoint reserved stage rates
and LFD1.1. The ordinary compensated martingale brackets and large-jump
rates are bounded above by the original stable ones. Requiring the
martingale displacement to be at most a/2 leaves actual ordinary
increments below a. Thus the same deterministic OCG/FWP geometry works
with the factor-four noise failure bounds already budgeted in RCA4.
The whole-window invariant tube still has probability at least 1/8.

The independent constant-rate common clock now gives

    Q_l(success)>=(1/8)(1-exp(-qH_*))=:c_f>0,       (LFD2.3)

where success means that its first event occurs before the domain exit
and with |X_0-X_1|<l. Positions are continuous at that common jump and
both velocities are reset to an admitted U in B. The terminal common
jump is excluded from the no-common geometric noise event and retained
in the actual PDE identities, exactly as in SOR/RCA.

## LFD3. The actual pre-observation measure and exact fiber deficits

Normalize the original classical solution so 0<=f<=1 on its full strip,
and let its actual approximating backward drift have magnitude at most
eta. Initially f at coordinate 0 and 1-f at coordinate 1 are at most
epsilon_gap. Put delta=epsilon_gap+eta T_star. The fixed-l microscopic
parameter is selected afterward so its consistency error fits this
prescribed delta allowance.

Let theta be the first common observation event and tau the common stop
at that event, domain exit, or G+H_*. Define a positive measure mu_l on
the ACTUAL pre-observation pair records (r,X_0,X_1,V_0,V_1) by

    int Phi dmu_l
      =E_(Q_l) int_G^(G+H_*) q 1_{r<tau}
                    1_{|X_0(r)-X_1(r)|<l}
                    Phi(r,X_0(r),X_1(r),V_0(r-),V_1(r-))dr.
                                                               (LFD3.1)

Its mass is exactly Q_l(success), hence lies between c_f and one.
This follows from the common-channel compensator. At every recorded
source set S=t_star-r. For either nonnegative gap g_0=f or g_1=1-f,
the same compensator gives the EXACT identity

    int [int_B H_U(u) g_i(S,X_i,u)du] dmu_l
       =E_(Q_l)[1_success g_i(S,X_i(theta),U)].     (LFD3.2)

The receiver has the full density H_U, independent of the pre-event
state, and both coordinates physically take that velocity. Applying
RCA's pointwise likelihood bound to the low gap and the unchanged
original-generator optional identity to the high gap gives

    int int_B H_U(u) f(S,X_0,u)du dmu_l<=A_l delta,
    int int_B H_U(u)[1-f(S,X_1,u)]du dmu_l<=delta.   (LFD3.3)

Failure exits and all overshoots were retained in deriving these gap
bounds; restricting to success only decreases a nonnegative quantity.
This is NOT an optional identity under a restricted measure.

Since H_U is the constant 1/|B| throughout B, define

    epsilon_i(S,X_i)=int_B g_i(S,X_i,u)du.

Then the complete actual weighted receiving fibers satisfy

    int epsilon_0 dmu_l<=|B| A_l delta,
    int epsilon_1 dmu_l<=|B| delta.                 (LFD3.4)

More generally every nonnegative predictable receiving density phi
with phi(u)<=C H_U(u), including dependence on the actual pair record,
obeys the corresponding bound with factor C. No derivative of phi or
of the coefficient is used. There is no Gamma square root and no
deleted microscopic receiving-ball contribution.

The two marginals of mu_l have the SAME physical clock, and all paired
positions are within l. Equivalently the signed fiber action satisfies

    int int_B H_U(u)[f(S,X_1,u)-f(S,X_0,u)]du dmu_l
                         >=c_f-(A_l+1)delta.        (LFD3.5)

## LFD4. Direct application to upper velocity contacts

Use WFC1's pointwise contact estimate with theta_*=sigma/(d+sigma).
For each actual source record choose an upper velocity contact v_i^*,
with one fixed contact radius and bounded Hessian penalty, whose entire
receiving contact ball lies in B. For example take a center c_i in
B_(1/4), maximize g_i(v)-(4/r_v^2)|v-c_i|^2 on B_(r_v)(c_i),
r_v=1/8. The contact lies within r_v/2 of c_i, and its contact ball of
radius r_v/2 is contained in B_(3/8), hence in B. This is WFC3's exact
interiority calculation with a smaller center range.

Let

    B_i=int [-Tg_i(S,X_i,v_i^*)]_+ dmu_l,
    Z_0=|B| A_l delta,       Z_1=|B| delta.

The pointwise fiber deficit required by WFC1 is bounded by epsilon_i
from LFD3.4. Integrating WFC1 directly and using Holder's inequality
therefore gives

    int g_i(S,X_i,v_i^*) dmu_l
       <=C Z_i+C Z_i^(theta_*)
                    (1+H_src+a_pen+B_i)^(1-theta_*).          (LFD4.1)

Here H_src is the normalized original source bound, and a_pen is the
fixed contact penalty coefficient. WFC1 is applied to the ORIGINAL
full classical PDE with its essential-norm extremal repair. It is not
replaced by a truncated contact equation. The measure and fiber bounds
are those of the actual approximating controlled law just constructed.

For L=log(1/delta) and l=L^(-a), 0<a<1, LFD2.1 gives
Z_i<=exp[-L+o(L)]. Thus a sufficient remaining contact budget is

    B_i<=exp[bL+o(L)],       0<=b<sigma/d.           (LFD4.2)

Indeed the nonlinear exponent in LFD4.1 is
-theta_*+(1-theta_*)b<0. This improves the earlier energy-based threshold
b<sigma/(2d). A polynomial bound in 1/l would be more than sufficient,
but no such contact transport estimate is presently proved.

The contact selection may depend measurably on the actual record; no
derivative of that selection is assumed. The term Tg_i at the selected
velocity still differs from transport along the actual velocity. LFD3's
linear receiving VALUE estimate does not pay that derivative discrepancy.

## LFD5. Precise gain and remaining scope

The new analytic input is full receiving-fiber smallness on a common
actual occupation measure, linear in the endpoint gap. It applies to
bounded nonnegative receiving weights dominated by H_U and can therefore
replace Cauchy-Schwarz receiving-label estimates in identities using
this same measure and receiver support.

It does not control collision flux at intervening positions between
X_0 and X_1, does not bound the negative contact transport B_i, and
does not infer spatial translation compactness from near-meeting.
The upper bound for the signed action LFD3.5 remains the substantive
unresolved step. The target Holder estimate is not claimed.

Sources: complete SOR and RCA actual-law/geometry/likelihood proofs and
their separate audits; WFC1--3 and its separate audit; SCI's exact
classical-test and essential-norm interface. The changed full-ball
baseline, finite residual drift, direct compensator identity, and
contact-budget exponent are reconstructed here and require their own
complete independent review.
