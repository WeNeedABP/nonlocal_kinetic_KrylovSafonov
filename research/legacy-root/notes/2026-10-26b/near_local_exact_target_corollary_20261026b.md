# The saved estimate for an all-dimensional near-local order band

This is a **proper partial resolution** of the exact problem in
`launch_message.txt`, not a resolution for every `s in (0,1)`.

Inputs, with complete proofs and separate audits:

* `local_kinetic_viscosity_pucci_bridge_20261026b.md`, Git
  `04ffb067a9eeee263f6c70ec7e6af0c090d9b868`, audited by
  `local_viscosity_pucci_bridge_independent_audit_20261026b.md`, Git
  `b5b2c693f0253a75cc2defeb93b073b84b429ae0`.
* `near_local_weighted_holder_blowup_20261026b.md`, Git
  `641f2d21c126dde9c3f0aaaec72cc231fbc869b4`, audited by
  `near_local_weighted_blowup_parent_audit_20261026b.md`, Git
  `02b1b8056375f31d5b519925c317995e7b3e40d6`.

The first input uses the explicitly identified diffusion estimates and
geometric argument of Hao--Zhang, arXiv:2609.15534v1. The additional
viscosity and one-sided-time bridge is proved in the repository; the
paper's strong-solution theorem is not silently applied to viscosity
limits.

## NTC1. Precise partial conclusion

For every `d>=1` and `0<lambda<=Lambda`, there exists
`s_bar=s_bar(d,lambda,Lambda)<1` such that the answer to the saved problem
is affirmative whenever `s_bar<s<1`. The exponent and constant have only
the dependencies allowed in that problem. No continuity of the base
variables and no source--receiver symmetry are added.

Indeed let `sigma=2s`. Choose a structural
`0<alpha<min(1,alpha_0)`, where alpha_0 is the local Liouville exponent for
the matrix ellipticity constants in NLB1. The audited normalized result
provides `sigma_bar<2`, which we may increase to be greater than one,
and a uniform normalized kinetic `C^alpha` estimate for
`sigma_bar<sigma<2`. Set `s_bar=sigma_bar/2`.

## NTC2. Exact normalization within the original domain

Take any point `z_0=(t_0,x_0,v_0)` in the target core, set

\[
 \rho=1/16,\qquad a=(2-\sigma)\rho^\sigma,
\]

and define

\[
 g(t,y,w)=f(t_0+a t,\ x_0+a t v_0+a\rho y,\ v_0+\rho w).
                                                               \tag{NTC2.1}
\]

The image of `(-3,0] x B_3 x B_3` lies strictly inside the original
equation region. In fact `a<=1/16`, so its earliest time is at least
`1/2-3/16>0`; its spatial norm is at most
`1/2+3a/2+3a rho<1`; and its velocity norm is at most
`1/2+3rho<1`. For all w in `R^d` its image still lies in the original
whole-velocity strip D. These margins are uniform in the center point.

The chain rule and change of velocity increment give exactly

\[
 Tg=(2-\sigma)L_{\sigma,\widetilde k}g+\widetilde h,
 \quad \lambda\le\widetilde k(z,\zeta)=\widetilde k(z,-\zeta)
                       \le\Lambda,\quad
 \|\widetilde h\|_\infty\le a\|h\|_\infty.                 \tag{NTC2.2}
\]

Here the dimensionless kernel coefficient is
`rho^{d+sigma}|zeta|^{d+sigma}` times the original K at increment
`rho zeta`. The factor `a rho^{-sigma}=2-sigma` is the required
normalization. Thus NLB applies without changing the original
ellipticity ratio or introducing any extra base regularity.

## NTC3. Pairs and the requested Euclidean norm

For a pair of sufficiently close points in the target core, use the later
one as z_0. For a uniform threshold
`delta_0=delta_0(s)>0`, both points map into NLB's compact core
`(-1,0] x B_1 x B_1`. This follows directly from
`|Delta t|<a`, `|Delta v|<rho`, and
`|Delta x-Delta t v_0|<a rho`, after decreasing delta_0.

For the transformed second point z', the symmetric kinetic distance is
controlled by

\[
 \max\left\{
 (|\Delta t|/a)^{1/\sigma},\ |\Delta v|/\rho,
 \left(\frac{|\Delta x-\frac12\Delta t(v+v')|}{a\rho}
                                      \right)^{1/(1+\sigma)}
 \right\}.
                                                               \tag{NTC3.1}
\]

Since both original velocities have norm at most one half, this is at
most `C_s |z-z'|^{1/(1+sigma)}` for Euclidean distances at most one.
The normalized estimate consequently gives

\[
 |f(z)-f(z')|
 \le C_{d,s,\lambda,\Lambda}
       (\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)})
       |z-z'|^{\alpha/(1+\sigma)}.                            \tag{NTC3.2}
\]

For distances at least delta_0 the same estimate follows from the
`L^infinity` bound after increasing the constant. Adding the supremum
norm proves precisely the saved type of estimate, for example with the
uniform smaller exponent `alpha/3`. If one first works with caps strictly
below t=1, all constants above are independent of the cap; taking their
supremum covers the original open target interval `(1/2,1)`.

## NTC4. What remains

The threshold is existential and may depend on the full ellipticity
contrast. No explicit value is extracted. Most importantly, this proof
does not establish the requested estimate at an arbitrary fixed order
`0<s<=s_bar`, nor does it furnish a counterexample there. The remaining
full problem is the same all-kernel estimate for those lower orders.
