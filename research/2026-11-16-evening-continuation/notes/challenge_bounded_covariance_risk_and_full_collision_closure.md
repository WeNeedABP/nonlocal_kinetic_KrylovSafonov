# Bounded covariance risks with a uniform physical-collision clock

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **BCV26**, version 3, frozen for independent audit.
Version 3 adds inherited NML provenance only; all mathematical formulas
and conclusions of version 2 are unchanged.
Status: proved auxiliary same-native-field collision estimate and exact
transport remainder. The unrestricted communication problem remains open.

The scalar risk below uses only a noisy RAW position observation and a
bounded velocity covariance correction. Its complete physical velocity
current has a structural linear clock, independent of the spatial noise
width. The actual harmonic work has a favorable sign. The true self-reset
has an additional favorable covariance term. The exact remaining transport
current is displayed; it is not assigned a sign.

A final, separately scoped specialization records the full-tail velocity
moments and a ridge affine-V regression in dimension one with sigma>1.
Its transport reduces to a third centered moment. It has no uniform scalar
risk coercivity as the ridge disappears. Root independently proposed the
bounded-feature regression envelope while this covariance note was being
completed; the unbounded-V specialization here is complementary to that
separate calculation.

## 1. Same ordinary population, field, and full row

Use one normalized original-birth fiber of the actual conservative natural
law, or reveal that fiber and average it afterwards with its unchanged
native weight. Write

    A_t = v dot grad_x + L_Q,
    Q(t,x,v,w) = q(t,x,v,w) g(v+w)/g(v),
    g(v)=c_g <v>^(-m),     m=d+sigma,     0<sigma<2,

where lambda<=q<=Lambda and q is even in the increment w. The canonical
symmetric-principal-value drift and all large receiving marks remain.

The SAME actual law contains the genuine marked reset

    a_*(Pi-Id),    Pi F(x,v)=int eta(v')F(x,v')dv',
    eta=Z_g^(-1)g^2,     a_*>0.

Its literal source is the ordinary population's OWN spatial/color
marginal tensor eta. No recent population is relabeled as a self-source.
The full row is split into that marked channel and its exact residual,
without adding the reset a second time.

On a pre-reward strip let 0<=U<=1 be the same bounded classical field

    (partial_t+A_t)U=0.                                      (BCV1)

For the native application U is the fixed future spatial reward field
constructed in NLA. Its actual ordinary full work is

    W_U(t)=E Gamma_Q U(t,X_t,V_t),
    int_J W_U(t)dt <= C delta.                              (BCV2)

The first velocity moment needed for transport is retained. Work first at
the fixed smooth classical stage. No measurable-row existence or new
classical passage is being asserted.

Let beta:R^d -> R^k be a FIXED bounded C_b^2 feature with |beta|<=1.
For example one can use a normalized vector of arctangents. The complete
natural row obeys structural bounds

    |L_Q beta|<=M_beta,       tr Gamma_Q beta<=G_beta.         (BCV3)

Here the vector jump square is the positive matrix of feature increments.
To check BCV3, pair the original even small marks, use the bounded first
and second feature derivatives, and retain the O(|w|) ground correction.
Both resulting small-mark products are O(|w|^2). The full large outgoing
rate is uniformly bounded by the Student receiving-tail convolution.
Thus BCV3 is not obtained by pretending Q is bounded and even globally.

## 2. Raw position observation and the signed mixed risk

At fixed epsilon>0 observe only

    Y=X+epsilon Z,
    k_epsilon(y)=c epsilon^(-d)(1+|y|^2/epsilon^2)^(-p),
    p>d/2.

Use the same observation kernel K_y=k_epsilon(y-X) for every quantity.
Write m=EK_y, and all conditional expectations below for this ONE actual
posterior:

    u=E[U|Y],       A=E[beta|Y],       vbar=E[V|Y],
    c=E[(U-u)(beta-A)|Y],
    d=E[(U-u)(V-vbar)|Y],
    S=E[(V-vbar) tensor (beta-A)|Y],
    T=E[(U-u)(V-vbar) tensor (beta-A)|Y].                    (BCV4)

Thus c is a k-vector, d a d-vector, and S,T are d by k matrices.
The letter A in BCV4 is a conditional feature mean, not the generator.

Define

    r=E U^2-int m u^2,
    H=int m |c|^2,
    P_kappa=r-kappa H,       0<kappa<1.                     (BCV5)

Conditional Cauchy--Schwarz and Var(beta|Y)<=1 give

    0<=H<=r,
    (1-kappa)r<=P_kappa<=r.                                (BCV6)

In particular this is a uniformly coercive signed correction of the
raw-position variance. It is NOT a posterior risk that observes the
complete live velocity. Its collision behavior is therefore distinct
from VSA/GVT's raw-position plus Gaussian-velocity risk.

The Student relative spatial score bounds derivatives of all bounded
conditional moments by C/epsilon. Together with E|V|<infinity, this
makes every transport integral below absolutely integrable at fixed
epsilon. Spatial localization can be removed using the integrable
fluxes. The scale is held fixed in all physical-current formulas.

## 3. Exact live moment equations

Put C=mc, j=m vbar and F=m E[V(U-u)(beta-A)|Y]. The harmonic product
rule, with the receiving value of U retained, gives

    partial_t m+div_y j=0,
    partial_t(mu)+div_y E[UVK_y]=0,

    partial_t C+div_y F
        +m(d dot grad_y)A+m S^T grad_y u = R,              (BCV7)

where

    R=E[K_y (U-u)L_Q beta]+E[K_y Gamma_Q(U,beta)].          (BCV8)

The full mark bilinear square is taken at the actual sender state.
The conditional covariance identity BCV7 is BWT's mixed moment identity,
here on the conservative natural law, so there is no endpoint-ground
potential term.

The raw-position risk satisfies

    d r/dt = W_U-2 int m d dot grad_y u.                  (BCV9)

The full harmonic equation BCV1 is essential. A population weighted by U
cannot be treated as a common-row immutable-label forward equation.

Since F-j tensor c=mT, differentiating H by the quotient rule gives

    (dH/dt)_transport
       = -2 int m c dot S^T grad_y u
         -2 int m c dot (d dot grad_y)A
         +2 int m T:grad_y c,                             (BCV10)

    (dH/dt)_collision = 2 int c dot R.                    (BCV11)

All derivatives of the conditional means and the base mass have been
retained. In particular the centered third-moment flux T, not the
uncentered F/m, appears in BCV10.

## 4. Uniform complete collision closure

Use reverse physical time, so the collision contribution to P_kappa is

    C_kappa = -W_U+2kappa int c dot R.                    (BCV12)

For the first term in BCV8, conditional Cauchy--Schwarz yields

    |int c dot E[K_y(U-u)L_Q beta]|
                                      <=M_beta r.        (BCV13)

For the full mixed jump square, mark Cauchy--Schwarz and BCV3 yield

    |int c dot E[K_y Gamma_Q(U,beta)]|
                                      <=sqrt(G_beta H W_U).  (BCV14)

Indeed its conditional bound is the square root of
E[K_y Gamma_Q U] times E[K_y tr Gamma_Q beta], and the latter is at
most G_beta m. Integrate once more by Cauchy--Schwarz.

Using 2kappa sqrt(G_beta H W_U)
<=W_U/2+2kappa^2 G_beta H, and then BCV6, proves

    BOX:
    C_kappa <= C_beta,kappa P_kappa - W_U/2,
    C_beta,kappa =
       [2kappa M_beta+2kappa^2 G_beta]/(1-kappa).          (BCV15)

The coefficient has NO epsilon dependence and no derivative norm of q.
No instantaneous fresh-receiver trace of Gamma U is used. This is the
actual ordinary full work, and its sign in BCV15 is favorable.

The same calculation can be read componentwise after splitting off the
true marked reset. U is not separately declared harmonic for the
residual row; one splits the COMPLETE product identity BCV7--12.

For the true reset,

    L_R beta=a_*(beta_eta-beta),
    tr Gamma_R beta<=4a_*,
    R_R=-a_*mc+E[K_y Gamma_R(U,beta)].

Consequently

    C_kappa^reset
      =-W_U^reset-2kappa a_*H
            +2kappa int c dot E[K_y Gamma_R(U,beta)]

      <=-W_U^reset/2
          -2kappa a_*(1-4kappa)H.                        (BCV16)

For 0<kappa<=1/8 this is at most
-W_U^reset/2-kappa a_*H. This is a real same-population reset gain.
The corresponding residual collision bound follows from its bounded
L beta and Gamma beta; there is no residual lower stable-row assertion.

For an immutable I in place of U, the same covariance functional has
no work terms: its collision current is 2kappa int c_I R_I, bounded by
C P_kappa(I), and its reset contribution is exactly -2kappa a_*H_I.
The live-field version adds the full harmonic square and its controlled
mixed term rather than hiding them.

## 5. Exact remaining transport, with no pressure term dropped

Combining BCV9--11, the COMPLETE reverse derivative at fixed epsilon is

    -dP_kappa/dt = T_kappa+C_kappa,                       (BCV17)

with

    BOX:
    T_kappa
      =2 int m(d-kappa S c) dot grad_y u
        -2kappa int m c dot (d dot grad_y)A
        +2kappa int m T:grad_y c.                        (BCV18)

Thus BCV15 does not supply a closed differential inequality for P_kappa.
The conditional covariance with physical V still enters the first
term; the feature-mean and centered third-moment terms are equally part
of the exact transport current.

There is no inequality here that discards the last two terms, replaces
S by a deterministic pressure, or estimates the absolute transport by
C P_kappa uniformly in epsilon. Bounding scores separately would
reintroduce powers of epsilon^(-1). The collision estimate alone does
not justify that operation.

For a moving Student width, its separate derivative satisfies

    |partial_epsilon P_kappa|
           <=C_beta,kappa epsilon^(-1) P_kappa.          (BCV19)

This follows from the relative scale score and the envelope formula
for the covariance. It retains the critical moving-scale cost; it is
not included in BCV17.

## 6. Exact native birth and fine faces

At a genuine product birth the immutable bit I and V are independent
conditional on the birth X. Since the observation is only noisy X,

    c_I=0,       H_I=0,       P_kappa(I)=r_X(I).          (BCV20)

This statement uses the same product eta receiver, not a fitted or
conditioned source.

If the SAME live U has birth fidelity e=E|U-I|, conditional centering
gives |c_U-c_I|<=2E[|U-I||Y]. Therefore, at that product birth,

    H_U<=4e,
    |r_X(U)-r_X(I)|<=2e,
    P_kappa(U)>=r_X(I)-(2+4kappa)e.                     (BCV21)

The numerical constants are convenient upper bounds. At a later time,

    0<=P_kappa(U)<=r_X(U)<=r_X(I)+2E|U-I|.               (BCV22)

Thus any established noisy raw-position coarse face and the SAME-law
native fine classifier pass to P_kappa with their actual fidelity
errors. This does not create a uniform positive coarse face at every
shrinking spatial noise width.

All these statements may be averaged over the unchanged original birth
fiber. On a recent law one must retain its actual old-parent source and
its larger ordinary-work budget. BCV16 is not asserted for that source.
The fixed future reward gap supplies BCV1 and the native work/fidelity
inputs, but no new quantitative smoothing estimate from that gap has
been proved here.

## 7. Full-tail natural moments beyond the crude prefix bound

The following elementary Lyapunov fact is useful for the V specialization.
It concerns the SAME original natural row, with no tail deletion:

    for every 0<p_0<d+2sigma,
    L_Q <v>^(p_0) <=C_(p_0)<v>^(p_0).                  (BCV23)

Here is the full proof. For |v|>=2, first integrate |w|<=|v|/2.
Use

    L_Q F=g^(-1)L_q(gF)-F g^(-1)L_q g

and original increment evenness. In this region the relative second
derivatives of gF and g are bounded by C|v|^(-2), so the paired
integrand is bounded in absolute value by

    C F(v)|w|^2/|v|^2.

Its integral is at most C F(v)|v|^(-sigma).
For |w|>|v|/2, discard the negative sender contribution for an upper
bound and put u=v+w. In |u|<=2|v|, the kernel is at most C|v|^(-m),
which cancels g(v)^(-1) up to a constant. The receiving integral is

    C int_(|u|<=2|v|) <u>^(p_0-m) du,

bounded by C, C log(2+|v|), or C|v|^(p_0-sigma), according as
p_0<sigma, p_0=sigma, or p_0>sigma. Each is bounded by C F(v).
For |u|>2|v|, w and u are comparable, and the receiving integral is

    C <v>^m int_(|u|>2|v|) <u>^(p_0-2m)du
                                      <=C |v|^(p_0-sigma).

It is finite exactly in the displayed range p_0<2m-d=d+2sigma.
Bounded v is handled by the same small-mark pairing and the complete
large receiving integral. This proves BCV23.

The true seed eta has all moments below d+2sigma. Standard stopped
Dynkin, Fatou and Gronwall therefore give

    sup_(S<=t<=S+H) E<V_t>^(p_0)<=C_(H,p_0).             (BCV24)

The argument is at the already constructed smooth actual stage; it is
not a new rough-row existence theorem. Compact birth X and X'=V also
give the corresponding position moments when p_0>=1. The same estimates
apply to genuine product continuations of these parents.

BCV23 is consistent with, and extends the exponent bookkeeping in, the
earlier remote RGT moment-four calculation. It does not assert endpoint
moments p_0=d+2sigma. The simple NLA prefix estimate p_0<d+sigma is a
sufficient weaker bound, not a sharp moment ceiling.

## 8. Dimension one, sigma>1: affine-V regression and exact transport

Now d=1 and 1<sigma<2. Choose 3<p_0<1+2sigma in BCV24, so every
third-moment transport flux below is integrable. Set

    vbar=E[V|Y],      s=E[(V-vbar)^2|Y],
    c_v=E[(U-u)(V-vbar)|Y].

For a ridge parameter rho>0 minimize

    E[(U-a(Y)-b(Y)V)^2]+rho int m b(Y)^2

over affine velocity predictors. The exact optimizer is

    b=c_v/(s+rho),       a=u-b vbar,
    e=U-a-bV,
    R_rho=r-int m c_v^2/(s+rho)
         =E e^2+rho int m b^2.                          (BCV25)

Normal equations give E[e|Y]=0 and E[e(V-vbar)|Y]=rho b.
This is a DIFFERENT functional from BCV5. It is nonnegative and at
most r, but no uniform lower comparison with r as rho decreases is
claimed.

At fixed positive rho, |b|<=1/(2sqrt(rho)). The Student score gives
|partial_y b|<=C epsilon^(-1)rho^(-1/2). One way to verify this is
to differentiate c_v and s under their centered formulas:

    |partial_y c_v|<=C epsilon^(-1)sqrt(s),
    |partial_y s|<=C epsilon^(-1)s.

All boundary fluxes are integrable by BCV24, so the following envelope
identities are legal globally at fixed epsilon,rho.

The complete reverse physical collision contribution is EXACTLY

    C_rho
      =2 E[K_y b(y)e(y)L_Q V] dy
          -E[K_y Gamma_Q(U-b(y)V)]dy.                   (BCV26)

There is no physical-collision contribution from the ridge base mass,
because noisy raw-X mass is unchanged by a velocity jump. The full
harmonic equation, rather than a false common-row equation for U mu,
gives BCV26.

The full row satisfies

    |L_Q V|<=C<V>,
    Gamma_Q V<=C<V>^2,
    Gamma_Q V>=a_*[V^2+Var_eta(V)]>=c<V>^2.             (BCV27)

The upper bounds follow from the same receiving-tail split as BCV23,
with powers one and two. The lower bound is the TRUE eta reset and
uses its zero mean and positive finite variance. Thus
|L_Q V|^2/Gamma_Q V is structurally bounded.

Applying the pointwise inequalities

    Gamma_Q(U-bV)>=b^2 Gamma_Q V/2-Gamma_Q U,
    2|b e L_Q V|<=b^2 Gamma_Q V/4+C e^2

proves, with constants INDEPENDENT of rho and epsilon,

    BOX:
    C_rho<=C R_rho+W_U-c E[K_y b(y)^2<V>^2]dy.           (BCV28)

For the true reset separately, the exact formula is even simpler:

    C_rho^reset
       =-2a_*rho int m b^2
          -E[K_y Gamma_reset(U-b(y)V)]dy <=0.           (BCV29)

It also retains the lower coefficient-square dissipation after spending
at most W_U^reset. None of these identities requires a conditional
pressure lower bound.

Finally the COMPLETE reverse transport is

    BOX:
    T_rho=2 int m[
           rho b partial_y u
          -rho b^2 partial_y vbar
          +E[e(V-vbar)^2|Y] partial_y b].               (BCV30)

For clarity, derive it before expanding centered moments. The envelope
gives forward transport

    -2 int m E[V e|Y] partial_y a
    -2 int m E[V^2 e|Y] partial_y b
    +2rho int m vbar b partial_y b.

Insert E[V e|Y]=rho b,
E[V^2 e|Y]=E[e(V-vbar)^2|Y]+2rho vbar b,
and a=u-b vbar. Reversing the sign gives BCV30.
Thus the nominal leading gradient of u is multiplied by rho, while
the centered third-moment term survives.

At rho=0 the formal identity has only
2 int m E[e(V-vbar)^2|Y] partial_y b. A general rho-down-to-zero
passage is NOT asserted: conditional pressure may degenerate, derivatives
of the optimizer need not be uniformly controlled, and the functional
loses uniform scalar-risk coercivity. The existence of a third moment
does not pay that transport remainder.

At an exact product birth and for I, b=0 and R_rho(I)=r_X(I).
For U, the ridge minimization is a contraction quadratic form on L2,
so its square-root risk differs from that for I by at most
(E|U-I|^2)^(1/2). This supplies a genuine native birth/fine transfer,
with a square-root error, without assuming a bounded affine predictor.

## 9. Provenance and exact remaining obligation

- BWT v1, challenge_two_color_pressure_and_uniform_native_weak_current_transfer.md,
  gives the inherited mixed/variance moment identities and their complete
  paired-current warning. BCV7 is that algebra on the conservative law.
- BPA v2, challenge_full_tail_bounded_coordinate_pressure_anomaly.md,
  gives the bounded-coordinate full-tail tests and the pressure gate.
- NLA v2, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, supplies the
  actual full natural law, true product reset, fixed future reward, and
  unchanged native work/fidelity order.
- VSA26 v1, blob 00dcd96b05902b1d29efdff39286fe677b237974, motivates
  comparing transport-paid and collision-paid ordinary-law potentials.
  BCV does not alter VSA's observation or its claims.
- RGT26 v1, blob afec2527e8471fb27d532a8d132757bf1a0653e4,
  already uses a full-tail natural moment-four Lyapunov estimate in its
  fixed d=3,sigma=1 construction.
- Root independently reconstructed BCV18 during this calculation and
  proposed the separate bounded-feature regression envelope. The
  unbounded-V ridge specialization BCV23--30 keeps its extra dimension,
  sigma, moment, and limit restrictions explicit.

The established gain is BCV15--16: a uniformly coercive bounded
covariance correction with an epsilon-independent collision clock
and a true self-reset gain. BCV28 is a complementary ridge regression
collision estimate with an actual coefficient-square penalty.
The exact transport obligations are BCV18 and BCV30. Neither is paid
by the present argument. No target Holder estimate, future-gap smoothing
theorem, or admissible counterexample is claimed.

Fixed project deadline: 2026-11-17 05:39:07 UTC.

## Provenance correction in version 3: the full moment input is inherited

The complete earlier NML v2 was recovered and read after the first audit:
research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md,
blob 4e3c82f3e99140dcb5623cce6f500514d923e758; independent audit
research/2026-11-13-continuation/audits/independent_audit_natural_path_moments_and_fixed_dimension_lift.md,
blob 860cc0e6c2ec920fe27f9508092543a28ddb3759.

NML9--13 already prove the sharp full natural path-supremum range
p<d+2sigma, including fixed count weights, by the stopped exact
original-to-natural likelihood. This is earlier and stronger provenance
for the moment input reconstructed by the Lyapunov argument here.
Neither that moment range nor the fixed-dimensional lifting principle
is a new result of this research window. The displayed moment proof is
retained as supporting mathematics; no formula or mathematical scope
is changed. The distinct current result in BCV is its same-field
covariance/regression ledger; the distinct result in PWW is the
small-fidelity polynomially weighted optional/predictable quadratic
work, including the actual postjump receiver weight. NML's path-moment
bound alone does not supply that small-work estimate or either missing
pressure/source sign.
