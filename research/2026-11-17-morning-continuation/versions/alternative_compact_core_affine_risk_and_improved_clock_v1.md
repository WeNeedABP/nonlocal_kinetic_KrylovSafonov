# Compact-core affine-risk domination and a stronger original-color clock

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **CCA27**, version 1.
Status: complete auxiliary candidate; separate reconstruction requested.
The exact Holder target and the shrinking-noise propagation gate remain open.

## 1. Statement on the actual original-color law

Use the complete constructed natural law of NML/MAL, with its original
eta-product velocity birth, compact original X birth, immutable original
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
Then

    BOX: R_epsilon >= c pi epsilon^(beta-m).                 (CCA1)

The constant is uniform over color masses, original compact spatial laws
and row smoothness. For beta in (m,B] with any fixed finite B>m, the constant
can be chosen uniform all the way down to beta=m, which itself is excluded
because its Student kernel is not normalizable.

No projected natural generator or projected ground law is used. The proof
takes a marginal observation of the same full actual law and regresses on
that law's full V. It does not require a moment at beta or at beta+2.

For the full observation m=D=d in OGC27, with its additional assumptions
P=d+2sigma>3 and d<beta<P, combining CCA1 with OGC3 improves its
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

Compact initial X and X'=V give the same path-tail control for X.
Fix one width epsilon_bar>0 inside MAL's allowed range. Its original-color
covariance floor and total covariance imply

    Cov_i(V_t)
      = E_i Cov_i(V_t|X_t+epsilon_bar N_bar)
          +Cov_i(E_i[V_t|X_t+epsilon_bar N_bar])
      >= kappa_0 Id,                                         (CCA4)

with one structural kappa_0>0 on [t_0,H]. The independent full-D Student
noise N_bar is used only to obtain this unconditional covariance floor.
No zero-noise limit or projection is taken.

Let the initial positions lie in B_(R_birth). For R>=1 use the SAME phase
core for both colors,

    K_R={|V_t|<=R, |X_t|<=R_birth+H R}.

If sup_(s<=H)|V_s|<=R, then the actual state belongs to K_R. Therefore,
with S=1+sup|V_s|,

    P_i(K_R^c)<=C R^(-p),
    E_i[|V_t|^j 1_(K_R^c)]<=C R^(j-p), j=1,2.                 (CCA5)

These estimates use actual path moments, not an independent X,V product
at the later time.

Write a_i=P_i(K_R), u_i=E_i[V_t 1_K]/a_i, and
C_i=Cov_i(V_t | K_R). For large structural R, a_i>=1/2.
The first and second truncated moments converge uniformly, by CCA5,
to their untruncated counterparts. More explicitly, division by a_i>=1/2
and the uniform first and second moments give

    |u_i-E_i V_t| <= C R^(1-p)+C R^(-p),
    ||E_i[V_t tensor V_t | K_R]-E_i[V_t tensor V_t]||
                         <=C R^(2-p)+C R^(-p).

Consequently ||C_i-Cov_i(V_t)||<=C R^(2-p), after enlarging C.
Choose R ONCE so that this is at most kappa_0/2. Then

    a_i>=1/2, C_i>=kappa_0 Id/2, |u_i|<=C_1.                  (CCA6)

The same R and constants work for every positive original color,
including arbitrarily small pi_i. If one color has zero mass, CCA1 is
trivial and no normalization is made.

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

For z=P_m x on K_R, |z|<=R_birth+H R=:R_X. The exact Student formula gives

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

The moment/order restrictions of OGC3 remain in this corollary.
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

Next: independently reconstruct compact covariance retention and CCA9,
then test the stronger lower bound within a complete same-observation
current. It does not establish a target-level candidate.
