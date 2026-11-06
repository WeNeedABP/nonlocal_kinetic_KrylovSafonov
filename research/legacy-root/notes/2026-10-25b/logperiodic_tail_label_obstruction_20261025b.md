# A shared tail-map label need not have a finite logarithmic scale budget

Date: 2026-10-25. Author: `/root`. Status: complete auxiliary calculation,
self-checked; separate review requested. This tests one possible shortcut
in the new Brownian clock lift. It does not refute that representation,
its inverse-spread estimates, projected occupation, or the target.

## LTL1. One admissible map with oscillations at every scale

Fix 0<epsilon<1, omega>0 and 0<sigma<2. For z!=0 put

    g(z)=1+epsilon cos(omega log|z|),
    T(z)=integral_0^z g(u)du.

Assign any value to g(0) within [1-epsilon,1+epsilon]. The function T is
odd, absolutely continuous, strictly increasing, and bi-Lipschitz with
constants 1-epsilon and 1+epsilon. For z>0 direct integration gives

    T(z)=z[1+epsilon/(1+omega^2)
                    (cos(omega log z)+omega sin(omega log z))].

The same displayed expression with log|z| applies for z<0. In particular
T'(z)=g(z) almost everywhere and no derivative at zero is required.

Push the scalar symmetric stable measure c_sigma |z|^(-1-sigma)dz
through T. At w=T(z), its density is

    K(w)=c_sigma |z|^(-1-sigma)/g(z).

It is even and satisfies, for w!=0,

    c_sigma (1-epsilon)^(1+sigma)/(1+epsilon)
       <= |w|^(1+sigma) K(w)
       <= c_sigma (1+epsilon)^(1+sigma)/(1-epsilon).

These are one fixed admissible ellipticity tuple. This is even an additive
kernel, so no claim of irregular solutions follows from this example.
The odd tail map of this kernel relative to the reference stable measure
is exactly T, by change of variables in its upper-tail integral.

## LTL2. Uniform label variance at every Gaussian clock size

Let G be standard normal and q>0. Then

    g(sqrt(q)G)=1+epsilon cos(theta_q+Z),
    theta_q=(omega/2)log q,             Z=omega log|G|.

The variable Z has a strictly positive continuous density on the entire
real line. For every theta the function cos(theta+Z) is nonconstant with
positive probability, so its variance is positive. That variance is a
continuous 2pi-periodic function of theta. Compactness therefore gives
a positive constant c_omega, independent of q, such that

    c_omega epsilon^2 <= Var[g(sqrt(q)G)] <= epsilon^2. (LTL2)

This argument is quantitative if desired. Reduce theta to [0,2pi]; use
the intervals of radius pi/6 centered at -theta and pi-theta. The cosine
is at least sqrt(3)/2 on the first and at most -sqrt(3)/2 on the second.
Their probabilities have a common positive lower bound from the minimum
of the Z density on the fixed compact interval [-13pi/6,7pi/6]. Using
Var Y=(1/2)E(Y-Y')^2 gives a uniform positive lower bound. The intervals
are disjoint, and the two ordered pair events cancel the factor 1/2.

## LTL3. Exact Brownian information cost

Let B_r be standard Brownian motion starting at zero. For one fixed q,
the bounded martingale

    M_r^(q)=E[g(B_q)|F_r]=P_(q-r)g(B_r),   0<=r<q,

has the heat representation and Ito differential

    dM_r^(q)=partial_z P_(q-r)g(B_r) dB_r.

Apply Ito isometry first up to q-eta. The bounded martingale converges
in L2 to g(B_q) as eta decreases to zero. Monotone convergence in the
quadratic variation therefore proves

    integral_0^q E|partial_z P_(q-r)g(B_r)|^2 dr
          =Var[g(B_q)] >=c_omega epsilon^2.         (LTL3)

This is the actual volatility label appearing when the tail map T is
interpolated by its Brownian heat martingale: its volatility is
P_(q-r)T'(B_r)=M_r^(q). Squaring that volatility to obtain a diffusion
coefficient does not remove the oscillations. Since M lies in the fixed
positive interval [1-epsilon,1+epsilon], the chain rule shows that the
corresponding integrated squared spatial derivative of M^2 is bounded
above and below by positive structural multiples of the quantity in
(LTL3). No claim is made that M^2 itself is a martingale.

In particular, if q_j=2^(-2j), then for every J,

    sum_(j=1)^J integral_0^(q_j)
          E|partial_z P_(q_j-r)g(B_r)|^2 dr
       >=c_omega epsilon^2 J.

Also the same information cost integrated with dq/q over (delta,1)
is at least c_omega epsilon^2 log(1/delta). All these labels arise from
one bounded positive derivative T', not independently chosen shell data.

## Exact implication and remaining route

REFUTED: boundedness and cross-scale sharing of T' alone imply a uniformly
summable, unweighted logarithmic-q Brownian label-information budget.

NOT REFUTED: bounds with the actual stable Palm weights, a compensating
physical-time derivative, spatial posterior smoothing, or the additional
conditional-law structure of the clock lift. A successful argument must
retain one of those mechanisms. It cannot replace the integrated label
charge by the range of T' without a valid identity. The example is a
coefficient-information obstruction, not a target counterexample.
