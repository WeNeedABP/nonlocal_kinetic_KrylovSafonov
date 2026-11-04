# Zero-source fixed-buffer calibration for contact-path compression

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: HMC. Status: explicit auxiliary calibration; independent
audit requested. Valid for every fixed `0<sigma<2`, in dimension one.

There are smooth bounded target-class fields with ZERO original source,
one fixed future buffer, one fixed comparable even row class, and
O(rho) full curvature budgets, whose quadratic-envelope contact-path
occupations converge to measures with a positive singular component.
The potential and its exact gradient relation are retained.

This rules out an UPPER-density or uniform-integrability inference
from NET's one-color budgets alone. It does **not** rule out lower
coverage or overlap: the limiting law constructed below also contains
an explicit positive Lebesgue component. In particular it is not a
counterexample to the original Holder theorem or to a sharp two-anchor
research gate.

Inputs for comparison: NET, `core_near_extremal_transport_envelope.md`;
the older SMC calibration
`../2026-11-02-window/direct_paid_residual_singular_maximizer_calibration.md`,
blob `e2c47c9d5c20e01b4f19b3b850d5cffc5caeded4`, has the opposite
winner-map orientation and a prescribed bounded source. HMC uses a
positive original generator to eliminate its source exactly.

## HMC1. A bounded potential with a Cantor second derivative

Choose `max(0,sigma-1)<theta<1`. On the interval `[a,d]=[1/4,1/2]`
construct the two-branch Cantor probability measure with contraction
`r=2^(-1/theta)<1/2`, and let C be its continuous distribution function,
extended by zero on the left and one on the right. Its support K is
null, while C is theta-Holder. Indeed a scale-r^j interval meets only
a bounded number of level-j construction intervals, each of mass
`2^(-j)=(r^j)^theta`. This proves the required uniform Holder estimate.

Let zeta be a nonnegative smooth cutoff on `[0,infinity)`, equal to
one below 2 and zero above 3. Define the even bounded function

`S(v)=int_0^|v| C(u)zeta(u)du`.

It is nonnegative and nondecreasing in |v|, belongs to C^(1,theta),
and on `0<v<2` has derivative C(v). In particular its distributional
second derivative on that interval is exactly the Cantor measure.

Choose an even bounded nonnegative smooth q, nondecreasing in |v|,
with `q(v)=v^2` for |v|<=2 and constant for |v|>=3. For example
integrate the nonnegative smooth derivative `2r chi(r)` on r>=0,
where chi is one below 2 and zero above 3. Fix kappa>0 and put

`psi_R(v)=R^2 q(v/R)+kappa S(v)`, `R>=2`.                (HMC1)

This is bounded, nonnegative, even, nondecreasing in |v|, and convex
on [-2,2]. On the positive part of that interval,

`psi_R'(v)=2v+kappa C(v)`.                              (HMC2)

Its C^(1,theta) norm is finite. Because `1+theta>sigma`, its absolute
paired stable curvature is bounded uniformly in its velocity center:

`sup_v int |delta_w^2 psi_R(v)| |w|^(-1-sigma)dw<infinity`. (HMC3)

The small marks use `|delta^2 psi_R|<=C|w|^(1+theta)` and the large
marks use boundedness. All constants below may depend on the fixed R.

## HMC2. Uniform positivity of the original generator on the source ball

Write `L0 f=(1/2)int delta_w^2 f |w|^(-1-sigma)dw`.
The same domination proves continuity of L0 S. Smooth bounded q also
has continuous L0 q, and

`ell0=(L0 q)(0)>0`

because q is nonnegative, vanishes at zero, and is not constant.
Scaling gives

`L0 psi_R(v)=R^(2-sigma)(L0 q)(v/R)+kappa(L0 S)(v)`.

Choose R sufficiently large that, on |v|<=2, the first factor differs
from `c0:=ell0 R^(2-sigma)` by at most c0/8 and the second factor has
absolute value at most c0/8. This is possible because sigma<2. Then

`(3/4)c0 <= L0 psi_R(v) <= (5/4)c0`, `|v|<=2`.           (HMC4)

Let eta_h be an even nonnegative smooth unimodal unit mollifier of
support [-h,h], and choose h_n down to zero with h_n<1/4. Set

`psi_n=psi_R*eta_(h_n)-(psi_R*eta_(h_n))(0)`.

Convolution of even radially nonincreasing functions is radially
nonincreasing, as follows by the layer-cake representation using
interval intersections. Applying this to `sup psi_R-psi_R` shows
that psi_n remains nonnegative with minimum zero at v=0. It is
bounded by a fixed P and is convex on [-3/2,3/2]. Moreover

`psi_n -> psi_R` in C^1 uniformly, with uniform C^(1,theta) bounds.

Stable pairing commutes with this convolution by the bound in HMC3.
Thus HMC4 holds for L0 psi_n on |v|<=3/2. Define

`a_n(v)=c0/(L0 psi_n(v))` on |v|<=1,

and extend it smoothly to the constant one outside |v|<3/2 by a
cutoff supported where the denominator remains positive. It obeys

`1/2 <= a_n(v) <= 2`                                   (HMC5)

for every n and v. The original kernel
`a_n(v)|w|^(-1-sigma)` is increment-even and has one fixed ellipticity
tuple. No source-receiver symmetry is needed.

## HMC3. Exact homogeneous classical fields and their budgets

For any small amplitude rho>0 set, on the fixed time buffer 0<=t<=2,

`W_(rho,n)(t,x,v)=1-rho psi_n(v)+rho c0 t`.               (HMC6)

These fields are bounded and smooth on all receiving velocities, and
on |v|<=1 they satisfy the native backward equation exactly:

`T W_(rho,n)+L_(a_n) W_(rho,n)=rho c0-rho a_n L0 psi_n=0`. (HMC7)

A reversal of time gives a classical solution of the original forward
target equation with h=0. The actual kernel bounds in HMC5 do not
depend on rho or n. The time interval [0,1] has the fixed extra buffer
[1,2], so there is no shrinking-endpoint contamination.

The global maximum is `M(t)=1+rho c0 t`, attained at v=0, and
`M(t)-W_(rho,n)=rho psi_n<=rho P`. The uniform full curvature bound is

`sup_(t,x,v) int |delta_w^2 W_(rho,n)|nu(dw)<=C rho`.       (HMC8)

Fix once and for all a sufficiently large b, larger than
`4(1+kappa+P+c0)`, and set the envelope coefficient `B=rho b`.
For H=1, NET's upper budget can be taken as `mathcal A=rho b`, so
its prescription B=mathcal A H^(-2/sigma) is respected. Initial
deficits, maximum growth and integrated full curvature are all
bounded by structural multiples of rho.

## HMC4. Exact winner maps and the limiting singular component

Maximizing `W_(rho,n)-B(v-c)^2` is equivalent to minimizing

`psi_n(v)+b(v-c)^2`.

For centers in the compact interval used below, a competitor v=c
has value at most P. The choice of b excludes all |v|>=3/2. Inside
that interval the objective is strictly convex. It has one smooth
global minimizer beta_n(c), with exact inverse relation

`c=Psi_n(v):=v+psi_n'(v)/(2b)`.                          (HMC9)

On `[a,d]` the limiting inverse is

`Psi(v)=(1+1/b)v+(kappa/(2b))C(v)`.                      (HMC10)

This is a strictly increasing continuous homeomorphism onto
`I=[Psi(a),Psi(d)]`, and I lies in the original source velocity ball
for the chosen b. The inverse maps beta_n converge uniformly on I
to beta=Psi^(-1). Their winning velocities lie inside |v|<1 for all
sufficiently large n.

Push unnormalized Lebesgue measure dc on I through beta. The resulting
measure on [a,d] is exactly the Stieltjes measure of Psi:

`beta_#(1_I dc)=(1+1/b)1_[a,d] dv+(kappa/(2b)) mu_K`.     (HMC11)

One can check this first on intervals, where both sides give the
increment of Psi, and then extend by uniqueness of finite measures.
The singular mass is kappa/(2b)>0. This blocks uniform upper Lq
bounds, q>1, and uniform absolute-continuity moduli for the smooth
winner populations. It does NOT block a lower Lebesgue bound: HMC11
contains an explicit positive one on the covered interval.

Because this unconfined envelope is independent of x and affine in
t, its selected NET paths are simply

`x_n(t,c)=t beta_n(c)`, `x_n(0,c)=0`.                     (HMC12)

They remain inside the source x ball for 0<=t<=1. Uniform convergence
of beta_n gives uniform convergence to x(t,c)=t beta(c). The limiting
spatial-time path occupation on 1/2<=t<=1 has positive mass on

`E={(t,x):1/2<=t<=1, x/t in K}`.

Each spatial slice tK is null, so E has zero spacetime Lebesgue measure.
Its limiting occupation mass is kappa/(4b)>0. Consequently the
smooth selected-path populations cannot have a uniform upper-density
or uniform-integrability estimate solely from the displayed budgets.

## HMC5. Retaining NET's literal confinement

This conclusion is unchanged if the exact confined NET field is
required. Choose a sequence of amplitudes rho_n>0 and numbers
zeta_n down to zero, and replace W by

`F_n=W_(rho_n,n)-rho_n zeta_n Psi_conf(t,x,v)`,

where Psi_conf is NED's transport-invariant confinement. Its original
source is bounded by `C rho_n zeta_n`, and its full absolute curvature
is still bounded by C rho_n. The exact global maximum is
`1+rho_n c0 t-rho_n zeta_n`. The same choice B=rho_n b satisfies
NET's budget after n is large.

On the fixed compact where the paths and winners lie, the normalized
minimization objective is

`psi_n(v)+b(v-c)^2+zeta_n Psi_conf(t,x,v)`.

It remains strictly convex there and its unique minimizer converges
uniformly in (t,x,c) to beta(c); outside that compact the quadratic
penalty excludes winners. The smooth selected path equation therefore
gives `x_n(t,c)->t beta(c)` uniformly. The same singular limiting
occupation follows. This is an exact common-potential construction,
not an arbitrary drift substituted for the envelope gradient.

## HMC6. The target premise that is absent

As rho tends to zero these fields have same-time oscillation at most
rho P. They cannot retain a low anchor of value zero and a high anchor
of value one at a fixed normalized separation. They are therefore not
the sharp native failure profiles in NCI/AHB. Their local homogeneous
equation also is not asserted on expanding velocity domains at fixed
normalization. Those missing premises must not be supplied by a
summary or by dividing away rho while keeping the old small budgets.

HMC establishes only that original-source cancellation, a fixed future
buffer, the true envelope gradient, and NET's one-color height/curvature
bounds do not imply an UPPER regularity estimate for the parameter-path
law. A lower common component for the high and low path families remains
a possible route: NET's receiving deficit depends on (t,x), so such a
component would transfer both integrated errors to the same positions.
The singular extra mass in HMC11 is compatible with that weaker goal.
