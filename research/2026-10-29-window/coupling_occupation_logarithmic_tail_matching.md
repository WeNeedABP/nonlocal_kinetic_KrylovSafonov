# Necessary logarithmic tail matching for stable hyperplane potentials

Date: 2026-10-29. Author: /root/coupling; requested by /root/receiver_trace.
Status: written asymptotic theorem, awaiting separate review. It supplies
necessary tail coefficients for a negative-degree occupation supersolution,
not existence of that supersolution or a Holder theorem.

This is a self-contained calculation for 0<sigma<2. It does not apply to
the local endpoint sigma=2 by taking the ratio variable to infinity first.

## OTM1. Stable integral of a borderline-integrable profile

Fix sigma in (0,2), p=1+sigma. Let u be a nonnegative C2 function on R.
Assume, for some eta>0 and c_+,c_->=0 with c_++c_->0, that

    u(r)=c_+/r+O(r^(-1-eta)),
    u(-r)=c_-/r+O(r^(-1-eta)),             r -> infinity,
    |u'(z)|<=C |z|^(-2),
    |u''(z)|<=C |z|^(-3)                  for |z|>=1.

Define

    q_u(z,w)=[u(z+w)+u(z-w)-2u(z)]/2,
    I_sigma u(z)=integral_R q_u(z,w)|w|^(-1-sigma)dw,
    P_u(z)=integral_R (q_u(z,w))_+ |w|^(-1-sigma)dw,
    N_u(z)=integral_R (-q_u(z,w))_+ |w|^(-1-sigma)dw.

These are finite. As |z|=r tends to infinity,

    I_sigma u(z)=(c_++c_-) r^(-p) log r+O(r^(-p)),
    N_u(z)=O(r^(-p)),
    P_u(z)=(c_++c_-) r^(-p) log r+O(r^(-p)).         (OTM1)

The same sum of tail coefficients occurs at both ends.

### Proof

First take z=r>0. On |w|<=r/2, Taylor's theorem and the tail Hessian bound
give |q_u(r,w)|<=C r^(-3)w^2. Its weighted integral is O(r^(-p)). On
|w|>r/2, nonnegativity gives (-q_u)_+<=u(r)<=C/r. The stable measure of
this region is O(r^(-sigma)). Together these prove N_u(r)=O(r^(-p)).

For the full signed integral, the small-mark part is already O(r^(-p)).
On the symmetric large-mark region, replacing the centered difference by
u(r+w)-u(r) leaves the integral unchanged. The source subtraction is
O(r^(-p)). Write x=r+w for the receiving velocity. Its leading contribution
comes from |x|<=r/2:

    integral_(|x|<=r/2) u(x)|r-x|^(-p)dx
       =r^(-p) integral_(|x|<=r/2)u(x)dx+O(r^(-p)).

Indeed, |(1-x/r)^(-p)-1|<=C|x|/r there, and
r^(-1) integral_(|x|<=r/2)|x|u(x)dx is bounded. The assumed integrable
tail remainder gives

    integral_(|x|<=r/2) u(x)dx=(c_++c_-)log r+O(1).

The remaining receiving region has |x|>r/2 and |x-r|>r/2. There u(x)<=C/r,
so its integral against |x-r|^(-p) is O(r^(-p)). This proves the signed
formula. Since P_u=I_sigma u+N_u, the positive-part formula follows.
The case z=-r is the same calculation after reflection, which exchanges
c_+ and c_- and leaves their sum unchanged.

## OTM2. The extremal coefficient is the upper ellipticity constant

For raw stable ellipticity constants 0<lambda<=Lambda, define

    M^+u=Lambda P_u-lambda N_u.

Then (OTM1) gives

    M^+u(z)=Lambda(c_++c_-)r^(-p)log r+O(r^(-p)).    (OTM2)

The logarithmic leading term is positive. It comes from the range of receiving
velocities whose mass accumulates like log r; its negative centered part has
no logarithmic leading term. This distinguishes the upper coefficient Lambda
from the lower coefficient lambda in the matching condition.

## OTM3. Transport and the required next-order tails

A degree -1 kinetic homogeneous potential on y>0 has the form

    U(y,w)=y^(-1/p)u(w/y^(1/p)).

At y=1,z=w, its transport is

    w partial_y U=-z[u(z)+z u'(z)]/p.                (OTM3)

Suppose the two tails have the more precise expansions

    u(r)=c_+/r+b_+ log r/r^(p+1)+O(r^(-p-1)),
    u(-r)=c_-/r+b_- log r/r^(p+1)+O(r^(-p-1)),

with corresponding once-differentiated remainder bounds O(r^(-p-2)). Then
(OTM3) equals

    +b_+ r^(-p)log r+O(r^(-p))       at z=r,
    -b_- r^(-p)log r+O(r^(-p))       at z=-r.

Consequently, if U is an extremal supersolution off the source,

    (w partial_y+M^+)U<=0           for y!=0,

its tail coefficients necessarily satisfy

    b_+ <= -Lambda(c_++c_-),
    b_- >=  Lambda(c_++c_-).                          (OTM4)

If equality holds, the next nonlogarithmic term must still be checked. These
conditions are not sufficient for the inequality in the finite-ratio region.

In particular the naive even profile u(z)=(1+z^2)^(-1/2) cannot serve as such
a supersolution: its transport is only O(r^(-2)) and its stable positive term
is (2Lambda) r^(-1-sigma)log r. For sigma=1 the logarithm alone defeats it;
for sigma<1 the stable term also decays more slowly. At sigma>1 this specific
tail comparison alone does not exclude the naive profile; (OTM4) applies to
the stated expansion with exponent p+1, which that naive profile does not
have unless sigma=1. No unsupported all-order exclusion is asserted.

## OTM4. Hyperplane source normalization and calibration

Extend by the reflection U(y,w)=U(-y,-w) on y<0. The one-sided traces for
w>0 are c_+/w and c_-/w. The desired distributional source

    -(w partial_y+M^+)U >= delta(y)

therefore requires c_--c_+>=1 in this normalization (equality for an exact
unit source). This boundary jump is separate from the finite-ratio and
logarithmic-tail obligations.

For the free Cauchy potential in `coupling_cauchy_occupation_calibration.md`,
the raw kernel coefficient is a/pi and c_+=1/2, c_-=3/2. Its corresponding
next coefficients are b_+=-2a/pi and b_-=2a/pi, consistent with the constant
coefficient version of (OTM4). The zero-velocity extremal defect proved in
that file persists for nonzero contrast despite this correct boundary
calibration.

## Scope

This identifies one precise requirement for an analytic or numerical
negative-degree profile search. A finite ratio discretization with only
c_+/|z| and c_-/|z| tails can miss the leading positive logarithmic term.
No initial integrability, killed comparison, uniform actual occupation bound,
or LSP tag exclusion follows merely from the matching calculation.
