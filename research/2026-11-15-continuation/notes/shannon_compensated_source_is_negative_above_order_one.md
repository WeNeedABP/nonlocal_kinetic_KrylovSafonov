# Shannon compensation also has a signed source above order one

Date: 2026-11-15 UTC. Authors: /root and /root/independent_route.
Abbreviation: **SSN**, version 1. Status: analytic auxiliary counterexample;
version-specific review requested. No target counterexample is claimed.

For EVERY fixed 1<sigma<2, a three-atom original prior and a positive
one-color source give a strictly NEGATIVE derivative of the Shannon
stable-face loss evaluated at the critical-kernel posterior. Consequently
the finite compensated Shannon functional is not monotone under positive
sources either. The proof uses exact full-tail stable kernels and an
explicit asymptotic; it does not rely on numerical signs or on a Gaussian
endpoint outside the target range.

## 1. Critical kernel and the entropy face

Work in dimension one. Let p_t be the symmetric stable probability
density with order sigma and the fixed normalization of KCO/SVS. Write

    K_a(x)=int_a^infinity p_t(x)dt/t.

At a=1 abbreviate p=p_1 and K=K_1. Stable scaling gives the exact formula

    K(x)=(sigma/|x|)int_0^|x| p(u)du,       x!=0,
    K(0)=sigma p(0).

In particular, with k_infty=sigma/2,

    K(x)~k_infty/|x| as |x|->infinity,
    c/(1+|x|)<=K(x)<=C/(1+|x|),
    0<p(x)<=C(1+|x|)^(-1-sigma).                    (SSN1)

These are the pinned stable bounds in SVS/RKP, with the exact far
coefficient supplied by the displayed scaling integral. The decisive
integrability property, valid here because sigma>1, is

    0<C_sigma:=int_R p(x)/K(x)dx<infinity.           (SSN2)

For finite compactly supported colored measures mu_0,mu_1 of positive
mass define, at any a>0,

    P_i=K_a*mu_i,       q_i=p_a*mu_i,
    P=P_0+P_1,         q=q_0+q_1,
    u_i=P_i/P,
    B_a^log(mu)=-sum_i int q_i(F)log u_i(F)dF.        (SSN3)

The logarithm is natural. Each u_i is globally bounded away from zero
and one at a fixed positive age for such compact finite priors. The
face loss is finite and uses the SAME critical-kernel posterior, not
the stable face's own posterior.

Adding a positive color-i atom at s has exact directional derivative

    d_(delta_(s,i)) B_a^log(mu)
      =int [-p_a(F-s)log u_i(F)
              +K_a(F-s){q(F)/P(F)-q_i(F)/P_i(F)}]dF. (SSN4)

This follows by differentiating the two colored moments and both
posterior denominators. All terms include the complete real line.
For the construction below the source is already present with positive
mass m, so P_i>=m K_a(F-s). This directly dominates the rational terms
by integrable face densities; compactness bounds the logarithm. Thus
SSN4 is an ordinary full-tail derivative, not a formal subtraction.

## 2. Three atoms with one light satellite

Fix c>1 and positive m,kappa,n, independent of L. Let

    mu_0^L=(kappa/L)delta_(-L)+m delta_0,
    mu_1^L=n delta_(cL),
    beta=delta_(0,0),                 L>=1.          (SSN5)

Both original color masses remain positive as L increases. All these
measures have compact support for every fixed L. Put

    K_s(x)=K(x),       K_-(x)=K(x+L),
    K_+(x)=K(x-cL),    epsilon=kappa/L,
    P_0=mK_s+epsilon K_-,  P_1=nK_+,
    r=P_1/P_0,        phi(r)=log(1+r)-r/(1+r).

The derivative D_L=d_beta B_1^log(mu^L) decomposes EXACTLY as

    D_L=R_L+E_L-N_L+O_L,                             (SSN6)
    R_L=int p(x)phi(r(x))dx,
    E_L=epsilon int p(x)K_-(x)P_1(x)/[P_0(x)P(x)]dx,
    N_L=epsilon int K_s(x)p(x+L)P_1(x)/[P_0(x)P(x)]dx,
    O_L=n int K_s(x)p(x-cL)/P(x)dx.

Every displayed piece is nonnegative and finite. The decomposition
combines the source's own face contribution before estimating it. That
cancellation is why the sign differs from a naive independent-source
entropy bound.

## 3. The source-center errors vanish at order 1/L

The elementary inequalities

    0<=phi(r)<=min(r^2/2,log(1+r))

follow from phi'(r)=r/(1+r)^2. On |x|<=cL/2, SSN1 and P_0>=mK_s
give r<=C(1+|x|)/L. Thus

    int_(|x|<=cL/2) p(x)phi(r)dx
       <=C L^-2 int_(|x|<=cL/2)(1+|x|)^2p(x)dx
       <=C L^-sigma.

Globally K(x-cL)/K(x)<=C(1+L), so the complementary integral is
at most C L^-sigma log(2+L). Since sigma>1,

    L R_L->0.                                        (SSN7)

Also P_1/P<=1 and P_0>=mK_s give the particularly short estimate

    L E_L <=(kappa/m)int [p(x)/K(x)]K(x+L)dx->0.       (SSN8)

Indeed p/K is integrable by SSN2, K is bounded, and K(x+L) tends to
zero for each fixed x. This is full-line dominated convergence; no
satellite or large receiver has been truncated from the expression.

## 4. The negative satellite term has a nonzero limit

Set

    b=n k_infty/(c+1),       d_0=m k_infty.

In N_L make the exact change x=-L+u. For fixed u,

    L K_s(-L+u)->k_infty,
    L P_0(-L+u)->kappa K(u)+d_0,
    L P_1(-L+u)->b.

The integrand of L N_L is bounded above by (kappa/m)p(u), because
K_s/P_0<=1/m and P_1/P<=1. Dominated convergence therefore yields

    L N_L -> kappa k_infty b
              int p(u)/[(kappa K(u)+d_0)
                         (kappa K(u)+d_0+b)]du.       (SSN9)

This uses the actual critical posterior at the light satellite.
Its mass kappa/L is small, but its posterior changes at order one
when the source mass at zero increases.

## 5. The opposite-color term has a smaller controllable limit

In O_L set x=cL+u. On |u|<=cL/2, L K_s(cL+u)<=C and P>=nK(u).
The integrand of L O_L is bounded by C p(u)/K(u), an integrable
function independent of L. For each fixed u it tends to
(k_infty/c)p(u)/K(u).

On the complementary set use instead P>=mK_s. Its total contribution
is bounded by

    (n/m)L int_(|u|>cL/2)p(u)du<=C L^(1-sigma)->0.

Consequently

    L O_L -> (k_infty/c) C_sigma.                    (SSN10)

This two-region argument pays the full opposite-color tail. A global
dominator obtained by inserting only P>=nK would not suffice near
u=-cL; the second original parent bound is necessary there.

## 6. A strict analytic negative sign for every 1<sigma<2

Combining SSN6--10 gives

    lim_(L->infinity) L D_L
      =k_infty C_sigma/c
         -kappa k_infty b int p(u)
              /[(kappa K(u)+d_0)(kappa K(u)+d_0+b)]du. (SSN11)

Take c=2 and any fixed m>0. For each kappa, as b increases the
second coefficient increases to

    k_infty int p(u)/[K(u)+d_0/kappa]du.

As kappa increases, this tends monotonically to k_infty C_sigma.
Choose kappa finite so that this last expression exceeds
3 k_infty C_sigma/4, then choose b finite so that the coefficient
in SSN11 exceeds 2 k_infty C_sigma/3. Finally set
n=b(c+1)/k_infty. These parameters are fixed before L increases.
The limit in SSN11 is then at most -k_infty C_sigma/6.

Hence, for all sufficiently large finite L,

    d_beta B_1^log(mu^L)
                  <=-k_infty C_sigma/(12L)<0.        (SSN12)

This is the announced exact counterexample to universal positive-source
monotonicity. It applies at every fixed stable order in (1,2), including
orders strictly inside the original problem. The value of L need not be
computed numerically for this existence theorem.

## 7. Consequence for the finite compensated Shannon functional

For a compact finite prior with total mass M and color fraction c_1,
let H(c_1)=-c_1 log c_1-(1-c_1)log(1-c_1), and define its finite centered
discrimination by

    D_a^log(mu)=int P(F) KL(Bernoulli(u_1(F))
                                  ||Bernoulli(c_1))dF.

Finiteness follows from NCD's integrable centered shift and the bounded
compact-prior color ratios. Its ordinary signed centered mass has
integral zero, so differentiation gives

    a partial_a D_a^log=B_a^log-M H(c_1).

The KCO probability channel contracts this discrimination, as follows
from conditional Jensen or the perspective inequality for relative
entropy. In particular 0<=B_a^log<=M H(c_1). These positive fixed-prior
facts do not imply positive source derivatives.

For 0<a<b define

    C_(a,b)^log(mu)=log(b/a)M H(c_1)+D_b^log-D_a^log
                  =int_a^b B_r^log(mu)dr/r>=0.        (SSN13)

Equivalently it is the finite full-output integral of
H_unscaled(P_0^a,P_1^a)-H_unscaled(P_0^b,P_1^b), where
H_unscaled(x,y)=(x+y)H(y/(x+y)). The integrand is nonnegative because
K_a>=K_b and H_unscaled is increasing in each coordinate. Its finite
integral is SSN13; no infinite entropies are subtracted without this
justification.

For the fixed finite counterexample in SSN12, the source derivative is
continuous in reference age near one. This follows by the same compact
ratio/full-face domination used for SSN4, uniformly on a positive age
interval. Therefore it stays negative on some interval [1,1+delta].
Differentiating the finite integral in SSN13 gives

    d_beta C_(1,1+delta)^log(mu^L)<0.                (SSN14)

Thus Shannon compensation does not repair the general signed-source
problem found for Brier compensation in CCR. The result does not rule
out a stronger estimate using additional actual native chronology,
particular coarse source geometry, or full physical work.

## 8. Provenance, computation and exact scope

Root first ran a reproducible 12,000-prior Cauchy source search, retaining
both source colors and all real-line tails. It found no negative values;
this is NOT a proof at sigma=1. A second 12,000-prior Gaussian comparison
found 38 negative configurations, with the smallest adaptively checked
value about -0.01294505. Those calculations motivated the satellite
construction, but are not used in SSN1--14.

The complete probe code is
`../code/shannon_compensated_source_probe.py`; its two result records
are under `../results/`. The Gaussian calculation is a diagnostic
outside the original sigma<2 range. The analytic stable proof above
is the reason the conclusion applies inside that range.

Root derived the three-atom scaling and the four-term decomposition.
The independent-route worker concurrently reconstructed the decomposition
and all limits and supplied the shorter full-tail bound SSN8. This is a
joint derivation; a subsequent written review is not to be described as
an independent blind discovery. No external expert or formal-verification
claim is made.

Exact mathematical dependencies: KCO v2
`7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`; NCD v1
`e4e6ca1c76dbb39b1dc7b9ac3211eaeaa1db77e0`; SVS/RKP kernel bounds as
bound in those sources. The displayed counterexample is an auxiliary
prior/source pair. It is not an actual native low-work kinetic family,
nor a bounded classical solution refuting the target estimate.

The integrability SSN2 fails at sigma<=1. This proof therefore makes
no source-monotonicity assertion, positive or negative, in that range.
