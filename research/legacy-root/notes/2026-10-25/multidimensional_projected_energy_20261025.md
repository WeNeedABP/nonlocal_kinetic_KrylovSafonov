# The direct pair-energy bound extends to every spatial direction

Date: 2026-10-25. Author: `/root/uniform_switching`. Status: complete
author-checked consequence of audited MSE. This is an energy theorem in
all d>=1, not a projected uniform-integrability or Holder theorem.

Let an existing d-dimensional actual kinetic process have the full
increment-even stable bounds, and let e be any unit vector. Set
X^e=e dot X and V^e=e dot V. Its scalar projected jump density is

    j_e(z)=int_(e-perp) k(ze+eta)
                    (z^2+|eta|^2)^(-(d+sigma)/2)deta,

with all time, state and predictable-history arguments held at the actual
base. Changing eta to -eta and using full increment evenness proves
j_e(-z)=j_e(z). Scaling eta=|z|xi gives

    c_(d,sigma) lambda |z|^(-1-sigma)
       <=j_e(z)<=c_(d,sigma) Lambda |z|^(-1-sigma),

where the positive finite constant does not depend on e. Symmetric
compensation gives zero projected drift. Changing from the full-space
unit-jump truncation to the scalar one creates only an absolutely integrable
even-annulus correction, whose signed first moment is zero.

The scalar projection need not be Markov. This causes no difficulty because
MSE's two tests only require predictable even compensators and dX^e=V^e dt.
For two independent copies, the difference projected compensator has the
corresponding doubled bounds. Arbitrary common stopping and all stopping
endpoints are inherited exactly. Initial projected velocities are bounded
by the original velocity bound.

Apply audited MSE at
`928b4617b9a1997b14ce6562fa6a8705e23d1843` to these scalar processes.
There are structural alpha>0 and C, uniform over e, such that

    E int_0^tau min(1,|e dot (X_t-Y_t)|)^(-alpha)dt<=C.
                                                               (MPE1)

Here alpha is the scalar inverse-velocity exponent divided by 1+sigma,
with the projected structural constants; in particular alpha<1. Since
|e dot (X-Y)|<=|X-Y|, this immediately implies the full spatial energy

    E int_0^tau min(1,|X_t-Y_t|)^(-alpha)dt<=C.       (MPE2)

Equivalently one may average MPE1 over e; the spherical integral of
|e dot z|^(-alpha) is C_(d,alpha)|z|^(-alpha) because alpha<1.
For independent surviving copies the result is the corresponding
time-integrated spatial Riesz energy of their projected laws.

The Fourier argument in SEC also works in dimension d+1: the spacetime
Riesz exponent is 1+alpha, its Fourier weight is
(tau^2+|xi|^2)^((alpha-d)/2)<=|xi|^(alpha-d), and time Plancherel reduces
it to the spatial alpha energy. Thus the isotropic spacetime energy
conclusion extends to all d as well.

This extension requires no Kakeya theorem. Its exponent is only a positive
energy order, independent of the full spatial dimension. It does not
establish absolute continuity in (t,x), does not yield PO, and does not
prove the target in d=2,3 or any other dimension.
