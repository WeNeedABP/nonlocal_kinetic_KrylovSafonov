# Concave-power absorption for finite reset controls

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary calculation, self-checked; independent review pending.
This is an analytic rederivation of finite-control color transfer, with
a retained dissipation term. It is not a new likelihood principle and
does not close the spatial comparison.

Provenance checked completely: ECT
`evenized_solution_color_transform_20261026.md`, blob
`5dc89bc0695f0fa4c17f3b6734b149e3acc873c1`; NRE
`noise_occupation_relative_entropy_bridge_20261026.md`, blob
`782e51dba195d6c51f2967ebd54f087d2804187f`; and the older single-reset
note `single_reset_entropy_transfer_20261025c.md`, blob
`f2782d2082174433c74d4e4fdb1929b94e0d34d4`.
The finite-rate changed law below is admitted through the existing
compatible original-channel likelihood construction. The new calculation
uses the PDE directly under that law to retain original dissipation.

## CPR1. Scalar inequality with its exact constant

Fix 0<p<1, a,b>0, and set

    D_p(a,b)=a^p+p a^(p-1)(b-a)-b^p>=0.

Let c>0 and gamma>=0. Direct scalar maximization gives

    gamma(b^p-a^p) <= (c/2)D_p(a,b)+A_gamma a^p,          (CPR1.1)

where

    A_gamma=[c(1-p)/2]
       [(1+2gamma/c)^(1/(1-p))-1-(2gamma/c)/(1-p)].       (CPR1.2)

Indeed divide by a^p and put z=b/a. The left side minus the defect term
is (gamma+c/2)z^p-(cp/2)z-gamma-c(1-p)/2. Its maximum over z>=0 is
exactly CPR1.2. The constant is nonnegative by convexity. For p=1/2,
A_gamma=gamma^2/c exactly. For general fixed p it is O_p(gamma^2/c)
when gamma/c is small and O_p(c^(-p/(1-p))gamma^(1/(1-p))) when large.

## CPR2. Original equation plus added resets

Let 0<=f<=1 be the actual classical solution color along an admitted
original stopped law, with original spacetime generator G satisfying

    Gf=b_f, |b_f|<=eta.

The bound eta includes any actual individual approximation consistency
error. Stop within a compact velocity set and retain all terminal values.
Let H_s(u) be a predictable probability density with fixed bounded
support and a fixed essential upper bound. Suppose the ORIGINAL kernel
on the admitted states satisfies

    K_s(v,u)>=c H_s(u)                               (CPR2.1)

for one c>0. The original stable lower bound supplies this on compact
source/mark ranges. Add the finite reset kernel
j_s(v,u)=gamma_s H_s(u), 0<=gamma_s<=gamma, keeping all original jumps.
Its law Q has generator G+Q_j, with

    Q_j phi=gamma_s int H_s(u)[phi(u)-phi(v)]du.

This added kernel need not be increment-even. No fixed-original-class
claim is made for the TOTAL controlled kernel. Its actual existence and
Q absolute continuity relative to the original law follow from the
existing compatible finite-rate likelihood construction: j/K<=gamma/c
and int j^2/K<=gamma^2/c per unit time. The latter gives the usual finite
L2 criterion. Thus original occupation-null sets remain null and the
essential source bound remains valid. The proof does not infer such a
law merely from a formal generator.

For epsilon>0 put a=f+epsilon and g=a^p-epsilon^p. The original chain
rule is exact:

    Gg=p a^(p-1)b_f-D_K,
    D_K=int D_p(f(v)+epsilon,f(u)+epsilon)K(v,u)du.

Apply CPR1.1 inside the reset average and use CPR2.1. Since A_gamma is
increasing in gamma,

    (G+Q_j)g
      <=-(1/2)D_K+A_gamma g
                    +A_gamma epsilon^p+p epsilon^(p-1)eta. (CPR2.2)

Every microscopic original jump appears in D_K. The lower bound

    D_p(a,b)>=c_p(b-a)^2 for 0<a,b<=2                  (CPR2.3)

follows by integrating the second derivative p(1-p)z^(p-2). Hence
D_K>=c_p Gamma_K(f) when 0<epsilon<=1.

## CPR3. Controlled near-color and energy bounds

For a probability initial law let B=E f(initial), let tau<=T be the
retained common stop, and set delta=B+eta T in (0,1]. Choose epsilon=delta.
Concavity gives E g(initial)<=E f(initial)^p<=B^p. Integrating CPR2.2
with the factor exp(-A_gamma r) and using g>=0 yields

    E_Q exp(-A_gamma tau)g_tau
       +(1/2)E_Q int_0^tau exp(-A_gamma r)D_K dr
                         <=C_p delta^p.             (CPR3.1)

The source term is bounded by p epsilon^(p-1)eta T<=p delta^p, and the
constant epsilon term by epsilon^p. The formula also holds when
A_gamma=0, with the evident limiting interpretation.

Since f^p<=g+epsilon^p and f<=f^p on [0,1], it follows that

    E_Q f_tau +E_Q int_0^tau Gamma_K(f)dr
                    <=C_p exp(A_gamma T)delta^p.     (CPR3.2)

Furthermore j<= (gamma/c)K, so the TOTAL controlled color energy obeys

    E_Q int_0^tau Gamma_(K+j)(f)dr
             <=C_p(1+gamma/c)exp(A_gamma T)delta^p.  (CPR3.3)

The high-color version uses 1-f. These are energy estimates under the
actual controlled law, derived from the PDE and concavity; they do not
silently transfer an unbounded original Gamma variable by entropy.

For each epsilon>0 the regularized observable is classical. The bounds
may first be localized using the individual compact derivative bounds;
nonnegativity of the dissipation then removes that localization. In the
case delta=0 one may instead send the color regularization epsilon to
zero after the same calculation with B=eta=0.

## CPR4. Precise scope and comparison with prior controls

For p=1/2 the exp(gamma^2 T/c) factor is the same scale as the familiar
L2 likelihood transfer. General p gives the corresponding Holder/Renyi
tradeoff. Thus CPR should not be advertised as overcoming the existing
finite-control cost. Its useful explicit form is the absorbed original
dissipation in CPR2.2 and the resulting controlled Gamma bound for a
general finite reset rate, including arbitrarily many Poisson tags.

The premise CPR2.1 holds for a full admissible original kernel. A receiver
cutoff which DELETES |u-v|<=epsilon_velocity does not satisfy it against
a full H when H charges that ball. One must use an admitted full-floor
approximation or retain the individual omitted-jump consistency/error
terms explicitly. No deleted cutoff is silently treated as full lower
ellipticity here.

At fixed gamma the controlled small-color bounds vanish with delta.
They can accommodate some growing gamma, but no positive overlap or
uniform spatial density for the controlled law follows. Infinite-rate
renewal, exact spatial matching, and a useful h=0 copied-clock limit
remain unproved. The original target is unresolved.
