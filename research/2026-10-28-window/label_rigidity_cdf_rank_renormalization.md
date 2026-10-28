# CDF rank renormalization excludes an integrable whole monokinetic law

Date: 2026-10-28. Core argument: /root; formalization: /root/label_rigidity.
Status: exact conditional theorem. No spatial density or renormalization
property is asserted for the general target law.

## CRR1. Statement

Let I=(a,b) be an open bounded time interval. On a filtered probability
space let V be a cadlag square-integrable martingale and

    X_t=X_a+integral_a^t V_s ds,

with continuous X. Suppose its WHOLE occupation on I is monokinetic:

    V_t=B(t,X_t),  dt times P-almost everywhere,

for a Borel B. Suppose the spatial mass and momentum occupations admit
densities rho,j with respect to dt dx, and locally in I times R satisfy

    rho in L^p,  j in L^q,  1/p+1/q=1,                (CRR1.1)

for some 1<=p<=infinity (possibly choosing exponents on each compact
buffer). In particular rho,j in L2_loc is sufficient. The momentum density
is j=rho B almost everywhere. The signed momentum measure is finite on
bounded time intervals because E|V_t| is uniformly bounded there.

Then V is almost surely constant on I. Thus an actual conservative
bounded-jump stable-comparable kinetic martingale cannot satisfy these
whole-occupation hypotheses on any nonempty open time interval.

The local integrability in (CRR1.1) is in the ordinary Lebesgue coordinates
(t,x). The graph assumption is global for the whole occupation on I; this
statement does not extract a continuity equation on a singular subcarrier.

## CRR2. Exact cumulative-mass derivatives

For every t define the actual cumulative distribution

    F(t,x)=P(X_t<=x).

It is a Borel function taking values in [0,1]. The continuity equation for
X and integrability of V imply distributionally on I times R

    partial_x F=rho,  partial_t F=-j.                  (CRR2.1)

The second formula includes no undetermined function of t. To verify it
directly, for a compactly supported smooth test psi(t,x), use the bounded
spatial primitive Phi(t,z)=integral_z^infinity psi(t,x) dx in the pathwise
chain rule for X. Its z derivative is -psi and is compactly supported;
Fubini and E integral |V_t|dt<infinity justify expectation. This gives the
second equality in (CRR2.1), including its normalization at spatial infinity.

Extend F in time outside I in any bounded way and convolve in (t,x) with
a nonnegative compactly supported smooth approximate identity. On a compact
time buffer J=[c,d] contained in I, for all sufficiently small epsilon,

    F_epsilon in [0,1],
    partial_t F_epsilon=-j_epsilon,
    partial_x F_epsilon=rho_epsilon.                   (CRR2.2)

Here the convolutions on J only read original values inside I, so the
arbitrary time extension creates no endpoint term.

Along each actual path, the ordinary smooth chain rule gives

    d F_epsilon(t,X_t)/dt
       =-j_epsilon(t,X_t)+V_t rho_epsilon(t,X_t).       (CRR2.3)

## CRR3. The commutator vanishes in expected path variation

For any fixed spatial cutoff k and the time buffer J, whole monokineticity
and j=rho B imply

    E integral_J 1_(|X_t|<=k)
          |-j_epsilon(t,X_t)+V_t rho_epsilon(t,X_t)|dt
    <= integral_(J times [-k,k])
          [rho |j-j_epsilon|+|j| |rho-rho_epsilon|] dt dx
    ->0.                                               (CRR3.1)

For 1<p,q<infinity this follows from Holder and strong local Lp/Lq
convergence of mollification, using a slightly larger compact buffer.
The endpoints are also valid. If p=infinity,q=1, the first term follows
from L1 convergence of j_epsilon and the bounded rho; the second follows
by dominated convergence with fixed weight |j|, since rho_epsilon is
uniformly bounded and converges almost everywhere. If p=1,q=infinity,
apply the same argument with the roles exchanged.

Also F_epsilon->F almost everywhere for dt dx. Boundedness by one and
absolute continuity of the spatial occupation give

    E integral_J |F_epsilon(t,X_t)-F(t,X_t)|dt ->0.      (CRR3.2)

Only local convergence is needed: after spatial truncation use the
integrability of rho; the remaining tails have arbitrarily small integrated
probability. Equivalently one may use bounded dominated convergence
against the finite occupation density on J times R.

Let A_k={sup_(t in J)|X_t|<=k}. On A_k the total variation of the smooth
path t -> F_epsilon(t,X_t) is bounded by the integrand in (CRR3.1).
Combining (CRR3.1)--(CRR3.2) and integrating over two times s,t in J yields

    E[1_(A_k) integral_J integral_J
                    |F(t,X_t)-F(s,X_s)| dt ds]=0.

Continuous paths are bounded on J, so union_k A_k has probability one.
Hence F(t,X_t) is a single random constant for dt-almost every t in J,
almost surely. Taking an increasing countable family of overlapping time
buffers gives one random variable M with

    F(t,X_t)=M,  dt times P-almost everywhere on I.     (CRR3.3)

This is the desired rank renormalization; no OSL assumption, scalar-flux
theorem, Markovization, or preassigned flow has been used.

## CRR4. The constant rank makes every future path predictable from one time

By disintegration of the occupation density, at almost every deterministic
t the law of X_t has density rho(t,.) and is nonatomic. Intersect those
times with the full-measure set on which (CRR3.3) holds almost surely.
Choose any t0 in that deterministic full-measure set. Then

    M=F(t0,X_t0) is F_t0-measurable,

and the probability-integral transform makes M uniform on (0,1).

For each other good deterministic time t define the Borel generalized
inverse

    Q_t(m)=inf{x: F(t,x)>=m},  0<m<1.

Continuity of the nonatomic CDF gives

    X_t=Q_t(M) almost surely.                           (CRR4.1)

Flat CDF intervals cause no difficulty: their attained plateau values
form a countable set, avoided by the uniform M. Equivalently the usual
quantile identity holds almost surely for any nonatomic distribution.

Choose a countable dense set of good times in (t0,b). By (CRR4.1), all
corresponding X_t are F_t0-measurable. Continuity of X then makes the
entire future position path on [t0,b) F_t0-measurable. For every s<b its
right difference quotients recover V_s, so V_s is F_t0-measurable as well.
The martingale property therefore forces

    V_s=E[V_s | F_t0]=V_t0,  s in [t0,b),              (CRR4.2)

first at deterministic s and then simultaneously by cadlag paths and a
countable dense set. Taking good t0 decreasing to a proves constancy on I.

## CRR5. Contradiction with actual stable production and exact scope

For the bounded-jump actual law with

    lambda |w|^(-1-sigma) 1_(|w|<=R)
       <=K_t(w)<=Lambda |w|^(-1-sigma) 1_(|w|<=R),

the predictable quadratic variation rate is bounded below by

    integral_(|w|<=R) w^2 lambda |w|^(-1-sigma)dw
       =2lambda R^(2-sigma)/(2-sigma)>0.

The martingale isometry on any positive subinterval contradicts (CRR4.2).
This applies equally after conditioning on an initial tag, whenever the
stated whole-law graph and density hypotheses hold for that conditional law.

The theorem is conditional on the ordinary-coordinate density bounds.
Neither NVC's observed covariance lower bound nor the LSP partition has
been shown to imply (CRR1.1). In particular PSH's graph only on a singular
spatial occupation component does not meet these hypotheses. The result
does give an explicit, proved mass-coordinate chain rule in a regime where
the earlier general pressureless-Euler discussion left it unpaid.
