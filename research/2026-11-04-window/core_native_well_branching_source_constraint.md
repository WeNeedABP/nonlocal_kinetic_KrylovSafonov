# A native source constraint on fixed-shape velocity-well branching

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: NWC. Status: auxiliary calibration and contact-tail lemma;
independent audit requested. This is not a general rigidity theorem for
all NSE envelope laws.

Inputs: NSE, SCL, NET; the carrier-coding challenge discussed in this
window. The calculation tests the original native equation at receiving
velocities away from the selected well center. It therefore sees a
source cost that an equation imposed only on the selected carrier
would miss.

## NWC1. A compensated first-difference bound at one actual contact

Let \(F\) be a field with global maximum \(M\), and suppose \(v_*\)
maximizes
\[
F(v)-B|v-c|^2.
\]
Suppress the fixed \((t,x)\) coordinates and set
\[
D=M-[F(v_*)-B|v_*-c|^2],\qquad p=2B(v_*-c).
\]
Then \(D\ge0\), \(|p|\le2\sqrt{BD}\), and
\[
F(v_*+w)-F(v_*)-p\cdot w\le B|w|^2.
\tag{NWC1}
\]

Choose one even smooth cutoff \(\chi\), equal to one on \(|w|\le1\)
and zero on \(|w|\ge2\), and put
\[
q(w)=F(v_*+w)-F(v_*)-p\cdot w\,\chi(w).
\tag{NWC2}
\]
The paired identity is exact:
\(q(w)+q(-w)=\delta_w^2F(v_*)\).
Let
\[
N_*=\int(\delta_w^2F(v_*))_-\,\nu(dw).
\]
If \(N_*<\infty\), then
\[
\boxed{\int|q(w)|\,\nu(dw)\le C(N_*+B+D).}
\tag{NWC3}
\]

For \(|w|\le1\), NWC1 bounds \(q_+\) by \(B|w|^2\).
For \(|w|>1\), the global maximum bounds
\(F(v_*+w)-F(v_*)\le D\), and the compact cutoff contributes at most
\(C|p|\). Thus
\[
\int q_+\,d\nu\le C(B+D+|p|)\le C(B+D).
\]
Pointwise,
\(q_-(w)\le(\delta_w^2F(v_*))_-+q_+(-w)\).
Integration proves NWC3, including integrability of the negative part.
The estimate is valid at nonsmooth contacts whenever the displayed
finite curvature premise holds; no derivative of the row is used.

This is stronger than controlling far receivers by the crude
\(D r^{-\sigma}\) bound at a shrinking radius. The compensated linear
term and the quadratic contact inequality retain the necessary
cancellation.

## NWC2. Transfer of the collision bound to off-center local tests

Suppose \(0<L\le L_0\), where \(L_0\) is a fixed small number, and let
\(u\) be a test velocity with \(|u-v_*|\le C_0L\).
Assume the following two local bounds:
\[
|q(u-v_*)|\le C_0 B L^2,\qquad
\sup_{|w|\le r_0L}|\delta_w^2F(u)|\le C_0B|w|^2,
\tag{NWC4}
\]
for fixed positive \(r_0,C_0\). Then for every admissible original row,
\[
\boxed{|L_kF(u)|\le C(N_*+B+D).}
\tag{NWC5}
\]
The constant depends on the displayed fixed local constants and the
stable parameters, not on \(L\).

The small marks cost \(C B L^{2-\sigma}\le CB\).
For the other marks, write \(F\) as its constant value at \(v_*\),
the compensated \(q\), and the smooth cutoff-linear term.
When \(|w|\ge r_0L\),
\[
|u-v_*+w|\le(1+C_0/r_0)|w|.
\]
Thus the shifted stable weight is bounded by a fixed multiple of
\(\nu(u-v_*+w)\). The translated \(q\) terms are paid by NWC3.
The center subtraction costs
\[
|q(u-v_*)|\nu(|w|\ge r_0L)\le C B L^{2-\sigma}\le CB.
\]
The cutoff-linear operator is bounded by \(C|p|\), since \(u-v_*\)
stays inside the region where that function is exactly linear.
Finally \(|p|\le B+D\). This proves NWC5.

This lemma does not require a prescribed global well profile. Arbitrary
far receiving values are allowed, provided the actual contact and its
negative paired-curvature budget are retained.

## NWC3. Four receiving velocities detect a fan gradient

First work in one dimension. On a spacetime neighborhood suppose
\[
F(t,x,v)=h(t,x)-B L^2
                  \phi\!\left(\frac{v-S(t,x)}{L}\right)
                  +R(t,x,v)
\tag{NWC6}
\]
holds on a velocity interval containing the center and all four
receiving neighborhoods.
Here \(B,L\) are CONSTANT on that neighborhood, \(S,h\) are \(C^1\),
and \(\phi\) is even. Choose fixed \(0<b<a\) such that
\[
\Delta:=a\phi'(a)-b\phi'(b)\ne0.
\tag{NWC7}
\]
The profile is uniformly bounded with uniformly bounded first derivative
on the local center region, and has uniform \(C^2\) bounds near
\(\pm a,\pm b\). It may have an increasingly sharply rounded central
corner; no uniform second derivative at zero is required.

Assume \(|v_*-S|\le c_1L\), with a fixed \(c_1\) smaller than the
distance to the off-center test neighborhoods. On the full intervening velocity interval assume the second-derivative
bound below; the transport bound is needed at the four test points:
\[
|D_v^2R|\le C B,\qquad |TR|\le\eta_R.
\tag{NWC8}
\]
At a classical contact, the stationarity relation gives
\(p=\partial_vF(v_*)\). Hence, after subtracting the linear term
in NWC2, Taylor's formula for \(R\) and the bounded local profile
derivative show that NWC4 holds at all four test velocities
\(S\pm aL,S\pm bL\). The local second-difference part also follows
from the off-corner \(C^2\) bounds. NWC5 therefore controls the
collision term at these four original sources by the SAME actual
contact quantities \(N_*,B,D\).

For the main part of NWC6,
\[
TF=h_t+v h_x+
 B L\phi'((v-S)/L)(S_t+vS_x)+TR.
\]
Taking the sum at \(S\pm aL\) minus the sum at \(S\pm bL\) cancels
\(h_t+v h_x\) and \(S_t\) exactly. The remaining main term is
\[
2B L^2\Delta\, S_x.
\tag{NWC9}
\]
If the original native equation \(TF+L_kF=g\) has \(|g|\le\eta\)
at these sources, NWC5 yields
\[
\boxed{
B L^2|S_x|
\le C\{\eta+\eta_R+N_*+B+D\}.
}
\tag{NWC10}
\]

The cutoff-linear tail in NWC2 is essential: an uncontrolled odd
receiving component cannot simply be bounded by the paired curvature.
NWC1 supplies its compensation and NWC3 pays the remaining first
difference.

The same calculation works in any dimension for a radial profile.
Testing at \(S\pm aLe\) and \(S\pm bLe\), with a unit vector \(e\),
replaces \(S_x\) by
\[
e^T(D_xS)e=e^T\operatorname{sym}(D_xS)e.
\]
Thus the symmetric spatial gradient of a radial velocity-well center
is constrained. No estimate on a purely antisymmetric rotation is
claimed or needed for this test.

## NWC4. A simpler globally prescribed-well version

If \(R=0\) and NWC6 is valid on ALL receiving velocities, with
\(\phi\) globally bounded and uniformly \(C^2\) only near the four
off-corner tests, then directly
\[
|L_kF(S\pm aL)|+|L_kF(S\pm bL)|
\le C B L^{2-\sigma}.
\]
The proof splits the scaled mark integral at a fixed distance from
the corners. The small marks see the local \(C^2\) bound; the rest
see only boundedness. The constant is uniform as a central smoothing
width tends to zero.

In that special case the stronger pointwise formula is
\[
|S_x|\le C\left(L^{-\sigma}
                  +\frac{\eta}{B L^2}\right).
\tag{NWC11}
\]
For a quadratic local profile, one could use the center and two
off-center velocities. Four off-center velocities are preferable
for a V-shaped pinning profile because they avoid any curvature
singularity at its rounded center.

## NWC5. Essential source bounds and native far receivers

For a globally classical receiving profile with an essential source
bound, the off-center operator bounds hold uniformly in a neighborhood
of each test velocity. The continuous transport derivative then
inherits the same bound at the test by approaching through equation
points.

For the NCI fields with Borel far receivers, use a finite receiving
radius first. Its absolute Pucci bound is continuous near each
off-center test. The remaining tail is bounded uniformly by NCI's
literal polynomial envelope together with the explicit confinement.
On a fixed source compact, that bound is of the form
\[
C R_0^{\alpha-\sigma}
  +C\alpha R_0^{\beta-\sigma},
\]
up to the fixed source-compact constants. Choose \(R_0\) large at
fixed alpha and then \(n\) large enough that this entire finite
receiving region is classical. A further slow diagonal makes the
tail remainder \(o(\alpha)\). This gives NWC10 with that additional
vanishing error.

This passage uses neither continuity of the Borel tail operator nor
an assumed equation value on a null-set receiving fiber.

## NWC6. Consequence for fixed-width grid-carrier pinning

Suppose a candidate NSE family is built, on each grid cell of length
\(\delta\), from a fan
\[
S(t,x)=\frac{x-\xi}{t-t_j}
\]
and a local well of the fixed shape NWC6, with width \(L_\delta\)
constant within that cell. Assume the claimed pinning event places
the actual selected winner in the center region required above, and
the same local constants apply on the middle half of each cell.

For NSE, \(B=b\alpha\), \(\eta+\eta_R\le C\alpha\), and
\[
E\int_0^1(N_*+D)\,dt\le C\alpha.
\]
Integrating NWC10 along the actual pinning event therefore gives
\[
E\int_0^1 1_{\rm pin}
         L_\delta^2 |S_x(t,X_t)|\,dt\le C_b.
\tag{NWC12}
\]
On the middle half of each cell,
\(|S_x|=(t-t_j)^{-1}\ge\delta^{-1}\).
Hence a pinning probability tending to one on a fixed positive
fraction of total time is incompatible with
\[
L_\delta^2/\delta\longrightarrow\infty.
\tag{NWC13}
\]

For a Brownian center to remain within one carrier interval whose
slope is fixed from the past at the start of each cell, on essentially
every fine cell, the conditional elementary Gaussian tail requires
its pinning width to dominate \(\sqrt{\delta}\) by a diverging factor.
The fixed-shape well mechanism would therefore violate NWC12.
This excludes that specific implementation of the carrier coding
under the full native source and actual curvature premises.

The statement is conditional on the local shape, fixed within-cell
parameters, and actual-winner pinning event just listed. It does not
show that every rough monotone drift must have the same form.

## NWC7. Variable depth or width is a separate obligation

The fixed-parameter scope cannot be dropped. In one dimension take
\[
F=h-A(t)\phi((v-S(t,x))/L(t)).
\]
The exact four-point transport combination is
\[
2A\left[
 (S_x+L'/L)\,\Delta(y\phi'(y))
 -(A'/A)\,\Delta\phi
\right],
\tag{NWC14}
\]
where each delta means the value at \(a\) minus the value at \(b\).
These extra terms may cancel the fan gradient.

For a quadratic profile, \(y\phi'=2\phi\). For example a depth
proportional to \((t-t_j)^2\) can make the local potential
\[
-B_0|x-\xi-(t-t_j)v|^2
\]
exactly transport invariant. A bounded invariant cutoff has the same
transport cancellation. Thus NWC10 must not be advertised as a
general fan no-go theorem.

For a locally linear V profile, \(y\phi'=\phi\) at the test radii.
The controlled quantity in NWC14 becomes
\[
S_x-\partial_t\log\!\left(\frac{A}{B_{\rm env}L}\right)
\]
when the envelope penalty \(B_{\rm env}\) is fixed.
The expression in parentheses is proportional to the effective
pinning width in the Brownian center. A fan therefore interacts with
the growth of that width, rather than only with the profile's velocity
length scale. A possible repeated-reset cost still needs its own
proof; it is not included in NWC12.

NWC establishes a paid source-versus-branching constraint for the
specified local well family. Extending it to variable wells or to
arbitrary native envelope graphs remains an executable research
task. The original Hölder target is unresolved.
