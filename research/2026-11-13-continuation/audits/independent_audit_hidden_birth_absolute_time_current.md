# Independent audit: hidden-birth absolute-time current and positive source face

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Candidate: HBA v1, exact blob 1a995bcfbe23f20babad874b4c5dd4c7a3b847aa.
Intended source: notes/hidden_birth_absolute_time_current_and_positive_source_face.md.
Verdict: **NO_GAP_FOUND in the stated same-law reformulation, finite-degree
current, native fine face, literal positive source face, and conditional
comparison geometry.** The remaining transport/current estimate is open.

## 1. Exact sources read and scope

I read HBA in full and reconstructed its claims without assuming the
parent's preliminary verdict. Supporting exact sources read were:

- PGRS v1 3c8c348a7e3b15516f1748669c431284c87ee92b;
- AFRP full joint coarse-kernel audit
  ef6b3b051c02868c3549f9d5d43ebafac80e0655;
- RKU v1 8b01af2e73168634b05d9cdff1469b252cb72211;
- RGT v1 ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff;
- DCA e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646;
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe.

NLA and its actual first-source conventions were developed in this
auditor's lane; this audit independently checks the NEW HBA argument,
rather than treating those shared inputs as new HBA conclusions.

The exact output is O=X_t+tau Y+epsilon Z, D=V_t-Y, with the Gaussian
epsilon fixed along the characteristic. The parent law is the unchanged
natural Q. The original source S is latent, while actual physical time
t=T-tau is specified by the experiment. No source timestamp has been
silently erased from an elapsed-age experiment.

## 2. Source masses, receiver, and normalization really match

NLA explicitly chooses r0=r at the true first product birth. The
postbirth ground-state normalization is independent of (s,x,I), so its
receiver is eta=rg/int rg and its source (s,x,I) masses are unchanged.
This is exactly the eta used independently for Y in HBA.

NLA1 and DCA1 retain positive per-color source masses on one COMMON
birth strip, not merely positive aggregate color masses at different
birth times. A direct check of this input is also available. Realize the
bounded product channel g(v)r(y)dy through a constant proposal clock of
rate g_max, independent of the initial bit, accepting with probability
g(v)/g_max. Before time b the event of no proposals has probability
exp(-g_max b), separately for each initial color. Choose structural
sender compacts so that their failure probability is much smaller than
p_* exp(-g_max b), using the native path tightness. The already paid
prior-gray event and true box-exit error are also smaller for small
alpha and the prescribed classical passage. The intersection therefore
retains a fixed positive amount of each color at EVERY source time
s in the common strip. On its velocity compact g(v)>=g_min>0.
This yields the common lower source-rate bound, including first-event
survival.

This check uses the no-PROPOSAL event only as a lower subset of the
event of no previous accepted product source. It does not condition the
future law on no further proposals. The source gate is predictable
and includes a jump that itself causes exit, so the full independent
receiving density eta is not cut off.

One may keep the unnormalized first-source measure, whose total mass
is at most one, or apply the one structurally positive TOTAL
normalization used in NLA. In either convention N_t(1)<=1 after the
chosen convention is fixed; no individual birth or color fiber is
divided by a small mass. A fixed normalization changes both HBA3's
source and HBA4's native constant by that same harmless factor.

Uniform spatial compact mass can be obtained either from the original
compact sender gate or from the inherited tightness and the common
per-color source-rate lower bound. Thus the native source supplies
HBA15 with a structural positive constant. If one works in an
application without that common-strip input, HBA15 is correctly stated
as the exact premise needed; separated birth supports would not suffice.

## 3. Common-time mixture and forward equation

For a test phi,

    N_t(phi)=int_a^min(t,b) B_s(Q_(s,t)phi)ds.

Applying Dynkin from s to t, then Fubini, produces

    partial_t N_t=A_t^*N_t+1_(a,b)(t)B_t

distributionally. No derivative of s->B_s is needed. Every cohort at
a fixed t sees exactly Q(t,x,v,w), independent of its latent S; hence
the common-time mixture closes under the same generator. The inflow
at the upper integration edge is the true postjump product B_t.

All later physical jumps remain in Q_(s,t). First-source selection
does not mean last-reset selection, and no later survival is imposed.

For the native decoder error, the exact change of variables is

    int_a^T+ dt int_a^min(t,b) ds
                 E_(B_s Q_(s,t))|theta(t,X)-I|
      =int_a^b ds int_0^(T+-s) dc
                 E_(B_s Q_(s,s+c))|theta(s+c,X)-I|.

The buffered age hypothesis places the right side inside the existing
NLA/CWF strip, giving HBA4 by positivity. It is not a fictitious
pointwise-time bound for the old elapsed-age family. The same
calculation transfers the needed moments.

## 4. Fine face with S latent

At fixed T and tau, physical t is known. Therefore the deterministic
theta_alpha(t,.) is a legal scalar estimator even without observing S.
The displacement is tau Y+epsilon Z, with epsilon<=tau_min<=tau.
Its fixed positive moment is bounded by C tau^beta independently of
the physical state or the tag.

The separated-level classifier consequently gives HBA8. For
z>=z0 the physical intervals t=T-exp(-z) lie in one fixed postbirth
strip. Extend the nonnegative error integral to that strip and apply

    int 1_(|theta(t,X)-I|>b0 alpha z)dz
                       <=|theta(t,X)-I|/(b0 alpha).

HBA4 pays this layer cake. The displacement tail is exponentially
integrable in z. This proves HBA9 for the scalar risk, and polynomial
risk is smaller because scalar predictors are included. The degree
does not enter the classifier or its constants in the fixed dimension.

The Gaussian error is fixed before differentiation; it does not
supply an unmentioned copy generator. The positive fine floor and
the native residuals are removed in HBA's stated order.

## 5. Exact current signs and local/global legality

Along forward physical time, O has drift D=V-Y. A physical jump changes
D by w while leaving O fixed. Applied to (I-g)^2, reverse time gives

    2(I-g)D.grad_O g +2(I-g)L_Qg -Gamma_Qg.

The derivative of the minimizing polynomial coefficients lies in the
same conditional polynomial space and vanishes against the residual
by the normal equations. A positive forward inflow B_t contributes
minus its squared residual loss in reverse time. This reconstructs
HBA10--11, including their signs and the literal receiving source.

The finite-degree physical inequality also checks independently:
the small full energy controls the finite Taylor coefficient vector,
the canonical small drift and higher small moments are bounded, and
the full large-mark rate permits Cauchy--Schwarz. Thus
|L_Qg|^2<=C_N Gamma_Qg. Young leaves half the full negative square.
RKU supplies the stated stronger fixed-dimensional constant if used,
without changing the separate moment/legal-passage obligations.

The conditional joint (O,D) kernel is strictly positive for epsilon>0,
for every nonzero N_t. Hence its fixed polynomial Gram matrix is
positive definite. On compact output and time sets with t>a and
positive tau, the moment entries are continuous and their inverse
is bounded. The per-time source mass and receiver moments make the
compactly cut off birth loss finite there.

To verify global source integrability without B_t<<N_t, multiply the
risk by an increasing compact output cutoff chi_R. The exact local
identity has birth term

    -int chi_R(O)(I-g)^2 dB_t.

Physical jumps leave chi_R(O) unchanged. The only new transport
boundary is bounded by

    (C/R) E_(N_t)[|I-g|^2|D|].

PGRS Section 6 controls this and all physical/transport terms at each
fixed degree under n+2sigma>4N+2, with the fixed positive epsilon/floor.
Its conditional moment estimates retain the actual total mass: after
integrating the conditional bounds, no inverse factor N_t(1) remains.
The native per-time source moment bound makes these integrable also as
t decreases to a.

Thus the non-source terms converge as R increases. Monotone convergence
for the nonnegative birth loss and the bounded risk show that the birth
loss is locally integrable and the global integrated identity holds.
There is no circular assumption of a bounded birth/current density ratio.

At t=a the Gram matrix vanishes, but it is never inverted there.
The bound 0<=E_(N,T)<=N_t(1)/4 and N_t(1)->0 gives the endpoint.
The same localized integral identity passes to a using nonnegative
source monotonicity and the physical moment bounds.

## 6. Literal product birth gives a degree-uniform positive obligation

At B_t, the real parent V and independent auxiliary Y both have
density eta and are independent of the spatial parent and I. Their
joint kernel is exactly

    int eta(y)eta(y+d)phi_epsilon(o-x-tau y)dy
      =tau^(-n) E_Z[
          eta((o-x-epsilon Z)/tau)
          eta(d+(o-x-epsilon Z)/tau)].

On the source strip, tau lies in a fixed compact positive interval.
Restricting |Z|<=1 gives a positive uniform lower kernel bound for
compact x,o,d. The upper kernel bound is uniform everywhere from
bounded eta and the positive lower tau.

If m_i^K(t) are the compact spatial birth masses and m(t)=B_t(1),
the copied color densities on a fixed output compact satisfy

    R_i>=c m_i^K(t),       R_0+R_1<=C m(t).

Their full conditional Brier risk is therefore at least
c m_0^K(t)m_1^K(t)/m(t). HBA15 integrates this to a positive constant.
The kernel constants are uniform in T in its fixed interval, so the
integrated source lower bound holds separately with a uniform constant
for each admitted T, then also after integrating T.

Every polynomial predictor is a particular measurable predictor of
(O,D). Its TRUE birth loss is bounded below by this full Bayes risk.
This proves HBA13--16 without a degree restriction beyond current
legality, and without asserting that N_b itself still has product
velocity structure.

The warning about N_b is necessary and correct. A propagated endpoint
is not substituted for the literal positive source.

## 7. Conditional comparison and limits of the result

Let the unproved remainder be bounded by A_T E+de_T and let W_T be
HBA's decreasing integrating factor. Then

    d(W_T E)<=W_T de_T-W_T 1_(a,b)(T-tau)S_(N,T)d tau.

At tau=T-a the risk is zero. Integrating from the fine face gives
HBA18 with the stated orientation. A bounded total clock gives
W_T>=exp(-K), so the positive source furnishes the contradiction
obligation that an initial coarse endpoint supplied before.

For tight horizon clocks, one common good horizon set works at every
fine floor. The source lower bound just proved is uniform in T, so
restricting to that set retains a positive source obligation; no upper
source-loss estimate is needed to discard the complementary set.
The nonnegative fine/error bounds can be taken on the full horizon
interval.

No estimate for the remaining transport current has been supplied by
HBA. Birth erasure is legal because physical time is retained and the
literal inflow is included. It does not prove a random-birth coarea
minorant, spatial density, normal trace, or the original Hölder target.
