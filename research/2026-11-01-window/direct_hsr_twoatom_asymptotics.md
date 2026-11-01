# Two-atom rare-mass asymptotics for the integrated heat-scale comparison

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: complete elementary derivation, independently written; separate audit
requested. This is a static quadratic-perspective diagnostic, not a kinetic
regularity proof or a coercivity result for arbitrary priors.

Inputs read: `stable_diagnostic_heat_scale_reduction.md`, especially HSR3--4,
and `stable_diagnostic_flat_prior_bregman_ratio.md`. No infinite prior or
unpaid large-q cutoff is used below.

## TA1. Result and normalization

Fix integer d>=1, 0<alpha<1, a unit vector e, and distance D>0. Let

    m_p=(1-p)delta_0+p delta_(D e),       0<p<1/2,
    r(0)=0,       r(D e)=1,
    s=d+2alpha,       ell_p=log((1-p)/p).

Use Gaussian heat kernels with covariance q I_d and the clock measure
q^(-1-alpha)dq, exactly as in HSR. Let L_p be the integrated heat posterior
variance, E_p the minimum integrated direct stable jump energy over all
off-support color extensions, and B_p=E_p-L_p the corresponding minimum
integrated Bregman remainder. Then, as p decreases to zero,

    E_p ~ c_(d,alpha) I_(d,s) D^(-2alpha) p^(d/s),
    L_p ~ (2^alpha/alpha) D^(-2alpha) p ell_p^alpha,       (TA1)

where

    c_(d,alpha)=2^alpha Gamma(d/2+alpha)/pi^(d/2),
    I_(d,s)=integral_(R^d) dz/(1+|z|^s)
            =|S^(d-1)| pi/[s sin(pi d/s)].              (TA2)

Consequently

    B_p/L_p ~ K_(d,alpha)
                       p^(-2alpha/(d+2alpha))/ell_p^alpha ->infinity,

    K_(d,alpha)
       =alpha Gamma(d/2+alpha) I_(d,s)/pi^(d/2)>0.       (TA3)

Thus rare masses make this optimized two-atom B/L ratio larger without
bound. Both quantities in TA1 have their entire q interval paid. The leading
heat loss is dimension-independent apart from the distance normalization;
the stable optimal energy retains the ambient dimension.

## TA2. Exact stable minimization and its leading constant

Direct substitution u=|w|^2/(2q) gives

    integral_0^infinity q^(-1-alpha) g_q(w)dq
             =c_(d,alpha)|w|^(-s),       w!=0.

At each center y off the two atoms, the total integrated energy density is

    c_(d,alpha)[(1-p)|y|^(-s)r(y)^2
                     +p|y-D e|^(-s)(1-r(y))^2].

Completing its square shows that its unique minimizing extension is

    rbar_p(y)=p|y|^s/[(1-p)|y-D e|^s+p|y|^s],           (TA4)

with the values zero and one at the respective atoms. The exact minimum is

    E_p=c_(d,alpha)p(1-p)
           integral_(R^d) dy/
                        [(1-p)|y-D e|^s+p|y|^s].       (TA5)

This integral is finite: its denominator never vanishes, and the integrand
decays as |y|^(-s), with s>d. Define

    delta_p=(p/(1-p))^(1/s),       y=D(e+delta_p z).

Then TA5 becomes the exact identity

    E_p=c_(d,alpha)D^(-2alpha)
             p^(d/s)(1-p)^(1-d/s) I_p,
    I_p=integral_(R^d)
                 dz/[|z|^s+|e+delta_p z|^s].           (TA6)

For each fixed z its integrand tends to 1/(|z|^s+1). Once delta_p<=1/2,
it is bounded by C_s/(1+|z|^s), uniformly in p: on |z|<=1 use
|e+delta_p z|>=1/2, and on |z|>1 use the |z|^s term. Dominated convergence
therefore gives I_p->I_(d,s), proving the first TA1 asymptotic with its
constant. Radial integration and u=r^s give

    I_(d,s)=(|S^(d-1)|/s)
                  integral_0^infinity u^(d/s-1)/(1+u)du,

which is the beta integral Gamma(d/s)Gamma(1-d/s), or equivalently TA2.
The integral representation itself suffices without evaluating the beta
integral.

This rescaling identifies the dominant spatial region: a neighborhood of
the rare atom with radius D p^(1/s), up to a factor tending to one. It does
not discard other spatial regions; dominated convergence covers all of them.

## TA3. Exact heat posterior formula

Let

    a_q(y)=(1-p)g_q(y),       b_q(y)=p g_q(y-D e).

For the Bernoulli color the posterior mean is b_q/(a_q+b_q), so

    L_q=integral_(R^d) a_q(y)b_q(y)/(a_q(y)+b_q(y))dy.

Evaluating this under the rare component Y=D e+sqrt(q)Z gives the exact
one-dimensional representation

    L_q/p=E_Z [1+exp(-ell_p+D^2/(2q)+(D/sqrt(q))Z)]^(-1),
    Z~N(0,1).                                          (TA7)

All other Gaussian coordinates integrate out. In particular L_q depends
on D and p but not d. The formula also shows L_q>0 for every q>0.

We will use two bounds, both valid for every q>0:

    L_q<=p,
    L_q<=sqrt(p(1-p)) exp(-D^2/(8q)).                    (TA8)

The first follows from a_q b_q/(a_q+b_q)<=b_q. For the second, bound the
same fraction by sqrt(a_q b_q) and integrate the Gaussian geometric mean.
There is no conditioning on an adaptive clock and no stochastic-intensity
argument here; all quantities are explicit heat observations of this finite
probability prior.

## TA4. Integrated heat asymptotic, including both q endpoints

Change variables q=D^2 u/(2ell_p). Formula TA7 yields

    L_p=p(2ell_p/D^2)^alpha
             integral_0^infinity u^(-1-alpha) F_p(u)du,

    F_p(u)=E_Z [1+exp(ell_p(1/u-1)
                                +sqrt(2ell_p/u)Z)]^(-1). (TA9)

For every fixed u<1, the exponent tends to positive infinity almost surely
under one common standard Gaussian Z, so F_p(u)->0. For every fixed u>1,
it tends to negative infinity and F_p(u)->1. At u=1, Gaussian symmetry
gives F_p(1)=1/2, which does not affect the integral.

The first TA8 bound gives F_p(u)<=1. The second gives

    F_p(u)<=exp[ell_p/2-ell_p/(4u)].

For u<=1/4 and ell_p>=1 this is at most exp(-1/(8u)). Therefore one
integrable dominating function for the integrand in TA9 is

    u^(-1-alpha)exp(-1/(8u))       on 0<u<=1/4,
    u^(-1-alpha)                  on u>1/4.

This pays q->0 and q->infinity simultaneously. Dominated convergence gives

    integral_0^infinity u^(-1-alpha) F_p(u)du
             ->integral_1^infinity u^(-1-alpha)du=1/alpha,

proving the second TA1 asymptotic. Thus the heat-information transition is
at q approximately D^2/[2log((1-p)/p)], and integrating all larger scaled
clocks produces the leading constant 1/alpha. No truncated-q term remains.

## TA5. Optimized Bregman ratio and a full two-atom consequence

For each extension agreeing with the two trace labels, the conditional-mean
orthogonality identity of HSR gives J_q=L_q+B_q. The heat loss is determined
solely by the trace labels, so minimizing integrated J is equivalent to
minimizing integrated B. With rbar_p from TA4 and the finite integrals proved
above, B_p=E_p-L_p follows without subtracting infinities. Since

    L_p/E_p ~ constant * p^(2alpha/s) ell_p^alpha ->0,

we have B_p~E_p, and TA3 follows.

There is also a qualitative positive minimum over the entire nondegenerate
two-atom family in fixed d and alpha. Indeed distance scaling multiplies
E,L,B by D^(-2alpha), and any two distinct real labels multiply them by the
square of their difference. Hence their ratio depends only on p. Reflection
and label exchange replace p by 1-p.

For each 0<p<1 the optimized B_p is strictly positive. At every center y
outside the perpendicular bisector of the atoms, the heat posterior odds

    [p/(1-p)]exp[(|y|^2-|y-D e|^2)/(2q)]

vary strictly with q. A single q-independent extension rbar_p(y) cannot
equal that posterior for almost every q. All heat weights are positive,
so integration of the nonnegative squared discrepancy gives B_p>0.

On any compact p interval inside (0,1), E_p is continuous by TA5 and an
integrable uniform spatial bound; L_p is continuous by TA7--8 and an
integrable uniform q bound. Therefore B_p/L_p is continuous and positive
there. TA3 and symmetry make the ratio diverge at both endpoints. Compactness
then gives a strictly positive, possibly nonexplicit minimum over all p.
This statement is restricted to two atoms and gives no conclusion for an
unbounded number of atoms or for general priors.

As a normalization check, at d=1 and alpha=1/2, TA5 can be integrated by
completing a quadratic square and gives exactly

    E_p=sqrt(2pi) D^(-1) sqrt(p(1-p)).

TA1 gives L_p~2sqrt(2)D^(-1)p sqrt(ell_p), so
B_p/L_p~(sqrt(pi)/2)p^(-1/2)/sqrt(ell_p), agreeing with TA3.

## TA6. Actual finite positive probability-density approximations

The preceding priors already are finite probability measures, with no
invariant or infinite-mass reference. To obtain strictly positive smooth
probability densities while retaining the asymptotics, fix p and use

    m_(p,epsilon)(x)=(1-p)g_(epsilon^2)(x)
                                  +p g_(epsilon^2)(x-D e),
    n_(p,epsilon)=m_(p,epsilon) rbar_p.

For this fixed p, rbar_p is bounded between zero and one and globally
Lipschitz. To check the latter, s=d+2alpha>1 makes |x|^s continuously
differentiable at zero; the denominator in TA4 is everywhere positive.
The derivative is bounded on compact sets and is O(1/|x|) at infinity by
the quotient formula. The Lipschitz constant may depend on p and D, which
is permitted for this fixed-p approximation.

Couple X_epsilon=X_0+epsilon Z_0, with X_0 distributed according to m_p.
Then rbar_p(X_epsilon) converges boundedly to the corresponding trace label.
For fixed q>0, heat-convolved numerators and denominators converge pointwise
to the atomic ones. Their quotients stay in [0,1], and the output densities
converge in L1 (or are dominated by a fixed integrable Gaussian envelope
for epsilon in a bounded sufficiently small range). Thus L_q and B_q for
these positive priors converge to their atomic values. The direct-energy
formula gives the same fixed-q convergence for J_q by this coupling.

Uniformly in epsilon, the same-law displacement bound and the fixed-p
Lipschitz constant give

    0<=L_q,B_q<=J_q<=min(d Lip(rbar_p)^2 q,1).

After multiplication by q^(-1-alpha), this is integrable on the whole
positive q axis. Dominated convergence therefore proves convergence of
all three integrated quantities to E_p,L_p,B_p. For each p one may choose
epsilon(p)>0 small enough that the E and L errors are, for example, at
most p times their respective positive atomic values. The resulting
positive probability-density family has exactly the TA1--TA3 asymptotics.
No claim of an epsilon bound uniform in p is needed or made.

If strictly positive color density or smooth ratios are desired, first use
r_eta=eta+(1-2eta)rbar_p, with fixed 0<eta<1/2. This multiplies J,L,B by
(1-2eta)^2 and preserves their ratio. Smooth convolution of r_eta preserves
its range and Lipschitz bound. Taking that smoothing sufficiently fine,
then the prior approximation sufficiently fine, preserves the same ratios
and asymptotics by the preceding fixed-p dominated-convergence argument.

## Scope

Rare two-atom masses are not a vanishing-B/L mechanism: the optimized ratio
instead diverges. The estimates include all spatial centers, both heat-clock
endpoints, and finite positive probability-prior approximations. They do
not establish the arbitrary-prior HSR inequality, test continuum Cantor
priors, or settle the kinetic Holder target. No shared or upstream file was
edited for this derivation.
