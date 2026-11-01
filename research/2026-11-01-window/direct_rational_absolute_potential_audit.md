# Audit of the fixed-rational absolute current potential

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_rational_absolute_current_potential.md`, exact blob
`2d330a84906159de17144608c159ebb455b297d3`.
Verdict: PASS. This supplies a bounded absolute-power potential for
the exact fixed-R noise flux, without yet paying its physical current.

The two kernel identities are correct in every velocity dimension.
The ratio C_R/p_R=(R^2+|u|^2)/[(d+1)R^2] reduces the
interpolation estimate to z<=(1+z^2)^{gamma/2}, valid for
gamma>=1. Holder under the same finite prior has conjugate
exponents corresponding to 1-gamma/2 and gamma/2. It therefore
gives the stated pointwise quadratic-perspective bound with no
conditional velocity moment assumption.

The Fourier multiplier ratio hat C_R/hat p_R is exactly
(1+R|eta|)^{-1}. Its representation as an exponential mixture
of Cauchy semigroups is a probability convolution, so
integral (mu*C_R)^gamma<=integral(mu*p_R)^gamma. This
establishes the same fine absolute-power edge with the factor
R^2(d+1)^gamma, uniformly as gamma decreases to one. It does
not identify the two observation kernels in the physical flux.

Every fixed common Gaussian observation commutes with these
velocity convolutions. The vector numerator may be signed, but
the perspective |Z|^2 f^{gamma-2} is jointly convex on f>0,
and its common-heat Hessian calculation gives exactly the
HPR coercivity factor 2(2-gamma)/gamma. Thus the heat-gradient
payment and Loewner monotonicity are legitimate for arbitrary
latent priors, with the usual positive-observation approximation.

Finally, the physical identity has the correct sign and factor:
from partial_t f+v.grad_x f=div_x Z+collision, the absolute
current is both

    -gamma(gamma-1) integral f^gamma B.grad_x log f

and (gamma-1) integral f^gamma div_x B. The latter is linear
in the spatial derivative, whereas heat dissipation is quadratic.
At stable kinetic age h, its direct metric comparison costs
h^{-1-1/sigma}; the fixed-R edge contributes R rather than
h^{1/sigma}. The extra factor R h^{-1/sigma} is therefore
real in this argument. The potential bound cannot by itself
be inserted as a strict coefficient in RDG/TSO.
