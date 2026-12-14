# A Gaussian-averaged shifted Hessian budget for the actual posterior root

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **GSH37**.
Status: proved same-prior analytic inequality. It does not establish
the defective Fisher comparison or pay a complete physical current.

## 1. Actual Gaussian convolutions and the question

Let mu be a finite positive measure of mass M on R^n, Gamma a positive
covariance, and L an n-by-d matrix. Put

    P=K_Gamma mu, Q=L^T Gamma^(-1)L.

For h in R^d write `P_h(y)=P(y-Lh)`. The positive semidefinite
Gaussian posterior covariance matrix in output coordinates is

    C_P(y)=D^2 log P(y)+Gamma^(-1)>=0.                    (H1)

For an independent W~N(0,r I_d), with ANY r>0, the following uniform
bound holds:

    E_W int P_W(y) tr[L^T C_P(y)L]dy
                          <=M(1+d/2) tr Q.              (H2)

In particular the bound does not grow with the Gaussian translation
variance r. The weight on the left is the genuinely shifted original
output density. It is not replaced by P or by an independent posterior.

This answers a specific weight-transfer question in the GBF/GTE
investigation. The challenge worker observed that, for the actual
posterior root, its negative Hessian is bounded by p times C_P.
The new calculation here retains the shifted output weight and proves
its Gaussian-averaged budget directly through relative entropy.

## 2. Relative entropy proves the shifted covariance bound

Define the relative entropy of the equal-mass densities by

    D(h)=int P_h log(P_h/P).

It is nonnegative. Gaussian data processing, or the log-sum inequality
applied to the joint source/noise measures, gives

    0<=D(h)<=M h^T Q h/2.                               (H3)

Indeed retain the original source label z, translate only its Gaussian
output by Lh, and then forget z. The joint relative entropy is exactly
M times the Gaussian shift entropy `h^T Q h/2`.

First assume mu has compact support. Differentiating after translating
the integration variable gives

    D^2_h D(h)=-int P_h(y)L^T D^2 log P(y)L dy.           (H4)

The entropy of a translated density is unchanged; equivalently H4
can be obtained by differentiating the combined relative-entropy
integrand, without assigning a sign to its two separate terms.
Thus

    int P_h tr(L^T C_P L)=M tr Q-Delta_h D(h).            (H5)

Gaussian integration by parts and D>=0 imply

    E Delta D(W)
       =E[(|W|^2/r^2-d/r)D(W)]
       >=-(d/r)E D(W)
       >=-(d/2)M tr Q.                                 (H6)

The last inequality uses H3 and `E W^T Q W=r tr Q`.
Substituting H6 in H5 proves H2. Compact support gives the needed
polynomial bounds for differentiation and integration by parts; H3
also supplies a direct integrable quadratic majorant for D itself.

For a general finite mu, truncate it to expanding compact sets.
Gaussian convolution and all its derivatives converge locally
uniformly. At points where M>0, P stays strictly positive, so the
matrix C_P and its shifted density converge locally. The integrand
in H2 is nonnegative. Fatou and convergence of the truncated masses
therefore prove H2 without any source-position moment or finite
differential entropy assumption. If M=0 the statement is trivial.

## 3. Consequence for the actual power decision

Let nu=g mu be another finite positive measure, with `0<=g<=G_max`,
and nu nonzero. Put A=K_Gamma nu and

    f=(A/P)^(p/2), 0<p<=1/2, F_max=G_max^(p/2).

These include the unfloored and intrinsic-floor unweighted decisions
in GBF37 (`5dbd13c471136738fe1439a6da5b4061959399d9`), with
`g=u^k+e`. They are analytic weights of the same original source,
not new physical laws.

Gaussian semiconvexity of log A gives the matrix inequality

    D^2 f=(p/2)f[D^2 log A-D^2 log P]
                  +(p^2/4)f grad log(A/P) tensor grad log(A/P)
          >=-(p/2)f C_P.                               (H7)

For the negative part of the directional Hessian, denoted by the
positive spectral part of its negative, H7 implies

    tr[(L^T D^2 f L)_-]
                     <=(p/2)F_max tr(L^T C_P L).

Consequently H2 proves the explicit shifted bound

    E_W int P_W tr[(L^T D^2 f L)_-]
            <=(p/2)F_max M(1+d/2)tr Q,                 (H8)

uniformly over EVERY r>0, arbitrary original mu, and the lower
intrinsic floor. For the scalar-block kinetic geometry
`Q=kappa^2 I_d`, the right side is `C_d p F_max M kappa^2`.
There is no exponential ratio of tilted Gaussian densities.

## 4. Exact limitation

H8 is an L1 budget for negative curvature, averaged over a Gaussian
translation. It does not assert a pointwise shifted bound or a bound
for its positive Hessian. In particular the sharp positive cusp in a
critical rare-pair posterior remains compatible with H8.

Integrating a Taylor remainder over a broad translation of variance
`r~1/(p kappa^2)` can still multiply H8 by r and leave an order-one
error. Thus H8 alone does not prove the needed defective estimate
`physical >=C p^(sigma/2)kappa^(sigma-2)V-Cp kappa^sigma`.
A quantitative interpolation, absorption, or use of the true receiver
is still required. The original selected rough row and material/source
price are separate obligations. This note removes one unjustified
weight replacement; it does not close the main theorem.
