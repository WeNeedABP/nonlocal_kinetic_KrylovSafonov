# Original colors: a fixed-noise linear pressure clock with explicit width loss

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **OCL27**, version 1.
Status: complete auxiliary proof; separate audit requested.

This is a statement about the SAME ordinary original-color law. It uses
the color genealogy to pay its signed affine pressure current at every
fixed positive observation width. The displayed clock diverges as that
width decreases. It does not close the native shrinking-noise gate or
the exact Holder target.

## 1. Actual-law scope and theorem

Let `0<sigma<2` and use the constructed full natural law of NML/MAL,

    X'=V,
    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    g(v)=c<v>^(-d-sigma),
    lambda<=q<=Lambda, q(t,x,v,w)=q(t,x,v,-w),

relative to `|w|^(-d-sigma)dw`, with all canonical drift and receiving
marks retained. The actual initial velocity is
`eta=g^2/int g^2`, independent of the original pair `(I,X_0)`, where
`I in {0,1}` is an immutable birth-measurable color and X_0 belongs to a
fixed compact set. No positive lower bound on either color's mass is
required. Work on a fixed elapsed-time strip `[t_0,H]` with t_0>0.

Impose the additional order/profile condition

    3/2<sigma<2,   d<beta<d+2sigma-3.               (OCL1)

Observe `Y=X_t+epsilon Z`, with the fixed Student shape

    k_epsilon(z)=c_beta epsilon^(-d)
                          <z/epsilon>^(-beta),

and `0<epsilon<epsilon_*`. Every conditional expectation below is under
the SAME complete colored ordinary law and this observation.

Write

    p=P(I=1|Y=y), r=p(1-p), mu=E_y V, A=V-mu,
    Sigma=E_y[A tensor A], c=E_y[(I-p)A],
    b=Sigma^(-1)c, e=I-p-b dot A,
    R(y)=E_y e^2, R=int m(y)R(y)dy,
    T=2 int m(y) E_y[e A tensor A]:grad_y b(y)dy.

Then, with `a_sigma=2/(1+sigma)`,

    2 int m |E_y[e A tensor A]:grad_y b|dy
          <= C epsilon^(-q) R,
    q=1+beta+a_sigma.                              (OCL2)

More precisely, if

    kappa_epsilon=c epsilon^(a_sigma),
    L_epsilon=C epsilon^(-beta)>=1,

the right side of OCL2 is

    C epsilon^(-1) kappa_epsilon^(-1) L_epsilon R. (OCL3)

All constants are uniform in the actual row's smoothness, the original
color masses, and the actual initial colored spatial measure on the fixed
compact set. They may depend on the fixed parameter tuple, beta, t_0,
H, and that compact set. The notation C may absorb a fixed upper bound
on epsilon; take epsilon_*<=1.

The order restriction is genuine for THIS proof. Increasing dimension
does not remove it: the Student integrability requirement beta>d and
the moment requirement beta+3<d+2sigma together force sigma>3/2.

## 2. Per-color conditional moments with the correct epsilon power

For each color with positive birth mass, normalize its complete sublaw
to a probability. Its initial velocity is still eta and is independent
of its spatial initial state. The same NML path estimate therefore gives

    E_i[(1+sup_(s<=H)|V_s|)^p] <=C_p,
              every p<d+2sigma, i=0,1.             (OCL4)

The constants are independent of the original color's mass. Compact
initial position and X'=V also control the corresponding X moments.

The elementary kernel inequalities needed here are, for 0<epsilon<=1,

    k_epsilon(y-x)
      <=C epsilon^(-d) <x>^beta <y>^(-beta),

    inf_(|x|<=R_0) k_epsilon(y-x)
      >=c_(R_0) epsilon^(beta-d) <y>^(-beta).       (OCL5)

The first follows from `<y><=C<x><y-x>` and
`k_epsilon(z)<=C epsilon^(-d)<z>^(-beta)`.
For the second, write
`k_epsilon(z)=c epsilon^(beta-d)(epsilon^2+|z|^2)^(-beta/2)`
and use `epsilon^2+|y-x|^2<=C_(R_0)<y>^2`.

By OCL4, choose ONE R_0 so that every normalized color has
`P_i(|X_t|<=R_0)>=1/2` for all t in the strip. Thus its output density
obeys

    m_i(y)>=c epsilon^(beta-d)<y>^(-beta).

Combining this with the first inequality in OCL5 gives

    E_i[<V_t>^3|Y=y]
       <= C epsilon^(-beta) E_i[<V_t>^3<X_t>^beta]
       <= C epsilon^(-beta)=L_epsilon,             (OCL6)

because beta+3<d+2sigma. This uses the unchanged joint law, not
independence of X_t and V_t. It holds at every output and separately
for each original color. Applying the two comparisons through the
scale-one weight `<y>^(-beta)` avoids the unnecessary epsilon^(-2beta)
loss from comparing twice to k_epsilon(y).

For all subsequent bounds write L=L_epsilon. Conditional Holder gives

    |mu_i|<=C L^(1/3), tr Sigma_i<=C L^(2/3),
    E_i[|V-mu_i|^3|Y=y]<=C L.                      (OCL7)

These bounds also hold for the mixed mean and centered third moment.
MAL's original-color statement supplies

    Sigma_i(y)>=kappa_epsilon Id,
    Sigma(y)>=kappa_epsilon Id.                    (OCL8)

There is no discarded output or rare-color normalization loss.

## 3. Exact binary regression geometry

The cases p=0,1 have e=b=R=0 and are harmless. For 0<p<1 put

    Delta=mu_1-mu_0,
    W=(1-p)Sigma_0+p Sigma_1,
    tau=(1+r Delta^T W^(-1)Delta)^(-1).

The exact rank-one covariance identities are

    Sigma=W+r Delta tensor Delta,
    c=r Delta,
    b=r tau W^(-1)Delta,
    1-b dot Delta=tau,
    R(y)=r tau.                                   (OCL9)

This is ZAF9's same-color algebra, not an added source-law assumption.
Let `a_I=V-mu_I`. Since `A=a_I+(I-p)Delta`, the actual residual is

    e=tau(I-p)-b dot a_I.                          (OCL10)

Conditional color centering removes the cross term in its square:

    R(y)=r tau^2+b^T W b.

In particular

    |b|<=sqrt(R(y)/kappa_epsilon).                 (OCL11)

This use of the residual itself, instead of a generic bound on b,
is what keeps the final current estimate linear in risk.

As an optional pointwise coarse comparison, OCL7 and OCL9 also give

    R(y)>=[kappa_epsilon/(kappa_epsilon+C L^(2/3))] r.
                                                               (OCL12)

Its coefficient vanishes with epsilon. It does not supply the
nonvanishing coarse face required by PFF.

## 4. Pressure needs a third moment, not a fourth moment

Define `H(y)=E_y[e A tensor A]`. Expand using OCL10:

    H=tau E_y[(I-p) A tensor A]
                   -E_y[(b dot a_I) A tensor A].   (OCL13)

The first expectation has the exact binary formula

    E_y[(I-p) A tensor A]
      =r[ Sigma_1-Sigma_0+(1-2p)Delta tensor Delta ].

OCL7 and `tau r=R(y)` bound this part in Frobenius norm by
`C R(y)L^(2/3)`. For the second part, conditional Holder and OCL7 give

    E_y[|a_I||A|^2]<=C L.

Using OCL11 proves

    |H(y)| <=C{ R(y)L^(2/3)
                       +sqrt(R(y)/kappa_epsilon)L }.             (OCL14)

No fourth conditional moment has been used. This differs from trying
to estimate `E[e^2|A|^2]` as an intermediate quantity.

## 5. Exact score projection and linear joint contraction

For the centered Student score s_j, `|s_j|<=C/epsilon`.
ARS's exact affine residual projection gives

    sum_j (partial_j b)^T Sigma(partial_j b)
                         <=C epsilon^(-2)R(y).     (OCL15)

It holds for I just as for any other fixed latent square-integrable
target. It differentiates only the observation kernel.

Pair pressure and predictor gradient in this SAME covariance metric:

    |H:grad b|
      <=|H Sigma^(-1/2)|_F |(grad b)Sigma^(1/2)|_F
      <=C epsilon^(-1) sqrt(R(y)/kappa_epsilon)|H|.

Substitution of OCL14 yields

    |H:grad b|
      <=C epsilon^(-1){
          kappa_epsilon^(-1/2)L^(2/3) R(y)^(3/2)
                 +kappa_epsilon^(-1)L R(y)}.

Since `R(y)<=r<=1/4`, L>=1 and kappa_epsilon<=1 after shrinking
epsilon_*, the second term dominates up to a structural constant.
Integrating against the actual m proves OCL3, hence OCL2.

Every factor is at the current same-law optimizer. The argument gives
absolute integrability of the joint contraction, not merely a formal
cancellation between undefined terms.

## 6. Physical ledger, width dependence, and the unresolved gate

For an original immutable color, ZAF's complete ordinary collision obeys

    C_I<=2 C_L R-(1/2)J,
    J=E[b(Y)^T Gamma_Q(V)b(Y)].

Combining it with OCL2 in the exact ordinary ledger gives, at FIXED
epsilon,

    -dR/dt <=(2 C_L+C epsilon^(-q))R-(1/2)J.        (OCL16)

This is a valid fixed-width linear risk clock, retaining the negative
feature damping. It is not a uniform small-noise clock. On a fixed
physical time interval its elementary Gronwall loss is
`exp(C epsilon^(-q))`. In particular, at the PFF polynomial widths
epsilon comparable to alpha^b, this written estimate gives no tight
clock and cannot be paired with PFF's merely logarithmic averaged fine
upper bound to infer native communication.

A changing epsilon adds its own observation derivative to the ledger.
A recent population adds the literal original-parent source and refit.
Neither term is contained in OCL16, and neither is removed here.

The theorem proves a narrower chronological fact than a generic
snapshot inequality: each color must be an ORIGINAL product-born
sublaw with the full actual path moment bound. A future-reward-selected
rare population does not satisfy that premise automatically. This
distinction is consistent with OAF/ORD.

The next useful improvement is to replace the polynomial width loss
by a paid joint current on the actual observation path, or to exploit
retained collision damping before the absolute pressure estimate.
The present method's beta+3 moment gate cannot be removed by dimension
lifting; any all-order extension needs a different conditional-moment
argument or a bounded-feature representation with its own exact ledger.

## Sources and review provenance

The complete source statements used here were read:

- NML v2, blob `4e3c82f3e99140dcb5623cce6f500514d923e758`: actual product-born sharp path moments, homogeneous in original-color mass.
- MAL26 v2, blob `339fb2fb8f461747a991a78c011f0af2b1660066`: actual every-output and original-color covariance floor.
- ZAF26 v2, blob `d2c5c15fb8a85feff665ae64adb598835bb55ad9`: original-color regression geometry and exact ordinary collision/transport ledger.
- ARS26 v2, blob `1d6a1b228045c2575974a15936762c43e79e1c7d`: residual-score projection and covariance-metric derivative bound.
- PFF26 v1: `research/2026-11-16-evening-continuation/notes/fourier_raw_position_fine_window_and_coarse_face_obligation.md`, especially its logarithmic fine bound and coarse-face restriction.

The source index and parked-approach navigation were searched before
this calculation. The binary rank-one identity and the score projection
are inherited. The result here is their combination with uniform
original-color conditional third moments and the explicit width clock.
No target resolution or novelty claim is made.
