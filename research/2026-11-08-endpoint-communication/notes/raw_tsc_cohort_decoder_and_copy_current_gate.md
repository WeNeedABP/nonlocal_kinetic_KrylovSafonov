# The raw TSC law permits a decoder error smaller than its source age

Date: 2026-11-09. Author: `/root/cohort_decoder`, following the raw-law
recovery proposed by `/root`. Abbreviation: RTC.
Status: recovered interfaces with an explicit conditional-curvature
derivation and diagonal; independent audit requested.
The exact target remains unresolved.

This returns to the RAW sharp profile on the actual TSC controlled
law. Its two deficits have a fixed complementary gap. The logarithmic
gap of the later ordered envelopes is not relevant to this law.
The physical decoder estimate below is compatible with the earlier
receiver/count results; it is not a new regularity class or an affine
velocity-carrier theorem.

## 1. Exact recovered sources and law distinction

The following sources were read completely at their frozen versions:

| Label and path | Git blob |
|---|---|
| AHB, `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md` | `1f03dfed40ed048469ae409ca9921d6bc36be82c` |
| AHB audit, `../../2026-10-30-window/scalar_audit_ancient_horizon_budget.md` | `d5e87e80f1a2c0b74929e5175cf22cc0c9cd4bf4` |
| TSC, `../../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md` | `1e1aabb824239c92006303a1ae982093520012d7` |
| MRP, `../../legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md` | `24bf43568433987c8b6f000bae1ca60d227d8b25` |
| OLU, `../../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md` | `dff516979027fa63cb85d0d789f7e5fd17514f06` |
| LAF, `../../2026-11-03-window/alternative_linear_age_original_profile_fidelity.md` | `b97bed3a45f1e921baa195ee582024fc0d9a3177` |
| LAF audit, `../../2026-11-03-window/root_audit_linear_age_fidelity_and_stable_entropy.md` | `5735d99e8dfff61a37b265b52ceca7fecffb3658` |
| WRC, `../../2026-11-03-window/alternative_age_weighted_receiver_cap_interface.md` | `388afd56a6bba168e8c9702e777c782fc053dc0e` |
| OAL, `../../2026-11-03-window/alternative_observed_age_likelihood_and_risk_refits.md` | `530a226f46ec24772b35c84ff53b5ed40071585d` |
| RSC, `../../2026-11-03-window/alternative_reset_source_spatial_current_cancellation.md` | `b3e36907824075263398e3104cde262d2a70e309` |

Fix a finite horizon T. Write f_alpha(t,x,v) for AHB's reflected
raw sharp profile, so the physical transport is X'=V. Let Q_alpha
be its TSC law, with immutable initial tag I and stable interval

    lambda/2 <= k_t^Q(w) <= Lambda+lambda/2.          (RTC1)

This is an ACTUAL predictable-kernel law. The control may retain
history and the initial tag. No state-only Markov property is needed
below. It is not identified with the original MRP martingale law P.
LAF's uncorrected martingale assertion on P is not imported into Q.

Use a prescribed compact initial tagged law allowed by MRP, with
both tag masses positive and initial own deficit O(alpha). In
particular the normalized two anchors permit bounded initial phase
support. Compactness supplies the weak-critical R^(-sigma) velocity
tail used below. With only the weaker initial moment in MRP1.3, that
tail must be weakened accordingly; it is not asserted from that
moment alone.

AHB/TSC give, on this ONE law,

    Y_t=I+(1-2I) f_alpha(t,Z_t)=Y_0+N_t-A_t,
    dA_t >= c0 W(t,Z_t)dt,
    W(t,z)=int |delta_w^2 f_alpha(t,z)|nu(dw),
    c0=lambda/4,
    E A_T + E int_0^T W(t,Z_t)dt <= C_T alpha.         (RTC2)

A is continuous, predictable, and increasing. The possible extra
nonnegative limiting drift in A is retained. At fixed alpha, all
MRP realization and TSC annulus limits have already been taken
before marking the source channel below.

## 2. Global positivity and the conditional raw-field budget

Choose 0<beta0<min(1,sigma) and put

    q(x,v)=(1+|x|^2+|v|^2)^(beta0/4).

The deterministic two-anchor range estimate on the fixed horizon,
with alpha sufficiently small, gives

    dist(f_alpha(t,z),[0,1]) <= C_T alpha q(z).

Set, for a fixed sufficiently large K_T,

    D(t,z,I)=I+(1-2I)f_alpha(t,z)+K_T alpha q(z)>=0.  (RTC3)

The stable-upper row and evenness give |Lq|<=Cq and
|v.grad_x q|<=Cq. The same bounds give the conditional Lyapunov
estimate after every genuine stopping time. Adding the q
semimartingale to RTC2 therefore yields

    E[D(t wedge zeta,Z_(t wedge zeta),I)
          +c0 int_s^(t wedge zeta)W(l,Z_l)dl | F_s]
       <=D(s,Z_s,I)+C_T alpha
                       E[int_s^(t wedge zeta)q(Z_l)dl | F_s]
                                                               (RTC4)

on {s<zeta}, for every actual localization exit zeta. The true
postjump exit value is included. This is conditional optional
sampling of the already supplied semimartingale, not a new weak
generator assertion at arbitrary source points. Bounded localization
and the inherited spare moments remove zeta if desired. In
particular

    sup_(t<=T) E D(t,Z_t,I) + E int_0^T W(t,Z_t)dt
                                                   <=C_T alpha. (RTC5)

The constants do not depend on a source age. Unlike OEG, there is
no core radius r, envelope penalty b, or gap alpha log b here.

## 3. Genuine source marking, including bounded reset sources

Mark actual Q_alpha jumps to obtain a source of constant total
rate kappa>0. Its predictable probability mark law Gamma_s(dw)
may depend on the actual prehistory, but assume

    Gamma_s(dw) <= C_G g(w)dw,

where g is one fixed even smooth compactly supported probability
density. The source compensator kappa Gamma_s(dw)ds must lie below
the actual lower floor in RTC1. Such a marking is obtained by
fresh thinning; the full physical law and all its jumps are
unchanged. The source count has compensator kappa ds in the
filtration retaining I. It need not be independent of the state.

The simple case Gamma_s=g is enough for the main estimate. The
bounded-mean reset source in RSC also fits, at every fixed reset
radius: its marks lie in a fixed ball and have a bounded density,
so a fixed even bump on a slightly larger ball dominates them.
Its constants and its admissible positive rate are retained and
may depend on that reset radius. No uniform estimate as the reset
radius tends to infinity is claimed.

Let s range over actual source times. Nonnegativity, compensation,
even pairing with g, and g<=C_g nu give

    (1/kappa) E sum_(s<=T, source) D(s,Z_s,I)
      <=C_G int_0^T E[int g(w)D(t,X_t,V_t+w,I)dw]dt
      <=C int_0^T E[D(t,Z_t,I)+W(t,Z_t)+alpha q(Z_t)]dt
      <=C_T alpha.                                  (RTC6)

The source is allowed to be noneven because only its dominating
receiver average is replaced by the even g average in this
nonnegative upper bound. No noneven source is subtracted and then
declared separately drift free. Its normalized q birth moment is
bounded by a constant, since its marks are bounded.

Use either the exponential or uniform probability age kernel k_h,
with h<=min(1,T), and its tail barF_h. Define the normalized seeded
positive population by

    nu_h(t)=E[barF_h(t) delta_(Z_t,I)]
             +(1/kappa) E sum_(0<s<t, source)
                                k_h(t-s)delta_(Z_t,I). (RTC7)

Every descendant is the ORIGINAL actual continuation under Q_alpha
after its genuine source jump. The population has mass one and
tag masses P(I=i) at each time, by constant source rate and the
seed. No future count is inserted into a predictable compensator.

Apply RTC4 after every source. The normalized birth estimate RTC6
and the conditional q moment imply

    int_0^T int D(t,z,I) dnu_h(t)dt <=C_T alpha.        (RTC8)

For exponential ages, the stopped damped product calculation keeps
the nonnegative terminal and damping deficit terms and gives

    int_0^T int W(t,z)dnu_h(t)dt
                                  <=C_T alpha(1+h^(-1)). (RTC9)

For uniform ages, integrate RTC4 to age h and divide its cumulative
curvature budget by h. The same estimate follows. The seed costs
only the old curvature in RTC5. The factor h^(-1) is retained;
RTC9 does not assert age-uniform curvature or receiving energy.

For R above a fixed initial/source threshold,

    int_0^T nu_h(t){|v|>R}dt <=C_T R^(-sigma).         (RTC10)

Indeed the source PREvelocity has the ordinary old-law tail,
the source mark is bounded, and the ACTUAL postbirth increment
has the conditional stable-upper maximal tail. Age integration
has bounded mass and moments. This is WRC2's source-history
argument; no Holder loss from a moment of the age weight is used.

## 4. One common RAW receiving decoder with gap one

Put F_alpha=clip_[0,1] f_alpha. For every tag and every receiver,

    |F_alpha(t,z)-I| <= D(t,z,I).                     (RTC11)

Choose a fixed even probability kernel J(w) proportional to
(1+|w|)^(-d-sigma). It is bounded above by C nu, and even pairing
as in RTC6 gives the full receiving bound

    int_0^T int int J(w)|F_alpha(t,x,v+w)-I|dw
                                                   dnu_h(t)dt
                                  <=C_T alpha(1+h^(-1)). (RTC12)

The polynomial receiver overshoot is included through the same
global q correction; no receiver cutoff has replaced the full
original tails.

Define a single deterministic spatial mean and decoder

    m_R(t,x)=|B_R|^(-1)int_(B_R) F_alpha(t,x,c)dc,
    A_R(t,x)=1_(m_R(t,x)>=1/2).                       (RTC13)

For |v|<=R, the lower bound J(c-v)>=c R^(-d-sigma)
on c in B_R gives

    |A_R(t,x)-I|
      <=2 |m_R(t,x)-I|
      <=C R^sigma int J(w)|F_alpha(t,x,v+w)-I|dw.    (RTC14)

There is no envelope gap division. The two raw receiving deficits
are m_R and 1-m_R, whose sum is exactly ONE. Combining RTC10--14
proves

    int_0^T int |A_R(t,x)-I|dnu_h(t)dt
      <=C_T[R^sigma alpha(1+h^(-1))+R^(-sigma)].     (RTC15)

For the ordinary old population mu(t), the identical argument uses
RTC5 and yields C_T[R^sigma alpha+R^(-sigma)]. Hence, for h<=1,

    e_(alpha,h,R)
      :=int_0^T int |A_R(t,x)-I|d[mu(t)+nu_h(t)]dt
      <=C_T[R^sigma alpha/h+R^(-sigma)].             (RTC16)

Choose h=alpha^theta with 0<theta<1/3 and

    R^sigma=(h/alpha)^(1/2).

Then

    e_(alpha,h,R)<=C_T(alpha/h)^(1/2),
    e_(alpha,h,R)/h<=C_T alpha^((1-3theta)/2) ->0.    (RTC17)

This is the desired actual common PHYSICAL spatial decoder with
error o(h), on the raw TSC law. Source parameters are fixed first;
Q_alpha is constructed at each fixed alpha before this diagonal.
No OEG constant-core or observed-state comparison is used.

## 5. What signed physical information now follows

For any uniformly bounded spacetime test psi, separate nonnegative
errors do suffice on THIS diagonal:

    |int_0^T int psi(t,x)|A_R(t,x)-I|d[nu_h-mu]dt|
                           <=||psi||_infinity e_(alpha,h,R)=o(h).
                                                               (RTC18)

This conclusion concerns the PHYSICAL position populations. It is
stronger than trying to subtract two OEG logarithmic errors at
an unrelated polynomial core age.

There is also an uncopied Bayes-information consequence without
assuming Lebesgue densities. For a tagged position population
rho=rho_0+rho_1, let b=d rho_1/d rho and

    E(rho)=int b^2 d rho,
    Risk(rho)=int b(1-b)d rho.

The fixed tag mass pi_1 gives E(rho)=pi_1-Risk(rho).
For a binary A_R, Risk(rho)<=int|A_R-I|d rho. Since
mu and nu_h have the same tag masses, RTC16--17 imply

    int_0^T |E(nu_h(t))-E(mu(t))|dt=o(h).             (RTC19)

This does NOT pay the cross-refitting expression
int (B_h-b)^2 dmu, where B_h is the cohort posterior. The cohort
may place very little mass where the old population is large;
its small error there then does not control the posterior when
weighted by dmu. The seed only supplies the lower comparison
nu_h>=barF_h(t)mu, whose exponential version degenerates as
exp(-t/h). OAL's componentwise relative comparison is a genuine
additional interface, not a consequence of RTC16.

## 6. Why the spatial-copy current is still open

RSC and CST work at a POSITIVE independent spatial copy horizon
tau, with scale ell_tau comparable to tau^(1+1/sigma). Their
old and cohort Bayes profiles are fitted to copied populations.
RTC18--19 do not identify those profiles with the uncopied
decoder or its uncopied Bayes information.

The raw sharp spatial modulus has exponent alpha/(1+sigma).
For instance, sets m_R<=1/4 and m_R>=3/4 are guaranteed to be
separated only at a scale comparable to exp(-c/alpha). A copy
scale that is merely a power of alpha need not preserve this
physical decoder. It is invalid to call the resulting copied
error o(h) solely from RTC17.

The archived WRC9 gives the more flexible exact comparison. With
S=log(1/tau), its direct copied classifier requires, in that
bound, h S/(source-count cap) tending to infinity. CST/RSC's
displayed current-transfer diagonal instead takes h=tau^M for
a sufficiently large fixed M, so h S tends to zero. These are
incompatible requirements for that direct argument. This is a
limitation of the stated estimates, not a nonexistence theorem
for a better copied or signed interface.

At fixed positive copy horizon, RSC's exact source/current
calculation, including all four rectangle faces, remains valid.
For a completed bounded reset its physical velocity current can
be cancelled. When sigma>1 and the reset radius is then removed
in its legal order, the residue is precisely

    integral_rectangle w(t,tau)[-partial_tau E(t,tau)]dt dtau >=0.
                                                               (RTC20)

Increasing independent spatial copy noise decreases binary
information, hence this sign. Neither RTC17 nor RTC19 makes
this term vanish or reverses its sign. At sigma<=1 the physical
velocity-tail removal itself also remains unpaid in RSC; its
bounded-reset identity is still valid.

Thus the useful recovered conclusion is explicit: physical
source-cohort decoder fidelity o(h) is available on raw TSC laws.
The present bottleneck is an actual copied-information/current
comparison or another communication argument that uses it.
No spatial binary label has been converted into an affine
velocity slab, and no common occupation component follows yet.

## 7. Relation to the archive

OLU already proves physical spatial-tag recovery and its limiting
moving partition on original martingale laws. WRC already retains
the real inverse-age receiving cost and proves the uniform tail
flags needed for age populations. Its capped argument also permits
qualitative physical o(h) diagonals after paying the displayed
count tail. RTC's TSC calculation uses the stronger full raw
curvature compensator to obtain the clean alpha/h receiving
budget directly, with no terminal count correlation.

LAF supplies a different, nearly linear time-fidelity statement
on its stated martingale law and keeps its own weighted-energy
inverse-age factor. RSC explicitly retains the copy-information
term. None of these older statements is superseded or weakened.
The exact original target is unchanged.
