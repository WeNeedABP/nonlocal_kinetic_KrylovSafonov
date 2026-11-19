# GSI32: a global logarithmic score increment and full-mark clock

Date: 19 November 2026 UTC. Author: `/root`.
Status: auxiliary kernel estimate. Independent audit requested.
It pays the complete logarithmic physical-kernel term for sigma>1;
it does not pay the live causal endpoint regret.

## 1. Exact kernel inputs and the new estimate

Use the normalized NQF causal hard-cap density p_t at one fixed
admissible intensity t>=T0. Its symmetric bounded phase-jump Levy
measure M has full linear span. Write

    C(theta)=int [cosh(theta.y)-1]M(dy),
    z=t grad C(theta(z)).

The exact sources already read and reviewed in this window are:

- NQF32, `alternative_nonstable_causal_exact_convolution_factor.md`,
  blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`;
- HLS32, `alternative_hardcap_logarithmic_relative_derivatives.md`,
  blob `45888cc3a772c172f21c440acb256128158c01d1`;
- HLC32, `alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`,
  blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`.

They supply the unique real saddlepoint, its positive Fourier inversion,
and the uniform identities/bounds

    grad log p_t(z)=-theta(z)+m_1(z),
    |m_1(z)|<=C t^(-1/2),
    |D2 log p_t(z)|<=C/t.                             (GSI1)

The new step is an increment bound for theta UNIFORM in the base point.
The estimate on its magnitude alone would not give that bound.
All constants below may depend on the fixed normalized kernel and t.

## 2. Uniform exponential monotonicity of the cumulant gradient

There is a finite restriction M0 of M, supported in a bounded annulus
away from the zero phase mark, whose covariance is positive definite.
For the causal measure one may take two separated nonzero slope bands
and a bounded velocity annulus. Let

    M0(phase)=m0<infinity,   |y|<=R0 on its support,
    int y tensor y M0(dy)>=lambda0 Id, lambda0>0.

For every unit vector e, the set `|e.y|>=a0`, with
`a0=sqrt(lambda0/(2m0))`, has M0 mass at least
`m*=lambda0/(2R0^2)`. Indeed its complement contributes at most
lambda0/2 to the e-direction second moment, while the whole set has
second moment at most R0^2 times its mass.

For arbitrary theta,Delta, exact hyperbolic subtraction gives

    Delta.[grad C(theta+Delta)-grad C(theta)]
      =2 int (Delta.y) cosh((theta+Delta/2).y)
                                      sinh((Delta.y)/2) M(dy)
      >=2 int (Delta.y) sinh((Delta.y)/2) M(dy).       (GSI2)

The inequality is pointwise because `a sinh(a/2)>=0` and cosh>=1.
There is no odd-sign omission. The small-mark integrals are finite
because the integrand is quadratic there.

Since `2a sinh(a/2)>=a^2`, GSI2 is at least lambda0|Delta|^2.
On the preceding uniform positive-mass directional set it is also at
least

    2m* a0 |Delta| sinh(a0 |Delta|/2).

For |Delta| above a fixed threshold this is bounded below by
`c |Delta| exp(c|Delta|)`, independently of theta. Thus for
z'=t grad C(theta+Delta), z=t grad C(theta),

    |Delta|<=|z'-z|/(t lambda0),
    |Delta|<=C log(1+|z'-z|/t).                       (GSI3)

The second bound follows by combining the exponential lower bound
at large Delta with the first bound on the fixed bounded remainder.
Increasing C handles the transition interval. In particular

    |theta(z+e)-theta(z)|<=C log(1+|e|/t)             (GSI4)

for EVERY z,e. This is a modulus of the inverse gradient, not an
unjustified differentiation of the saddlepoint map.

## 3. Global paired logarithmic increments

Let ell=log p_t. For |e|<=1 the Hessian estimate in GSI1 gives
`|grad ell(z+e)-grad ell(z)|<=C_t |e|`. For |e|>=1, GSI1 and GSI4
give

    |grad ell(z+e)-grad ell(z)|
                         <=C_t[1+log(1+|e|)].        (GSI5)

The bounded Fourier-score remainder is retained here; it need not
have a separate logarithmic increment estimate. Its small increments
were handled by the full Hessian identity instead.

Integrating the difference of gradients along the two segments yields

    |ell(z+e)+ell(z-e)-2ell(z)|<=C_t F(|e|),
    F(r)=r^2                              if 0<=r<=1,
         r[1+log(1+r)]                   if r>1.     (GSI6)

For example the left side equals the absolute value of
`int_0^1 [grad ell(z+s e)-grad ell(z-s e)].e ds`.
Applying GSI5, with the small-increment Hessian bound where needed,
proves GSI6. The constant is UNIFORM in the base point z.

## 4. Complete original-row logarithmic clock when 1<sigma<2

Write the actual causal kernel at age h in its exact kinetic scaling

    K_h(z)=det(S_h)^(-1)p_t(S_h^(-1)z),
    S_h=c diag(h^(1+1/sigma)Id_x,h^(1/sigma)Id_v),
    t=a c^(-sigma),      D0 w=(0,w).

For every output y, original sender z, and original velocity mark w,
GSI6 gives

    |delta_(D0 w)^2 log K_h(y-z)|
           <=C_t F(|w|/[c h^(1/sigma)]).             (GSI7)

The determinant term cancels in the paired difference. If q(z,w) is
ANY increment-even nonnegative row bounded by U, then

    |L_q^z log K_h(y-z)|
       <=(U/2)int |delta_(D0 w)^2 log K_h(y-z)|nu(dw)
       <=C_(d,sigma,t,c,U)/h,       1<sigma<2.       (GSI8)

Indeed the change of variables w=c h^(1/sigma)u contributes
`c^(-sigma)h^(-1)`, and the radial integrals are bounded by

    int_0^1 r^(1-sigma)dr =1/(2-sigma),
    int_1^infinity r^(-sigma)[1+log(1+r)]dr
                  <=C[1/(sigma-1)+1/(sigma-1)^2].

This is an absolutely convergent FULL paired mark integral, including
every original outer mark. No markwise posterior ratio, pointwise
prior density, or exchange symmetry is assumed. The first logarithmic
score itself remains unbounded, consistently with HLS and DTC.

## 5. Why this isolated logarithmic clock stops at order one

The restriction sigma>1 is genuine for this hard-cap logarithm. At any
fixed normalized base point z, the saddlepoint upper bound and a
vertical Chernoff tilt show, for all sufficiently large |w|,

    log p_t(z+D0 w)<=-c |w|log|w|+C.

To justify it uniformly in the direction of w, use the tilt
`theta=(0,epsilon log|w| w/|w|)` with a fixed sufficiently small
epsilon>0. Bounded jumps imply `C(theta)<=C |theta|^2 exp(R|theta|)`;
choose epsilon so R epsilon<1. Then the linear tilted term is
`epsilon |w|log|w|+O_z(log|w|)`, which dominates tC(theta).
The Fourier upper bound has no positive determinant growth: the
cumulant Hessian has a fixed positive lower bound. The same argument
applies to z-D0w.

Consequently the paired logarithm is eventually at most
`-c|w|log|w|`. For a constant positive stable row its tail integral
is negative infinite when sigma<=1, since
`int_1^infinity r^(-sigma)log r dr=infinity`.
This is a fact about the separated logarithmic term. The COMPLETE
physical current of a bounded live label may still be finite through
cancellation with its positive Fenchel remainder; this observation
does not justify splitting those terms at sigma<=1.

## 6. Application interface, not a current closure

NBL31's bounded exponential labels obey the exact full-mark identity
`R h'-h-h log(h'/h)=h log R+h Phi(R h'/h)`, with a positive native
reserve. Installing the causal NQF kernel in that identity uses GSI8
to pay its physical logarithm at a fixed inverse-age rate for sigma>1.
The causal transport commutator can then cancel the shape-age term
exactly, but leaves the ACTUAL vertical endpoint decision regret.

The positive native/mixed reserve must still pay that endpoint, with
its own physical time, source, receiving and fine/coarse faces. GSI8
does not prove such absorption and does not enlarge the target's
established theorem ranges. Its concrete gain is a full-tail,
sender-uniform logarithmic estimate that a bounded Hessian estimate
alone would not supply.
