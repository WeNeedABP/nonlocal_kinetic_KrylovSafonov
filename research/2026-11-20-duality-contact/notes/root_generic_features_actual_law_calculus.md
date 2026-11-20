# GAC35 — Generic features give calculus on a fixed actual kinetic law

20 November 2026. Author: `/root`.
**Auxiliary theorem; independent audit requested.**
The unrestricted target remains open.

The feature-selection mechanism is inherited from FNC35
`640b3bba2df20341e969bb3a0020dda7ae754bcf` and PFK35
`08adde14771b96c0d5b1f31801d25a60a533fb3a`. The complete PFK source
was read, as were LSP35 `8b6facc10880fe5961a009ff10333741f638b430`
and HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`.
The inspected current source indices contain no version of the
fixed-actual-carrier argument below.

The new point is the order of choices: the ORIGINAL law is fixed before
the independent feature parameters. Coordinatewise concavity then gives
unique kernels on its possibly singular occupation measure. A joint
Moreau envelope supplies sufficient phase regularity to pass the ordinary
smooth jump formula on THAT law, without assuming a phase density or
selecting a new martingale solution.

## 1. Fixed law, finite stage, and the variational family

Fix a finite classical stage, a finite time strip with buffers, and a
given kinetic semimartingale

    dX_t = epsilon_0 V_t dt,          epsilon_0 in {1,-1}.

Its velocity has no continuous martingale part and has the actual
predictable even jump compensator

    k_t(w) |w|^(-d-sigma) dw dt,
    lambda <= k_t(w)=k_t(-w) <= Lambda,       0<sigma<2.       (G1)

The usual symmetric truncation has zero velocity drift. A deterministic
original row k(t,Z_t,w) is the main application, but a given predictable
history-dependent row is also allowed. The law and the row are
INDEPENDENT of the auxiliary parameter eta below.

Use finite-stage original atom fields g(t,a) and ell_a(t,a), continuous
in phase and C1 in time on every active compact, with jointly continuous
time derivatives there. Let h(t,z) be a prescribed center field, also
independent of eta. For the self-target application h is the original
smooth plateau ell(t,z). It is C1 in time and position, C2 in velocity,
and its displayed derivatives are bounded on each finite-stage compact.

Choose smooth bounded phase features psi_m separating probability
measures on the eventual active compact, and positive weights c_m with

    sum_m c_m [
       ||psi_m||infty + ||grad psi_m||infty
       + ||D_v^2 psi_m||infty
       + ||v dot grad_x psi_m||infty ] <= 1.                  (G2)

One can use a countable dense collection of compact smooth tests with
sufficiently small positive weights. Put

    P_eta(a)=sum_m c_m eta_m psi_m(a),
    eta in [-2,2]^N,       pi=product Unif[-1,1].              (G3)

The series and its stated derivatives converge uniformly. Fix delta>0,
a phase regularization radius r>0, and kappa>0. Let Q_t be a smooth
positive definite transported matrix on the fixed strip. Set

    V_eta(t,z,b)
      =inf_(mu probability) {
         integral [g(t,a)+delta P_eta(a)] dmu(a)
         +(1/(2r)) |integral a dmu-z|_(Q_t)^2
         +(kappa/2)[integral ell_a(t,a)dmu-b]^2
                            }.                               (G4)

Here b is an independent scalar target, not a selected label.
The real application may subtract a known smooth transported phase
potential q^r(t,z) and add a constant. Write

    W_eta(t,z)=V_eta(t,z,h(t,z))-q^r(t,z).                      (G5)

Assume the infima relevant to a declared enlarged compact are attained,
and ALL minimizing measures are supported in one compact K_* there,
uniformly over eta. Their graph is locally compact under convergence
of the displayed variables. These are localization hypotheses:
HNU's recession argument, with the bounded feature correction included,
is one way to supply them. They are not obtained by dropping tiny
weights or by merely bounding their weighted mean distance.

For the stochastic passage below, also assume W_eta has a common
finite-stage global bound, or a common sub-sigma receiver-growth
majorant, and a uniform local velocity C1,1 bound on enlarged source
compacts. The bounded cutoff construction is the simplest instance.
The following sections prove that the joint Moreau formula supplies
the needed local phase regularity; global tails remain declared inputs.

## 2. Uniqueness on ANY parameter-independent carrier

Fix one point (t,z,b). As a function of eta, V_eta is concave in every
coordinate, because it is the infimum of functions affine in eta.
It is Lipschitz in coordinate m with constant
delta c_m ||psi_m||infty. At a point of differentiability in eta_m,
keeping any minimizing measure fixed and comparing both signs of a
parameter increment gives

    partial_(eta_m) V_eta
                    =delta c_m integral psi_m dmu             (G6)

for EVERY minimizing measure.

For each coordinate, one-dimensional concavity gives differentiability
for almost every value of that coordinate. Product Fubini and a
countable intersection show that, for pi-almost every eta at this
fixed point, all formulas G6 hold. The separating family then makes
every minimizing measure identical. Denote it by mu_eta(t,z,b).

Now let nu be ANY finite Borel measure on the space of (t,z,b), chosen
independently of eta. No absolute continuity of nu is assumed.
Applying Fubini once more yields

    the minimizer is unique for (nu tensor pi)-almost every point.
                                                                  (G7)

Local compactness and continuity of the objective give a Borel
minimizer graph; equivalently the moments in G6 and the continuous
injective moment embedding of P(K_*) give a measurable unique kernel.
Thus the exceptional set in G7 is measurable. A sigma-finite carrier
is covered by a countable union of finite restrictions.

In particular one may use the ACTUAL occupation carrier

    nu(A)=E integral_0^T
                   1_A(t,Z_t,h(t,Z_t)) 1_(live compact) dt.    (G8)

The original law and h are independent of eta, so G7 applies even if
this carrier is singular in every physical coordinate.

The same argument can simultaneously include the actual receiving
carriers on the finite mark annuli 1/n<|u|<n. For example their points
may be (t,Z_(t-)+(0,u),h(t,Z_(t-))) for a frozen target, or the same
post-jump phase with its prescribed post-jump target. Their original
jump compensator is independent of eta. Taking the countable union
of these carriers makes the needed pre- and post-center optimizers
unique almost everywhere without assigning a density to either
carrier. An original atom selected from the kernel may still depend
on eta; its original PDE is used pointwise, not through G7.

Because the quadratic terms in G4 fix only the mean phase and mean
label, a unique minimizing measure has at most 2d+2 atoms. To check
this, a measure with more than 2d+2 disjoint positive-mass pieces has
a nonzero signed perturbation preserving mass, all 2d phase means,
and the label mean. Both small signs are feasible and leave the
quadratic terms unchanged. The remaining cost is linear in the
measure. Optimality forces its signed variation to be zero, giving
two distinct optimizers, a contradiction. The linear generic
features do not add moment constraints to this support count.

## 3. Joint Moreau regularity and exact finite-stage bounds

For fixed t, the objective in G4 is jointly convex in (mu,z,b):
the atom integral is linear in mu, and the two quadratic terms are
convex functions of linear moments and (z,b). Partial minimization
therefore makes V_eta convex in (z,b).

On the other hand, after subtracting

    (1/(2r)) |z|_(Q_t)^2 + (kappa/2)b^2,

the same objective is affine in (z,b) for each fixed mu. Its infimum
is concave. Hence, in the distributional matrix order,

    0 <= D_(z,b)^2 V_eta <= diag(Q_t/r, kappa).                (G9)

This proves local C1,1 regularity in the whole (z,b) variable, including
the mixed derivatives, with a bound independent of second derivatives
of the original atom fields. It may depend on the finite r and kappa.
No claim uniform as r goes to zero or kappa to infinity is made.

Strict convexity of the quadratic terms also shows that all optimizers
have the same pair of moments

    y_eta=integral a dmu,       beta_eta=integral ell_a dmu.

The gradient formulas are

    grad_z V_eta = Q_t(z-y_eta)/r,
    partial_b V_eta = kappa(b-beta_eta).                       (G10)

These moments and gradients are continuous in all finite-stage
variables by the locally compact minimizing graph. A unique kernel is
not needed for G9--G10.

Composing with the prescribed smooth h in G5 gives continuous phase
first derivatives and locally bounded second velocity derivatives.
For example the phase chain has the terms V_zz, V_zb grad h,
V_bb grad h tensor grad h, and V_b D^2 h. Formula G9 and the finite
stage derivatives of h bound them wherever they are needed.
The time and position derivatives needed for the kinetic drift remain
locally bounded. The source constants may depend on these finite-stage
bounds at this calculus step; later research inequalities must track
their own uniform constants separately.

## 4. A genuine time derivative at a unique-kernel point

Fix eta and a point (t_0,z_0,b_0) where the optimizing measure is unique.
All nearby minimizing measures converge weakly to that measure: otherwise
local compactness would yield a different optimizer at the limiting
point. The time derivative of the objective for a FIXED measure is

    integral g_t dmu
      +(1/(2r)) (y-z)^T Q_t' (y-z)
      +kappa(beta-b) integral (ell_a)_t dmu,                  (G11)

with the obvious additional term if one elects to use time-dependent
features. Each term is continuous in the nearby variables and in the
weak measure on K_*. Consequently every nearby active objective time
slope converges to the same value in G11.

The two elementary competitor inequalities for a minimum give the
actual partial_t V_eta at the unique point, equal to G11. They also
show more than pointwise differentiability: upper and lower nearby
time difference quotients are trapped by the nearby active objective
slopes. Thus the distributional time derivative, which exists and is
locally bounded because the value is locally Lipschitz, approaches
G11 essentially uniformly in shrinking neighborhoods of this point.

After the smooth target composition, the actual time derivative of
W_eta is

    partial_t W_eta
       =partial_t V_eta+V_b partial_t h-partial_t q^r.         (G12)

Its mollified time derivatives converge to this value at every
unique-kernel point of G5. Phase derivatives converge there as well,
and in fact uniformly on compact sets for the continuous first phase
gradients. This is stronger than simply knowing that a time derivative
exists at Lebesgue-almost every phase point.

Let D_eta(t,z) denote the resulting kinetic material derivative
partial_t W_eta+epsilon_0 v dot grad_x W_eta on the unique-kernel set,
and assign any bounded measurable value on its complement. Equations
G7--G8 make that arbitrary complement invisible to actual occupation
on the product space.

## 5. Smooth-generator convergence requires no density

Mollify W_eta on a slightly larger source/time patch, using its declared
global bounded or sub-sigma receiver extension. Let W_(eta,n) be the
smooth functions. They converge locally uniformly, with a uniform
finite-stage velocity C1,1 bound on each enlarged source compact.

For the actual row in G1, write the paired operator

    L_(k_t) W(t,z)
       =(1/2) integral delta_w^2 W(t,z) k_t(w)nu(dw).

Its convergence under this mollification can be proved WITHOUT
convergence of the Hessian on the law:

* On |w|<rho, the common C1,1 bound makes the absolute contribution
  at most C rho^(2-sigma), uniformly in n, eta and the row.
* On rho<=|w|<=R, uniform convergence on the receiving compact gives
  convergence uniformly over all rows bounded by Lambda.
* On |w|>R, the common bounded or sub-sigma receiver majorant makes
  the tails uniformly small.

First let n grow at fixed rho,R, then let rho decrease and R grow.
This proves uniform convergence of the full paired generators on
the declared live source compacts. It uses sigma<2 and keeps EVERY
original receiving value. In particular it does not move the
merely measurable coefficient to a nearby source point.

At (actual occupation tensor pi)-almost every source, Section 4
also gives D W_(eta,n) -> D_eta. The derivatives have finite-stage
uniform bounds. Dominated convergence therefore applies along the
SAME actual law on the product probability space. No Lebesgue
occupation estimate is used at this step.

## 6. The actual-law Dynkin formula and source inequalities

Apply the ordinary smooth time-dependent jump formula to
W_(eta,n)(t,Z_t), with eta sampled independently of the original law.
Stop while the sending centers remain in the fixed compact and before
the buffered time boundary. If a large jump exits, the full post-jump
value is used.

The generator convergence and the actual-carrier time convergence
in Section 5 let the stopped drift integrals pass in L1. Terminal
values pass by uniform convergence on bounded receiver sets and the
same tail majorant. This proves, on the product space,

    E_pi E W_eta(tau,Z_tau) - E_pi E W_eta(0,Z_0)
        = E_pi E integral_0^tau
                 [D_eta(t,Z_t)+L_(k_t)W_eta(t,Z_t)]dt.         (G13)

The start can be any time inside the declared buffered strip.
No derivative trace at the initial instant is required.

The same passage applied to the smooth martingale increments shows
that the difference between the value process and its displayed
drift integral is a martingale on the product space. Localize first
if using a sub-sigma rather than bounded global majorant. Consequently
G13 has the usual conditional and bounded stopping-time forms.
By disintegration it holds for pi-almost every fixed eta on the
predeclared original law. This is a generic feature choice AFTER
fixing the law, not a change of that law.

In particular, if the independently derived variational calculation
proves at its unique-kernel sources

    D_eta+L_(k_t)W_eta <= A_eta-C_eta,       C_eta>=0,           (G14)

with the declared integrable source bound, then

    E W_eta(tau,Z_tau)
        +E integral_0^tau C_eta
       <=E W_eta(0,Z_0)+E integral_0^tau A_eta                 (G15)

for the same generic eta. Measurable positive costs and their full
original receiving tails can be retained by monotone truncation.
The lemma supplies the calculus needed to use G14; it does NOT
prove G14 or pay a coefficient mismatch in that inequality.

A finite or countable predeclared collection of original laws,
classical stages, time/source patches and receiver annuli is handled
by intersecting the corresponding full-pi-measure sets. Source and
feature estimates that are uniform for every eta remain uniform
after this choice. This does not manufacture a uniform parameter
derivative or a uniform phase Sobolev bound from Fubini.

## 7. Source cost of the generic feature and strict scope

The perturbation in G3 is LINEAR in the original atom measure.
At every original source and every admissible row, G2 gives

    |(D+L_k)(delta P_eta)| <= C delta.                        (G16)

The full tail is finite because the features are bounded and the
small marks use their bounded second velocity derivatives. A fixed
constant shift of size at most 2delta restores nonnegativity of the
atom obstacle when needed; this changes initial heights by the
explicit amount and changes no derivative or generator. The
one-atom identity retains the full literal feature receiver. It
has no new quadratic mean-label remainder.

The order of choices is load-bearing. If the actual law is selected
using eta, it is NOT independent of eta and G7 cannot be applied
to its changing occupation carrier without another argument.
Likewise the lemma does not identify a genuine contact image with
the actual center law, infer a density of that image, remove the
Moreau radius price, or make the composed label phase regular
independently of the original label.

The supported result is an all-order, same-law calculus mechanism
for the source-paid joint Moreau/feature construction, including
singular original occupation, true receiving jumps, and finite-stage
to-native limit ordering. No target Holder estimate is asserted.
