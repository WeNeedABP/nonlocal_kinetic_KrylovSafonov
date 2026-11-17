# Forgetting the original birth time on an absolute focal clock

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **ABF26**, version 1.
Status: complete auxiliary change of observation; independent audit requested.
No source-current improvement or communication theorem is claimed.

The original birth time can be made latent while preserving the same
native field, bit, actual paths, receiver and integrated fine face. The
focal horizon must then be an ABSOLUTE physical time. Retaining the old
elapsed horizon together with the current physical time would reveal
the birth time again. The legitimate mixture below leaves OPJ's actual
old-parent flux, with a new fitted predictor; it does not remove that flux.

## 1. One unchanged finite birth population

Use NLA v2's normalized genuine first-source population. Write beta(dS)
for its ORIGINAL birth-time marginal, supported in [s_-,s_+] with
s_+<=T0<T1. Given S, the initial colored phase measures are product
measures with the SAME eta receiver. Their actual full continuation has
the common smooth natural row Q(t,x,v,w), independent of which birth
fiber is observed. The immutable bit is I and the same global field U is
the actual conditional expectation of the prescribed later spatial
time-average reward Y supported in (T1,T2).

For t>=S write mu_(i,S,t), B_(i,S,t), and nu_(i,S,h,t) for the ordinary,
literal product and seeded recent colored measures. In physical time,

    B_(i,S,t) = (pi_x mu_(i,S,t)) tensor eta,

    nu_(i,S,h,t) = exp[−(t−S)/h] mu_(i,S,t)
       + int_S^t h^(−1)exp[−(t−r)/h]
                      B_(i,S,r) P_(r,t) dr.                 (ABF1)

This is the inherited actual mild formula. It uses no new propagation,
source-time selection or posterior fit.

Choose one physical t0>T0 and a nonempty compact interval of absolute
horizons [L_-,L_+] with t0<L_-<L_+<T1. All these choices are structural.
For t>=t0 define, with the SAME beta and no t- or L-dependent weights,

    mu_(i,t)=int mu_(i,S,t) beta(dS),
    nu_(i,h,t)=int nu_(i,S,h,t) beta(dS),
    B_(i,t)=int B_(i,S,t) beta(dS)
           =(pi_x mu_(i,t)) tensor eta.                    (ABF2)

All original cohorts have been born by t0. Their total mixed mass is
one and both original color masses are unchanged. No conditional
normalization by the number of births before a moving time is used.

For an absolute L in [L_-,L_+] put

    t=L−tau,       0<tau<=L−t0,
    O=(X_t+tau V_t+W_tau^copy) mod 2R Z^d,
    Psi=psi(V_t+S_tau^copy).                               (ABF3)

This is precisely the JCF/JMK joint-copy observation, but predictors
receive only its output and the known physical t (equivalently L,tau).
They do NOT receive S. R is fixed along a characteristic, as before.

If one instead kept an elapsed horizon ell and current age ell−tau,
then knowledge of physical t would give S=t−ell+tau. That is not birth
forgetting. Formula ABF3 changes the deterministic clock convention so
that S is genuinely latent.

## 2. Exact forward equations and every birth boundary

Linearity and the common actual row give, for t>=t0,

    partial_t mu_i = A_t^* mu_i,
    partial_t nu_i = A_t^* nu_i + h^(−1)(B_i−nu_i).     (ABF4)

The recent initial measure at t0 is generally NOT a fresh product.
It is the exact mixture in ABF1--2; it is not replaced by B_(t0).
The per-birth short-recent/source comparisons already include the
original product seed, and integrating their total variation bounds
against beta preserves them.

For completeness, if the mixed population is used BEFORE all births
finish, let

    mu_hat_(i,t)=int_(S<=t) mu_(i,S,t) beta(dS)

and similarly nu_hat. Let F_i^0(dt,dx,dv) be the original finite birth
measure, whose velocity factor is eta. Then the exact equations are

    d mu_hat_i = A_t^* mu_hat_i dt + F_i^0,
    d nu_hat_i = A_t^* nu_hat_i dt
              + h^(−1)(B_hat_i−nu_hat_i)dt + F_i^0.       (ABF5)

Thus the original-birth source cannot be dropped by calling S latent.
On a reversed absolute characteristic it contributes the NEGATIVE
birth-loss term to the risk ledger, evaluated at the current predictor.
The native first-source time measure is absolutely continuous by its
bounded-intensity predictable compensation, so this statement is a
differential identity at almost every physical time. For a general
atomic birth measure the exact risk jump is retained instead; it is
the integral of the incoming loss along the linear interpolation from
the old measure to the old measure plus the incoming measure.

There is a useful linear cancellation, which gives no risk sign: since
Pi F_i^0=F_i^0 for the literal product birth, the defect
D=nu_hat−Pi mu_hat satisfies the same commutator equation

    (partial_t−A_t^*+h^(−1))D
                 =(A_t^*Pi−Pi A_t^*)mu_hat.              (ABF6)

Both original-birth sources cancel in this DIFFERENCE. They remain
present in the two separate populations and their risk ledgers.

## 3. Same harmonic field and full current/source ledgers

For t>=t0 all paths use the same U(t,z), I and actual Q. The ordinary
absolute field error is still the expectation of |Y−I|: conditional
expectation and the affine identity for a bit give

    E_mu_t |U(t,Z_t)−I| = E |Y−I| <= C delta.            (ABF7)

The inherited integrated literal receiving error is also unchanged:

    int E_B_t |U(t,Z)−I| dt <= C delta.                (ABF8)

The same-field recent error, all ordinary/counted work bounds, and
their actual source-count representations can be integrated in S
before disintegration. The counters remain genuine path variables
initialized at their original births; hiding S from a predictor does
not delete these variables from the proof. In particular ABF1 and
pre-reward harmonicity imply the pointwise coarse estimate

    E_nu_(h,t)|U−I| <= C delta + C delta/h.             (ABF9)

Indeed propagation of |U−I| is exact before T1, the seed part is at
most its terminal error, and the exponential source density is at most
1/h. The source integral in ABF8 is used without assuming pointwise
small receiving error.

At a fixed positive copy floor, mixed moment matrices are the beta
integrals of the individual matrices. Their current symmetric Bayes
predictor is fitted to those MIXED matrices. Every envelope and
generator identity in JCF/JHT/JRT is then derived on ABF4, with that
same predictor throughout. All physical receiving tails, the natural
drift, covariant square, independent copy and literal source remain.
The row is not averaged over S or replaced by another row.

The moment/box proof of JHT is uniform per original birth and therefore
survives ABF2. JMK supplies the required matrix floor on the fixed torus.
The mixed source is exactly B_t in ABF2, not a product formed from a
separately fitted color posterior. The inherited polynomial estimates
hold after mixture because their native error inputs and positive
moment bounds are integrated before applying the same estimates.

## 4. Coarse and fine faces do survive

The two mixed color masses pi_0,pi_1 are positive structural constants.
At every t in the fixed current strip, actual natural first moments
of X,V are bounded, also after normalization within either color.
This follows from the compact original X support and the SAME eta
initial velocities, followed by NLA's endpoint-ground moment bound.
The true product and seeded recent mixtures have the same uniform
moment bound. Choose one compact phase box carrying at least half of
each color's mass.

On the coarse face t=t0, tau=L−t0 stays in a compact positive interval.
The actual independent copy density is positive and continuous, with
a uniform positive minimum on the compact set of required output
differences. Hence each real-output color density has a fixed positive
lower bound on one fixed output ball. The scalar Brier overlap on
that ball has a positive lower bound. Periodization can only increase
scalar Bayes risk, and the uniform cone comparison gives the same
positive coarse lower bound for the immutable matrix risk. This proof
does NOT assume that nu_(h,t0) is a new product birth. ABF9 transfers
the coarse face to the live risk when delta/h tends to zero, as in the
JSG schedule.

For the fine face the correct argument is a common classifier, not
data processing in the wrong direction. The actual deterministic
theta_j(t,x) does not use S. Its original integrated fidelity is

    int E_mu_t |theta_j(t,X_t)−I| dt <= C alpha+o_j(1).  (ABF10)

The same spatial or spacetime level-set classifier from RPI/STB can
therefore be applied after forgetting S. At each fixed tau, changing
absolute horizon L to physical t=L−tau has Jacobian one. Integrating
the unchanged beta mixture and then doing the ordinary layer cake
gives the same constant logarithmic fine budget. For literal product
sources the receiver and copy displacement estimate is unchanged;
for seeded recent sources, either RPI's Ch/tau total variation bound
or STB's true-birth spacetime classifier applies after mixture.

Thus the periodic matrix and live fine estimates retain exactly the
JSG additions C h/tau_min, C Z R^(−p0) and C delta Z. No information
about S is required by the classifier. In contrast, the optimized
risk itself increases when S is forgotten, so an upper bound for
the S-observed optimized risk ALONE would not justify this step.

The common positive-floor family is fixed in the original native
order. The new coarse estimate delta/h is paid by JSG's h=delta^b,
b<1; if amplification is used, retain its factor explicitly. The
displayed JSG exponents have b<1/4 and amplification at most
delta^(−eta), eta<1/2, so delta^(1−b−eta) still tends to zero.

## 5. Exact mixture penalty and the unchanged old-parent flux

For the literal mixed product source let N_(i,S)(y) be the individual
joint-copy matrix densities at the SAME physical t and absolute L.
Let Z_S and Z be their individual and mixed symmetric Bayes predictors,
respectively. Put N_S=N_(0,S)+N_(1,S). The exact least-squares identity is

    r_B^mix − int r_(B,S) beta(dS)
       = int beta(dS) int Tr[(Z−Z_S)N_S(Z−Z_S)]dy
       =: J_birth >= 0.                                  (ABF11)

This is a new fitted predictor on the same mixed source. It is not
permission to substitute an individual predictor into the mixed ledger.

The old colored spatial current is still

    j_i(t,dx)=int beta(dS) int p mu_(i,S,t)(dx,dp),
    partial_t m_i+div_x j_i=0,        t>=t0.             (ABF12)

Keep the old parent p, the literal fresh receiver v~eta and the same
joint copy in one actual coupling. OPJ's exact product ledger becomes

    (r_B^mix)' = T_parent^mix + C_B^mix,

    T_parent^mix
       =2 E[(I I_n−Z(O))Psi dot
                        (((p−v) dot grad_y)Z(O))Psi],
    0<=C_B^mix<=C A0 r_B^mix.                             (ABF13)

No term involving S appears, but p is still the ACTUAL old velocity.
It has not become an independent eta sample. Subtracting the averaged
individual product ledgers from ABF13 gives the precise bookkeeping
for the loss of the record:

    J_birth' = T_parent^mix − int T_parent,S beta(dS)
                  + C_B^mix − int C_B,S beta(dS).        (ABF14)

Nonnegativity of J_birth gives no sign to this derivative. It is not
a favorable replacement of the old-parent current by an endpoint
potential. The finite-h source identity retains OPJ's signed-small-
primitive correction with the mixed predictors and measures, exactly
as before.

## 6. Scope and checked provenance

This is a valid alternative observation family, with unchanged native
faces, and an exact account of its source. It yields no new sign for
ABF13 or ABF14. Retaining physical time also retains the missing
line-time or synchronization trace; merely hiding S does not authorize
time-erasing coarea in the native classifier.

Sources read completely for this test:

- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**.
- STB v2, `../../2026-11-13-continuation/notes/spacetime_birth_classifier_and_constant_moving_recent_fine_budget.md`,
  **8a30f8d9d82ae97508e65ba65730ba696582dc91**; its classifier already
  avoids observing the later additive-source time, while its original
  birth S is still observed. The present note does not claim discovery
  of its classifier or layer-cake mechanism.
- MFC, `../../2026-10-28-continuation/source_moving_frame_coarea.md`,
  **676e0d3f6f971f02a76327051459da65298e5784**; physical-time-retaining
  line-space regularity remains equivalent to the original spacetime
  question after the exact shear.
- RTC, `../../2026-11-03-window/alternative_reset_time_coarea_minorant.md`,
  **02c6a364cb7de2cd241869dbb33a5e6c15329d2e**; its actual next-reset
  minorant erases the reset time, and does not synchronize a moving
  spacetime classifier.
- RVP, `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  **84fecb4a1221fbe7e15d40527bbe12e2fd4581a1**; one common physical row
  with simultaneous product births retains its outgoing singular
  carrier. Birth mixing does not generically create conditional phase
  density. That law is not a native two-color failure family.
- JHT26 v3, **b4a40dd97005b23590600a9ddf57e6cc967cb49b**;
  JRT26 v1, **33780b0a3c5b54bbbcc4791c4c025e6e72add68e**;
  JSG26 v1, **fec603e4fc0bc3c7fea53ef6d10cea0a79d1ff47**;
  OPJ26 v1, **36e00215160bb55da97a55693c30b985670bebc5**.

The parent proposed this exact absolute-clock test. The resulting
same-law mixture, boundary-source bookkeeping, faces and Jensen-gap
identity were derived here. No inherited frozen source was modified.
