# Log-fast transverse tails do not inherit the Gaussian frozen-current bound

**LTF30 v1, 18 November 2026. Author: /root.**
Status: complete auxiliary countertest; independent audit requested.
This is a limitation of a proposed pointwise observation-kernel estimate,
not a counterexample to the original Hölder problem or to the conditional
native FLG/SAC route.

## 1. Exact claim being tested

The compatible kinetic Gramian in FKG30 has derivative in the actual
instantaneous mark direction. For a Gaussian, the frozen-label kernel
can admit a relative lower current bound because its stable incoming
gain overwhelms its adverse dilation far along that direction.

That pointwise conclusion cannot be imported into the new log-fast
observation. Even for one constant admissible stable row, there is no
constant \(C\), uniform in the observation center and in the small
heavy-component weight, for
\[
 (T+L)G_r\ge-CG_r/r.
 \tag{1}
\]
Here \(T\) acts in the future free chart and the remaining age is
\(r=T_*-t\). The countertest below concerns (1). It does not assert
failure of an integrated optimized native-risk inequality, whose
actual label, curvature and receiver reserves are additional terms.

## 2. Compatible coordinates at one age

Take \(d=1\), any fixed \(0<\sigma<2\), and fix \(r=1\).
Let
\[
 D_r=(r,1)^\top,\qquad
 \Gamma_r=\int_0^r u^{2/\sigma-1}D_uD_u^\top\,du.
\]
Write \(B=\Gamma_1^{-1/2}D_1\), so
\[
 |B|^2=2+4/\sigma.
\]
Choose a unit vector \(e\) parallel to \(B\), and a perpendicular unit
vector \(e^\perp\). For \(R\to\infty\), put
\[
 z_R=R(e+e^\perp)/\sqrt2.
\]
Every actual velocity mark translates \(z_R\) along the \(e\)-line.
Its perpendicular component remains \(R/\sqrt2\).

Let \(1<\beta<2\), and use the normalized radial kernel
\[
 g(z)=Z_\beta^{-1}
       \exp\{-F(|z|)\},\qquad
 F(u)=[\log(e+u^2)]^\beta.
 \tag{2}
\]
It is positive and integrable with all polynomial moments. The
normalization cancels from every ratio below.

## 3. The complete stable generator is negligible relative to this tail

For any one constant positive stable multiplier \(q_0\), define the
paired line generator
\[
 {\cal L}g(z)
 =\frac{q_0}{2}\int_{\mathbb R}
 [g(z+Bw)+g(z-Bw)-2g(z)]|w|^{-1-\sigma}\,dw.
\]
Then
\[
 \frac{|{\cal L}g(z_R)|}{g(z_R)}\longrightarrow0.
 \tag{3}
\]

Here is a direct full-mark bound. Put
\[
 L_R=\log(e+R^2),\qquad
 \ell_R=R/L_R^{\beta-1}.
\]
Constants below may depend on the fixed \(\sigma,\beta,B,q_0\).

On the line segment \(|w|\le c\ell_R\), the radius stays comparable
to \(R\), the logarithmic gradient of \(g\) is at most
\(CL_R^{\beta-1}/R\), and its logarithmic Hessian is at most
\(CL_R^{\beta-1}/R^2\). The relative Hessian of \(g\) is therefore
at most \(CL_R^{2\beta-2}/R^2\), uniformly along this segment, with
a bounded relative value ratio. Pairing and integration give
\[
 \frac1{g(z_R)}
 \int_{|w|\le c\ell_R}
 |g(z_R+Bw)+g(z_R-Bw)-2g(z_R)|
 |w|^{-1-\sigma}\,dw
 \le C R^{-\sigma}L_R^{\sigma(\beta-1)}.
 \tag{4}
\]

For every real \(w\), the perpendicular component gives
\[
 |z_R+Bw|\ge R/\sqrt2.
\]
Since \(g\) is radially decreasing,
\[
 \frac{g(z_R+Bw)}{g(z_R)}
 \le \exp\{F(R)-F(R/\sqrt2)\}
 \le \exp\{CL_R^{\beta-1}\}.
\]
The same holds for the other receiver. Hence the complete remaining
tail costs at most
\[
 C\ell_R^{-\sigma}\exp\{CL_R^{\beta-1}\}
 =C R^{-\sigma}L_R^{\sigma(\beta-1)}
          \exp\{CL_R^{\beta-1}\}.
 \tag{5}
\]
This tends to zero because \(\beta-1<1\). Equations (4)--(5) prove
(3), retaining both small-mark pairing and all large marks.

The argument is not a large-mark omission: the fixed transverse
component prevents any physical mark from reaching the central peak
of the observation kernel.

## 4. The compatible adverse dilation still diverges

Set
\[
 G_r(Y)=(\det\Gamma_r)^{-1/2}
             g(\Gamma_r^{-1/2}Y).
\]
The exact radial identity from FKG30 is
\[
 r\partial_r\log G_r
 =-Q+\beta\,
   \frac{[\log(e+|z|^2)]^{\beta-1}}{e+|z|^2}
        |B_r^\top z|^2,\qquad Q=1+2/\sigma.
 \tag{6}
\]
At \(r=1,z=z_R\), \(|B^\top z_R|^2=|B|^2R^2/2\). Thus
\[
 \partial_r\log G_r\big|_{r=1,z_R}
 =-Q+\frac{\beta|B|^2}{2}
       L_R^{\beta-1}\frac{R^2}{e+R^2}
 \longrightarrow+\infty.
 \tag{7}
\]

The true future free chart \(\Xi_t=(X_t+rV_t,V_t)\) cancels deterministic
kinetic transport. A physical velocity mark has direction \(D_r w\).
Consequently its frozen kernel current is
\[
 (T+L)G_r=-\partial_rG_r+L_{D_r}G_r.
\]
Combining (3) and (7),
\[
 \frac{(T+L)G_r}{G_r}\bigg|_{r=1,z_R}
 \longrightarrow-\infty.
 \tag{8}
\]
This disproves the uniform pointwise bound (1).

## 5. A small legal heavy component does not make the bound uniform

Let \(j\) be a fixed smooth positive Student density in the future free
coordinates, and replace \(G_r\) by
\[
 G_r^\epsilon=(G_r+\epsilon j)/(1+\epsilon).
\]
Choose
\[
 \epsilon_R=\exp[-2F(R)].
\]
At \(r=1,Y_R=\Gamma_1^{1/2}z_R\), the ratio
\(\epsilon_R j(Y_R)/G_1(Y_R)\) tends to zero. The full line generator
of \(j\) is uniformly bounded, by its bounded Hessian and value, so
\(\epsilon_R |L_{D_1}j(Y_R)|/G_1(Y_R)\to0\) as well. The fixed heavy
component has no age derivative. Therefore (8) persists for the
legal positive mixture as \(\epsilon_R\downarrow0\).

The same conclusion holds for a kinetically scaled Student component:
its age derivative divided by its own density is bounded, and its
extra weighted contribution is negligible with this choice of
\(\epsilon_R\).

This is compatible with the proposed log-fast full-mark Fenchel
schedule. If \(\log(1/\epsilon_R)=qD\), choose
\(q\to\infty,\ D=q^a\) with \(a(\beta-1)<1\), and solve for \(R\).
The inverse-power mark bound may then remain uniformly controlled,
while the separate frozen dilation bound (1) still fails. They are
different claims.

## 6. Consequence for the active proof attempt

The new log-fast observation can provide favorable power/clock
parameters without providing a Gaussian frozen-current estimate.
Any completion must retain the actual native curvature, fold, power
Fenchel, or augmented-clock terms in its signed comparison. The
present countertest does not discard those terms in a purported
counterexample to the original theorem.

Next action: check the exact native augmented-envelope derivative
with its declared full receivers and time faces. Do not replace its
unpaid signed residual by (1).
