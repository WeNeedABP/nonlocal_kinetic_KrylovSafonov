# Root audit of full natural drift, pressure production, and pair curvature

Date: 2026-11-13 UTC. Auditor: /root.
Source: NDP v1, notes/full_natural_dissipation_pressure_and_pair_curvature.md,
blob 58b6c550cdbce48c05f300f89e9c978ccefb2af8.
Verdict: **NO_GAP_FOUND in the stated full-law auxiliary estimates**.
No pressure inverse, transport-current sign, or target theorem is obtained.

## Full-tail moments and the Lyapunov sign

For p<n+2sigma, split the receiving integral at the incoming radius R.
The region near the origin contributes CR^p, the region near the sender
and the middle annulus contribute at most C(1+R^p), and the far receiving
tail contributes CR^(p-sigma). Its integrability threshold is exactly
p<n+2sigma. Together with the paired small-mark expression, this
justifies the polynomial moment generator.

In the paired formula for g times F_p increments, the term
(g_+-g_-)(F_+-F_-) is nonpositive because the two radial functions have
opposite monotonicity. The remaining small-mark term is at most
C R^(p-2)|w|^2, whose integral is C R^(p-sigma).
The fixed ball of receiving velocities near zero has a uniformly
positive natural density when |v| is large. It contributes a negative
multiple of R^p. All positive outer increments cost only
C R^(p-sigma). This proves L_Q F_p<=C-cF_p.

NML's finite-horizon path moments permit localization first. The paired
generator is absolutely bounded by C F_p, so the cutoff passage is
integrable. Gronwall gives the stated uniform endpoint Lyapunov bound.
It is not promoted to a time-uniform path supremum.

## Inward drift and complete jump covariance

The identity
(v dot w)[g(v+w)-g(v-w)]<=0 is pointwise and uses no derivative of q.
For large v, receiving velocities in a fixed ball give a strict
negative multiple of |v|^2 in v dot a_Q. For bounded nonzero v the
nonnegative integrand may be compared with the constant lower row.
Its divided-by-|v|^2 limit at zero is strictly positive by radial
symmetry; compactness completes the lower bound.

The upper linear bound for a_Q uses the full p=1 tail bound at large
incoming velocity. At small v, the paired difference vanishes at both
v=0 and w=0, yielding C|v||w| on bounded marks by bounded mixed second
derivatives of g. On large marks it is C|v||w|^(-m-1).
Both paired integrals are finite and give |a_Q|<=C|v|.

When n+2sigma>2, the covariance upper bound follows from p=2.
Small marks give cI everywhere. At large incoming velocity the fixed
receiving ball yields exactly a positive combination of v tensor v
and I. Therefore c(I+v tensor v)<=M_2<=C(1+|v|^2)I.

The square of the bounded canonical small drift is at most C M_2.
For the large drift, Cauchy--Schwarz uses its FULL uniformly finite
rate and its FULL second jump moment. Hence a_Q tensor a_Q<=C M_2.
No large-jump removal or hidden symmetric natural row is used.

## Moment and pressure equations

After a fixed dimension lift if needed, p>3 makes the third raw
moment and all moment-source tests integrable. Spatial convolution is
performed on the actual incoming law. The drift and jump covariance
inside conditional expectations remain evaluated at the incoming
phase, not at the blurred observation.

The zeroth, first, and second moment equations follow from the exact
full generator. Centralizing them gives
D_t Sigma=A_cent-rho^(-1)div C
            -(grad b)Sigma-Sigma(grad b)^T.
The actual third centered-moment flux is retained.

For any vector xi, a_Q tensor a_Q<=C M_2 gives
2(xi dot(V-b))(xi dot a_Q)
 >=-(1/2)xi dot M_2 xi-C|xi dot(V-b)|^2.
After conditioning, at least half of M_2 remains. Its lower bound and
E[V tensor V|O]=Sigma+b tensor b prove
A_cent>=c(I+b tensor b)-C Sigma.
This is a source bound; it does not give a pointwise lower bound for
Sigma.

For H_q=rho^q(det Sigma)^(-(q-1)/2), the coefficients of div b cancel
exactly in its conservative derivative. The remaining source gives
the two positive terms trace(Sigma^-1) and b dot Sigma^-1 b.
The third-moment divergence has the precise coefficient and sign shown
in NDP17. This entropy calculation is correctly restricted to regions
where the inverse and boundary passage are legitimate; neither a
global inverse-pressure estimate nor a vanishing-smoothing passage
has been established.

## Pair curvature

For two independent actual natural paths, the projected position
difference Z is continuous and dZ=U dt. In the product
phi_epsilon'(Z)U, only U jumps. Its drift is exactly
phi_epsilon''(Z)U^2 plus phi_epsilon'(Z) times the difference of full
natural drifts. The martingale has a finite bracket by the complete
second moment. Bounded phi' and the first moments pay both endpoints
and the drift integral.

Since phi_epsilon''>=c/epsilon on |Z|<=epsilon, the stated uniform
strip estimate follows on the full law. It is an L1 pair-curvature
bound. It does not imply uniform integrability of the corresponding
rank derivatives or a matching-time overlap.

The exact new source and all indicated dependencies were read.
The improved inward drift, full covariance, and mean-velocity pressure
production are valid auxiliary inputs. The old centered third-moment/
inverse-pressure transport and the common-flux problem remain open.
