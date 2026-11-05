# A velocity latch fails even with position-dependent coefficients when no label remains hidden in position

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete scoped reduction, independent audit requested.
This extends the architecture test RRP1, not the full kinetic coupling
theorem. Its exact conditional-independence premise is essential.

Inputs read in full: `scalar_coupling_probe.md`, frozen
`45292c4a2feb92d0188446803beb88193493c48b` (SCP1--6), and
`radial_relay_probe.md`, frozen
`c6d2ee13d55044886d25bfdcab9746a19d971b17` (RRP1--4).

## NHL1. Actual law and the no-hidden-information condition

Work in d=1 with one actual SCI finite-remainder kinetic law and one
initial binary label I. Both label populations use the SAME original
kernel throughout a read interval [s,s+t]. Allow arbitrary Borel
position dependence. For this individual approximant assume

    K(r,x,v,w)=b(r,w)+R(r,x,v,w),
    b(r,w)>=lambda |w|^(-1-sigma),
    0<=R,  R=0 for |w|<delta,
    K<=Lambda |w|^(-1-sigma),                         (NHL1.1)

where b is deterministic, base-independent, and even, and R is even.
The microscopic cutoff delta>0 may be arbitrarily small. This is
exactly the extended SCP1 class, including the finite-shell constructions
used by IM2 and KTP after choosing their common small-jump baseline.

Let mu_i(r) be the velocity law under I=i. Suppose for almost every r
in the read interval that

    Law(X_r | V_r=v,I=0)=Law(X_r | V_r=v,I=1)           (NHL1.2)

where both conditional populations are present. At velocities carried
by just one population, use its conditional spatial law as the common
version. Equivalently, for the mixture law,

    I is conditionally independent of X_r given V_r.   (NHL1.3)

This says that the FULL current phase contains no additional information
about I beyond its velocity. It does not require the phase law to be
a product, or X and V to be independent, or K to be position-independent.
It is required through the read interval, not only at its beginning.

## NHL2. One common projected scalar kernel

Disintegrate the mixture law in physical time and velocity, obtaining
a jointly measurable conditional law alpha_r(dx|v). Define

    Kbar(r,v,w)=integral K(r,x,v,w) alpha_r(dx|v).       (NHL2.1)

On unused source fibers choose any admissible value. This preserves
the evenness, stable bounds, and the SAME deterministic additive part b;
the residual remains zero below delta. By (NHL1.2), the same Kbar is
the conditional averaged kernel under either label.

Apply the original martingale problem to a smooth bounded test depending
only on velocity. The transport derivative is zero. Both marginal laws
therefore satisfy the SAME scalar forward equation

    d/dr integral phi(v) mu_i(r,dv)
       =integral Lbar_r phi(v) mu_i(r,dv).             (NHL2.2)

No claim is made that the original projected path V is Markov. For the
one-time law conclusion below it is enough to identify (NHL2.2).

The scalar equation has a unique probability evolution for every initial
measure in this finite-remainder class. Here is the relevant elementary
argument. Let P^b_(u,r) be the additive deterministic-time transition
family from b. The residual generator B_r has bounded B_b operator norm
at most `2 (Lambda-lambda) integral_(|w|>=delta)|w|^(-1-sigma)dw`.
Variation of constants gives

    mu(r)phi =mu(s)P^b_(s,r)phi
       +integral_s^r mu(u) B_u P^b_(u,r)phi du.        (NHL2.3)

This identity follows first with smooth bounded terminal tests by the
time-dependent additive backward test and localization, then with bounded
Borel tests by bounded-kernel iteration. Equivalently, it is the Dyson
expansion of the explicit additive-path/finite-proposal construction.
The expansion converges absolutely on each bounded time interval because
the residual total rate is finite. If two finite signed-measure evolutions
solve it with the same initial data, their total-variation difference
is bounded by this finite operator norm times its own time integral;
Gronwall makes it zero. Thus both original velocity marginals equal

    mu_i(s+t)=mu_i(s) Pbar_(s,s+t),                    (NHL2.4)

for ONE scalar transition family Pbar. Although its definition uses the
fixed mixture's spatial conditionals, after those have been fixed it is
an ordinary deterministic Borel time/velocity kernel in the SCP class.

## NHL3. Uniform loss of a fine velocity code

SCP supplies structural gamma in `(0,min(1,sigma))` and C, independent
of delta and all base oscillations, such that for any coupling pi of
the two written velocity laws,

    TV(mu_0(s+t),mu_1(s+t))
       <=min(1,C t^(-gamma/sigma)
                       integral |v-v'|^gamma pi(dv,dv')).             (NHL3.1)

Here TV is `sup_A |mu_0(A)-mu_1(A)|`. Integrate the scalar point-start
bound of SCP against pi; (NHL2.4) justifies using it despite the original
position dependence. If the written laws place equal masses in common
cells of diameter rho, a cellwise coupling gives

    TV(mu_0(s+t),mu_1(s+t))<=C(rho/t^(1/sigma))^gamma.   (NHL3.2)

More generally, suppose both populations had the same deterministic
velocity before an arbitrary kinetic write interval of duration tau_w.
The full even-kernel maximal estimate, integrated with exponent gamma,
gives a coupling through that original velocity with cost at most
`C tau_w^(gamma/sigma)`. Hence

    TV(mu_0(s+t),mu_1(s+t))
                   <=min(1,C(tau_w/t)^(gamma/sigma)).   (NHL3.3)

This is RRP1's write/read loss with a strictly broader coefficient scope:
position dependence is allowed, provided it stores no additional current
label information during the read stage.

If (NHL1.2) also holds at the terminal read time, the complete terminal
phase laws factor as `alpha_(s+t)(dx|v) mu_i(s+t,dv)`. Their TV distance
equals that of their velocity marginals: one inequality follows by the
common Markov lift alpha, and the reverse by projection onto V. Thus
for a balanced initial label every terminal FULL-PHASE decoder has error

    at least (1-TV(mu_0(s+t),mu_1(s+t)))/2.            (NHL3.4)

In particular a sufficiently long read relative to a very short write
has a fixed nonzero classification loss under this premise.

## NHL4. Exact relevance to an alternating X--V relay

An architecture may not evade scalar latch mixing merely by retaining
position dependence in its coefficient formula after announcing that
the label has been transferred entirely to V. If the transfer is literal
in the information sense (NHL1.3), its velocity marginals still use one
common scalar kernel and obey (NHL3.3). Successful long-lived storage
would have to retain or regenerate additional label information in the
conditional spatial distribution while the read proceeds.

The condition is exact. Small conditional mutual information or small
conditional-TV discrepancy has NOT been substituted into it. A direct
finite-activity perturbation estimate would pay a rate of order
delta^(-sigma), which is not uniform in the microscopic cutoff. Nor do
the original posterior-energy estimates currently establish (NHL1.3).

Consequently this does not exclude strongly correlated simultaneous
two-coordinate storage, the possibility left open by RRP3--4. It gives
a precise necessary information channel for that remaining mechanism,
not a complete per-cycle loss theorem or a solution of the target.
