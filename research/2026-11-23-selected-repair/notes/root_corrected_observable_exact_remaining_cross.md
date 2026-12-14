# A corrected observable with an exact remaining mixed receiving term

Date: 23 November 2026. Author: `/root`.
Identifier: **WCC37**.
Status: **finite-stage complete lower-current reduction; independent audit requested**.
The mixed receiving term in W12 below remains unbounded in the required
direction. No propagation theorem or target resolution is claimed.

## 1. Exact inputs and one actual law

The inputs are the actual source-feasible RTO law and complementary cap fields,
ACK37 (`65edddc55ca7611ab0347c268f35e01bee519765`), NFR35
(`458d6c63c06528355ea2416674d9b95c0b6781ea`), and the following new sources:

- GSC37, `ce1767a307c609feac6bdcec4697eb7304b337fa`, with audit
  `d8ad894ad275ba2a946f26cacf4f71138077be3b`;
- USP37, `potential_universal_score_superpotential_and_copy_defect.md`,
  `066544f4eded3babe505acc900ebde741d4d5edb`;
- PMI37, `repair_student_potential_mark_increment_bounds.md`,
  `68cb258ad218967e85a6f72472db5ad08a960540`, with audit
  `dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`;
- CPC37, `root_capped_copy_pointwise_score_clock.md`,
  `8ca4704a3cc448a36695251a4299af281a84eb4e`, with audit
  `1845b1ebd49f7dde488a9f4fa95615109420a042`.

Fix a terminal T and a positive terminal-age cutoff epsilon. The potential
cost is stopped at T-epsilon, as in USP. The actual physical row q has
`a<=q<=b`, is increment even and source feasible, and its law is conservative.
Its common future-shifted cap fields h_i=f_i+u(t) satisfy

    A_q h_i+delta J_i<=-eta,
    g_i=exp(-beta_h h_i), beta_h=B/H.                     (W1)

At each calendar time the h_i lie in one common interval of width H.
The ratio band of g_0/g_1 is therefore `[exp(-B),exp(B)]`.
The original gray deficit including the common buffer is

    Ehat=(1+ell)-int(g_0+g_1)dmu, ell=exp(-B).             (W2)

Choose the observer intensity c as in CPC, with q0=q-a/4 having lower
bound a0=3a/4. All choices are fixed before differentiating. The observer
remains independent of the actual law. No argument below requires the
actual q to optimize a new functional: source feasibility and row bounds
are enough for this reduction. If later work uses raw optimality of the
new functional, a corresponding SLO construction is a separate step.

## 2. Universal translated kernel and unweighted gray penalty

Let V_N(t,e) be the CPC/GSC score majorant for the complete Gaussian
q0-minus-capped-copy kernel, multiplied by its structural constant. Use
the USP construction for the row interval containing q0, obtaining
`P_N^epsilon(t,e)>=0` with

    (partial_t+L_(q0,z,t))P_N^epsilon<=-V_N
                             on t<T-epsilon,             (W3)

for every allowed source row q0. In free coordinates a physical source
jump translates e by L_t w; the sign of e is immaterial because the
potential and Gaussian are even. The cost and the potential are universal
over that row class, so they depend on the independent observer N and
the relative displacement, not on the actual marginal or its feedback.

Fix gamma>=1 and put

    w_N(t,e)=exp(-gamma P_N^epsilon(t,e)),
    k_N(t,e)=K_(Gamma_t^T(N))(e)w_N(t,e),
    m_N(t)=int k_N(t,e)de in (0,1].                       (W4)

For each N this is a convolution kernel with source-independent mass.
There is no source-by-source normalization and no replacement of its
receiving values by values of K alone.

At fixed N define a_i=k_N*(g_i mu), and let the actual old decision be

    theta_N(y)=(1/2)log(a_1(y)/a_0(y)), |theta_N|<=B/2.

Write U=int 2sqrt(g_0g_1)dmu. The corrected signed observable is

    F_k(N)=2int sqrt(a_0 a_1)dy-m_N U-R Ehat,
    Fbar_k=E_N F_k(N).                                   (W5)

Only the nonnegative Jensen gap is weighted by k_N. The gray penalty is
UNWEIGHTED. Weighting it by m_N would introduce a different time-current
term and is not done here.

For `L0(z,theta)=g_0(z)e^theta+g_1(z)e^(-theta)-2sqrt(g_0g_1)(z)`,

    F0_k:=F_k+R Ehat
        =inf_theta int mu(dz)int k_N(y-z)L0(z,theta(y))dy>=0. (W6)

The common cap buffer is already included in the g_i. Formula W6 is the
exact variational identity; the old decision in all currents below is
the minimizer for k_N, not the Gaussian K decision from an earlier note.

## 3. Coarse and fine interfaces survive at this scope

USP gives a finite random bound `0<=P_N^epsilon<=B_N(t)`, with all fixed
moments uniformly bounded after averaging N, independently of epsilon.
Therefore

    exp(-gamma B_N)F0_K <= F0_k <= F0_K.                  (W7)

Both inequalities follow by applying the pointwise kernel comparison to
the nonnegative loss L0 before taking the infimum over decisions.

The upper bound means that every inherited all-prior negative fine strip
for `F0_K-R Ehat` is also negative for W5. When t>=T-epsilon the potential
is zero, and the original Gaussian functional is recovered exactly.

For a native coarse entrance, choose the usual positive-probability compact
covariance event on which the original Gaussian gap is bounded below.
Uniform moments of B_N permit a fixed bound B_N<=M with probability losing
at most half that event. On their intersection W7 gives a structural
positive coarse gap. This uses an intersection of events, not a false
independence between B_N and Gamma. For H/R large the unweighted gray
penalty and common buffer cost are small at entrance. The resulting
positive constant may depend on gamma and the structural observer choices,
but not on H,R, the classical stage or epsilon.

These observations do not establish the unproved current estimate below.
They show why the candidate still has the needed geometric endpoints.

## 4. Source completion and a held-back decision reserve

The first height derivative of W5 at a source is

    b_i=-beta_h [int k_N(y-z)
                     (g_i e^(sign_i theta_N)-sqrt(g_0g_1))dy
                                                   +R g_i].

Since m_N<=1, `R>=exp(B/2)` implies b_i<=0. W1 therefore gives the
favorable source contribution

    S_N=int sum_i |b_i|(eta+delta J_i)dmu>=0.              (W8)

For the finite receiving comparison, write W5 as the k_N integral of
`L0+(R/m_N)(g_0+g_1-1-ell)` on the mass-one actual law. NFR applies with
effective gray coefficient R/m_N>=R. Its near-one factor is consequently
at least the original kappa_R. The source-average old-decision Euler
identity holds for k_N just as for any common positive convolution kernel.

Let P_k be the full unit-row frozen decision Bregman current for k_N:

    P_k=int nu(dw)int 2sqrt(a_0a_1)(y)
                 [cosh(theta_N(y+L_t w)-theta_N(y))-1]dy>=0.

Choose R large enough that the NFR loss satisfies `epsilon_R b<=a/8`.
Holding back the constant row a/4 gives the completed physical lower bound

    completed_physical >= S_N+(a/8)P_k+J_frozen(q0;k_N),
    q0=q-a/4.                                           (W9)

The residual frozen current is exactly the source integral of
`L0(z,theta_N(y)) L_(q0,z)k_N(y-z)`. All stable marks and true receivers
remain. No posterior row is refitted at the receiver.

## 5. The literal copy can be bounded with the old decision

Adding a boundary variance mark b at calendar t changes K_Gamma to
K_(Gamma+b L_tL_t^T). It does not change P_N^epsilon(t,e): every future
cost in its defining integral uses a covariance at a later u>t, where
that boundary mark is absent. Thus its receiving kernel is literally

    k_b(e)=w_N(t,e)K_(Gamma+b L_tL_t^T)(e).

This need not equal a Gaussian convolution of k_N. Nevertheless W6 gives
the valid one-sided old-decision comparison

    F0(k_b)-F0(k_N)
       <=int mu(dz)int [k_b-k_N](y-z)L0(z,theta_N(y))dy.   (W10)

No exact finite-difference identity with an old Euler derivative is claimed.
W10 is sufficient because the future-removal copy enters with a minus sign.
It also includes the changing `m_N U` baseline automatically, through L0.
The unweighted gray penalty has no observer dependence.

At finite observer truncations, use the independent-boundary decomposition
and W10 before taking limits. The potential's explicit time derivative at
fixed future realization gives the separate term `K_Gamma partial_t w_N`.
Consequently W9 and W10 yield the complete lower-current inequality

    dFbar_k/dt >= E_N S_N+(a/8)E_N P_k
      +E_N int mu(dz)int L0(z,theta_N(y))
             [(partial_t+L_(q0,z))(K_Gamma w_N)
                                  -w_N B_(c,cap)K_Gamma]dy. (W11)

Here `partial_t` in the bracket is the potential-time part. The changing
Gaussian covariance is accounted for by the displayed copy operator.
This convention prevents counting its derivative twice.

## 6. Exact reduction to the mixed receiving term

For the exponential weight define the nonnegative full jump remainder

    B_(q0)(w_N)=int q0 w_N
       [exp(-gamma Delta P_N)-1+gamma Delta P_N]nu(dw)>=0.

Equation W3 and the exact chain rule imply

    (partial_t+L_(q0,z))w_N
                    >=gamma V_N w_N+B_(q0)(w_N).

CPC gives `L_(q0,z)K-B_(c,cap)K>=-V_N K`. Expanding the literal product
in W11 therefore proves

    dFbar_k/dt >= E_N S_N+(a/8)E_N P_k
       +(gamma-1) E_N int mu(dz)int k_N L0 V_N dy
       + C_mix(t),                                      (W12)

where the sole remaining signed term in this lower bound is

    C_mix(t)=E_N int mu(dz)int L0(z,theta_N(y))
                  [K_Gamma B_(q0)(w_N)
                            +Gamma_(q0,z)(K_Gamma,w_N)]dy. (W13)

The first term inside its bracket is nonnegative; it is deliberately kept
with the mixed increment because they can interact. The second is the
full receiving product `int q0 Delta K Delta w nu` and has no known sign.

At a single source/output/mark set `r_K=K'/K` and
`u=-gamma Delta P_N`. Their combined integrand divided by K w is

    r_K(exp(u)-1)-u.                                    (W14)

It is not nonnegative in general. Minimizing unrestricted u gives
`1-r_K+log r_K`, and the resulting Gaussian-log bound has a divergent
quadratic large-mark integral for sigma<2. That minimization is therefore
not an admissible full-tail estimate. Even keeping the incoming w L_qK
and minimizing the combined expression only gives log r_K, with the
same problem. A successful estimate must use the actual potential and
the full finite receiving expression.

## 7. Meaning and finite-stage justification

Work first with the positive age cutoff, a finite controlled physical
annulus with full constant background, and finite observer mark truncations
plus a positive covariance floor. The potential is an explicit universal
Student-barrier integral, not a functional of the evolving prior. Its
ordinary time and phase chain rules are available there. Bounded decision
tests, fixed-age covariance inverse moments and the potential derivative
moments permit the usual local current identities; nonnegative reserves
can be exhausted by Fatou. Any use beyond that finite-stage scope must
retain the stated order of limits. The uniform sign comparisons above
do not insert a hidden classical-derivative constant into W12.

ACP37 and PMI37 prove small physical product errors when the actual affine
cap contrast xi occurs in the mixed increment. W13 has the order-one
entropy loss L0 instead. It has not yet been rewritten as such a paid xi
product plus favorable terms. The small xi energy cannot simply be applied
to an expression that lacks xi.

Thus W12 is a concrete complete-current reduction with favorable source,
decision and score terms, valid coarse/fine interfaces, and one explicit
remaining mixed receiving term. Controlling its negative contribution by
the retained reserves and an R-independent error tending to zero would
be a substantive new step toward the native contradiction. This note
establishes neither that control nor the unrestricted Hölder estimate.
