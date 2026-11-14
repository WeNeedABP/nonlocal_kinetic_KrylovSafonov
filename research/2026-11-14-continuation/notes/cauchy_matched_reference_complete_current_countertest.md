# A Cauchy countertest for the complete matched-reference current

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **CMC**, version 1.
Status: explicit auxiliary countertest with a complete current limit;
independent audit requested. This is NOT a native fixed-source example.

MSO cancels a common constant physical channel exactly. This note shows
that the resulting complete current still cannot have a bounded
structural risk clock for arbitrary finite frozen priors. The test uses
one common smooth increment-even row, all physical and reference tails,
the coevolving Student weight, and a positive fixed Gaussian floor at
each tested model. No derivative of a kinetic stable density is needed.

## 1. Fix one tuple and one reference law

Take d=1, sigma=1 (thus s=1/2), and fix ANY 0<lambda<Lambda.
Use the original full generator

    L_0 phi(v)=(1/2) int_R delta_w^2 phi(v) |w|^(-2)dw.

With the Fourier convention for which a Cauchy density of scale b
has transform exp(-b|xi|), this generator has symbol -pi|xi|.
Fix kappa=lambda/2. For the MSO reference process of coefficient
kappa, let (C_x,C_v) have the unit-time joint kinetic law. Then

    (S_tau^x,S_tau^v) in law = (tau^2 C_x,tau C_v),
    C_x has density p_b(y)=b/[pi(b^2+y^2)],
    b=pi kappa/2.                                         (CMC1)

The last statement follows directly from MSO2:
int_0^1 |r xi|dr=|xi|/2. No independence of C_x and C_v is asserted.

Keep g_S(v)=<v>^(-2), h(f)=exp(-<f>^beta), 0<beta<1, and any fixed
positive smooth rho with bounded relative derivatives, for instance
the JBP rho. Let c>0 be a small number fixed in Section 4. At the
model tested at tau, use Gaussian floor

    epsilon_tau=c tau^2.                                  (CMC2)

Within that model's current differentiation, epsilon_tau is held
CONSTANT as in MSO. Its value may differ between countertest models;
there is no extra epsilon' current in the calculation below.

## 2. Frozen parents and one common physical row

Fix a small a>0, chosen after c and the structural tuple. For every
tau>0 define a mass-one tagged parent measure

    M_tau=(1/2) delta_(x=0,v=0,I=0)
          +(1/4)delta_(x=a tau^2,v=0,I=1)
          +(1/4)delta_(x=-a tau^2,v=0,I=1).                (CMC3)

The single smooth original row is

    q_tau(x,v,w)=lambda+(Lambda-lambda)
                         sin^2(pi x/(2a tau^2)).          (CMC4)

It is independent of v,w, so it is increment-even for every mark;
lambda<=q_tau<=Lambda globally. At the color-zero parent its value
is lambda, and at both color-one parents its value is Lambda. The
row does not take I as an argument. Its spatial derivatives may grow
as tau decreases, which is permitted by the original measurable-row
class and by the frozen-current interface being tested.

For the residual row in MSO set

    r_0=lambda-kappa=lambda/2,
    r_1=Lambda-kappa,
    r_1-r_0=Lambda-lambda>0.                              (CMC5)

This is a finite-prior experiment, not the prescribed actual first
source. In particular its velocity point masses and shrinking spatial
configuration do not satisfy the native fixed-birth geometry by fiat.

## 3. Complete rescaled density and generator limit

Write A=0 for color zero and A=+/-a equiprobably for color one.
The MSO observation at the parent is

    F=tau^2(A+C_x+cZ),
    D=tau C_v-Y,
    W=tau C_v,

with weight g_S(W)h(F). Introduce y=F/tau^2, keeping d=D. Let
p_{i,tau}(y,d) denote the ACTUAL weighted densities in these scaled
output coordinates. For one parent coordinate A, its kernel is

    H_{tau,A}(0;y,d)
       =h(tau^2 y) E[g_S(tau C_v)rho(tau C_v-d)
                                      phi_c(y-A-C_x)].     (CMC6)

The densities are the mixture in CMC3. Put p=p_b*phi_c and
p_a(y)=[p(y-a)+p(y+a)]/2. Dominated convergence, including L1 in
(y,d), gives

    p_{0,tau} -> h(0)rho(-d)p(y)/2,
    p_{1,tau} -> h(0)rho(-d)p_a(y)/2.                      (CMC7)

For L1 convergence, use continuity of translations in L1 for rho,
g_S(tau C_v)->1 almost surely, h(tau^2 y)->h(0), and the integrable
Gaussian probability kernel. All multipliers are bounded. The same
argument gives pointwise convergence because rho and phi_c are bounded.

The limiting posterior is therefore

    u_a(y)=p_a(y)/(p(y)+p_a(y)),                            (CMC8)

independent of d. All densities are positive, so actual posterior
convergence follows pointwise as well.

The complete physical generator must be checked, rather than inferred
from density convergence. Under a physical velocity jump w=tau r,
the scaled likelihood is

    H_{tau,A}(r;y,d)
       =h(tau^2 y) E[g_S(tau(C_v+r))rho(tau(C_v+r)-d)
                                   phi_c(y-A-C_x-r)].      (CMC9)

Since |w|^(-2)dw=tau^(-1)|r|^(-2)dr, the tau-multiplied complete
parent generator is exactly

    (1/2) int_R [H_{tau,A}(r)+H_{tau,A}(-r)-2H_{tau,A}(0)]
                                                   |r|^(-2)dr.  (CMC10)

For tau<=1, its output L1 integrand satisfies

    ||delta_r^2 H_{tau,A}||_1 <= C_c min(r^2,1).            (CMC11)

For |r|<=1, differentiate CMC9 twice in r. Derivatives of g_S are
bounded, derivatives of rho are integrable, Gaussian derivative L1
norms are finite, and factors tau,tau^2 only improve the bound.
The output multiplier h(tau^2 y)<=1 is independent of r. For |r|>1,
use the bounded total L1 mass of each of the three kernels. Thus
CMC11 is uniform in tau and in the hidden reference samples AFTER
their probability average. It controls both the canonical PV and the
complete large tail; no Gaussian shift likelihood is integrated over
that tail.

At each fixed r, CMC9 converges in L1 to
h(0)rho(-d)p(y-A-r). CMC11 and dominated convergence in CMC10
therefore prove L1 convergence of the complete scaled physical action.
Multiplication by the residual coefficient r_i gives the limiting
colored action r_i L_0[p_i's spatial density].

Let J_tau be MSO9's COMPLETE residual current at this snapshot, and
R_tau its unrestricted risk. The bounded posterior gradients in the
L1 Bayes-risk chain rule can be paired with the just-proved L1 actions.
Pointwise bounded posterior convergence handles the limiting action;
the L1 action remainder tends to zero. Consequently

    tau J_tau -> h(0) J_bar(a,c),
    R_tau -> h(0) R_bar(a,c)>0,                            (CMC12)

where

    J_bar=-1/2 int_R [ r_0 u_a^2 L_0 p
                         +r_1(1-u_a)^2 L_0 p_a ]dy,
    R_bar=1/2 int_R p p_a/(p+p_a)dy.                      (CMC13)

CMC12 is a full current statement, not an isolated covariance-box or
truncated-moment calculation.

## 4. Exact positive coefficient at Cauchy order

First set c=0 only for computing the coefficient; a positive c will
then be fixed. For the Cauchy density,

    p_b''/p_b=2(3y^2-b^2)/(b^2+y^2)^2,
    L_0 p_b=pi partial_b p_b=(y^2-b^2)/(b^2+y^2)^2.

Therefore

    A(0):=int_R (p_b''/p_b)L_0p_b dy
       =int_R 2(3y^2-b^2)(y^2-b^2)/(b^2+y^2)^4 dy
       =pi/(2b^3)>0.                                     (CMC14)

For the final equality scale y=bt and use

    int (1+t^2)^(-4)dt=5pi/16,
    int t^2(1+t^2)^(-4)dt=pi/16,
    int t^4(1+t^2)^(-4)dt=pi/16.

Now restore p=p_b*phi_c and define A(c)=int(p''/p)L_0p.
This coefficient is continuous at c=0. Indeed, for every derivative
order needed here,

    |partial_y^k p_b|+|partial_y^k L_0p_b|<=C_(b,k)p_b.

Convolution preserves these relative bounds. The family p_b*phi_c is
uniformly tight for c in a bounded interval, its derivatives converge
locally to those of p_b, and |(p''/p)L_0p|<=C p. Local convergence
plus the uniform tail bound proves continuity. Fix ONCE a c>0 small
enough that A(c)>=A(0)/2>0. All countertest models now have a strictly
positive fixed floor CMC2.

For this fixed p, Taylor's formula with the same relative derivative
bounds gives, uniformly in y for small a,

    p_a=p+(a^2/2)p''+O(a^4 p),
    L_0p_a=L_0p+O(a^2 p),
    u_a=1/2+(a^2/8)(p''/p)+O(a^4).                        (CMC15)

All O constants are independent of y and tau. The relative bounds
also apply at nearby translates, because |p'|<=C p implies bounded
nearby shift ratios. The integrated remainders in CMC13 are therefore
bounded by C(r_0+r_1)a^4.

Since int L_0p=int L_0p_a=0, their constant loss coefficients 1/4
cancel exactly in CMC13. Insert CMC15 to obtain

    J_bar(a,c)=(a^2/16)(r_1-r_0) A(c)
                                  +O((r_0+r_1)a^4).      (CMC16)

Choose a>0 sufficiently small AFTER the fixed tuple and c. Then

    J_bar(a,c)>0.                                         (CMC17)

At c=0 the displayed leading coefficient is explicitly
a^2(Lambda-lambda)pi/(32b^3). Positivity persists at the actual
positive c chosen above. No contrast threshold is needed: for every
fixed Lambda>lambda, a can be fixed small enough to make the quadratic
term dominate the quartic remainder.

The risk is close to 1/4, with

    R_bar(a,c)=1/4-O(a^4).

This last observation is explanatory, not needed for the positive
lower bound in CMC12: two nearly identical spatial laws differ first
at order a^2 in their density, while their existing classification
advantage is of order a^4. Unequal physical coefficients can increase
that advantage at order a^2.

## 5. Excluded current estimate and precise scope

Combine CMC12 and CMC17. For one fixed structural tuple, one fixed
reference kappa=lambda/2, and fixed a,c>0,

    J_tau/R_tau ~ [J_bar(a,c)/R_bar(a,c)] tau^(-1) -> +infinity.
                                                               (CMC18)

Thus NO bounded structural constant C can make

    J_res <= C R

hold over all finite frozen parents for the matched kinetic stable
observation of MSO. Because MSO10 is a valid complete upper ledger,
this also excludes its generic pointwise covariance payment by the
retained half-small square, complete large receiving loss and C R.
One cannot infer that payment merely from common-channel cancellation,
stable comparability, and output smoothing.

The original physical row is shared, smooth and increment-even; all
receivers and the canonical PV are present. The terminal Student weight
and output weight were included before passing to the limit. The
positive Gaussian floor is fixed during each current differentiation.

The family M_tau is NOT the native first-source population on its fixed
birth strip, is not accompanied by the SAME fixed future harmonic
reward, and is not asserted to satisfy its vanishing work identities.
CMC18 does not refute a genuinely signed native prefix estimate or the
original Hölder target. Its remaining relevance is exact: any successful
MSO closure must use that native chronology or additional native work,
not a prior-independent pointwise current bound.

Dependencies:

- MSO v1: matched_joint_stable_observation_and_coevolving_terminal_weight.md,
  c7ed0808b0f05f3187ccd2900dc006113aba70d4, for the exact residual current.
- PRC-L v2: 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049, for the bounded
  concavity-gradient current formula; the new scaled L1 passage is
  proved in Section 3 rather than inferred from that source.

The coefficient calculation and limiting argument are self-contained.
No numerical sign claim or external kinetic regularity theorem is used.
