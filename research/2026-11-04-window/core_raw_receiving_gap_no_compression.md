# Raw joint-envelope receiving work and directional noncompression

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: RGC. Status: exact auxiliary geometric estimate, with an
actual-law consequence from JSE. Independent audit requested.

This is a raw-value counterpart of the inherited RNC
(research/2026-11-01-window/direct_log_envelope_residual_no_compression.md,
blob 6349a1a834891c4e62e7ea92b23d5c0505895664).
RNC uses an exponential receiving residual at an upper test contact.
Here the nonnegative gap already paid by JSE supplies the work, and the
central envelope's own quadratic lower support supplies the receiving
comparison. No upper receiving test or test-Hessian bound is needed.
The conclusion remains a directional noncompression estimate, not a
density or common-component theorem.

## RGC1. Exact joint geometry

Fix physical time t and position x, and let
\[
G(c)=\sup_{y,v}\{F(y,v)-A|x-y-t(c-v)|^2-B|c-v|^2\},
\qquad A,B>0.
\tag{RGC1}
\]
The supremum is attained and continuous in the applications below;
one may first work with the finite classical input compacts of JSE.
Put
\[
b=B+At^2,\qquad m(y,v)=v-\frac{At}{b}y.
\tag{RGC2}
\]
Fix a central active input z_0=(y_0,v_0) at c, and write
\[
\eta_0=x-y_0-t(c-v_0),\qquad
p=2At\eta_0+2B(v_0-c).
\]
The quadratic support obtained by retaining this input is
\[
G(c+w)-G(c)\ge p\cdot w-b|w|^2.
\tag{RGC3}
\]
The translated-input comparison, which changes input v_0 to v_0+w
and output c to c+w, gives the individual nonnegative receiving gap
\[
H(w)=G(c+w)-G(c)-F(y_0,v_0+w)+F(y_0,v_0)\ge0.
\tag{RGC4}
\]
Its paired sum is exactly JSE's gap:
\[
\mathcal E(w)=H(w)+H(-w)
=\delta_w^2G(c)-\delta_w^2F(y_0,v_0)\ge0.
\tag{RGC5}
\]

Fix a unit vector e and d>0. Let z_+=(y_+,v_+) and z_-=(y_-,v_-)
be active inputs at c+de and c-de. Define their projected effective
displacements by
\[
\delta_+=e\cdot[m(z_+)-m(z_0)],\qquad
\delta_-=e\cdot[m(z_0)-m(z_-)].
\tag{RGC6}
\]
Both are nonnegative. Indeed, adding the two maximizing inequalities
at two centers gives monotonicity of the corresponding effective
input projection. Assume for the estimate that
\[
0\le\delta_+,\delta_-\le\delta.
\tag{RGC7}
\]
Only the displayed projection must be small; full input proximity is
not required.

## RGC2. The two maximizing comparisons

Let
\[
Q_c(y,v)=A|x-y-t(c-v)|^2+B|c-v|^2.
\]
For the positive center, source maximization and positive-center
maximization imply respectively
\[
F(z_+)-F(z_0)\le Q_c(z_+)-Q_c(z_0),
\]
\[
F(y_0,v_0+w)-F(z_+)
\le Q_{c+de}(y_0,v_0+w)-Q_{c+de}(z_+).
\]
The exact expansions are
\[
Q_c(y_0,v_0+w)-Q_c(z_0)=p\cdot w+b|w|^2,
\]
and
\[
Q_{c+de}(z)-Q_c(z)
=-2bd\,e\cdot\left[m(z)+\frac{At}{b}x-c\right]+bd^2.
\]
Consequently
\[
F(y_0,v_0+w)-F(z_0)
\le p\cdot w+b|w|^2-2bd(e\cdot w-\delta_+).
\tag{RGC8}
\]
The negative center gives the analogous bound with -e and delta_-.
Combining RGC8 with RGC3 yields
\[
H(w)\ge2bd(e\cdot w-\delta_+)-2b|w|^2,
\tag{RGC9}
\]
and its negative-cone counterpart. These estimates use the SAME
original input F and the SAME actual central contact as the JSE work.

## RGC3. Cone lower bound and inverse estimates

On the positive cone e.w >= 3|w|/4, when
\[
4\delta\le |w|\le d/4,
\]
RGC9 gives
\[
H(w)\ge\frac{bd}{2}|w|.
\tag{RGC10}
\]
The identical inequality holds on the opposite cone using z_-.
Since the complementary individual gap is nonnegative, integration
of the paired gap against the standard stable measure gives
\[
\mathscr E
:=\int_{\mathbb R^N}\mathcal E(w)|w|^{-N-\sigma}\,dw
\ge c_N b d\int_{4\delta}^{d/4} r^{-\sigma}\,dr,
\qquad \delta<d/16.
\tag{RGC11}
\]
Here N is the velocity dimension, while d is the scalar center
displacement. The constant c_N is positive and dimensional. With an actual row
a(w)>=l multiplying the gap, the right side is multiplied by l.
No integral restricted to a measure-zero velocity line is used.

For sigma=1, after a harmless dimensional adjustment of constants,
\[
\delta\ge \frac d{16}
\exp\left(-\frac{\mathscr E}{c_N b d}\right).
\tag{RGC12}
\]
For 1<sigma<2,
\[
\delta\ge\frac14
\left[
(d/4)^{1-\sigma}
+\frac{(\sigma-1)\mathscr E}{c_N b d}
\right]^{-1/(\sigma-1)}.
\tag{RGC13}
\]
Both formulas remain true when delta>=d/16 because their right sides
are no larger than d/16. These estimates rule out exact collapse of a
fixed center interval at a finite-work central contact when sigma>=1.

There is also a useful all-orders version. For every 0<sigma<2,
\[
\delta\le d/32
\quad\Longrightarrow\quad
\mathscr E\ge c_{N,\sigma}b\,d^{2-\sigma}.
\tag{RGC14}
\]
Indeed the radial interval [d/8,d/4] then lies inside the interval in
RGC11. At sigma<1 the lower integral remains finite as delta tends to
zero, so RGC11 does not exclude exact collapse merely from finite work.

In the following probabilistic statement the center displacement is
denoted h.

## RGC4. Consequence on the actual JSE law

Use the actual JSE output law and its retained active input measure.
For every fixed output state and central active input, let
C_h(theta) be the event that there exist active inputs at c+he and
c-he whose projected effective displacements are at most theta h.
One may choose measurable near-minimizers, or equivalently define the
event through the compact active graph. The finite-native graphs
supply an immediate measurable version; the limiting active graph is
closed on each localization.

For theta<=1/32, RGC14 applies pointwise on this event. Since
b_t=B+At^2>=B and JSE pays its nonnegative gap on this SAME law,
\[
E\int_0^1\int
 1_{C_h(\theta)}\,\mu_t(dy\,dv\,da)\,dt
\le \frac{C\alpha}{B h^{2-\sigma}}.
\tag{RGC15}
\]
The right side may of course be replaced by its minimum with 1.
This is not a transfer to another law. It follows directly from
JSE17 and the pointwise receiving comparison.

If A=B=alpha b_0, a fixed macroscopic compressed center band therefore
has time-probability at most C/(b_0 h^{2-sigma}). If B is held positive
while alpha tends to zero, that probability tends to zero. The
sigma>=1 inverse inequalities may also be integrated or combined
with Markov's inequality for the actual local gap clock.

## RGC5. What the work does not currently supply

The effective input m is forced by the Galilean quadratic form.
Replacing it by velocity v alone is invalid when the active input
position changes with the output center. At t=0 it reduces to v.

The estimate is weighted by the physical stable scale. If compression
is tested on a dyadic center scale h_j, the lower gap contribution on
its corresponding mark annulus is of order
\[
B h_j^{2-\sigma}.
\tag{RGC16}
\]
After using separated annuli, the available payment is therefore a
WEIGHTED count of compressed scales. Because sigma<2, these weights
are summable toward zero. It does not follow that the unweighted
number of compressed scales, a logarithmic Jacobian loss, or a density
norm is controlled. The scale at which the total alpha budget can pay
one such compressed band is
\[
h_*\asymp(\alpha/B)^{1/(2-\sigma)}.
\tag{RGC17}
\]
No assertion of regularity below h_* is made.

This is compatible with HMC's singular parameter occupation example:
absence of complete collapse of a fixed interval does not imply
absolute continuity of a monotone map or of its pushforward.
Likewise RGC15 alone gives no common component of the two kinetic
output occupations. A closing argument would need to turn the paid
receiving gap into a non-summable scale cost, or combine this estimate
with native transport/source constraints that control repeated fine
compression. That additional implication is not established here.
