# The unrevealed scale mixture retains a stable source debit and a rate-weighted commutator

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: USL. Version 1, frozen candidate; independent audit requested.
Scope: exact full source/current bookkeeping. The source-current gate stays open.

## USL1. Same actual populations and moving parameter

Use MCS v1 97c7fe17997ca77370752b28ca7d6184cc2b39a2 and QSM v1
50a030406fc80379be6cd7842c950f0928539442, with the SAME natural baseline
generator A=T+L_Q, genuine product-born initial law, observed S,
immutable I, and all physical tails and companion marks.

At fixed inner scale z>=0 put

    l_z=exp(-z/sigma),      h_z=exp(-z),      lambda_z=1/h_z=exp(z),
    K_z phi(x,v)=int Gamma_(l_z)(w)phi(x,v+w)dw.

The ordinary tagged law mu_c and seeded actual recent law nu_z(c) obey

    partial_c mu=A* mu,
    partial_c nu_z=A*nu_z+lambda_z(K_z*mu-nu_z),
    nu_z(0)=mu_0.                                        (USL1)

The seed is mu_0. It is generally NOT K_z*mu_0 for an additive source.
This distinction is kept below.

For Z>=1 let

    nu_bar_Z=(1/Z)int_0^Z nu_z dz.

The inner laws and their h_z,l_z are fixed when differentiating in
physical age c. On the observation diagonal set

    c=L-tau,       Z=log(1/tau),

on a fine interval with Z>=1. The inner scale is unrevealed.

Let G be the SAME F or U before reward, and u its posterior under
nu_bar_Z for O=X_c+tau V_c+W_tau and observed S. Write

    V_bar=E_(nu_bar_Z)(G-u(O))^2,
    Loss_u(rho)=E_rho(G-u(O))^2.

For receiving K_z*mu the field G is evaluated at the TRUE receiving
velocity. An expectation involving the unchanged parent field is
written explicitly when it is introduced.

## USL2. The complete source and moving-boundary terms

At fixed Z the reverse-age source in the true-variance ledger is

    S_Z=(1/Z)int_0^Z lambda_z
                   [Loss_u(nu_z)-Loss_u(K_z*mu)]dz.       (USL2)

The death term is RATE WEIGHTED. It is not V_bar times the averaged
source rate, and no posterior conditioned on the inner scale is used.

Differentiating the upper scale and normalization gives exactly

    partial_Z nu_bar_Z=(nu_Z-nu_bar_Z)/Z.

The homogeneous squared-loss envelope derivative therefore gives the
moving contribution

    M_Z=[V_bar-Loss_u(nu_Z)]/(tau Z).                      (USL3)

In particular the positive normalization coefficient is precisely
1/(tau Z), while the negative endpoint loss is retained.

The full HVR conditional-variance ledger, initially for classical
fields at positive copy floor, is consequently

    dV_bar/dtau
      =PhysicalMean_Q - PhysicalSquare_Q + CopyCurrent
                  +S_Z+M_Z+FieldDrift.                   (USL4)

Here

    PhysicalMean_Q=2 E_(nu_bar_Z)(G-u)L_Q^z u,
    PhysicalSquare_Q=E_(nu_bar_Z)int Q|Delta G-Delta u|^2nu(dw).

The complete actual natural row is used. HVR's exact canonical-drift
and copy conventions are unchanged. For U harmonic before reward,
FieldDrift=0. For a classical Bellman V_n it is
2 E_(nu_bar_Z)(V_n-u)J_n; the limiting version is the corresponding
continuous compensator pairing. No part of PhysicalSquare_Q is
spent anywhere below.

Exact background: HVR 39f5d7e13dbbb32466bbae912a7c1c5a05834c14,
NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8,
NKT 67572740022fb34a27c07e033f4f4d6797876b72.

## USL3. The rate-averaged convolution is a truncated stable kernel

Define the finite even kernel

    J_Z(w)=(1/Z)int_0^Z exp(z) Gamma_(exp(-z/sigma))(w)dz,
    Lambda_Z=int J_Z(w)dw=(exp(Z)-1)/Z.                   (USL5)

Let m=d+sigma, r=|w| and l_min=exp(-Z/sigma). Direct substitution gives

    J_Z(w)=(sigma c_G/Z) r^(-m)
          int_r^(r/l_min) u^(m-1)(1+u^2)^(-m)du.           (USL6)

For Z>=1 this proves, with structural constants,

    J_Z(w) comparable to
       Z^(-1) (r max l_min)^(-m)<r>^(-m).                 (USL7)

In particular J_Z is comparable to Z^(-1)|w|^(-d-sigma) on
l_min<=|w|<=1; its small core is bounded and its full large tail is
comparable to Z^(-1)|w|^(-2m).

To check the comparison: below l_min integrate u^(m-1) on an interval
inside (0,1); above 1 integrate u^(-m-1). On the middle annulus the
integration interval contains 1 and has logarithmic length at least
1/sigma, so a fixed one-sided interval adjacent to 1 gives the lower
bound. The corresponding upper integral over (0,infinity) is finite.

Consequently

    J_Z(w)dw<=C Z^(-1) k0(w)dw<=C Z^(-1)Qnu(dw).          (USL8)

Thus the source does contain a true stable-scale convolution operator
with coefficient 1/Z. Its prior in the following debit is ordinary mu,
not nu_bar_Z.

## USL4. Paid receiving-field substitution for the whole kernel

Under mu and its copy let G_0=G(c,X,V), G_1=G(c,X,V+w),
O_0=X+tau V+W_tau, and O_1=O_0+tau w.
Replacing only G_1 by G_0 in the rate-averaged source loss costs

    |e_Z(c)|<=2 E_mu int J_Z(w)|G_1-G_0|dw
       <=C [exp(Z)/Z^2 * E_mu Gamma_QG(c)]^(1/2).         (USL9)

This is Cauchy--Schwarz with USL8 and Lambda_Z. It does not compare
two posterior functions or move a loss onto another prior.

The ordinary full bracket bound is int dc E_mu Gamma_QG<=C d_j.
Hence

    int dc |e_Z(c)|<=C sqrt(d_j) exp(Z/2)/Z.              (USL10)

For the family of FIXED columns, Fubini on c=L-tau and Z=log(1/tau)
gives

    int_(tau_min)^(tau0) int dL |e_Z(L-tau)|dtau
       <=C sqrt(d_j) int_0^(tau0) tau^(-1/2)/log(1/tau)dtau
       <=C sqrt(d_j),                                   (USL11)

where tau0<=exp(-1). An external amplification bounded by G_max
costs at most C G_max sqrt(d_j). The moving derivative itself has
already been retained in USL3; USL11 is an integrated error estimate.

## USL5. Exact source decomposition and the new nonnegative debit

Let u_mu=E_mu[G_0|S,O_0] for the same field and copy. Put

    R_Z=(1/Z)int_0^Z exp(z)
            [Loss_u(nu_z)-Loss_u(mu)]dz,                 (USL12)

and define, on the ORDINARY parent prior,

    D_J=E_mu int J_Z(w)|u(O_0+tau w)-u(O_0)|^2dw,
    L_J^obs u(O_0)=int J_Z(w)[u(O_0+tau w)-u(O_0)]dw.

After USL9's field substitution, expanding the same squared loss gives

    S_Z=R_Z-D_J+2 E_mu(u_mu-u)L_J^obs u+e_Z.              (USL13)

Indeed
(G_0-u(O_1))^2-(G_0-u(O_0))^2
=|Delta u|^2-2(G_0-u(O_0))Delta u,
and conditioning G_0 on O_0 gives u_mu. This is an identity on the
true parent prior. D_J is a NEW source convolution debit; the full
negative physical square in USL4 remains untouched.

QSM gives E_mu|u_mu-u|^2<=C/Z. Markwise Young, spending only a chosen
fraction epsilon of D_J, yields

    2 E_mu(u_mu-u)L_J^obs u
       <=epsilon D_J+C_epsilon Lambda_Z/Z
       <=epsilon D_J+C_epsilon/(tau Z^2).                (USL14)

Thus one rigorous upper reduction is

    S_Z<=R_Z-(1-epsilon)D_J
                         +C_epsilon/(tau Z^2)+e_Z.        (USL15)

The absolute remainder in USL14 is NOT already a closing native error.
Under the coefficient-one amplification G(Z)=Z, its integral is
proportional to int dZ/Z, which diverges with the fine range. A closing
argument must improve or retain this refit term within the complete
signed expression. Nor has R_Z acquired a sign.

## USL6. Why the rate-weighted death prior does not self-average

Write

    rho_tilde_Z(c)=
       [int_0^Z exp(z)L_z(c)dz]/[exp(Z)-1].

Then R_Z=Lambda_Z E_mu[(rho_tilde_Z-1)(G-u)^2].
This is a different density from rho_Z=A_Z/Z in QSM.

The common marking makes its covariance explicit:

    Cov(L_z(c),L_r(c))
      =[1-exp(-c(exp(z)+exp(r)))]
        /[c_*^2(exp(z)+exp(r))]
          int k0(w) min(p_z(w),p_r(w))dw.                (USL16)

For |z-r|<=1 the two Student channel densities
kappa_z Gamma_(l_z) and kappa_r Gamma_(l_r) have pointwise ratios
bounded above and below by structural constants. Therefore

    int k0 min(p_z,p_r)dw
       =int min(kappa_z Gamma_(l_z),kappa_r Gamma_(l_r))dw
       >=c c_* exp(min(z,r)).

At any buffered physical age c>=c0>0, for sufficiently large Z,
USL16 is bounded below by a positive structural constant when
z,r lie in [Z-1,Z]. All covariances are nonnegative. The normalized
weight exp(z)/(exp(Z)-1) assigns that last unit interval a fixed
positive mass. Hence

    Var rho_tilde_Z(c)>=c1>0                             (USL17)

for those c,Z. Its variance also has a structural upper bound by
the individual shot-noise variances and Cauchy--Schwarz.

USL17 is on the ACTUAL full marked path law. Projection to a phase
or output may reduce the variance, so it is not a lower bound for a
specific native risk/current. It proves exactly that QSM's
unweighted C/Z chi-squared estimate cannot simply be reused for the
rate-weighted source prior in USL12.

## USL7. The exact commutator and its initial layer

Set D_z=nu_z-K_z*mu. Equation USL1 gives

    partial_c D_z=(A*-lambda_z)D_z
                         +(A*K_z*-K_z*A*)mu,
    D_z(0)=(Id-K_z*)mu_0.                                (USL18)

The actual source is lambda_z D_z in reverse age. It consists of
this initial layer and the complete kinetic/row commutator propagated
by the unchanged full physical evolution.

As a diagnostic, if A* commutes with K_z*, then

    D_z(c)=exp(-lambda_z c)(Id-K_z*)mu_c.

For immutable labels the source is therefore only this exponentially
small initial-layer current. In USL13, the rate-weighted R_Z then
cancels the apparent convolution debit and refit contributions,
up to that layer. This is an operator calibration, not a kinetic
common-profile counterexample; kinetic transport normally does not
commute with velocity convolution.

The calibration shows why the stable debit in USL13 cannot be kept
while the recent-minus-ordinary term is dropped on the strength of
unweighted population closeness.

## USL8. Native work and the remaining exact gate

PCB v1 baf9ee27beb960309a751597b31b319747d9d51a pays each fixed
L_z-weighted instantaneous bracket/curvature/kinetic-variation integral
by C d_j/h_z. Averaging first at fixed Z gives C d_j exp(Z)/Z.
Integrating the corresponding fixed-column bound along tau yields

    C d_j int_(Z0)^(Zmax) dZ/Z
       <=C d_j log(Zmax/Z0).                             (USL19)

This pays the bounded-coefficient Bellman field-drift error in USL4.
USL11 pays the receiving-field substitution. Under the usual
polynomial amplification caps these are vanishing native errors
after the prescribed fixed-alpha classical/exit passage.

What remains is the SAME-weight signed quantity

    PhysicalMean_Q - PhysicalSquare_Q + CopyCurrent
       +R_Z-D_J+2 E_mu(u_mu-u)L_J^obs u
       -Loss_u(nu_Z)/(tau Z).                            (USL20)

The positive normalization term V_bar/(tau Z) is explicit and MCS/QSM
supply its compatible moving fine face. No bound of USL20 by a tight
risk clock plus a vanishing weighted error is proved here.

The next executable test is whether the full kinetic/row commutator
USL18, the negative physical square, and the ordinary stable source
debit in USL13 together control USL20. The exact source rate weights
and the negative endpoint loss must be retained in that test.
