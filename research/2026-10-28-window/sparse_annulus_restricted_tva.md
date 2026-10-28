# Restricted classical approximation and one-band Liouville

Date: 2026-10-28. Author: `/root`.
Status: complete candidate with the class-preservation interfaces explicit;
independent audit requested. This is an auxiliary proper-class result,
not a resolution of the unrestricted problem.

## SBA1. Class, conventions, and statement

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, a0 in [lambda,Lambda], and an
increment annulus E={r_-<|w|<r_+}, where 0<r_-<r_+<infinity. The empty
set is also allowed. Let nu(dw)=|w|^(-d-sigma)dw, T=partial_t+v.grad_x,
and delta_w u=u(v+w)+u(v-w)-2u(v). Use the PHYSICAL normalization

    L_k u=(1/2) integral delta_w u k(z,w) nu(dw).

The allowed kernels satisfy lambda<=k<=Lambda, k(z,w)=k(z,-w), and
k(z,w)=a0 for w outside E, at every base. Define the restricted extremals

    M_E^+u=(a0/2) integral_(E^c) delta_w u nu
             +(1/2) integral_E [Lambda(delta_w u)^+
                                  -lambda(delta_w u)^-] nu,
    M_E^-u=(a0/2) integral_(E^c) delta_w u nu
             +(1/2) integral_E [lambda(delta_w u)^+
                                  -Lambda(delta_w u)^-] nu.       (SBA1.1)

All viscosity statements use the inherited patched-test definition.
Suppose u is bounded and continuous on an open time/space strip with
ALL receiving velocities, and satisfies

    M_E^-u-H <= Tu <= M_E^+u+H                              (SBA1.2)

on an open phase region, H>=0. On each compact product cylinder with a
slightly larger product neighborhood inside that region and time strip,
there are classical approximants w_n converging locally uniformly to u,
with ||w_n||_infinity<=||u||_infinity+o(1), satisfying

    Tw_n=L_(k_n)w_n+h_n,   |h_n|<=H,
    lambda<=k_n<=Lambda,   k_n(z,w)=k_n(z,-w),
    k_n(z,w)=a0 on E^c.                                    (SBA1.3)

The equation holds on a fixed neighborhood of the prescribed compact
cylinder. The global approximants are C^1 in time and smooth in x,v on
compact sets. Constants used to construct them may depend on r_-,r_+;
the SOURCE bound and the kernel class in (SBA1.3) are exact.

This is the restricted counterpart of
`../../two_sided_classical_viscosity_approximation_20261027a.md` (TVA,
substantive exact-source version b142d2a4df250ef186d695f634bfac7e065d3664;
current source 4ea38731d3b7478b40173aba2bde5e2674200c79). The changes
below verify every place where its proof could leave the restricted
class. Its factor (2-sigma) can be removed throughout the proof, or
absorbed into its fixed-order ellipticity constants; no order limit is
taken in this note.

## SBA2. Restricted one-sided smoothing

The restricted extremals are translation invariant in the kinetic group:
the group translations used for whole-velocity envelopes leave the
increment w unchanged. The reflection (t,x,v)->(-t,x,-v) also preserves
E. Thus the envelope and reflected-sign steps of TVA2 apply with the
same fixed E, provided the uniform Jensen residual is checked.

Here it is explicit. The concave scalar integrand of M_E^- is

    F_w(q)=a0 q                         if w notin E,
    F_w(q)=Lambda q-(Lambda-lambda)q^+   if w in E.

For a probability average of scalar values q,

    F_w(Eq)-E F_w(q)
       =(Lambda-lambda)1_E(w)[E(q^+)-(Eq)^+] >=0.           (SBA2.1)

This is exactly the Jensen defect in JSR2.1 with a multiplier 1_E;
outside E there is no defect. Every small/middle/large increment bound
in `../../nonlocal_jensen_uniform_residual_20261026b.md` (JSR,
9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38) therefore remains valid, with
no larger error. The almost-everywhere and integrability step underlying
JSR uses the same translation invariance, semiconcavity and positive
ellipticity bounds. These hold for (SBA1.1). An alternative verification
in this finite-band case is to subtract the bounded continuous term

    M_E^+u-a0 L_1u=(1/2) integral_E
       [(Lambda-a0)(delta_w u)^+ +(a0-lambda)(delta_w u)^-] nu;

on compact base sets this term is continuous, since E has finite measure
and receiving velocities remain in a compact set. The analogous lower
term is continuous as well. The local semiconcave a.e. step then reduces
to the constant-coefficient operator, with these continuous terms on
the source side. No unrestricted selector is invoked.

Consequently, for every tau>0, the two separate smooth approximations,
velocity-tail patch, ordered barriers, and affine-in-time corrections in
TVA2--3 yield globally smooth barriers a<=b-2tau, constant in phase off
a compact set, whose errors from u on the desired cylinder are O(tau).
The velocity patch costs C||u||_infinity R^(-sigma), using only Lambda.
All transport derivatives and phase jets of the barriers are bounded.
The two inequalities are the restricted versions of TVA2.4. This step
does NOT claim that a single convolution preserves both inequalities.

## SBA3. Finite nonlinear remainder, exact selector

Set c_E(w)=lambda on E and c_E(w)=a0 off E. Let beta be the smooth
nondecreasing cutoff in TVA3 and p_eta(q)=q beta(q/eta), so
0<=q^+-p_eta(q)<=eta. Define

    P^+w=L_(c_E)w+(Lambda-lambda)/2 integral_E p_eta(delta_j w) nu(dj),
    P^-w=L_(c_E)w-(Lambda-lambda)/2 integral_E p_eta(-delta_j w) nu(dj).
                                                                  (SBA3.1)

The entire nonlinear remainder has finite intensity nu(E). There is no
small-jump modification outside E, and no epsilon cutoff is needed.
For any smooth bounded g,

    |M_E^+g-P^+g|+|M_E^-g-P^-g|
            <=(Lambda-lambda) eta nu(E).                       (SBA3.2)

Choose eta after the barriers so this is <=tau. The same +/-4tau(t-t0)
corrections as TVA3 make the barriers satisfy

    Ta-P^+a-H<=0,     P^-b-Tb-H<=0

on the good neighborhood. For every 0<=theta<=1,
theta P^+w+(1-theta)P^-w equals L_k w EXACTLY, where

    k(z,j)=c_E(j)+(Lambda-lambda)1_E(j)
       {theta beta(delta_j w/eta)+(1-theta)beta(-delta_j w/eta)}.
                                                                  (SBA3.3)

At most one beta term is nonzero. Hence this k is even, lies in the
ORIGINAL [lambda,Lambda], and equals a0 off E. Smoothing introduces no
source error after this realization. When E is empty the remainder
vanishes and the same construction is the constant-coefficient case.

## SBA4. The single classical equation exists in the same class

Use exactly the smooth theta(z,r)=Theta((r-a)/(b-a)), exterior correcting
sources A,B, and q(z,r) from TVA4. In particular theta is nonincreasing
in r, equals one on a and zero on b; A,B vanish on the desired equation
cylinder; q=(2theta-1)H+theta A-(1-theta)B. Solve

    Tw=theta(z,w)P^+w+(1-theta(z,w))P^-w+q(z,w),
    w(t0)=(a(t0)+b(t0))/2.                                  (SBA4.1)

There is one change to TVA5: its additive baseline is now L_(c_E),
rather than the isotropic lambda-stable operator. This still has the
exact properties used there. Let Z be the symmetric Levy process with
Levy density c_E(w)nu(dw). In coordinates y=x-tv, the baseline evolution
is convolution with (-integral_s^t r dZ_r,Z_t-Z_s), with multiplier

    exp[- integral_s^t psi_(c_E)(eta-r xi) dr],
    psi_(c_E)(zeta)=integral [1-cos(zeta.w)]c_E(w)nu(dw).       (SBA4.2)

It is a positive contraction, commutes with every y,v derivative, and
is strongly continuous on BUC. These facts follow directly from
convolution with this probability law and its stochastic continuity;
no explicit stable heat kernel or target regularity theorem is needed.

The remaining nonlinear operator in moving coordinates has finite
measure support E, bounded smooth scalar nonlinearities after the
temporary cap, and smooth bounded coefficients. It is globally
Lipschitz on BUC after that cap. A finite constant C makes N+C Id order
preserving: receiving values have the favorable sign, and all central
terms have a finite Lipschitz cost. The contraction integral equation
with (S(t,s)) from (SBA4.2) has a solution by Picard iteration, and the
order-preserving version gives a<=w<=b. The cap is inactive.

For clarity, the coefficient regularity at velocity infinity required
in this step is also preserved. Derivatives of L_(c_E) applied to the
compactly supported phase part of a barrier can be put on that phase
part, not on c_E. For large |v| their receiving increments have size
comparable to |v|, so they are bounded by C_k(1+|v|)^(-d-sigma).
The finite-E nonlinear term is zero for sufficiently large |v|. Thus
A,B approach their time-dependent constants with the same derivative
decay as in TVA5. After x=y+tv, discard large velocities with that
bound and use ordinary compact uniform continuity on the remainder.
This proves time continuity in every BUC^k norm. Shifts (-tj,j) are
continuous in application to BUC^k; here j even ranges over a bounded
annulus. Differentiating the Picard equation and applying Gronwall at
each derivative order gives all bounded phase derivatives. The small
j baseline integral is continuous by the second derivative bound and
integrability of |j|^2 nu; the tail is integrable. The classical time
equation follows. These are precisely the existence, comparison, and
regularity arguments of TVA5, with every replacement justified.

Finally use (SBA3.3) with theta(z,w(z)). On the prescribed cylinder,
q=(2theta-1)H, so |h|<=H EXACTLY. The barrier bounds give uniform
convergence and ||w||_infinity<=||u||_infinity+O(tau). Sending tau to
zero proves (SBA1.3). None of the realizing kernels uses roughness at
an increment outside the fixed E.

## SBA5. Uniform one-band Holder estimate and viscosity transfer

Suppose log(r_+/r_-)<=W, with W fixed. Every kernel in (SBA1.3) has
the decomposition k=a0+r, |r|<=Lambda-lambda, r=0 off E. Thus

    integral_(|w|<1)|r(z,w)|^2 |w|^(-d)dw
       <=|S^(d-1)|(Lambda-lambda)^2 W.                       (SBA5.1)

The constant factor a0 has Hilbert factor norm product a0<=Lambda.
The established EDH theorem in
`entropy_approximation_square_dini_holder.md`, with its separate
interface audit, consequently gives an exponent gamma>0 and an estimate
constant depending only on d,sigma,lambda,Lambda,W, UNIFORMLY over
the band radius and a0 in [lambda,Lambda]. This also holds after any
kinetic dilation: E is replaced by E/R, whose log width is unchanged.

Applying that classical estimate to (SBA1.3), then taking the uniform
limit on compact cylinders, transfers it to the bounded continuous
restricted viscosity sandwich. All receiving velocities are retained;
no Borel exterior-data approximation is asserted here.

## SBA6. Ancient subcritical-growth Liouville

Let u be continuous on (-infinity,0] x R^(2d), satisfy the homogeneous
restricted sandwich for t<0, and obey

    sup_(Q_R) |u| <=C(1+R)^alpha,  R>=1,
    0<alpha<min(gamma,sigma,1),                              (SBA6.1)

on the usual backward kinetic cylinders, with the analogous translated
growth needed for fixed centers. Then u is constant. This applies to
the sharp STF profiles used by the sparse-annulus proof.

Indeed, on a backward time/space box of radius R, clip u smoothly at
height C'R^alpha, chosen so clipping is the identity for |v|<=2R.
For |v|<=R only receiving increments |j|>=R are changed, and the
growth tail is bounded by C R^(alpha-sigma). The clipped bounded
continuous function therefore satisfies the SAME restricted sandwich
with H_R<=C R^(alpha-sigma); the class is unchanged, since this is an
error bound at the existing fixed extremals. SBA1--5 and dilation by R
give a uniform Holder estimate with solution and scaled source norms
O(R^alpha). At any fixed equal-time pair of phase points, their scaled
Euclidean separation is O(R^-1) (the x separation is even smaller).
Their oscillation is at most C R^(alpha-gamma), tending to zero.
Thus u(t,x,v)=c(t) for each t<0. In the viscosity sandwich all velocity
second differences vanish, so c'=0 in the one-dimensional viscosity
sense; c is constant. Continuity includes the terminal cap t=0.
All estimate cylinders can have top time strictly below zero, so there
is no unproved extension across that cap. The same-time argument avoids
requiring alpha<sigma*gamma when sigma<1.

## SBA7. Scope and audit obligations

This note does not select a one-band kernel from an unrestricted Pucci
sandwich. The RESTRICTED inequalities (SBA1.2) are an essential input.
The sparse-annulus proof must preserve its original masks through a
fixed-alpha blowup and establish those inequalities in the limit.
The independent audit should check masked Jensen smoothing, exact
off-band baseline, classical existence for that baseline, uniform
radius-independent EDH constants, and the same-time Liouville scaling.
