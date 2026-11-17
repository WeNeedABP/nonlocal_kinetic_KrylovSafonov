# Compact-core affine-risk domination and a stronger original-color clock

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **CCA27**, version 2.
Status: complete auxiliary candidate; separate reconstruction requested.
The exact Holder target and the shrinking-noise propagation gate remain open.
Version 1, with its sufficient compact spatial birth hypothesis, is
preserved at `../versions/alternative_compact_core_affine_risk_and_improved_clock_v1.md`,
blob `f88bee9d488a9030eff7947e557bec39240f2a27`. Version 2 replaces
that hypothesis for CCA1 by uniform original-color spatial tightness,
using Holder together with the unchanged strict velocity p>2 moment.
The OGC current corollary retains ALL of OGC's separate hypotheses.

## 1. Statement on the actual original-color law

Use the complete constructed natural law of NML/MAL, with its original
eta-product velocity birth, immutable original
color I, full receiving row, and positive elapsed-time strip [t_0,H].
Let the full dimension be D. The dimension, law and ground profile are fixed
before any native defect limit. Let pi_i=P(I=i), pi=pi_0 pi_1.

Observe any fixed orthogonal coordinate projection Z=P_m X in R^m,
1<=m<=D, through an independent Student kernel

    k_epsilon(y-z)=c_(m,beta) epsilon^(-m)
                       <(y-z)/epsilon>^(-beta), beta>m,
    0<epsilon<=epsilon_0<=1.

Regress the original bit I on the FULL actual velocity V in R^D,
with coefficients depending on this same observation Y=Z+epsilon N.
Denote the resulting unpenalized affine risk by

    R_epsilon=inf_(a,b) E[(I-a(Y)-b(Y).V)^2].

Assume the actual normalized original-color path moment of some p>2 is
uniform on the fixed horizon. NML supplies this if p<D+2sigma.
Assume also that the normalized original-color spatial laws are uniformly
tight on the observation strip:

    sup_(i,t) P_i(|X_t|>R)<=omega(R),  omega(R)->0.              (CCA0)

These normalized-color bounds must be uniform in any retained original
birth fiber. Compact initial X is one sufficient case, but is not
required. The actual native first-source law instead has a fixed small
spatial p_0 moment, as proved in Section 2 below.
Then

    BOX: R_epsilon >= c pi epsilon^(beta-m).                 (CCA1)

The constant is uniform over color masses and row smoothness, with its
dependence on the declared velocity moment and spatial tightness bound
retained. For beta in (m,B] with any fixed finite B>m, the constant
can be chosen uniform all the way down to beta=m, which itself is excluded
because its Student kernel is not normalizable.

No projected natural generator or projected ground law is used. The proof
takes a marginal observation of the same full actual law and regresses on
that law's full V. It does not require a moment at beta or at beta+2.

For the full observation m=D=d in OGC27, retaining its COMPLETE additional
hypotheses (including compact initial X, or the uniform spatial beta
moment explicitly used in its proof), P=d+2sigma>3 and d<beta<P,
combining CCA1 with OGC3 improves its
linear same-prior fixed-noise pressure estimate to

    2 int m |E_y[e A tensor A]:grad b|dy
       <= C epsilon^(-1-2beta+d)
                    Phi_sigma(epsilon)^(-1) R_epsilon,        (CCA2)

where Phi is MAL's unchanged every-output covariance scale.
This improves the written exponent in OGC4; it still diverges as noise
vanishes and does not pay PFF's propagation gate.

## 2. A structural compact core for EACH normalized original color

For pi_i>0, normalize its original sublaw to a probability P_i.
The original eta birth and NML give, uniformly over the color,

    E_i [(1+sup_(s<=H)|V_s|)^p] <= M_p, p>2.                  (CCA3)

Fix one width epsilon_bar>0 inside MAL's allowed range. Its original-color
covariance floor and total covariance imply

    Cov_i(V_t)
      = E_i Cov_i(V_t|X_t+epsilon_bar N_bar)
          +Cov_i(E_i[V_t|X_t+epsilon_bar N_bar])
      >= kappa_0 Id,                                         (CCA4)

with one structural kappa_0>0 on [t_0,H]. The independent full-D Student
noise N_bar is used only to obtain this unconditional covariance floor.
No zero-noise limit or projection is taken.

For R>=1 use the SAME phase
core for both colors,

    K_R={|V_t|<=R, |X_t|<=R}.

Velocity tails follow from CCA3. On the separate spatial-tail event,
Holder uses that same high velocity moment without requiring a high
spatial moment. For j=1,2,

    P_i(K_R^c)<=C R^(-p)+omega(R),
    E_i[|V_t|^j 1_(K_R^c)]
        <=C R^(j-p)+M_p^(j/p)omega(R)^(1-j/p).               (CCA5)

These are actual joint-law estimates. Neither independence of X,V nor
a moment of their product is assumed.

Write a_i=P_i(K_R), u_i=E_i[V_t 1_K]/a_i, and
C_i=Cov_i(V_t | K_R). For large structural R, a_i>=1/2.
The first and second truncated moments converge uniformly, by CCA5,
to their untruncated counterparts. More explicitly, division by a_i>=1/2
and the uniform first and second moments give

    |u_i-E_i V_t|
       <=C[R^(1-p)+omega(R)^(1-1/p)+R^(-p)+omega(R)],
    ||E_i[V_t tensor V_t | K_R]-E_i[V_t tensor V_t]||
       <=C[R^(2-p)+omega(R)^(1-2/p)+R^(-p)+omega(R)].

Consequently

    ||C_i-Cov_i(V_t)||
       <=C[R^(2-p)+omega(R)^(1-2/p)] ->0,                     (CCA5a)

after enlarging C and taking R sufficiently large that omega(R)<=1.
Choose R ONCE so that this is at most kappa_0/2. Then

    a_i>=1/2, C_i>=kappa_0 Id/2, |u_i|<=C_1.                  (CCA6)

The same R and constants work for every positive original color,
including arbitrarily small pi_i. If one color has zero mass, CCA1 is
trivial and no normalization is made.

### 2.1 Actual original first-source spatial tightness

For the native construction the original tagged phase starts in a fixed
compact set. The original even upper row gives uniform conditional-color
spatial p_0 moments on a finite strip for any fixed
0<p_0<min(1,sigma), by its stable maximal estimate. For the first
original product mark of rate g(V), the source density at s is bounded
above by g_max times the original law. Its per-color mass is bounded
below on the designated source strip: on a fixed velocity ball g has
a positive minimum; the original velocity tail, the earlier-event
probability bounded by g_max times the strip length, and the already
paid gray/box exclusions leave a fixed positive fraction of each
original color. This is FPC7's argument with NLA's hazard g.

Dividing the spatial moment numerator by that per-color source mass
therefore gives a uniform normalized spatial p_0 moment for almost
every original birth s and color i. The natural transformation replaces
the independent receiver r by eta and leaves that source spatial/birth/
color marginal unchanged. NML's postbirth velocity moment and X'=V
propagate the weak spatial moment to the observation strip. Hence

    omega(R)<=C R^(-p_0),
    ||C_i-Cov_i(V_t)||
       <=C[R^(2-p)+R^(-p_0(1-2/p))].                         (CCA5b)

This proves the needed common compact core without asserting that the
initial source is compact or has high spatial moments. Retained original
S fibers are handled by their uniform per-s source mass lower bound,
not by normalizing an arbitrary rare event. Arbitrary spatial laws with
no common tightness bound do NOT satisfy a uniform CCA1 constant:
two colors translated farther and farther apart are an obstruction.

## 3. Affine prediction on the compact submeasure is coercive

Consider the unnormalized mixture restricted to K_R,

    nu_K=sum_i pi_i P_i((X_t,V_t) in . , K_R),
    M=nu_K(1)=pi_0 a_0+pi_1 a_1 in [1/2,1].

Its normalized color weights are
q_i=pi_i a_i/M. Put r=q_0 q_1, Delta=u_1-u_0 and
W=q_0 C_0+q_1 C_1. By CCA6, W>=kappa_0 Id/2 and |Delta|<=2C_1.

The exact binary rank-one regression identity gives

    inf_(a,b) int (I-a-b.V)^2 dnu_K
       = M r/[1+r Delta^T W^(-1)Delta]
       >= c M q_0 q_1
       = c pi_0 pi_1 a_0 a_1/M
       >= c pi.                                              (CCA7)

The constant is structural because r<=1/4, W has the fixed floor,
and both means are bounded. This is a finite-dimensional quadratic
minimization; it does not involve any posterior at output y.

## 4. Dominate the NONNEGATIVE loss before taking its infimum

For z=P_m x on K_R, |z|<=R=:R_X. The exact Student formula gives

    k_epsilon(y-z)
      =c_(m,beta) epsilon^(beta-m)
                      (epsilon^2+|y-z|^2)^(-beta/2)
      >= (2+2R_X^2)^(-beta/2)
                  epsilon^(beta-m) k_1(y).                   (CCA8)

The kernel normalization is identical on both sides. In particular
the constant in CCA8 is uniform for beta in (m,B], even though
c_(m,beta) tends to zero as beta decreases to m.

At a fixed y the full unnormalized output risk is exactly

    m_epsilon(y) R_epsilon(y)
      =inf_(a,b) sum_i pi_i E_i[
                 (i-a-b.V_t)^2 k_epsilon(y-P_m X_t)].

The loss is nonnegative. Restrict its prior integral to K_R and apply
CCA8 BEFORE taking the infimum. Thus

    m_epsilon(y)R_epsilon(y)
       >=c epsilon^(beta-m) k_1(y)
             inf_(a,b) int (I-a-b.V)^2 dnu_K
       >=c pi epsilon^(beta-m) k_1(y).                       (CCA9)

Integrating in y and using int k_1=1 proves CCA1.
No squared Brier lower bound or division by a conditional small color
mass occurs. The actual affine predictor is allowed to depend on y
arbitrarily; the infimum in CCA9 is separately taken at every y.

## 5. The improved current follows with all existing costs retained

OGC3, under its full-observation assumptions, proves

    2 int m |E_y[e A tensor A]:grad b|dy
       <=C epsilon^(-1-beta) Phi_sigma(epsilon)^(-1) pi.

Divide by CCA1 only when pi>0. This yields CCA2. If pi=0, the risk,
residual and current vanish, so the same result holds directly.
The complete ordinary immutable collision from ZAF remains

    C_I<=2 C_L R-(1/2)J, J=E[b^T Gamma_Q(V)b].

Therefore at a FIXED positive width the resulting ledger is

    -dR/dt <=[2 C_L+C epsilon^(-1-2beta+d)
                            Phi_sigma(epsilon)^(-1)]R-J/2.   (CCA10)

No feature damping was used in CCA1 or CCA2. It remains available in
the joint ledger. At sigma=1 the inverse logarithm in Phi is retained.

All moment/order/spatial hypotheses of OGC3 remain in this corollary.
The weakened spatial-tightness premise of CCA1 by itself does not
justify OGC3's spatial beta moment or its original-color likelihood
ratio comparison. A different pressure theorem may use CCA1 only
after that theorem's own hypotheses have been checked.
A partial-position current needs its own exact partial-observation ledger
and covariance floor. CCA1 already applies to that observation, but this
note does not silently transfer OGC's full-position transport identity.

## 6. Coarse/fine compatibility remains a real obligation

CCA1 is the actual Student-tail power, not a nonvanishing fine-width floor.
For fixed beta>m and epsilon=alpha^b it is polynomial in alpha; PFF's
averaged fine upper bound is only logarithmic. Those bounds coexist.

Letting beta decrease to m does not automatically fix this. Although the
constant in CCA1 is uniform and epsilon^(beta-m) can then stay positive,
PFF's noise-displacement estimate explicitly requires a positive moment
below beta-m. Its exponent and constants must be retained for a changing
Student profile. A fixed-profile fine-window theorem cannot be reused
uniformly in this limit. The new bound supplies no such fine theorem.

Likewise an earlier larger observation has a separate changing-observation
derivative. A recent mixture has the literal original-parent source and refit.
Neither is paid by compact-core domination.

## Sources, versions and next action

- NML v2: `4e3c82f3e99140dcb5623cce6f500514d923e758`.
  The exact original eta birth, path-supremum moments, and fixed-dimensional
  full rebuild are retained.
- MAL26 v2: `339fb2fb8f461747a991a78c011f0af2b1660066`.
  Only its fixed-width original-color covariance floor is needed for CCA1.
- ZAF26 v2: `d2c5c15fb8a85feff665ae64adb598835bb55ad9`.
  Its rank-one regression identity is reconstructed in CCA7.
- OGC27 v1: `afcce394657fe527c86dc3b62dce0d50c6df2ed9`.
  Its separately audited global-moment pressure bound is used only in CCA2.
- PFF26 v1: `fourier_raw_position_fine_window_and_coarse_face_obligation.md`,
  read completely for the explicit fine-scale and changing-profile limitations.
- FPC, `first_product_source_cohort_native_ledger.md`,
  `df7c59b45683c4dee3b570780eceb1469e283adc`, especially its per-s
  two-color source mass and weak spatial-moment argument.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, for the same
  actual first source with r0=r, its inherited gates and full natural
  continuation. These sources were read completely for the v2 repair.

Next: independently reconstruct compact covariance retention and CCA9,
then test the stronger lower bound within a complete same-observation
current. It does not establish a target-level candidate.
