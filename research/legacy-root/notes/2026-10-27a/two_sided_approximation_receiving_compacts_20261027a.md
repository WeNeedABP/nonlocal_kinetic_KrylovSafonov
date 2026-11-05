# Two-sided approximation on independently prescribed receiving compacts

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: precise interface addendum to the independently audited TVA proof.
The exact target remains unresolved.

The mathematical construction in
two_sided_classical_viscosity_approximation_20261027a.md was audited at
substantive Git blob b142d2a4df250ef186d695f634bfac7e065d3664. This
addendum makes explicit a choice already available in TVA2--TVA6:
the compact set on which approximation is requested need not be a
compact set on which the equation is imposed.

## TRC1. Independent equation and receiving sets

Use TVA1's fixed \(0<\sigma<2\), \(0<\lambda\leq\Lambda\), \(H\geq0\),
and bounded continuous \(u\) on an open time/spatial strip with every
receiving velocity. Let
\(\mathcal C_0=I\times X_0\times V_0\) have a slightly larger product
neighborhood on which

\[
                 M^-u-H\leq Tu\leq M^+u+H
\]

holds in the patched-test viscosity sense. Let \(K\) be ANY compact
subset of the continuity strip whose time projection is contained in
\(I\). There are the classical TVA approximants \(w_n\), with

\[
 \|w_n-u\|_{L^\infty(K)}\longrightarrow0,\qquad
 \|w_n\|_\infty\leq\|u\|_\infty+o(1),
\]

and the exact realizing equation

\[
 Tw_n={2-\sigma\over2}\int\delta_jw_n(z)\,k_n(z,j)
                |j|^{-d-\sigma}\,dj+h_n(z),
 \quad \lambda\leq k_n\leq\Lambda,\quad k_n(z,j)=k_n(z,-j),
 \quad |h_n|\leq H
\]

on one fixed neighborhood of \(\mathcal C_0\). No inequality for \(u\)
is required on \(K\setminus\mathcal C_0\), and no bound for \(h_n\) is
asserted there.

The approximants are constructed on TVA's larger closed time interval
\(J\), with \(I\) strictly inside \(J\), so the stated equation includes
an open time neighborhood of both endpoints of \(I\).

## TRC2. Proof by the choices in TVA

Fix a small tolerance \(\tau\). In TVA2 choose the velocity cutoff
radius large enough both to contain the velocity projection of \(K\)
and to make the modification of the tails in the good equation
neighborhood at most \(\tau\). Choose a smooth phase cutoff equal to
one on the union of \(K\) and the good equation neighborhood, with its
spatial support compactly inside the continuity strip. Its velocity
support is compact.

The invariant upper/lower envelopes converge locally uniformly to \(u\)
everywhere in the continuity strip, independently of where the viscosity
inequalities are assumed. Their subsequent mollifications have the
same convergence. Choose both parameters small enough that the smooth
functions \(a_0,b_0\) approximate \(u\) within \(\tau\) on the entire
compact support of the chosen cutoff. The JSR one-sided residual
estimates are used only in the fixed good equation neighborhood.

The common cutoff and the downward/upward shifts in TVA2 therefore
give globally ordered smooth barriers \(a,b\), within \(3\tau\) of \(u\)
on \(K\). The affine-time correction in TVA3 changes this bound by
at most \(4|J|\tau\). The source correction \(q\) in TVA4 is permitted
to absorb all endpoint residuals outside the good equation region.
It does not require that the phase cutoff and the source cutoff have
the same support.

Consequently TVA5's global comparison gives

\[
       a\leq w_\tau\leq b,\qquad
       \|w_\tau-u\|_{L^\infty(K)}\leq(3+4|J|)\tau.
\]

The exact realizing kernel and source in the good neighborhood are
unchanged. Let \(\tau\downarrow0\). This proves TRC1.

## TRC3. Diagonal convergence and weighted receiving tails

Take an increasing exhaustion \(K_n\) of the continuity strip restricted
to time interval \(I\), with every compact subset eventually contained
in \(K_n\), and use TRC1 with tolerance tending to zero. The equation
neighborhood can remain fixed throughout this choice. Then \(w_n\to u\)
locally uniformly on that whole strip and the same global norm bound
holds.

In particular, for every compact time/spatial base set \(B\) in the
strip and every fixed \(r>0\),

\[
 \sup_{(t,x)\in B,\ |v|\leq R_0}
 \int_{|j|>r}|w_n(t,x,v+j)-u(t,x,v+j)|
                   |j|^{-d-\sigma}\,dj\longrightarrow0.
\]

Indeed, split at a large finite receiver radius. On the finite part,
uniform convergence on one receiving compact gives convergence of
the integral, since \(|j|>r\). On the remaining part, the common global
bound gives a uniform \(C(\|u\|_\infty+1)R^{-\sigma}\) tail. First let
\(n\to\infty\), then \(R\to\infty\).

The same argument proves convergence with weight
\((1+|v'|)^{-d-\sigma}\) and for both \(v+j\) and \(v-j\). This is the
precise interface needed when a later nonlocal viscosity envelope uses
receivers outside the equation region. It asserts convergence for a
fixed bounded clipped input \(u\); a later limit in the clipping radius
requires its own explicit polynomial-growth tail estimate.

No sharp Holder seminorm is preserved or needed in this addendum.
