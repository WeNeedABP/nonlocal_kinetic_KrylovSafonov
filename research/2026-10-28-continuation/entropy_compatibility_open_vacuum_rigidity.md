# Open dual vacuum is affine; a regular trapped band has zero pressure

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: auxiliary rigidity under explicit open-set hypotheses.
Independent audit requested. No classification of fractal vacuum follows.

## EOV1. An open vacuum rectangle cannot hide hh curvature

Use MDI's convex dual Phi=(U+y^2/2)^*, with U convex and W2,1 in the
original base domain. Consider a dual rectangle J_h times J_eta on
which R' has zero area, so E' fills it up to null sets. Assume its full
subgradient image under Phi lies in a compact subset of the original
base domain; this keeps conjugacy entirely inside the paid W2,1 region.

MDI gives Phi_etaeta=0 and Phi_heta=0 as distributions on this
rectangle, since both derivatives have no singular part. Consequently

    Phi(h,eta)=g(h)+beta eta

there, up to an additive constant, for one convex function g. The
ordinary second derivative g'' is zero, but at this stage a singular
second derivative has not been discarded.

In fact g must be affine. If not, the union of its subgradient values
on a smaller h interval contains a nondegenerate t interval I. For
any t in that interval choose h with t in partial g(h). For every eta
in a smaller eta interval J, local convexity gives

    (t,beta) in partial Phi(h,eta).

Fenchel duality then implies

    (h,eta) in partial[U(t,y)+y^2/2] at (t,beta).

In particular the vertical subgradient of W=U+y^2/2 at (t,beta)
contains the entire interval J, for every t in I. Each convex vertical
slice y->W(t,y) therefore has a derivative jump of size at least |J|
at y=beta. Slicing the nonnegative measure D_yy W gives

    D_yy W(I times {beta}) >= |I| |J| >0.

This contradicts W in W2,1, whose second derivatives are absolutely
continuous with respect to planar Lebesgue measure. Thus g is affine,
and the FULL Hessian of Phi vanishes on the vacuum rectangle, including
its previously allowed singular hh part.

By covering a connected open region filled almost everywhere by E'
with overlapping rectangles, Phi is affine throughout that region.
Different connected open vacuum components may correspond to different
constant physical gradients. The argument makes no claim about a
measurable vacuum set with empty interior.

## EOV2. A regular occupied band trapped between two open vacuum pieces

Here is a second precise restriction on simple models. Suppose on an
open h interval there is a smooth occupied band

    g_-(h)<eta<g_+(h)

with Phi_etaeta=1 throughout, and suppose the open regions just below
and above it are vacuum regions to which EOV1 applies. Assume Phi is
C1 across both interfaces and C2 inside the band. Write the affine
vacuum potentials as

    alpha_- h+beta_- eta+gamma_-,
    alpha_+ h+beta_+ eta+gamma_+.

Inside the band integration in eta gives

    Phi=eta^2/2+a(h)eta+b(h).

Continuity of Phi_eta at the two interfaces yields

    g_-=beta_--a(h),       g_+=beta_+-a(h).

The band width beta_+-beta_->0 is constant. Continuity of Phi_h gives

    a'(h)g_-+b'(h)=alpha_-,
    a'(h)g_++b'(h)=alpha_+.

Subtracting shows that a' is constant. Differentiating either identity
then gives b''=(a')^2. Thus throughout the band,

    Phi_hh=(Phi_heta)^2,
    det D2Phi=0.                                       (EOV2.1)

But an ordinary MDI region obtained from a finite physical Airy Hessian
A with A11>0 satisfies the strictly positive identity

    Phi_hh-(Phi_heta)^2=1/A11>0.

Therefore such a regular trapped band cannot represent an ordinary
Airy region of positive area. This excludes a convenient family of
piecewise-band countermodels. It does not exclude unbounded occupied
bands, interfaces with time events, or fractal interlacing of R' and E'.
In particular no finite-perimeter, weak-Sard, or finite-current-boundary
conclusion is asserted from EOV1--2.
