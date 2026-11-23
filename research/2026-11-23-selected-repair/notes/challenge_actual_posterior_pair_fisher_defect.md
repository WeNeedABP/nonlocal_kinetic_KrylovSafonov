# Copy Fisher is an actual posterior-pair distance up to a small base defect

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PFD37**.
Status: proved same-prior analytic identity and uniform defective
comparison. A lower current for this posterior-pair moment remains open.

## 1. Original objects and exact scope

Use GBF37 `5dbd13c471136738fe1439a6da5b4061959399d9`, with
root audit `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; LCP37
`a2e3c5c89d39451b0cd822ef9924c5cdfd30816e`, with audit
`612349b9505415a011b59265dcf83e711ced410a`; and GMS37
`6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`. The full sources
were read. GSH37 `b0047f89150fcaa3c35c8baf8fcbabf84549ba54`,
audited at `1f5e0b82ad832f67ea7242e3cd0a9406279685ad`, gives
a related shifted negative-Hessian budget. The present identity does
not require a shifted output weight.

Fix one original finite source measure mu on R^n, of mass M>0,
and a measurable source feature 0<=g<=G_max. Assume nu=g mu
is nonzero. Let Gamma be positive, L an n-by-d physical jump map,
and 0<p<=1/2. Set

    P=K_Gamma mu, A=K_Gamma nu, R=A/P,
    Q_mat=L^T Gamma^(-1)L, kappa=||Gamma^(-1/2)L||,
    W(y)=P(y)R(y)^p.                                    (P1)

The intrinsic-floor case is g=u_i^k+e, G_max=1+e. The unfloored
case is g=u_i^k, with positive colored mass. No lower source-feature
bound is needed. The letter W in P1 is a density, not a random mark.

At the SAME output y use the actual base and colored posteriors

    pi_y(dz)=K_Gamma(y-z)mu(dz)/P(y),
    q_y(dz')=K_Gamma(y-z')nu(dz')/A(y).                   (P2)

The product pi_y tensor q_y is an analytic posterior pair. It is
not an independently evolved pair of physical histories. Its weight
is W(y)dy throughout; it is not replaced by P or by mu.

## 2. Exact directional scores and covariance identity

Write

    s=L^T grad log P,
    d=L^T grad log R,
    C_pi=L^T Gamma^(-1)Cov_(pi_y)(z)Gamma^(-1)L,
    C_q=L^T Gamma^(-1)Cov_(q_y)(z')Gamma^(-1)L.

Gaussian differentiation gives exactly

    d=L^T Gamma^(-1)(E_q z'-E_pi z),
    Delta_L log R=tr C_q-tr C_pi,
    Delta_L=tr(L^T D^2 L).                              (P3)

Define the genuine posterior-pair distance moment

    J_pair=int W(y) E_(pi_y tensor q_y)
                   |L^T Gamma^(-1)(z'-z)|^2 dy,         (P4)

and the actual local covariance Fisher

    V_L=p(1-p)int W |d|^2.                              (P5)

The conditional pair identity is

    E|L^T Gamma^(-1)(z'-z)|^2
               =|d|^2+tr C_pi+tr C_q.                  (P6)

Integration by parts with the LITERAL weight W gives

    int W(tr C_q-tr C_pi)
          =-int W[s+p d].d.                             (P7)

Indeed grad log W=grad log P+p grad log R. Combining P6
and P7 yields the exact formula

    V_L=p J_pair+p int W s.d-2p int W tr C_pi.            (P8)

Thus the two corrections are entirely original-base score/covariance
terms. No colored posterior covariance has been discarded or declared
Gaussian. P8 includes its full contribution inside J_pair.

## 3. The base correction is genuinely of order p

Since R<=G_max, the original Gaussian own-noise identities imply

    int W |s|^2 <=B_0,
    int W tr C_pi <=B_0,
    B_0=G_max^p M tr Q_mat.                              (P9)

For example the sum of the base posterior squared mean noise and
its covariance trace is its conditional Gaussian-noise second moment;
integrating against P gives exactly M tr Q_mat. Multiplication by
R^p costs at most G_max^p. The separate bounds P9 are therefore
valid without any phase-space first or second moment of mu.

Cauchy in P8 gives

    |V_L-p J_pair|
       <=sqrt[p B_0 V_L/(1-p)]+2p B_0.                  (P10)

For every fixed eta in (0,1), Young's inequality yields the uniform
two-sided defective comparison

    (1-eta)V_L-C_eta p B_0 <=p J_pair
                           <=(1+eta)V_L+C_eta p B_0,
    C_eta=2+1/(2eta).                                   (P11)

For instance

    (2/3)p J_pair-2p B_0 <=V_L<=2p J_pair+6p B_0.        (P12)

In the isotropic kinetic geometry Q_mat=kappa^2 I_d, B_0 is
bounded by a structural multiple of M kappa^2 when G_max<=2.
The constants are uniform in p, the lower intrinsic floor, k, the
source rarity, and the actual posterior. Summing the two colored
slots only adds a fixed factor to the base budget.

Consequently a finite-Gaussian or full-stable lower current can be
tested against p J_pair instead of V_L, at a paid Cp base defect.
This is an exact reformulation of the difficult quantity; it is not
itself the desired lower current.

## 4. Integrability and arbitrary finite original priors

Here is an explicit moment justification for P4--P8. Let
xi=Gamma^(-1/2)(y-z) and 0<lambda<1/2. Since
g<=G_max^p g^(1-p), conditional Holder gives

    K_Gamma[g exp(lambda p|xi|^2)mu]
       <=G_max^p A^(1-p) B_lambda^p,
    B_lambda=K_Gamma[exp(lambda|xi|^2)mu].                (P13)

Multiplication by P^(1-p)A^(p-1), integration, and Holder give

    int W E_(q_y) exp(lambda p|xi|^2)
       <=G_max^p M(1-2lambda)^(-np/2).                  (P14)

The base posterior has its original Gaussian moment, with the
harmless factor G_max^p. Thus the colored own-noise second moment
is finite of order M/p and the base moment is finite of order M.
The pair difference is the difference of those two noise variables,
so P4 and P5 are finite, with no source-position moment assumption.

Prove P7 first for compactly supported mu, truncating g consistently.
The Gaussian derivatives have polynomial bounds and the weighted
densities have Gaussian tails, justifying output cutoffs and integration
by parts. For general mu, compact restrictions converge locally in
all convolutions and derivatives. P13 also gives uniform integrability
on distant output sets: their contribution is bounded using
(int_E P)^(1-p)(int B_lambda)^p. The original P is tight, and
the truncated output densities are bounded by P. Together with the
exponential own-noise estimate, this proves convergence of the pair,
Fisher, covariance and cross terms in P8. The exact identity survives
the limit, rather than only one Fatou direction.

## 5. A second defective reduction to the same Gaussian bridge entropy

Let a=R^(p-1), B=K_Gamma a and I=int W=int B dnu. The
GBF analytic bridge joint measure is

    nu(dz)K_Gamma(y-z)a(y)dy.

At a fixed source z its normalized output law has density
K_Gamma(y-z)a(y)/B(z). Define its entropy against the SAME
source-centered Gaussian by

    D_z=K_Gamma(a log a)(z)/B(z)-log B(z),
    D_noise=int B(z)D_z nu(dz)>=0.                       (P15)

This is GMS's endpoint Gaussian entropy, not the entropy of the
source marginal relative to mu. In particular a rare source's bare
mass logarithm is not inserted as a spurious transport price.

The Gaussian exponential test at parameter 1/4 yields

    int nu K_Gamma a |xi|^2
                       <=4D_noise+2n(log 2)I.           (P16)

Conditioning the SAME joint measure on y gives exactly W(y)q_y.
Using the posterior mean difference in P3 and the base Gaussian
moment then proves

    V_L<=C_n p kappa^2
                       [D_noise+G_max^p M].             (P17)

The bound is valid when P15 is finite, and otherwise is a harmless
extended inequality. For the fixed positive intrinsic floor it is
finite directly. Usual positive approximation gives any further
unfloored application after its integrability is checked.

P17 shows that order-one copy Fisher requires a Gaussian bridge
entropy of order 1/p, or a comparable critical posterior distance in
P11. It does not assert that this entropy is small or that the relaxed
current controls it. Those quantitative comparisons remain open.

## 6. Relation to the research frontier

GRD's small high-frequency family fits the Cp base scale; RPS's rare
critical family has p J_pair of order one. P11 distinguishes those
two mechanisms on the actual output posterior without fitting a new
law. A putative current bound must retain this exact weight and pair;
it may not import an actual two-particle history or substitute its
unweighted source marginals. The selected rough row, full receiving
heights, signed source price, and native endpoint order remain as
before. No complete oscillation or regularity claim is made.
