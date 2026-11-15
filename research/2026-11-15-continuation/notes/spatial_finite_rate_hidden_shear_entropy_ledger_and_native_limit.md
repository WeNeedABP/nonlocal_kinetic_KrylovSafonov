# A finite-rate hidden-shear ledger retains the actual native limit

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **FCL**, version 1.
Status: new auxiliary approximation and exact vector-measure entropy
identity; independent audit requested. Uniform absorption of its signed
current remains open. No full-law receiving posterior is identified.

HLO has closed observation transport and an observable harmonic reference
row, but its classical-posterior formula had a weak-chain obligation.
At a positive PHYSICAL small-mark cutoff that obligation can be resolved
without differentiating a spatial posterior. The cutoff is used only as
an approximation to the fixed native smooth stage. Its Bellman values
and literal source/fine estimates converge to the full native ones by a
copied-control coupling using the actual GSM/NGB coefficient regularity.

Consequently a current estimate uniform in this cutoff would suffice
without first identifying an ordinary full-law incoming posterior. The
current estimate itself is not proved here. In particular weak law
convergence is not used to assert convergence of conditional entropies.

## 1. Exact fixed-stage inputs and physical cutoff

Fix alpha and one native classical index j. The row is the specific
all-mark GSM row q, not an arbitrary measurable elliptic row. GSM7 gives
globally bounded derivatives in phase/time and scaled mark derivatives
at this fixed j. Split q=q0+c_j, q0=lambda/4. The NGB control margin is
kappa_c=lambda/8. Controls b are predictable, original-even, tag-blind,
and |b|<=kappa_c. The original limiting values use their union C_fin of
finite physical control annuli.

Keep the Student ground g, bounded auxiliary shears |e|<=R,
g_e(v)=g(v+e), the SAME bounded smooth spatial reward, and its two
complementary rewards Y_0=Y, Y_1=1-Y. All present starting and terminal
anchor times precede the reward strip. EGB identifies the full values

    P_i^e(s,z)=sup_(b in C_fin) E_(s,z)^(g_e,b) Y_i.       (FCL1)

For 0<delta<1 define an auxiliary law by deleting only physical marks
|w|<=delta from the entire original controlled row. Its natural jump
kernel is

    Q_(e,b,delta)(r,z,dw)
      =1_(|w|>delta)(q(r,z,w)+b(r,w))
                               g_e(v+w)/g_e(v) nu(dw).   (FCL2)

The deterministic motion is X'=V. This finite-rate law is equivalently
written in compensated form with the truncated canonical drift

    b_(e,b,delta)^g
      =int_(delta<|w|<=1) w(q+b)
                              [g_e(v+w)/g_e(v)-1]nu(dw).

Original evenness cancels the unweighted linear integral. No drift is
discarded. Every physical tail |w|>1 remains unchanged. NLA's relative
Student tail bound and the bounded small receiving ratio give

    sup_(r,z,e,b) Q_(e,b,delta)(r,z,R^d)
                         <=C(1+delta^(-sigma))=:C_delta. (FCL3)

Define P_i^(e,delta) by the same supremum as FCL1 with FCL2, and let
U_delta be the uncontrolled g-ground value of the same reward. The full
reference harmonic value is U. This construction does not declare the
cutoff row to be a row satisfying the target's lower bound at all marks.

## 2. Uniform-over-control convergence at fixed native j

For gamma=(2-sigma)/2>0 there is a finite C_(j,R), independent of the
control annulus, copied predictable control, starting state and delta,
such that

    sup_(s,z,e,|e|<=R,b in C_fin)
      |E^(g_e,b)_(s,z) Y_i-E^(g_e,b,delta)_(s,z) Y_i|
                                      <=C_(j,R) delta^gamma.     (FCL4)

Here the horizon is fixed. In particular

    sup_(|e|<=R) ||P_i^(e,delta)-P_i^e||_infinity
          +||U_delta-U||_infinity <=C_(j,R)delta^gamma.           (FCL5)

The exact coefficient input is essential. For the small physical marks,
split the transformed row into the (q0+b) part and the c_j part. NGB18--19
prove a globally L2-Lipschitz radial amplitude for the first part when
the SAME predictable control is copied, uniformly in that control and
its annulus. Its phase dependence is only the Student ratio. NLA4 and
GSM7 give the corresponding fixed-j bound for the c_j part. These
statements also hold for g_e, uniformly on |e|<=R.

Write F(z,xi) for either full small-physical-mark amplitude, using its
auxiliary stable mark xi. A realization of the physical cutoff is

    F_delta(z,xi)=F(z,xi)1_(|F(z,xi)|>delta).

This amplitude has finite auxiliary activity; it can be constructed by
interlacing and is not claimed to have a cutoff-uniform Lipschitz norm.
The comparison instead uses the exact decomposition

    F(Z,xi)-F_delta(Z_delta,xi)
       =[F(Z,xi)-F(Z_delta,xi)]
                       +F(Z_delta,xi)1_(|F(Z_delta,xi)|<=delta).

The first term has the FULL map's L2-Lipschitz bound. The second has
squared auxiliary integral at most

    C int_(|w|<=delta)|w|^2 nu(dw)<=C delta^(2-sigma).             (FCL6)

The removed canonical drift is also at most C delta^(2-sigma): original
evenness leaves w(q+b)[g_e(v+w)/g_e(v)-1], bounded by C|w|^2.
The full small drift is globally phase Lipschitz with constant C_(j,R),
uniformly in copied b. Kinetic drift is globally linear.

Couple the two small compensated noises through these same maps. Before
the first unmatched large proposal, the maximal inequality and Gronwall
give

    E sup_(r<tau_mismatch)|Z_r-Z_(delta,r)|^2
                                      <=C_(j,R)delta^(2-sigma). (FCL7)

Matched large increments leave their difference unchanged. For large
physical marks, NGB19 bounds the integrated difference of the two
copied-control kernels by C_(j,R)|Z-Z_delta|. Its proof uses GSM phase
derivatives and the full relative Student tail derivative bound. Maximal
coupling therefore gives P(tau_mismatch<=H)<=C_(j,R)delta^gamma. The
reward is globally Lipschitz at fixed j and bounded with bounded total
time weight. Its difference before mismatch is paid by FCL7; afterward
its boundedness pays the mismatch probability. This proves FCL4.

The copied control is adapted to the common enlarged driving filtration;
it has the same predictable compensator and does not acquire a label
argument. NGB's verification inequality applies to such predictable
controls. A Markov optimizer can be copied in either direction, and
external randomization cannot improve the verified value. Thus taking
the two suprema proves FCL5. Small omitted quadratic variation by itself
would not prove FCL4 for arbitrary measurable state rows.

## 3. Finite-rate Bellman fields and complete remaining work

At positive delta the remaining Hamiltonian is the bounded Lipschitz
operator

    J_delta(P)=kappa_c/2 int_(|w|>delta)|D_(g_e)P(w)|nu(dw).       (FCL8)

In free transport coordinates its bounded-function integral equation
has a unique bounded solution by Picard iteration on short time strips
and continuation. All operators have finite norm bounded by C_delta.
This is a pointwise along-characteristic integral construction; no
global sup-norm strong continuity of unbounded free transport is used.
The measurable maximizing rule is b=kappa_c sign(D_(g_e)P) on |w|>delta.
Its law has bounded total activity, hence an ordinary interlacing
construction. Verification gives the value and, before reward,

    dP_i^(e,delta)(r,Z_r)=dM_i-dK_i,
    dK_i=J_delta(P_i^(e,delta))(r,Z_r)dr.             (FCL9)

The full exterior control used in this verification gives the same
value as C_fin. Indeed truncate any such control at |w|=R_c and couple
until the first deleted controlled tail proposal. Its hazard tends to
zero for every fixed state and is bounded by the full finite tail rate.
Dominated convergence along the original controlled law gives vanishing
expected hazard for every start. No uniform-in-sender tail cutoff is
asserted. The reverse inequality follows from inclusion of controls.

We have 0<=P_i^(e,delta)<=1, P_0^(e,delta)+P_1^(e,delta)>=1. Adding the
two value decompositions gives, from every pre-reward state,

    E(K_0+K_1)([s,T])<=G_delta(s,z)<=P_i^(e,delta)(s,z),
    G_delta=P_0^(e,delta)+P_1^(e,delta)-1.            (FCL10)

Thus the COMPLETE remaining-mark curvature in FCL8 is paid by the same
own-bit cost. BPE's convex decreasing coordinate entropy proof applies
verbatim and also gives

    E int_s^T int_(|w|>delta) Q_e
                 sum_i d(P_(i,+)|P_i)nu(dw)dr
       +E sum_i int_s^T(-log P_i)dK_i
                  <=P_I(s,z)log(e^2/P_I(s,z)).       (FCL11)

All receiving arguments in FCL10--11 are literal. The symbols on their
right sides denote the cutoff fields. Constants contain no C_delta.

## 4. The literal original sources are kept fixed

Use EXACTLY the full-law GSL sources, with kappa_reset=a_* and a_0=a_*:

    B_i(ds,dx,dv)=kappa_reset 1_(I_src)(s)ds
                                 mu_i^X(s,dx)eta(v)dv,
    eta(v)=r(v)g(v)/a_0,
    d=sum_i int P_i(s,z)B_i(ds,dz),
    M=sum_i B_i(total).                              (FCL12)

The mu_i are the original full natural population, not a cutoff
population. For each source use initial weight rho_e(v)B_i and pi(e)de,
then continue by the actual cutoff q^(g_e) law. This is an auxiliary
continuation from a literal original source; no assertion is made that
these B_i are reset compensators of the cutoff law.

EGB's pointwise ground comparison and FCL5 give

    d_delta:=sum_i int pi(e)rho_e(v)P_i^(e,delta)(s,z)B_i
                   <=C_R d+C_(j,R)M delta^gamma.      (FCL13)

FCL10--11 and conditional continuation pay all cutoff future work,
loss and near-bit errors by d_delta, and its coordinate entropy by
C_R d_delta log(e^2 M_R/d_delta), with M_R the bounded weighted source
mass. The conditional source label and all future jumps are retained.

The terminal raw harmonic fine face also satisfies

    E_sources |U_delta(T,Y_(delta,T))-I|
                       <=C_R d+C_(j,R)M delta^gamma.  (FCL14)

Here Y_(delta,T)=(X_(delta,T),V_(delta,T)+e), and the same original
anchor average and pi(e) are used. To prove FCL14, couple the actual
full and cutoff q^(g_e) continuations from the same weighted source.
FCL5 bounds U_delta-U uniformly. The FULL U has fixed-j globally bounded
phase derivatives by NLA4, so FCL7 and the mismatch probability pay its
endpoint difference. The remaining full-law face is exactly GSL/EGB's
time-averaged stable velocity fine estimate. Its cost is C_R d. No
conditional terminal posterior is assumed continuous under this limit.

## 5. Hidden-shear observation and an absolutely continuous birth prior

Fix a revealed cohort (s,T), with tau_s=T-s bounded below by the
structural separation of I_src and J. Hide e, keep |e|<=R, sample one
independent Student noise N_epsilon, and observe HLO's

    O_r=(Y_r,C),
    Y_r=(X_r-(T-r)e,V_r+e),    C=N_epsilon-e.          (FCL15)

Transport and physical marks close:
Y_x'=Y_v, C'=0, and (Y,C)->(Y+(0,w),C). In these coordinates the actual
and reference remaining rows are

    c_e=1_(|w|>delta)q(r,Y_x+(T-r)e,Y_v-e,w)g(Y_v+w)/g(Y_v),
    d_ref=1_(|w|>delta)q(r,Y,w)g(Y_v+w)/g(Y_v),
    b_e=c_e-d_ref.                                  (FCL16)

The reference row is observable. Its clipped harmonic vector is
h_0=eta_c+(1-2eta_c)U_delta(r,Y), h_1=1-h_0, with 0<eta_c<=1/4.
The notation eta_c distinguishes this entropy floor from the velocity
receiver eta. The cutoff native coordinates are

    p_i=eta_c+(1-2eta_c)P_i^(e,delta)

pulled back by the inverse shear.

The ordinary observed birth measure is absolutely continuous in (Y,C),
even if mu_i^X(s) is singular. For fixed original x, the map
(e,v,N)->(Y_x,Y_v,C) has absolute determinant tau_s^d. Its density is

    m_(i,s,T)^0(Y,C)
      =(kappa_reset/a_0) tau_s^(-d) g(Y_v)
        int mu_i^X(s,dx)
          r(Y_v-e)pi(e)k_epsilon(C+e),
                  e=(x-Y_x)/tau_s.                 (FCL17)

This follows from eta(v)rho_e(v)=r(v)g(v+e)/a_0. Integrating FCL17
recovers exactly the original weighted source mass. It does not assert
positivity everywhere, smoothness, or a density in the latent e variable.

## 6. Finite-rate propagation and the incoming trace

Use free observation coordinates (A,Y_v,C), A=Y_x-rY_v. Transport
disappears. A physical mark is the same translation for every latent e:

    (A,Y_v,C)->(A-rw,Y_v+w,C).                       (FCL18)

Let m_r be the observed marginal and n_(i,r) its measure weighted by
p_i. The finite-rate interlacing construction preserves absolute
continuity of m_r: at a fixed physical mark the preimage of a Lebesgue
null set under FCL18 is null; the original observed marginal gives it
zero mass, also after multiplication by any nonnegative latent rate.
Integrating marks and summing the finite-rate Poisson series proves
the assertion. The latent joint law in (e,O) need not be absolutely
continuous. The same conclusion holds for n_i because p_i is bounded.

Their forward equations are absolutely continuous curves in L1. One
can see this directly from the bounded incoming/outgoing measures:
they are absolutely continuous in the observed coordinates, jointly
measurable with physical time, and have L1 norm at most C_delta M_R.
Thus the time-integrated weak equations are Bochner L1 equations.
For any bounded observable test a, their derivatives in free coordinates
are

    <a,m'>=E int c_e(a_+-a)nu(dw),
    <a,n_i'>=E int c_e p_(i,+)(a_+-a)nu(dw)
                      -(1-2eta_c)E[a J_delta(P_i)].             (FCL19)

The receiving weight in the SECOND equation is p_(i,+) in BOTH its
incoming and outgoing terms. Indeed the along-characteristic native
equation cancels a L_(c_e)p_i in the product formula. Replacing that
outgoing weight by p_i would lose a native jump term. FCL9, or its
bounded along-characteristic integral construction, justifies FCL19
without differentiating P_i in observed phase.

The cone eta_c m<=n_i<=(1-eta_c)m is preserved. Choose the L1 versions
which are pointwise absolutely continuous in time for almost every
observation. A nonnegative absolutely continuous scalar function has
derivative zero almost everywhere on its zero set. At m=0 its outgoing
rate is zero, so FCL19 for m implies that its nonnegative incoming rate
is zero for almost every such (r,O). Therefore

    the time-integrated actual incoming observed measure is
                         absolutely continuous with respect to m_r dO dr.
                                                               (FCL20)

The reference incoming measure is dominated by a structural multiple
of the actual one, because d_ref/c_e has structural bounds for every
nonzero retained mark. Thus the ordinary posterior
u_i=n_i/m is unambiguously defined at receiving outputs for all currents
below, up to null sets of their actual time-integrated measures. FCL20
is a finite-rate assertion. It is not passed to delta=0 by weak
convergence.

## 7. Exact posterior entropy chain without spatial derivatives

Put Phi(p_0,p_1,h)=d(p_0|h)+d(p_1|1-h). Define

    E_delta(r)=int m_r(O)Phi(u_0(r,O),u_1(r,O),h_0(r,O))dO.

On the cone in Section 6 the perspective derivatives in (m,n_0,n_1)
are bounded: the n_i derivatives are log(u_i/h_i), of absolute value
at most L=log((1-eta_c)/eta_c), and the m derivative is 1-u_0-u_1.
The along-characteristic derivative of h is bounded by C_delta since
h is harmonic for the finite reference row. The L1 chain rule therefore
applies; it can equivalently be obtained by the scalar absolutely
continuous chain rule at almost every O and integration. At m=0 the
vector derivative is zero almost everywhere by Section 6, so no
nonlinear birth derivative is being suppressed.

Let V=(p_0,p_1,h_0), A=(u_0,u_1,h_0), E_0=V-A, and use + for FCL18.
Let L_A be the FULL affine support of Phi at A. When evaluated at V
with the same h it is sum_i[p_i log(u_i/h_i)-u_i+h_i]. When evaluated
at V_+, it additionally includes the old h derivative times h_+-h;
this receiving term must not be dropped.

Substitution of FCL19 and D_0 h=-L_(d_ref)h gives the exact identity

    E_delta(T)-E_delta(s)
        =int_s^T (Z_delta+S_delta+R_delta)dr+Err_delta,           (FCL21)

where all terms are on the actual latent (e,O) law,

    Z_delta=E int b_e[Phi(A_+)-Phi(A)]nu,
    S_delta=E int d_ref B_Phi(A_+|A)nu >=0,
    R_delta=E int {
       c_e[grad Phi(A_+)-grad Phi(A)].E_+
                  +b_e grad Phi(A).(E_+-E_0)}nu,                 (FCL22)

and

    Err_delta=-E int_s^T sum_i log(u_i/h_i)L_(b_e)p_i dr
       -(1-2eta_c)E sum_i int_s^T log(u_i/h_i)dK_i.               (FCL23)

These are exactly HLO's grouped currents, now for the actual posterior
at finite physical rate. All integrals are absolutely finite at fixed
delta and eta_c. No spatial derivative of u occurs.

For an explicit check of the chain rule, its jump part before regrouping
is

    E int c_e sum_i[p_(i,+)Delta log(u_i/h_i)-Delta u_i]nu
           +E int d_ref sum_i (u_i/h_i)Delta h_i nu,

followed by the loss term in FCL23. The missing h term in a careless
support calculation is precisely supplied by the full affine support
at A evaluated at V_+. Algebra then gives FCL21--23. Conditional
centering eliminates the closed transport term, as in HLO, without
assuming that an ordinary posterior equals an incoming row posterior.

Because the underlying signed original multiplier is even,
|L_(b_e)p_i|<=C A_(g_e,>|delta|)P_i. FCL10 and the bounded native scores
therefore give, after the literal source/cohort averages,

    |Err_delta|<=C_R L d_delta.                     (FCL24)

FCL11 also retains the BPE native coordinate entropy bound if a later
absorption argument uses it. Neither statement bounds R_delta alone.

## 8. Both faces and the exact sufficient remaining inequality

The birth observation and its prior are independent of the physical
cutoff. Its common-source harmonic error floor is the same GSL one,
because U_delta is a single common field in [0,1]. HLO5's paired-source
identity X-X'=tau_s(N_epsilon-N_epsilon') is unchanged. The original
sharp profile and LFB therefore select a logarithmic noise scale with
small actual source bit risk. FCL13 pays the native own-bit source
error. HLO/NPP's projection lemma then gives a fixed positive initial
entropy floor c_0 for all sufficiently small native errors and delta.
This argument uses finite-measure posteriors only.

For fixed alpha,j,eta_c,epsilon, FCL5 gives uniform convergence of the
birth native fields and harmonic values. Since the birth prior is
literally unchanged, its posterior and its entropy face converge as
well. At the terminal face Jensen, FCL10 and FCL14 instead give the
direct upper bound

    E_delta(T)<=C_R L[d+C_(j,R)M delta^gamma].       (FCL25)

No continuity of terminal conditional expectation under weak law
convergence is required or claimed. It is the raw fine upper estimate
that has been transferred by the actual coupling.

Combining FCL21, FCL24 and the two faces gives

    c_0+<S_delta>
      <=C_R L[d+C_(j,R)M delta^gamma]
                              -<Z_delta+R_delta>.   (FCL26)

Angle brackets retain ALL original source, shear, anchor and physical
time integrations. A sufficient next theorem is a cutoff-uniform bound

    <Z_delta+R_delta> >=-theta <S_delta>-omega_alpha,
       theta<1,    omega_alpha->0,                 (FCL27)

at the original native limit order and the good LFB scale. FCL27 is
OPEN. For example the already legal entropy schedule L~alpha^(-p),
p<1, makes the native d~alpha term vanish. At fixed alpha and j one
first chooses delta small enough that C_(j,R)M delta^gamma contributes
arbitrarily little. One then removes the native classical errors in
their original order and finally sends alpha to zero. Equivalently one
can choose a diagonal delta_j after each fixed native stage. Individual
GSM derivative constants enter only this disposable approximation rate,
not the required constant in FCL27.

FCL27 would contradict FCL26 entirely within the finite-rate ledgers.
One need not first prove that Z_delta, R_delta or S_delta converge to
formulas involving an ordinary full-law posterior. Any attempt to make
that further identification must retain possible singular incoming
trace defects. No such defect is set to zero here.

## Exact sources and provenance

- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`: exact fixed-j coefficient
  smoothness and radial small-map construction.
- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`: predictable control
  verification, NGB18--19 copied-control coupling and limiting values.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: canonical natural
  drift, full relative tail, fixed-stage harmonic derivative bounds.
- EGB v1 `a02cad54e21abbcb7efa8b671d65d4f724f5f842`, BPE v1
  `1ac81b413e41d63945a4085f73d8ab642060fa73`: actual e-ground value
  comparison, literal later sources, native work and entropy.
- GSL v1 `03a0b2b480ae49193e12665f8cb1baeb61fc7044`: exact original
  B_i, compact common-source floor and full terminal velocity face.
- HLO v1 `56a62946d964e874cac216927bbdd1dc7dff6df6`: hidden-shear
  observation, source projection and full grouped-current algebra.

Parent proposed the finite-rate vector-measure route and emphasized its
incoming-null-set and genuine native-limit obligations. The physical
cutoff coupling, explicit birth density, L1 chain with FCL20, and the
precise sufficient finite-rate gate are derived here. This is an
auxiliary reduction, not a new positive sign estimate. Fixed window:
2026-11-15 14:37:22 UTC to 2026-11-16 00:37:22 UTC.
