# Relative entropy of the quadratic envelope's actual Euler joint

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **QER37**.
Status: proved same-prior entropy and weighted source-gradient bounds for
the NEW quadratic source envelope. No full stable relative-current or
copy estimate is asserted.

## 1. Exact sources and scope

Use QSE37,
`potential_quadratic_source_envelope_relative_gap_and_current.md`, exact
`ffc8eb9089f566b50757e9585d72eb0c371b3139`. The new actual law is a separate
construction, QSL37,
`repair_quadratic_source_envelope_actual_law.md`, exact
`6a6785bc7c7751d3f270abc2f932e53d56fc5a68`; this note proves an algebraic
inequality on any one prior and does not need to transfer an optimizer
from another objective. QSE's source decisions and source stationarity
are retained literally.

The root independently supplied the weighted implicit-gradient
application in Section 5 after the entropy estimate was communicated.
The entropy estimate, including its source-mismatch sign, was derived
here. This shared contribution is recorded before independent audit.

Let mu be a finite positive measure of mass M, let K=K_Gamma be a positive
Gaussian, and let P=K*mu. Take `0<p<=1/4`, `m=2/p`, `k>0`, and
`c=(k+1)/k`. The two original features satisfy

    0<=v_i<=1,  v_0 v_1=0.

For QSE's actual minimizing source decisions s_i, put

    A_i=K*(s_i^m mu), R_i=A_i/P, f_i=R_i^(p/2),
    B_i=K*(R_i^(p-1)), C_i=s_i^m B_i,
    pi_i=2s_i^(m-1)B_i=2k(v_i-s_i),
    C_i=k s_i(v_i-s_i),  0<=s_i<=v_i.                 (E1)

Let N_i=int P f_i^2 and S_i=int s_i^2 dmu, and define

    Z_s=sum_i(N_i-S_i)>=0,
    Z=Q_k(v_0)+Q_k(v_1)-int(v_0^2+v_1^2)dmu>=0,
    G_v=int(1-v_0-v_1)dmu>=0.                         (E2)

QSE gives the exact identity

    Z=c Z_s+c(k+1)sum_i int(s_i-v_i/c)^2 dmu.         (E3)

All statements involving a vanished slot use its zero measure
continuation. No expression `0 times infinity` is used to define it.

## 2. The two actual finite measures

Define measures on original source and Gaussian output by

    dPi_i=mu(dz)K(y-z)s_i(z)^m R_i(y)^(p-1)dy,
    dTheta_i=s_i(z)^2 mu(dz)K(y-z)dy.                 (E4)

Pi_i has source marginal C_i mu and output marginal P f_i^2 dy.
Theta_i has source marginal s_i^2 mu. They need not have the same
mass. Throughout, D denotes UNNORMALIZED relative entropy:

    D(Pi||Theta)=int log(dPi/dTheta)dPi-Pi(1)+Theta(1).

It is nonnegative. Pi_i is absolutely continuous with respect to
Theta_i. On their positive support,

    log(dPi_i/dTheta_i)=(m-2)(log s_i-log f_i).

Consequently

    sum_i D(Pi_i||Theta_i)
      =(m-2)sum_i[int C_i log s_i dmu
                         -int P f_i^2 log f_i dy]-Z_s. (E5)

The integrals are finite: E1 bounds `C_i|log s_i|` by k/e, while
`f_i^2|log f_i|` is bounded and P has finite mass. This also justifies
truncated-log passage at zero. The formula does not declare the
Euler-tilted conditional distribution Gaussian.

## 3. Conditional power interpolation and the native mismatch sign

At a fixed output y, use the ACTUAL base posterior
`K(y-z)mu(dz)/P(y)`. Put Y=s_i^2, a=(E Y^(1/p))^p=f_i^2, and
delta=a-EY. Then `0<=delta<=a<=1`. With r=1/p and X=Y/a,
`E X^r=1`, and the elementary inequality

    x log x <= (x^r-x)/(r-1)

gives

    E(Y log Y)-a log a
       <=delta[p/(1-p)+log(1/a)]
       <=delta[p/(1-p)+log(1/delta)].                (E6)

Use the continuous zero conventions. Integration over the two
output spaces, of total reference measure 2M, and concavity of
delta log(1/delta) yield

    sum_i[int s_i^2 log s_i dmu-int P f_i^2 log f_i]
       <=(Z_s/2)[p/(1-p)+log(2M/Z_s)].               (E7)

The difference between C_i and s_i^2 must still be handled. From E1,
with t=c s_i,

    (C_i-s_i^2)log(c s_i)
       =[(k+1)/c^2]t(v_i-t)log t.                   (E8)

This is nonpositive when t<=v_i or t>=1. In the only positive case
`v_i<t<1`,

    t(t-v_i)|log t| <= (1-v_i)t|log t| <=(1-v_i)/e.

At an inactive source v_i=0 one has s_i=0 and the expression is zero.
Since the two original native features are disjoint, summing the
active-source bound costs G_v, not the sum of two unrelated gray
masses. Thus

    sum_i int(C_i-s_i^2)log s_i dmu
       <=-log(c)Z_s+[(k+1)/(e c^2)]G_v.             (E9)

This is the point where the original complementary native features
and the exact Moreau stationarity are used. An arbitrary capped
feature or a posterior replacement would not give E9.

Multiplying E5 by p, substituting E7-E9, and using
`p(m-2)=2(1-p)`, the term p Z_s cancels EXACTLY. We obtain

    p sum_i D(Pi_i||Theta_i)
      <=(1-p)Z_s log(2M/Z_s)-2(1-p)log(c)Z_s
           +[2(1-p)(k+1)/(e c^2)]G_v
      <=(1-p)Z_s log(2M/Z_s)+C_k G_v.               (E10)

By E3, a convenient weaker monotone form is

    p sum_i D(Pi_i||Theta_i)
         <=C_k[Z log(e C_k M/Z)+G_v].               (E11)

The constant in the logarithm can be chosen large enough on the
bounded range of Z/M; alternatively E10 avoids this shorthand.

## 4. Actual conditional entropy and the natural-scale mean score

For C_i(z)>0 define the actual analytic conditional

    rho_(i,z)(dy)=K(y-z)R_i(y)^(p-1)dy/B_i(z).

The finite-measure entropy chain rule gives

    D(Pi_i||Theta_i)=D(C_i mu||s_i^2 mu)
             +int C_i Ent(rho_(i,z)||K_z)dmu.        (E12)

The first term is nonnegative, hence E10-E11 control the conditional
entropy without changing its posterior. For Gamma=p Sigma, Gaussian
entropy to mean gives

    |Sigma^(-1/2)E_rho(Y-z)|^2
          <=2p Ent(rho||K_z).

Therefore

    sum_i int C_i|Sigma^(-1/2)E_rho(Y-z)|^2dmu
           <=C_k[Z log(e C_k M/Z)+G_v].             (E13)

This is a relative bound at the NATURAL Sigma scale, not merely the
smaller covariance p Sigma scale. It is valid for the same exact
source/output joint measure as the variational current.

## 5. Weighted source-gradient consequence

Assume the native features are C^1. Their canonical extensions in
E1 are smooth implicit functions of the smooth positive B_i on each
positive slot. Put chi_i=B_i s_i^(m-2)=C_i/s_i^2 and
eps=1/(m-1)=p/(2-p). Differentiating the actual stationarity gives

    D s_i=[k Dv_i-s_i chi_i Dlog B_i]/[k+(m-1)chi_i]. (E14)

For any fixed derivative direction or Euclidean family of directions,

    C_i|Dlog s_i|^2
      <=[k/(2(m-1))]|Dv_i|^2+2eps^2 C_i|Dlog B_i|^2. (E15)

Indeed the first coefficient follows from
`sup_(chi>=0) chi k^2/[k+(m-1)chi]^2=k/[4(m-1)]`.
For a physical derivative D=L^T grad with
`L^T Gamma^(-1)L=kappa^2 I`, the Gaussian conditional identity and
entropy to mean give `|Dlog B_i|^2<=2kappa^2 Ent(rho_i||K_z)`.
Thus

    sum_i int C_i|L^T grad log s_i|^2dmu
       <=[k/(2(m-1))]sum_i int|L^T grad v_i|^2dmu
          +C_k p kappa^2[Z log(e C_k M/Z)+G_v].      (E16)

There is no unweighted source-gradient assertion. At a zero native
feature, its first derivative vanishes and the displayed weighted
statement is interpreted by positive approximation. Fixed-stage
native derivatives are allowed in the first term; no stage-uniform
derivative constant is claimed.

## 6. What remains unpaid

E10 and E16 do not control the whole finite-shift moment-generating
function of rho, nor the QSE Q18 source-minimum adaptation. A small
conditional mean does not force its conditional covariance or its
finite-shift deficit to be small. The full BRH allocation, true
receiving remainder, extra Moreau square, and literal covariance
derivative must remain in any current estimate.

On the actual native source-feasible law, G_v is controlled by its
true entrance and source budgets. This note does not integrate
`G_v/tau` through a fine-time singularity, does not change the law,
and does not infer a contradiction or a regularity theorem.
