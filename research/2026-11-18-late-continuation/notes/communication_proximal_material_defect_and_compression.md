# The actual proximal fan has a paid two-sided material defect

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **PHJ31**, version 1.
Status: proved actual-source budget and exact smooth-branch identities.
No averaged endpoint inverse-capture estimate is asserted.

This note isolates the source term in the scalar proximal compression
problem. The material derivative is paid on the same NSE/SOF law:
no CPB stable-law budget is transferred to a Brownian-center law.
The generating function obeys a precise Hamilton--Jacobi identity
where a unique smooth selector exists. The already retained NBG
work is its center-convexity term. The remaining spatial derivative
of the material defect has not been paid.

## 1. Exact original construction and a fixed upper reference

The following complete sources were read at this use point:

- NSE, research/2026-11-04-window/core_native_brownian_center_envelope_law.md,
  blob 15ac751466206b6d6582058b09d1e3eaa28de537;
- SOF, research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md,
  blob 8722c1037b5281e83375a0a2b2e89c891a4c2300;
- NBG, research/2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md,
  blob 4e800bf771666424f65c879bafbe8883890a53a2;
- ICC, research/2026-11-08-endpoint-communication/notes/curvature_controls_inverse_center_compression.md,
  blob ec645fae8b92fc82f1f5a964c49ec7ac58f0be5e,
  and its complete audit 1b5b4da53356d7d240ab099989a0d307e94deb74.

Work at each original classical stage before the native limits.
Write \(F_i\) for NSE's confined upper potential, so on every
declared source compact
\[
 |TF_i+L_kF_i|\le C\alpha+o(\alpha),\qquad
 T=\partial_t+v\partial_x, \quad \lambda\le k\le\Lambda.
                                                               \tag{PHJ1}
\]
All receiving values and the original stable tail are retained.

It is convenient to replace its time-varying maximum \(M_i(t)\)
by the fixed reference \(\overline M_i=\sup_{0\le t\le H}M_i(t)\).
On the declared strip,
\[
                0\le\overline M_i-M_i(t)\le C_H\alpha+o(\alpha).
                                                               \tag{PHJ2}
\]
Here is a direct justification if needed in addition to the original
range bound. At a global classical maximum, the spatial gradient
vanishes and the full even generator is nonpositive, so (PHJ1)
gives the lower Dini derivative \(M_i'\ge-C\alpha-o(\alpha)\).
The fixed-field maximum is locally Lipschitz in time. Combine this
lower decrease bound with NSE1's upper total increase from time zero.
The global maxima lie in the valid original source region by NSE's
confinement. This proves (PHJ2).

Define the actual nonnegative normalized deficit and envelope
\[
 h_i={\overline M_i-F_i\over\alpha},\qquad
 D_i(t,x,c)=\inf_v\{h_i(t,x,v)+b|v-c|^2\}.              \tag{PHJ3}
\]
They have exactly the same active velocities as NSE. Replacing
\(M_i(t)\) by \(\overline M_i\) changes the normalized height only
by a bounded amount; it changes neither a velocity difference nor
the selected physical law. The center is still the original
\(C_t=Z+\sqrt2 B_t\), and \(X'\) is the selected active velocity
or its retained Young-measure mean.

For a broad initial \(Z\) uniform on \([-R,R]\), IFO31's actual
average initial receiver estimate gives the height/action constant
\(C_R\le C(1+R^\sigma)\), with the other SOF parameters fixed.
One may instead keep any fixed entrance of finite expected height.

## 2. A genuine two-sided material-work bound

Put
\[
 A_h(t,x,v)=\int|\delta_w^2h(t,x,v)|\,\nu(dw),
 \qquad H(t,x,v)=Th(t,x,v).
\]
At every valid classical source, (PHJ1) and increment evenness imply
\[
                    |H|\le C+{\Lambda\over2}A_h+o(1). \tag{PHJ4}
\]
If the original equation initially holds only essentially, this
pointwise bound follows from continuity of the two Pucci extremals
of the fixed smooth bounded field, exactly as in CPB's elementary
essential-source repair. Only that algebraic repair is used; no
law or CPB occupation estimate is imported.

NSE12--13 pay both signs of the original receiving curvature on
its actual selected scheme. Since \(A_h=\alpha^{-1}A_F\), they give,
with the same source localization, full receivers, and limiting order,
\[
 E\int_{\rm alive}\!\int A_h(t,X_t,v)\,\mu_t(dv)\,dt\le C_R,
\quad
 \boxed{\ E\int_{\rm alive}\!\int|H(t,X_t,v)|\,\mu_t(dv)\,dt
                                                   \le C_R.\ } \tag{PHJ5}
\]
At the mesh stage these are the corresponding sums at the actual
flight winners. The curvature passage is annulus first, then the
native limits, as in NSE. Fixed-stage \(H\) is not evaluated at
an independently copied receiver.

After the native limit, (PHJ5) may be retained as a signed material
work measure with bounded total variation on each fixed localization.
It does not identify a function \(Th_\infty\), a spatial derivative
of that measure, or its value on a different law. That distinction
is essential in the calculations below.

## 3. Exact smooth-branch generating function

On a localized branch where the true minimizer \(g(t,x,c)\) is unique
and the needed classical derivatives exist, set
\[
 \mathcal H(t,x,c)={c^2\over2}-{D(t,x,c)\over2b}
  =\sup_v\left\{cv-{v^2\over2}-{h(t,x,v)\over2b}\right\}.          \tag{PHJ6}
\]
It is convex in \(c\), and the envelope identities are
\[
 \mathcal H_c=g,\quad \mathcal H_x=-{h_x(t,x,g)\over2b},
 \quad\mathcal H_t=-{h_t(t,x,g)\over2b}.
\]
Therefore
\[
 \boxed{\quad
 \mathcal H_t+\mathcal H_c\mathcal H_x
                    =-{H(t,x,g)\over2b},\qquad
 \mathcal H_{cc}=g_c\ge0.
 \quad}                                                       \tag{PHJ7}
\]
Equivalently,
\[
 D_t+\left(c-{D_c\over2b}\right)D_x=H(t,x,g),
 \qquad g=c-{D_c\over2b}.                                    \tag{PHJ8}
\]
These are equalities, not just the upper material inequality obtained
by discarding positive receiving curvature.

Under the actual \(dX=g\,dt\), \(dC=\sqrt2\,dB\) on this branch,
Itô's formula gives
\[
 d\mathcal H(t,X_t,C_t)
       =\left(g_c-{H(t,X_t,g)\over2b}\right)dt
                               +\sqrt2\,g\,dB_t.       \tag{PHJ9}
\]
Thus \(g_c\) is the favorable energy production, while the entire
material defect is paid by (PHJ5). In particular its expected time
integral is bounded on a fixed smooth localization using the height
and center-moment bounds.

For nonsmooth or multiple active branches, one must use NBG's actual
finite Gaussian step, rather than assert (PHJ9) as an Itô formula for
a rough joint envelope. The generating function in (PHJ6) differs
from NBG's convex \(\Phi\) by only a time-independent constant.
Its conditional Gaussian Bregman gap is exactly NBG2, and NBG5--9
already give a positive retained work measure with bounded mass.
No ordinary-time Hessian trace in a rough native limit is claimed.

## 4. Endpoint compression and its free-transport cancellation

On a smooth scalar ordered family with \(C_t^z=z+\sqrt2B_t\), let
\(J_t=\partial_zX_t^z\), with common initial spatial point. Then
\[
 J'_t=g_xJ_t+g_c,\qquad J_0=0.
\]
Consequently \(Q_t=J_t-t\) satisfies the exact equation
\[
 Q'_t=g_xQ_t+\mathcal K_t,\qquad
 \mathcal K_t=g_c+t g_x-1
       =-{D_{cc}+tD_{xc}\over2b}.                      \tag{PHJ10}
\]
The instantaneous negative \(g_x\) alone is therefore not the right
compression ledger; the center response can compensate it.

There is an exact test of this distinction. For a purely spatial
free-transported profile
\[
                         h(t,x,v)=h_*(x-tv),
\]
the envelope has the form \(D(t,x,c)=d_t(x-tc)\). Thus
\[
                         g_c+t g_x=1.                 \tag{PHJ11}
\]
At smooth points (PHJ10) gives \(J_t=t\). More generally, choose
equivariant actual minimizers in the Euler scheme. The transformation
\((x,v,c)\mapsto(x+tz,v+z,c+z)\) leaves both the profile and its
quadratic penalty unchanged, so induction on each actual mesh gives
\[
                         X_t^z=X_t^0+tz.              \tag{PHJ12}
\]
This passes to the same jointly retained limits. No future Brownian
conditioning is used in the selection. Spatial feedback may be large,
yet there is exact inverse capture in this particular geometry.

The restriction “purely spatial” matters. A general free-transported
profile \(h_*(x-tv,v)\) retains a separate velocity argument and does
not obey (PHJ11). Nor does this diagnostic claim that every such
transported profile satisfies the native full nonlocal source bound.

## 5. The remaining averaged estimate

IFO31 shows that a sufficiently strong actual inverse-image density
cap, for example \(1/(2\kappa Rt)\) with \(\kappa>1/2\), combines with
the source-paid \(o(R^2)\) fan displacement to force native overlap.
ICC already controls same-fiber center response at \(\sigma\ge1\);
it does not move that comparison to different physical positions.

The newly explicit quantity available for the moving-fiber problem
is the scalar \(H\) in (PHJ5)--(PHJ9), with its correct law. To use
(PHJ10) one still needs a weak, source-sensitive estimate for the
kinetic mixed derivative \(D_{cc}+tD_{xc}\), or an equivalent
upper-density estimate for the sampled endpoint. Differentiating
(PHJ7) introduces derivatives of \(H\) that (PHJ5) does not pay.

A stochastic integration-by-parts argument could try to move those
derivatives onto actual Gaussian center tests. It must retain their
norm, the position dependence of the selected family, the Bregman
work measure, and the actual change-of-law cost. Treating a
conditional future Brownian path as independent of that feedback
would discard the same unresolved term. No such averaged capture
bound is asserted here.

