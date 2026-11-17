# Full natural-row determinant pressure entropy with an explicit positive-ridge defect

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **NME26**, version 2, notation-only clarification.
Status: complete ordinary-law moment/entropy calculation and controlled
subcritical ridge defect. The third-pressure flux remains OPEN.

This extends the inherited MPE moment calculation from its truncated
velocity-martingale premise to the COMPLETE actual natural row. NVR's
directional sector pays the new velocity drift with a bounded entropy
clock. A positive covariance ridge removes every inverse-definition
issue but creates an exact compression term; that term is retained and
estimated below. No inverse-pressure production budget or spatial
density conclusion is asserted.

## 1. Actual law, full tails, and fixed positive observation

Keep one genuine ordinary natural continuation from the current NLA
construction,

    Q(t,x,v,w)=q(t,x,v,w) g(v+w)/g(v),
    g(v)=c<v>^(-d-sigma),
    lambda<=q<=Lambda,       q(t,x,v,w)=q(t,x,v,-w).

Here Q is a multiplier relative to the full stable reference measure

    nu_d(dw)=|w|^(-d-sigma)dw;

thus the actual receiving jump measure is Q(t,x,v,w)nu_d(dw). The
fixed reference normalization is included in all structural constants.

Every receiving mark, the canonical natural drift, and the true constant
eta reset remain. The population is conservative on the physical strip;
no recent source is silently treated as a self-source. Assume

    d+2sigma>3,

and use the actual uniform p_0 moment from BCV for one
3<p_0<d+2sigma. The same eta product birth supplies that moment.
This note is uncolored and does not need a new harmonic field.

Fix a Student spatial width epsilon_0>0 and let

    K_(a)=k_(epsilon_0)*gamma_(2a),       a>=0.

Here gamma_(2a) has covariance 2a Id, so partial_a K=Delta_y K.
The actual physical law is independent of a. The positive Student
factor supplies bounded relative output derivatives uniformly in a.

Let m(t,a,y) be the output density and E_y the actual posterior.
Set

    u=E_y V,        A=V-u,
    Sigma=E_y[A tensor A],
    T_(k,i,j)=m E_y[A_k A_i A_j],
    B=E_y[Gamma_Q(V)+A tensor L_Q V+L_Q V tensor A].   (NME1)

The letter B is a matrix here, not a birth measure. Every expectation
in B is at the actual sender and includes the full receiving integral.
For a fixed ridge zeta>0 put

    C=Sigma+zeta Id.

No conditional covariance lower bound is needed. The second moments
define C and B; the third moment makes the complete tensor flux T
integrable. All formulas are first at the already constructed smooth
actual stage and then in the weak moment sense supplied by that law.

## 2. Full natural drift is paid by the directional sector

The complete NVR26 directional estimate is

    (L_Q V)(L_Q V)^T <= C_L Gamma_Q(V),                (NME2)

as positive matrices. It follows from original increment evenness and
the complete ground-ratio pairing, not from pretending that Q is
increment even. Also

    Gamma_Q(V)>=a_*[Sigma_eta+V tensor V],             (NME3)

where Sigma_eta is the fixed positive eta covariance.

Define

    D=E_y tr(C^(-1)Gamma_Q(V)).

Since E_y[A^T C^(-1)A]=tr(C^(-1)Sigma)<=d, ordinary conditional
Cauchy--Schwarz and NME2 give

    |E_y[A^T C^(-1)L_Q V]|
                    <=sqrt(C_L d D).

Therefore

    BOX:
    tr(C^(-1)B)>=D-2sqrt(C_L d D)
                         >=D/2-2C_L d.              (NME4)

The constant is independent of zeta and of the spatial observation.
No mixed fourth moment is used: one applies Cauchy--Schwarz to
C^(-1/2)A and C^(-1/2)L_Q V, then the matrix inequality NME2.

The true reset supplies the exact lower bound

    D>=a_*[
           tr(C^(-1)Sigma)+u^T C^(-1)u
                            +tr(C^(-1)Sigma_eta)]
      =a_*[d-zeta tr(C^(-1))+u^T C^(-1)u
                            +tr(C^(-1)Sigma_eta)].   (NME5)

Its first, unexpanded form is a sum of nonnegative terms. In particular,
if c_eta is the smallest eigenvalue of Sigma_eta,

    D>=a_* c_eta tr(C^(-1)).

There is no adverse ridge loss in this weaker lower bound: simply
retain the positive Sigma_eta part rather than separately estimating
d-zeta tr(C^(-1)).

## 3. Complete physical covariance and entropy ledger

Write G_(i,k)=partial_k u_i and D_t=partial_t+u dot grad_y.
The exact ordinary moment equations are

    D_t m=-m div u,
    D_t Sigma
       =B-m^(-1)div T-G Sigma-Sigma G^T,              (NME6)

where (div T)_(i,j)=sum_k partial_k T_(k,i,j).
This identity includes the physical velocity drift and its receiving
quadratic production. It is not a martingale covariance equation.

Consequently

    D_t log det C
       =tr(C^(-1)B)-m^(-1)C^(-1):div T
                  -2 div u+2zeta tr(C^(-1)G).        (NME7)

The last term is required because the transported covariance is Sigma,
whereas the inverse is that of C=Sigma+zeta Id.

For q>1 set kappa=(q-1)/2 and

    H=m^q (det C)^(-kappa).

The ordinary mean-compression terms cancel as in MPE, but the ridge
term remains:

    BOX:
    partial_t H+div_y(u H)
       =-kappa H tr(C^(-1)B)
          +(kappa H/m) C^(-1):div T
          -2kappa zeta H tr(C^(-1)G).                (NME8)

In particular the sign of the ridge term in this FORWARD identity
is negative. Compressive G can make it adverse.

Let E_zeta(t,a)=int H dy. At fixed positive epsilon_0,zeta, all global
terms are legitimate and the integrated identity is

    partial_t E_zeta
       +kappa int H tr(C^(-1)B)
       =F_zeta+R_zeta,

    F_zeta=-kappa sum_k int T_(k):
                       partial_k[(H/m)C^(-1)]dy,
    R_zeta=-2kappa zeta int H tr(C^(-1)G)dy.          (NME9)

Combining NME4 gives the useful bounded-clock inequality

    BOX:
    partial_t E_zeta+(kappa/2)int H D
       <=2kappa C_L d E_zeta+F_zeta+R_zeta.           (NME10)

The inverse-pressure production remains coercive: NME5 and
arithmetic-geometric mean imply

    (kappa/2)H D
       >=(kappa a_* c_eta d/2)
                 m^q(det C)^(-kappa-1/d).            (NME11)

At q=1+1/d this is the same inverse-determinant power 3/(2d) as
MPE's density interface, with the displayed full-natural-row constant.
The third-pressure term F_zeta has no sign or bound in NME10.

If physical time endpoints are used, NME9 retains their exact E_zeta
values. A compactly supported physical-time test avoids those endpoints
but does not make F_zeta small. An externally injected/recent law would
have its additional literal moment-source terms; it is outside the
conservative ledger just written.

## 4. Fixed-ridge global legality

For every fixed epsilon_0>0, the observation kernel satisfies

    |grad K_a|<=C epsilon_0^(-1)K_a,
    |D^2 K_a|<=C epsilon_0^(-2)K_a,

uniformly in a. Also m<=M_(epsilon_0) and int m=1. Thus

    0<=H<=zeta^(-kappa d)
                         M_(epsilon_0)^(q-1)m.       (NME12)

Conditional centered differentiation gives

    -C epsilon_0^(-1)Sigma
       <=partial_k Sigma<=C epsilon_0^(-1)Sigma,

    (partial_k u)(partial_k u)^T
       <=C epsilon_0^(-2)Sigma.                      (NME13)

The first inequality is a quadratic-form inequality. It implies bounded
relative C derivatives, bounded grad H/H, and the corresponding bound
for partial_k[(H/m)C^(-1)] with its explicit fixed zeta inverse.

The mean flux uH is integrable by the first actual moment. The tensor
flux paired in NME9 is integrable by the third actual moment, NME12,
NME13 and fixed zeta>0. The collision terms are integrable by the second
actual moment and the complete estimates
|L_Q V|<=C<V>, tr Gamma_Q(V)<=C<V>^2.
These bounds permit spatial cutoff removal and the weak time identity.
They do not supply a bound uniform in zeta for F_zeta.

## 5. Exact auxiliary heat dissipation with the ridge retained

All raw smoothed moments obey partial_a f=Delta_y f. Therefore

    partial_a u=Delta u+2 grad(log m) dot grad u,
    partial_a C=Delta C+2 grad(log m) dot grad C
                              +2sum_l (partial_l u) tensor (partial_l u).

For each l define

    ell_l=partial_l log m,
    B_l=C^(-1/2)(partial_l C)C^(-1/2),
    b_l=C^(-1/2)partial_l u,
    t=q-1=2kappa.

The same matrix computation as MPE gives EXACTLY

    (partial_a-Delta_y)H=-H sum_l Q_l,                (NME14)

    Q_l=tq ell_l^2-t^2 ell_l tr B_l
          +(t^2/4)(tr B_l)^2+(t/2)tr(B_l^2)
                                  +t|b_l|^2
       =tq[ell_l-t tr(B_l)/(2q)]^2
          +(t^2/(4q))(tr B_l)^2
          +(t/2)tr(B_l^2)+t|b_l|^2 >=0.             (NME15)

No simultaneous diagonalization is used. The factor corresponds to
Gaussian covariance 2a; covariance a would give one half on the
right after the same calculation.

At fixed positive epsilon_0,zeta, the bounds in Section 4 justify

    -partial_a E_zeta=int H Q,       Q=sum_l Q_l.     (NME16)

Adding a ridge does not damage this heat identity. Its additional
term appears only in the physical compression ledger NME8.

## 6. A genuinely controlled subcritical ridge-compression limit

This section estimates ONLY R_zeta, not F_zeta or E_zeta.

Since C>=zeta Id,

    zeta^2 tr(C^(-1))<=d zeta.

For G as above, matrix Cauchy--Schwarz gives

    |tr(C^(-1)G)|^2
       <=tr(C^(-1)) sum_l|C^(-1/2)partial_l u|^2.

Using Q>=2kappa sum_l|b_l|^2 yields the pointwise Young estimate

    |2kappa zeta H tr(C^(-1)G)|
       <=eta H Q+[kappa d zeta/(2eta)]H             (NME17)

for every eta>0. This is an exact payment by the SAME auxiliary heat
metric, with its own positive sign and explicit remainder.

There are two useful rigorous consequences at fixed Student width.

First, NME13 also bounds sum_l|b_l|^2<=C epsilon_0^(-2).
Together with NME12 this directly implies, on a bounded physical strip,

    int_J int |2kappa zeta H tr(C^(-1)G)|dy dt
       <=C_(J,q,epsilon_0)
                          zeta^(1/2-kappa d),         (NME18)

uniformly for a in a fixed bounded range.

Second, integrating over an auxiliary band 0<=a_0<a_1<infinity
uses the heat endpoint identity and removes the direct inverse-score
factor from that argument. Equations NME12 and NME16 give

    int_J int_(a_0)^(a_1) int H <=C zeta^(-kappa d),
    int_J int_(a_0)^(a_1) int H Q <=C zeta^(-kappa d).

Cauchy--Schwarz in all these variables consequently gives

    BOX:
    int_J int_(a_0)^(a_1) int
             |2kappa zeta H tr(C^(-1)G)|dy da dt
       <=C_(J,a_0,a_1,q,epsilon_0)
                          zeta^(1/2-kappa d).         (NME19)

Thus the entire positive-ridge compression defect tends to zero when

    1<q<1+1/d,

without a conditional covariance floor. At the critical q=1+1/d,
these estimates give only a bounded O(1) quantity; they do not prove
vanishing. Above that exponent they give no such conclusion.

The constants still depend on the fixed Student width. No simultaneous
epsilon_0-down-to-zero passage, no finite limit of E_zeta, and no
uniform inverse-pressure production bound has been inferred. In
particular removing this one ridge defect does not pay F_zeta.

For a chosen physical noise path a(t), the forward entropy derivative
would gain a'(t)partial_a E_zeta=-a'(t)int H Q.
A growing a can therefore pay NME17, but that direction does not by
itself reach an unsmoothed terminal face. The heat-direction caveat
already recorded in MPE remains in force.

## 7. Provenance, scope and next action

The complete inherited note
`research/2026-10-29-window/root_matrix_pressure_entropy.md`,
blob `2cfd792ddee298a6fb368978e95f2f5f427ad6a4`, was read.
It supplies the uncolored determinant entropy, its third-pressure
flux, the exact Gaussian matrix heat square, and the conditional
density interface. Those are inherited, not new claims.

NVR26 v1, blob `9076534d2c74641282dcd294fae3d4d1a6f0c625`,
supplies the complete natural directional sector and true reset.
BCV26 v2, blob `8be4e3e3899e49b9e9d41c6d86144feef922d328`,
supplies the actual moment range and full tail bounds. The author
suggested using NVR to restore MPE's production under the complete
natural row; the parent requested the positive-ridge version.

The scoped additions are NME4--11's full-natural-row drift payment
and exact ridge compression term, together with the rigorously
controlled subcritical limit of THAT term in NME18--19. They do not
pay the actual third-pressure flux or prove the positive/negative
determinant budgets needed for spatial L^q occupation. No phase
density is claimed; general phase absolute continuity is separately
known to fail in this repository's allowed broader class.

The next executable step is to estimate F_zeta in NME9 using the
same actual chronology, or to identify a full signed correction that
controls it with legal noise and endpoint terms. Absolute fourth-moment
or inverse-pressure estimates must not be assumed from the ordinary
moment budget. The authoritative target remains unresolved.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit, and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
