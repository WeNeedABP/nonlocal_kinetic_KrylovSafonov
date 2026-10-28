# Logarithmic transport controls Dini label uncertainty after spatial noise

Date: 2026-10-28. Author: `/root/rank_trace`, implementing the dyadic
matching proposal of `/root`. Status: proved auxiliary implication;
independent reconstruction requested. This does not resolve the original
Holder target or by itself prove a CDF-rank trace.

The exact input is SCL2.1 in
`../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`.
Unlike a bound for one independent coupling, its bound holds for EVERY
same-time subcoupling. That quantifier is essential below.

## LDB1. Abstract input and conclusion

Let J be a bounded time interval and let

    nu_i(dt,dx) = dt mu_i(t,dx),   i=0,1,

be finite nonnegative Borel measures on J x R^d, given by measurable
kernels. Put M = nu_0(J x R^d)+nu_1(J x R^d). Suppose that

    sup_gamma int log_+(1/|x-y|) gamma(dt,dx,dy) <= C_L,       (LDB1.1)

where gamma ranges over nonnegative same-time subcouplings whose (t,x)
and (t,y) marginals are bounded by nu_0 and nu_1 respectively. Define
log_+(1/0)=infinity. No spatial density is assumed.

Let G be any R^d-valued random variable with E|G|_1 < infinity, independent
of all other variables, and suppose its law has a density g. For h>0 let
g_h(z)=h^(-d)g(z/h), and set

    f_(i,h)(t,z) = int g_h(z-x) mu_i(t,dx),
    R(h) = int_J int min(f_(0,h),f_(1,h)) dz dt.                (LDB1.2)

Then

    int_0^1 R(h) dh/h <= C_d C_L + C_d(1+E|G|_1) M.          (LDB1.3)

In particular this holds for standard Gaussian spatial noise. R is the
unnormalized Bayes classification error for the binary tag from (t,X+hG)
under the finite tagged measure. If M>0, normalization divides R and the
right side by M. Physical time is never perturbed or coupled across
different values.

## LDB2. One finite hierarchical matching pays all its scales

For theta in [0,1)^d, use the nested shifted dyadic partitions

    D_n^theta = {theta + 2^(-n)(k+[0,1)^d): k in Z^d}, n>=0.

Their half-open convention is fixed. Set

    E_n(theta) = int_J sum_(Q in D_n^theta)
                         min(mu_0(t,Q),mu_1(t,Q)) dt.          (LDB2.1)

For every fixed theta and integer N>=0, a single same-time subcoupling
gamma_(N,theta) satisfies, for almost every t and EVERY cell Q at every
level 0<=n<=N,

    gamma_(N,theta),t(Q x Q) = min(mu_0(t,Q),mu_1(t,Q)).        (LDB2.2)

Here is a constructive proof that also proves the needed measurability.
Inside each level-N cell, match the two restricted measures by the
product of their normalized restrictions, multiplied by the minimum of
their masses. A zero mass produces the zero measure. Subtract the
matched marginals. The residual in that cell belongs to at most one tag.
At level N-1, inside each parent, match the two residual measures by the
same product rule, and subtract the new marginals. Because every child
has only one residual tag, this new matching never adds a pair inside
one child. After matching the parent its residual again belongs to at
most one tag. Continue to level zero. Sum all the resulting measures.

All operations are restriction to fixed Borel cells, kernel integration,
multiplication, and division by positive measurable masses. Thus they
produce measurable kernels in t. There are finitely many levels and
countably many cells, so their nonnegative sum is a measurable kernel.
At each step its marginals are paid by previously unmatched marginal
mass, which proves the subcoupling property. At any cell Q, all possible
opposite residual mass is matched before leaving Q. Exactly one residual
sign remains, so the total matched inside Q is its smaller original tag
mass. Higher-level matchings cannot put both endpoints back inside Q,
because only one tag remains there. This proves (LDB2.2).

For each pair (x,y), let

    D_(N,theta)(x,y) = sum_(n=0)^N sum_(Q in D_n^theta)
                                             1_Q(x)1_Q(y).

The common-cell indicators form a prefix, since the partitions are
nested. If their largest level is m, then |x-y|<=sqrt(d) 2^(-m).
Consequently, including the case with no common cell,

    D_(N,theta)(x,y)
       <= 1 + log_2(sqrt(d)) + log_+(1/|x-y|)/log(2).          (LDB2.3)

The diagonal has infinite logarithmic cost, so (LDB1.1) automatically
excludes any diagonal mass of the constructed subcoupling. Tonelli,
(LDB2.2), and (LDB2.3) imply

    sum_(n=0)^N E_n(theta)
       = int D_(N,theta) dgamma_(N,theta)
       <= C_L/log(2) + [1+log_2(sqrt(d))] M.                  (LDB2.4)

Letting N increase proves the SAME uniform bound for the infinite sum.
No limiting optimizer and no convergence of coupling kernels is needed.
The kernel construction can also be made jointly measurable in
(theta,t): each cell is the translate of a fixed half-open cube and
every operation above is measurable. In particular each E_n(theta) is
measurable and can be averaged over theta.

## LDB3. Random grid classification bounds the blurred Bayes risk

Fix a level n and write r=2^(-n). For each (theta,t), assign a cell Q the
majority tag of its original masses mu_i(t,Q), choosing tag zero in a
tie. This defines a measurable classifier c_(theta,t)(y). Classify the
noisy observation Y=X+hG by that rule. If X and Y lie in the same cell,
a classification error is contained in the original cell's minority
mass. The remaining errors are contained in the cell-boundary crossing
event. Therefore Bayes optimality gives

    R(h) <= E_n(theta) + B_(theta,n,h),                        (LDB3.1)

where B is the total tagged finite measure of pairs (X,X+hG) lying in
different grid cells.

When theta is uniform in [0,1)^d, its reduction modulo r is uniform in
[0,r)^d because r=2^(-n). For fixed x,y a coordinate boundary separates
them with probability at most min(1,|x_j-y_j|/r). The union bound gives

    P_theta(x,y are in different cells) <= |x-y|_1/r.

After integrating x,t and the noise, (LDB3.1) yields

    R(h) <= int_([0,1)^d) E_n(theta) dtheta
                                      + M E|G|_1 h 2^n.     (LDB3.2)

For h in (4^(-(n+1)),4^(-n)], use exactly this level n. Integration
against dh/h on these disjoint intervals and summation in n gives

    int_0^1 R(h) dh/h
       <= log(4) int_([0,1)^d) sum_(n>=0) E_n(theta) dtheta
          + (3/2) M E|G|_1.                                  (LDB3.3)

Indeed int_(4^(-(n+1)))^(4^(-n)) h 2^n dh/h = (3/4)2^(-n).
Applying (LDB2.4) proves (LDB1.3). No moment of X, compact spatial
support, ordinary density of mu_i, or spatial tail estimate was used.

## LDB4. Exact consequences and limitations for the failure law

For the actual sharp-failure law, use exactly

    mu_i(t,dx) = E[1_(I=i) W(V_t) delta_(X_t)(dx)],
    W(v)=(1+|v|)^(-d-sigma).

SCL2.1 supplies (LDB1.1), so (LDB1.3) holds for this WEIGHTED law. This
does not silently remove W. More generally, if new tagged occupations
tilde_nu_i are bounded by A nu_i for one fixed A<infinity, then any of
their subcouplings divided by A is admissible for (LDB1.1). The same
result holds with logarithmic budget A C_L. In particular the
unweighted occupations restricted to |V_t|<=B have such a bound with
A=(1+B)^(d+sigma). Fixed whole-path restrictions sup_J |V|<=B also obey
the domination, regardless of their lack of adaptedness; only their
time-indexed spatial measures enter this theorem.

Let f_h=f_(0,h)+f_(1,h), and define the posterior p_h=f_(1,h)/f_h
where f_h>0, with any value where f_h=0. Since

    (1/2) min(p_h,1-p_h) <= p_h(1-p_h)
                                      <= min(p_h,1-p_h),

the weighted posterior label variance has the same Dini integrability:

    int_0^1 int f_h p_h(1-p_h) dt dz dh/h < infinity.          (LDB4.1)

For any additional bounded variable A with |A|<=K under the same finite
measure, Cauchy--Schwarz conditionally on (t,Y) gives

    |Cov(I,A | t,Y)|^2 <= K^2 p_h(1-p_h).

Thus the integral of f_h times this squared covariance also has a finite
dh/h integral, uniformly over h-dependent bounded A. This is an actual
integrated scale budget for correlations with the immutable label.

The theorem does NOT give Dini integrability of binary posterior Shannon
entropy: the extra factor log(1/min(p,1-p)) is not bounded by a constant.
It also does not by itself control a coefficient--velocity covariance,
CDF-rank variation, a current evaluated on a singular trace, or an
unweighted full-velocity law with no further tail input. Those would
require their own explicit comparisons with (LDB4.1). The original
unrestricted Holder problem remains open.
