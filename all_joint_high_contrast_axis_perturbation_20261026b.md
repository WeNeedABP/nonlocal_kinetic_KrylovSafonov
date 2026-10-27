# All-joint high-contrast perturbation and an axis corrector

Date: 2026-10-27. Author/reconstruction: `/root/entropy_flux/tube_adjoint`.
Provenance: `/root/clock_hessian` had supplied an earlier tentative transport-
corrector suggestion to `/root`; following or in parallel with that suggestion,
`/root/entropy_flux` independently developed the present explicit corrector
and perturbation split. This author reconstructs the estimates, cutoff
uniformity, scaling, and axis scope. No exclusive priority is asserted.
Status: **proved perturbation and corrector bounds, with an off-axis barrier
corollary using the separately proved SBP core**. No stopping or no-go theorem
is supplied here, and no target conclusion is asserted.

## HAP1. Exact perturbation

Fix `0<sigma<2`, `m=1+sigma`, and `0<p<1`. For fixed `Y!=0`, let
`delta=|Y|^(1/m)<=1`. A signed C2 velocity slice F satisfies

    |F(v)|<=C0(delta+|v|)^(-p),
    |F'(v)|<=C0(delta+|v|)^(-p-1),
    sup_(|v-W|<=3/8)|F''(v)|<=C2,                 (HAP1.1)

at a source `3/4<=|W|<=5/4`, uniformly in delta. Let pi be ANY joint
Levy measure on `(u,w)`, allowing null coordinates, with nonzero marginals

    epsilon |u|^(-1-sigma)du,   |w|^(-1-sigma)dw.  (HAP1.2)

Use original coordinate compensation. The joint relative-velocity action
minus the single dominant `-w` action is exactly

    D_pi F(W)=int [F(W+u-w)-F(W-w)
                    -F'(W)u 1_(|u|<=1)] dpi.    (HAP1.3)

At fixed delta>0, both compensated generators exist by boundedness of
F, local Taylor bounds, and the finite marginal tails. Subtracting the
single generator using the exact w marginal gives HAP1.3. No joint
density, symmetry, independence, or alignment is assumed.

All estimates below remain uniform if the two marginals are cut off
symmetrically below arbitrary coordinate thresholds. The subtracted
single generator then uses that same truncated dominant marginal.
This includes coordinatewise pushforwards with null-null mass removed.

## HAP2. The three-region proof

For `0<r<=1/8`,

    |D_pi F(W)|<=C[epsilon r^(-sigma)delta^(-p)
       +sqrt(epsilon)r^(1-sigma/2)+epsilon r^(2-sigma)
       +r delta^(-p)+r^(1-p)+r].                  (HAP2.1)

Constants depend only on sigma,p,C0,C2 and the fixed source ranges.

On `|u|>r`, the compensator integrates to zero exactly by the even u
marginal on the finite annulus `r<|u|<=1`. The two F-values are bounded
by `C delta^(-p)` and the marginal tail has mass at most
`C epsilon r^(-sigma)`. This gives the first term. The absolute
compensator integral is also bounded by that term, since
`|u|1_(|u|<=1)<=1` and `delta^(-p)>=1`.

On `|u|<=r,|w|<=1/4`, all intervening velocity arguments are within
3/8 of W. Taylor's formula gives

    |F(W+u-w)-F(W-w)-F'(W)u|<=C(|u||w|+u^2).

Cauchy--Schwarz with the two coordinate marginal second moments bounds
the first integral by `C sqrt(epsilon)r^(1-sigma/2)`; the second is at
most `C epsilon r^(2-sigma)`. This remains true for singular joint laws.

On `|u|<=r,|w|>1/4`, put
`osc_r F(v)=sup_(|h|<=r)|F(v+h)-F(v)|`. The dominant w density on this
region is bounded, so the raw difference costs at most
`C int_R osc_r F(v)dv`, after `v=W-w`. For `|v|<=2r` use the value
bound to get `C r delta^(-p)`. For `|v|>2r` use the derivative bound:

    osc_r F(v)<=C r(delta+|v|/2)^(-p-1).

Its integral is at most `C r(delta+r)^(-p)<=C r^(1-p)`.
The remaining compensator is at most
`C r int_(|w|>1/4)|w|^(-1-sigma)dw<=C r` because F'(W) is uniformly
bounded. This proves HAP2.1 and absolute integrability of its combined
integrand. Each moment/tail bound and the finite-annulus cancellation
survives symmetric truncation, proving the asserted cutoff uniformity.

## HAP3. High-contrast choice of scale

For `0<epsilon<=8^(-m)` choose `r=epsilon^(1/m)`. Exactly,

    epsilon r^(-sigma)=r,
    sqrt(epsilon)r^(1-sigma/2)=r^(3/2),
    epsilon r^(2-sigma)=r^3.

Thus, since `r<=1` and `delta<=1`,

    |D_pi F(W)|<=C[r delta^(-p)+r^(1-p)].          (HAP3.1)

This is an absolute bound and applies to signed slices. The delta-singular
term is retained; it is not a uniform small perturbation on its own.

## HAP4. Corrector, sign, and the single-generator bound

Let chi be nonnegative smooth, one on `[0,1]`, and zero on `[2,infinity)`.
Put `beta=1-p/m` and, for nonzero Y,W,

    Q(Y,W)=-sgn(W)sgn(Y)|W|^(-m)|Y|^beta
                             chi(|Y|/|W|^m).      (HAP4.1)

Set Q=0 when either coordinate is zero; its value at the joint origin
is immaterial here. It has kinetic degree -p. With `delta=|Y|^(1/m)`,

    Q(Y,v)=sgn(Y)delta^(-p)q(v/delta),
    q(z)=-sgn(z)|z|^(-m)chi(|z|^(-m)).            (HAP4.2)

The smooth q vanishes near zero and has derivative bounds
`q^(j)(z)=O(|z|^(-m-j))` at infinity for j=0,1,2. Hence Q obeys HAP1.1,
including the uniform source Hessian bound. It is C2 in W with locally
continuous W derivatives off the joint origin, including at Y=0,W!=0,
where those derivatives tend to zero like `delta^(m-p)`.

Let `rho=delta+|W|` and let `L_nu` have density `|w|^(-1-sigma)`.
Then

    sup_(rho=1)|L_nu Q|<=C_Q,                     (HAP4.3)

uniformly also for symmetrically truncated versions of L_nu. Indeed,

    int_R |Q(Y,v)|dv=delta^(1-p) int_R|q(z)|dz<=C. (HAP4.4)

The q integral is finite since m>1, and the factor is bounded since
p<1. At delta=0 the slice is zero. On the normalized sphere, local W
Hessians are uniformly bounded on a fixed source neighborhood away
from the joint origin, by homogeneity and continuity. Taylor controls
`|w|<=1/4`. On `|w|>1/4`, its bounded density and HAP4.4 control the
receiving value; the source term is bounded and the symmetric finite
compensator cancels. This proves HAP4.3, including cutoff uniformity.

Where `|Y|/|W|^m<=1` and Y!=0,

    W Q_Y=-beta |W|^(-sigma)|Y|^(-p/m)
          =-beta |W|^(-sigma)delta^(-p).           (HAP4.5)

This Q is favorable for `+W partial_Y`. For actual backward transport
`-W partial_Y`, use -Q. In general, for transport `b W partial_Y`,
`b in{-1,+1}`, set `Q_b=b Q`; then `b W partial_Y Q_b` is HAP4.5.

## HAP5. Exact conditional off-axis absorption

First state the core premises explicitly. Suppose P is kinetically
homogeneous of degree -p, positive and comparable to `rho^(-p)`, continuous
off the origin, C2 in W with locally continuous derivatives there, and
differentiable in Y when Y!=0. Assume its slice value/first derivative
bounds are HAP1.1 and, on `rho=1,Y!=0`,

    (b W partial_Y+L_nu)P<=-c0<0.                 (HAP5.1)

Then there are constants K and `epsilon_*>0` such that, for every
`0<epsilon<=epsilon_*`, `r=epsilon^(1/m)`, the positive comparable
function

    G_epsilon=P+K r Q_b

satisfies, for EVERY joint law with marginals HAP1.2,

    A_pi G_epsilon<=-(c0/2)rho^(-p-sigma),
                                         whenever Y!=0.   (HAP5.2)

The operator uses transport `b W partial_Y` and original coordinate
compensation. No stopping conclusion is part of this assertion.

Normalize rho=1. On `delta<=1/4`, the source has `3/4<=|W|<=1` and
chi=1, so HAP3 and HAP4 yield

    A_pi G_epsilon
      <=-c0+[C_P-K beta+K C_Q r]r delta^(-p)
            +C_P r^(1-p)+K C_Q r+K C_Q r^(2-p).   (HAP5.3)

Choose K large compared with `C_P/beta`, then r small enough that the
bracket is negative and the other errors are at most c0/2. The latter
errors tend to zero precisely because p<1. On `delta>=1/4`, all local
source velocity arguments remain in a fixed kinetic compact set away
from zero, even if W=0. The proof of HAP2 applies there with uniform
local derivative bounds and no small delta singularity. Both jump
perturbations are `O(r^(1-p))`; the complete transport/single-generator
action of Q_b is bounded there. Smaller r pays this region too.
The comparison `|Q_b|<=C rho^(-p)` preserves positivity for small r.
Kinetic dilation of the joint law gives HAP5.2 at all radii, since
transport and stable actions both have degree `-p-sigma`.

For cutoff marginals, use their matching single generator. On the unit
sphere, replacing `L_nu P` by its cutoff changes it by
`O(eta^(2-sigma))`, uniformly by the local W Hessian bound. Thus a small
additional cutoff retains the conclusion with c0/4 instead of c0/2.
At radius rho the small parameter is `eta/rho`. This is pointwise
consistency, not an assertion about a coupled-process limit.

## HAP6. The now available additive core and normalization

The source `stable_backward_kernel_singular_potential_20261026b.md`
(SBP, frozen `8f5091c0cf6fe1454668449e820cfa21495e4311`) was read in full.
It supplies the core premises for every `0<p<min(1,sigma)`, from its
weighted backward heat-kernel potential. SBP and its external heat-kernel
input are used here as separate proved inputs, not re-audited in this file.

SBP normalizes the velocity generator as `D_sigma=c_sigma L_nu`.
If its core and source are P_c,phi_c for
`W partial_Y+c_sigma L_nu`, define for the current convention

    P_b(Y,W)=P_c(b Y/c_sigma,W).

Then exactly

    (b W partial_Y+L_nu)P_b
                  =-phi_c(b Y/c_sigma,W)/c_sigma.

The positive comparison, homogeneity, and derivative bounds survive
this fixed linear change. Thus HAP5 supplies a positive degree -p
OFF-AXIS barrier against all joint couplings for sufficiently small
epsilon at every fixed stable order. This is an auxiliary all-joint
generator conclusion, not yet a polarity, no-cost, or Holder theorem.

## HAP7. Axis obligations are real

Q is not C1 in Y across Y=0,W!=0: its Y derivative is of order
`|Y|^(-p/m)`. The exponent is less than one, but local integrability
alone is not a stochastic chain rule. A later stopped-path argument
must justify this cusp by regularization, localization, or a proved
finite-variation chain rule together with jump integrability.

Nor can HAP5.2 be asserted as a finite pointwise all-joint inequality
on Y=0. For W!=0, choose a finite positive measure on the graph
`(u,w)=(u,u+W)`, dominated by both translated marginal densities on
a compact u interval avoiding zero and -W. Add independent one-coordinate
jumps for the two residual marginals. This is an admissible joint law,
but its graph component lands at relative velocity zero with positive
intensity. At Y=0 that is the joint origin, where a positive
`rho^(-p)` core is singular. Its joint jump action can therefore be
infinite even though the single stable receiving integral is finite
for p<1.

The proposed stopping argument may use zero physical time on Y=0
away from the joint origin and nonjump/predictable crossings, but those
claims require separate proof. This file establishes only the stated
uniform perturbation, corrector, and OFF-AXIS generator interface.
