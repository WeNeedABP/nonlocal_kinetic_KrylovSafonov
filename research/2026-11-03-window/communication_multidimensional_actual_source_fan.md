# An actual broad-source segment current in every velocity dimension

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary construction and quantitative profile-work bounds.
Independent audit requested. This is a normal current made from actual
finite-rate source events, with their unchanged physical futures retained.
It is not a parallel horizontal current, a spatial anchor, or a complete
solution of the research target.

## FAN1. Actual source records and the finite broad channel

Work in velocity dimension d>=1. Let sigma in (0,2) and let the original
predictable even row have the target's stable bounds. Fix B>0 and choose

    j_B(w)=j0 1_(0<|w|<B),
    0<j0<=lambda/(4B^(d+sigma)),
    lambda_B=j0 omega_d B^d,
    Gamma_B(dw)=1_(|w|<B)dw/(omega_d B^d),

where omega_d is the volume of the unit ball. This channel is at most
K/4 and has finite constant rate. It can be marked disjointly from NIB's
tiny channel exactly as in BRC1; the dimension plays no role in that
compensator argument.

On a fixed retained interval J, sum the true broad events with a
predictable weight A_(tau-)H_(tau-) in [0,1]. The weight may be the
genuine fidelity-alive restriction and HGT hybrid restriction. Retain
the event index, source time t, physical position x, PREvelocity u,
actual mark w, immutable label I, and the entire original trajectory,
including its actual POSTsource future. Call the resulting positive
source-record measure beta. A broad event that causes genuine death is
included with its PREalive weight; its true POSTvelocity remains recorded.

After projecting out future-dependent marks, compensation gives

    beta(dt,dx,du,dw,dI)
        =beta_pre(dt,dx,du,dI) Gamma_B(dw).             (FAN1)

Write m=mass(beta)=mass(beta_pre). No factorization of the retained
future from w is asserted. The original process and its future row are
never changed by the construction below.

## FAN2. The marked segment and its complete normal boundary

For each genuine source record define the oriented velocity-segment
current

    C_(u,w)=w integral_0^1 delta_(u+theta w) dtheta.     (FAN2)

Its time and position components are zero. In the distributional
divergence convention, direct evaluation on a C1 test gives

    div_v C_(u,w)=delta_u-delta_(u+w).                  (FAN3)

Its mass is |w| and its boundary variation is at most two (exactly two
for a nonzero mark if the endpoints remain distinguished). Both
endpoints are the true PRE and POST source states. There is no omitted
intermediate time, substituted future, or evenness cancellation.

Integrate these currents over beta while keeping the source record
passive. This yields a finite family of normal currents with

    marked mass <=B m,      marked boundary mass <=2m. (FAN4)

Here "marked" means that differentiation is only in the displayed
physical variables; the source/future record is an arbitrary measurable
passive parameter. Projecting those marks away gives an ordinary finite
normal current. No differentiable structure on path space is required.
Future-dependent tests are permitted if they are uniformly C1 in the
active velocity variable.

For a fixed PRErecord, averaging only the uniform mark in FAN1 gives
the explicit density, with z=v-u and r=|z|,

    C_u(v)= z/(d omega_d) [r^(-d)-B^(-d)] 1_(0<r<B),
    q_B(r)=|C_u(v)|
          =[r^(1-d)-r/B^d]/(d omega_d).              (FAN5)

Indeed, the change of variables z=theta w gives
z/(omega_d B^d) integral_(r/B)^1 theta^(-d-1)dtheta.
The outward flux through a radius-r sphere is 1-(r/B)^d; hence its
distributional divergence is delta_u-Gamma_B(v-u), including the
unit atom at u and zero exterior flux at r=B. Its exact mass is

    integral q_B(|z|) dz=dB/(d+1)=E_GammaB |W|.       (FAN6)

Keeping u and w as passive source marks prevents cancellation between
different records, so the total marked mass is [dB/(d+1)]m. After
different PRErecords are mixed in the unmarked physical current,
vector cancellation may occur; only the corresponding upper bound
is asserted there.

This is a positive measure of oriented segments. Their velocity vectors
point in different directions. It is not a fixed-sign vertical coefficient
or a mass-additive normal subcurrent of an already chosen mixed current.
In dimension one it also differs from BRC's second-order hinge current:
FAN3 has PRE/POST endpoint atoms, whereas the hinge has its additional
per-mark compensator atom and threshold-interval boundary.

## FAN3. The exact receiver hypothesis needed for profile work

Let U(t,x,v) be the same original profile and I the immutable source
label. Suppose the true source squares are paid:

    e_pre =integral |U(t,x,u)-I|^2 d beta,
    e_post=integral |U(t,x,u+w)-I|^2 d beta.            (FAN7)

Assume also the explicit bounded-oscillation hypothesis

    |U(t,x,u+z)-I|<=M
    for beta_pre-a.e. (t,x,u,I) and Lebesgue-a.e. |z|<B. (FAN8)

This is needed for the multidimensional intermediate-velocity estimate.
It is not inferred from the source square bound. In a sharp normalized
family, when the inherited alpha-Holder seminorm is at most one on all
these same-time source balls and the genuine PREalive error is at most
K alpha<=1, FAN8 follows with M<=1+max(1,B). That use must check that
the entire fixed source ball lies in the controlled profile domain.

Let

    F(t,x,u,z)=|U(t,x,u+z)-I|,
    J_1=integral_beta integral_0^1 |w| F(theta w)dtheta.

Future marks can be forgotten in this UNWEIGHTED integral, so FAN1 and
FAN5 give exactly

    J_1=integral_beta_pre integral_(|z|<B) F(z)q_B(|z|)dz. (FAN9)

The endpoint error of the complete marked boundary is at most

    sqrt(m e_pre)+sqrt(m e_post).                     (FAN10)

No intermediate profile value is replaced by a PRE or POST value.

## FAN4. Quantitative unweighted intermediate error in every dimension

For 0<delta<B, split the integral in FAN9. From FAN5,

    integral_(|z|<delta) q_B dz<=delta,
    integral_(delta<|z|<B) q_B^2 dz
           <=[1/(d omega_d)] integral_delta^B r^(1-d)dr.

Cauchy--Schwarz on the far region therefore gives

    J_1 <=m M delta
        +sqrt(m B^d e_post/d)
                         [integral_delta^B r^(1-d)dr]^(1/2). (FAN11)

Write theta_0=e_post/(m M^2) in [0,1], when mM>0. The degenerate
zero cases follow directly. In dimension one q_B<=B Gamma_B and hence

    J_1<=B sqrt(m e_post),                              d=1. (FAN12)

For d=2 use delta=B sqrt(theta_0). For d>2 use
delta=B theta_0^(1/d). This yields

    J_1<=C B sqrt(m e_post)
                   sqrt[1+log(mM^2/e_post)],            d=2, (FAN13)

    J_1<=C_d B m^(1-1/d) M^(1-2/d) e_post^(1/d),        d>2. (FAN14)

At e_post=0 these right sides are interpreted as zero; FAN9 vanishes
because the fan density is absolutely continuous with respect to the
uniform receiving volume. For e_post=mM^2, use the trivial full fan
mass estimate, or delta=B in FAN11.

Thus bounded source mass and bounded oscillation convert true POST
square fidelity into a vanishing intermediate error in all dimensions.
The rate changes with dimension because the averaged fan has the
integrable singularity |z|^(1-d) at the true PREstate. Uniform bounded
receiver-kernel domination, available for a scalar hinge, is not asserted
for this fan.

## FAN5. Complete original-profile work and arbitrary base pushes

Write C_beta for the marked segment family. Subtracting the constant
label I separately on each source record and using FAN3 gives

    |<div(U C_beta)-U div C_beta,Phi>|
       <=J_1 ||grad_v Phi||_infinity
          +[sqrt(m e_pre)+sqrt(m e_post)]||Phi||_infinity. (FAN15)

This distributional formula defines the work without differentiating U.
It uses the entire marked endpoint boundary. It holds for measurable
dependence on the retained physical future, provided the displayed test
norms are uniform in all passive marks. It is a distributional work
bound, not an unproved total-variation bound for the work distribution.

Any specified measurable base map S(t,x), independent of the active
velocity variable, can be applied to the source record while preserving
the velocity segment. FAN3, FAN4 and FAN15 are unchanged. This assertion
uses no derivative of S. When an actual completed chart is available,
one retains the inverse-identified physical record for U and I.
This does not establish an all-dimensional chart theorem or an
additional horizontal current.

## FAN6. A future-dependent receiving-log weight can also be retained

Let ell>=0 be any measurable function of the TRUE source record,
possibly depending on its entire actual future, with

    L_2=integral ell^2 d beta<infinity.                 (FAN16)

Weight the segment and its entire boundary by this same ell. In
particular, a POSTmark-dependent weight is not averaged out by evenness.

The unweighted squared intermediate integral has the sharper elementary
bound

    J_2=integral_beta integral_0^1 |w|F(theta w)^2dtheta
       <=C_d B m^(1-1/d) M^(2-2/d) e_post^(1/d).       (FAN17)

For d=1 this follows from q_B<=B Gamma_B and gives J_2<=B e_post.
For d>1, the near ball costs at most m M^2 delta; on its complement,
q_B<=delta^(1-d)/(d omega_d) gives cost at most
(B^d/d)e_post delta^(1-d). Choosing
delta=B[e_post/(mM^2)]^(1/d) proves FAN17.

Cauchy--Schwarz over the whole marked source and its segment parameter,
using integral ell^2|w|d beta<=B L_2, now gives

    integral_beta ell integral_0^1 |w|F(theta w)dtheta
       <=C_d B sqrt(L_2) m^((d-1)/(2d))
                    M^(1-1/d) e_post^(1/(2d)).        (FAN18)

The weighted marked-boundary error is at most

    sqrt(L_2)[sqrt(e_pre)+sqrt(e_post)].                (FAN19)

Consequently FAN15 has a weighted version with the right sides of
FAN18--19. In particular, if m,M,L_2 are uniformly bounded and the true
PRE/POST squares are O(Delta), the weighted current work is
O(Delta^(1/(2d))+sqrt(Delta)).

RLF supplies an important conditional application: whenever its actual
receiving trace gamma_h and source moment estimates are available in
the inherited bounded-jump model,

    ell_h=log(1+gamma_h)/log(1/h)

has uniformly bounded L_2 on the same fixed finite broad channel.
The estimates above then use the ORIGINAL gamma_h, with its true
POSTmark and actual future, even under Q_N<=2P or a predictable hybrid
restriction. No Q_N-redefined posterior is substituted. The receiving
trace assertion retains RLF/FAT's model scope. The unweighted segment
construction itself only needs the finite actual channel and FAN7--8,
and is valid with full residual tails.

## FAN7. Near-identity source transfer with the whole future intact

For the BRC/HGT two-disjoint-channel construction in any dimension,
let beta_N and beta_P be the corresponding source-record measures.
The dimension-free LBF count identity gives

    ||beta_N-beta_P||_var
       <=2lambda_B |J| delta_N+lambda_B tau_m.          (FAN20)

This is variation on the common source-record space, retaining the
entire actual physical path. The current and complete marked-boundary
differences therefore satisfy

    ||C_betaN-C_betaP||_var
                         <=B ||beta_N-beta_P||_var,
    ||div C_betaN-div C_betaP||_var
                         <=2 ||beta_N-beta_P||_var.   (FAN21)

These unweighted inequalities require no path-closeness or endpoint
density theorem. Under actual uniformly close common base maps,
uniformly Lipschitz base tests add only map displacement times the
bounded marked mass/boundary mass. No claim of total-variation transfer
after two different base maps is made.

For an unbounded ell, unweighted source TV alone does not transfer the
ell-weighted current. One may use uniform higher moments and truncation
if those are separately established, or estimate the weighted work
directly by FAN18--19 as above. This distinction prevents a hidden
bounded-test substitution.

## FAN8. What this gives and the exact remaining obligation

BRC/RLF's original martingale and source compensation provide
e_pre+e_post<=C Delta_U for the fixed broad channel, including under
the near-identity hybrid. With FAN8 this produces a genuine normal
velocity segment current in every dimension, complete endpoint
boundary, retained actual future records, and vanishing original-U
work. The receiving-log variant is available under its stated genuine
trace-moment premise.

Its base is still the original source time and position. It does not
give overlap of two original time-position populations, a source-active
occupation trace, a same-base second independent horizontal direction,
or a mass-additive ancestry statement for the whole current. A
positive velocity fan can sit above spatially segregated bases.
Those missing spatial/source identifications cannot be inferred from
normality or the paid work estimate alone.

The next executable question is whether the actual source chronology
can identify this paid endpoint/fan family with a positive population
that has a genuine horizontal trace in the same original completed
chart. Such an identification must retain true source and death faces
and cannot substitute a frozen or independently controlled future.

## Provenance

BRC: communication_fixed_broad_source_hybrid_component.md,
blob cc600e45c342a75c06c1314c8650d6048aba6cec.
LBF: communication_broad_source_linear_future_transfer.md,
blob 72a97efaa4a36aa06ac62c18ea6c77491a58f6ac.
RLF: communication_receiving_log_source_profile_fidelity.md,
blob 9f2404ef16798de5df4142a03da419e6e3d9e74d.
Independent RLF audit:
pairing_audit_receiving_log_source_fidelity.md,
blob 00d11ee14be278a21cb2518a62042d894fb8a781.
Independent BRC audit:
pairing_audit_fixed_broad_source_hybrid_component.md,
blob aa2ceed94570c0cd0bbc46f07ed05ca4fb99460b.
All-dimensional segment, radial kernel, and work estimates are direct
derivations in this note; no external current theorem is imported.

