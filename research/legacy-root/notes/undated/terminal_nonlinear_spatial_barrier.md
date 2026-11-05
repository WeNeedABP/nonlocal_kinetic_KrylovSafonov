# Terminal nonlinear spatial-phase barriers at and above order one

Version TNS1, 2026-10-24. **New auxiliary candidate; author reconstructed,
independent review requested.** This note applies the bounded-drift scalar
barrier to an exact transported nonlinear phase. Unlike the scalar-image
occupation estimate, its conclusion is a terminal probability bound with
the full kinetic clock. It retains a deterministic spatial regularity
hypothesis and does not prove arbitrary-set projected occupation.

Dependencies: the complete drift-free TVB profile construction, reconstructed
in `terminal_affine_barrier_audit.md`, frozen
`529d2f51b0a15b689ec3491a262a765b19c80666`, and the critical-order barrier
BDS2 in `bounded_drift_scalar_barrier.md`, frozen
`fe0f26c881efca2d6d490e785de4d57448596153`. The complete separate BDS audit
is `bounded_drift_scalar_barrier_audit.md`, frozen
`16be1cfa506a52676658018574b2a2380760ea73`.

## TNS1 — Exact statement and phase process

Fix d>=1, 1<=sigma<2, lambda,Lambda, and an actual global cutoff kinetic
process of the repository's full class: full additive lambda-stable
velocity noise, arbitrary Borel increment-even residual density between
the stable bounds, and exact `dX=V dt`. Stop it at the first exit tau_D
from a bounded phase-space rectangle D, with |v|<=R before exit. All
constants below are uniform in the physical cutoff and coefficient
oscillation.

Let psi be real C2 on the relevant time strip and all spatial points, with
all first and second derivatives bounded, and assume

\[
 0<a_*\le |\nabla_x\psi(t,x)|\le A_*
 \tag{TNS1.1}
\]

on the stopped spatial rectangle. The global derivative assumptions can
be replaced by a C2 extension with the stated bounds on a neighborhood
of that rectangle; only values at its spatial points occur in the jump
calculation. The phase itself need not be bounded.

There are 0<alpha<1 and C<infinity depending only on the structural
parameters, D and the stated phase bounds, such that for every 0<T<=1,
0<r<=1, deterministic initial state in D and center c,

\[
 \boxed{\quad
 \mathbb P\{T<\tau_D,
             |\psi(T,X_T)-c|<r\}
 \le C\left(\frac{r^\sigma}
                       {r^\sigma+T^{1+\sigma}}\right)^\alpha.
 \quad}
 \tag{TNS1.2}
\]

The same estimate holds conditionally from any deterministic or stopping
starting time, for the shifted deterministic phase and a remaining
horizon at most one, whenever the stated bounds persist. No closure of
the scalar phase as a Markov process is assumed.

For a fixed terminal time T, put l=T-t and

\[
 D\psi=\psi_t+\nabla_x\psi\cdot v,
 \qquad Z_t=\psi(t,X_t)+lD\psi(t,X_t,V_t).
 \tag{TNS1.3}
\]

The exact kinetic transport calculation gives

\[
 T[\psi+lD\psi]
 =l T(D\psi),\qquad
 T(D\psi)=\psi_{tt}+2v\cdot\nabla_x\psi_t
                            +v^T D_x^2\psi\,v.
 \tag{TNS1.4}
\]

Thus the predictable drift of Z has magnitude at most Bl before exit,
for a fixed B. A velocity jump w changes Z by
`l grad_x psi(t,X_t) dot w`. For t<T its scalar jump density is even
and is between

\[
 l^\sigma\ell |z|^{-1-\sigma}
 \quad\hbox{and}\quad
 l^\sigma L |z|^{-1-\sigma},
 \qquad
 \ell=c_{d,\sigma}\lambda a_*^\sigma,
 \quad L=c_{d,\sigma}\Lambda A_*^\sigma.
 \tag{TNS1.5}
\]

There is no continuous martingale covariance. Projection does not add a
compensation drift, because all relevant increment measures are even.
In particular the actual drift remains exactly TNS1.4, regardless of
the state dependence of the original kernel. Finally
`Z_T=psi(T,X_T)`, which is the terminal variable of interest.

## TNS2 — Critical order one

Suppose sigma=1. Define the remaining noise clock

\[
 q(t)=\int_t^T(T-s)\,ds=(T-t)^2/2.
\]

Let U_r(q,y) be the BDS2 bounded-drift supersolution with parameters
ell,L,B. It satisfies

\[
 \partial_q U_r-\mathcal M^+_{\ell,L}U_r
                         -B|\partial_yU_r|\ge0,
 \quad U_r(0,y)\ge1_{\{|y|<r\}},
 \quad 0\le U_r(q,y)\le C(r/(r+q))^\alpha.
 \tag{TNS2.1}
\]

Here `0<=q<=1/2`, within the proved BDS horizon. For the actual process,
the combined drift of `U_r(q(t),Z_t-c)` is at most

\[
 l[-\partial_qU_r+\mathcal M^+U_r+B|\partial_yU_r|]\le0.
\]

The bounded nonnegative stopped test therefore yields

\[
 \mathbb P\{T<\tau_D,|\psi(T,X_T)-c|<r\}
       \le C(r/(r+T^2/2))^\alpha.
\]

This is TNS1.2 after a fixed numerical change of C. The exponent may
depend on B. In particular no smallness of the phase curvature or its
time derivatives is imposed.

## TNS3 — Above order one: integrable drift cost

Suppose 1<sigma<2. Use the drift-free scalar TVB supersolution
`U_r^0(q,y)` with parameters ell,L and exponent alpha_0. Its profile
gives

\[
 \partial_qU_r^0-\mathcal M^+U_r^0\ge0,
 \quad
 |\partial_yU_r^0|\le C(r^\sigma+q)^{-1/\sigma}U_r^0,
 \quad
 0\le U_r^0\le C[r^\sigma/(r^\sigma+q)]^{\alpha_0}.
 \tag{TNS3.1}
\]

Put `q(l)=l^(1+sigma)/(1+sigma)` and define

\[
 G_r(l)=CB\int_0^l
             u(r^\sigma+u^{1+\sigma}/(1+\sigma))^{-1/\sigma}du.
 \tag{TNS3.2}
\]

The constant C here is the logarithmic-derivative constant in TNS3.1.
Uniformly in r,

\[
 0\le G_r(l)
 \le CB(1+\sigma)^{1/\sigma}
                 \frac{\sigma}{\sigma-1}l^{1-1/\sigma},
 \qquad 0\le l\le1.
 \tag{TNS3.3}
\]

This is exactly the integrability of `u^(-1/sigma)` at zero. Now use

\[
 F(t,z)=e^{G_r(T-t)}
                   U_r^0(q(T-t),z-c).
\]

Its combined drift along Z is at most

\[
 e^{G_r(l)}\{
 -G_r'(l)U_r^0
 +l^\sigma[-\partial_qU_r^0+\mathcal M^+U_r^0]
 +Bl|\partial_yU_r^0|\}\le0.
 \tag{TNS3.4}
\]

The last inequality follows from TNS3.1 and the exact derivative of
G_r. At the terminal time G_r(0)=q(0)=0, so the test dominates the
terminal slab indicator. At the initial time its supremum is at most

\[
 C e^{CB(1+\sigma)^{1/\sigma}\sigma/(\sigma-1)}
 \left(\frac{r^\sigma}
       {r^\sigma+T^{1+\sigma}/(1+\sigma)}\right)^{\alpha_0}.
\]

Stopping and discarding the nonnegative exit value proves TNS1.2.
The exponent alpha_0 is independent of B, while the prefactor need
not remain bounded as sigma decreases to one. TNS2 handles that
endpoint by a different argument.

For both proofs, bounded-test Dynkin is applied first with compact
localizing times. The test is bounded and nonnegative, including
overshoots in v, so localization is removed without a first velocity
moment. The C2 phase supplies exactly the C1 transport and C2 velocity
regularity needed for this test; no third phase derivative occurs.

## TNS4 — A Borel-time family of spatial level sets

For each deterministic terminal t, suppose g_t(x) is a spatial C2
function with the same uniform first/second spatial derivative bounds
and the same nonvanishing-gradient lower bound on the stopped
rectangle. The family may be merely Borel in t; no time derivative
of g_t is required. Freeze this one function throughout the comparison
interval by setting `psi(s,x)=g_t(x)`. Then TNS1.2 gives, for every t>0
and every Borel choice of scalar center c(t),

\[
 \mathbb P\{t<\tau_D,|g_t(X_t)-c(t)|<r\}
 \le C\left(\frac{r^\sigma}
                      {r^\sigma+t^{1+\sigma}}\right)^\alpha.
 \tag{TNS4.1}
\]

One may reduce alpha so `alpha(1+sigma)<1`. Integrating then yields

\[
 \mathbb E\int_0^{T\wedge\tau_D}
            1_{\{|g_t(X_t)-c(t)|<r\}}dt
 \le C\min\{T,r^{\sigma\alpha}T^{1-\alpha(1+\sigma)}\}.
 \tag{TNS4.2}
\]

The same conclusion holds for a Borel-time family of globally C1,1
spatial functions with uniform Lipschitz gradient and bounded first
derivative. Indeed spatial mollification gives smooth phases with
uniform Hessian bound, gradient at least a_*/2 on the rectangle for
all sufficiently small mollifier scales, and uniform function error
tending to zero. Apply TNS4.1 to radius `r+error` and pass to the
limit. For a local formulation the gradient lower bound is assumed
on a fixed neighborhood, so mollification does not leave its domain.

These are terminal and occupation bounds for regular curved spatial
level-set tubes. They do not give a modulus for arbitrary Borel sets
in time-position space. Neither an arbitrary measurable graph nor a
regularity assertion for the actual conditional mean is included.
No assertion is made here for sigma<1.
