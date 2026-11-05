# Small-exponent extremizers: sharp cones and almost-pure velocity fibres

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: written auxiliary proof; /root/direct_hitting independently checked
ZEP1--4 and found no immediate issue, including the terminal-cap sign.
A full parent reconstruction is requested.
This note sharpens the structure of a possible lower-order endpoint
failure. It supplies no comparison between different time/spatial fibres.

Inputs are the weighted blowup in
fixed_order_viscosity_liouville_openness_20261027.md (FVO) and its geometry
source near_local_weighted_holder_blowup_20261026b.md (NLB). The good-order
equivalence is in good_parameter_openness_liouville_equivalence_20261027a.md.
The finite-radius classical companion is
actual_power_contact_velocity_flattening_20261027a.md (VFC). Its VFC6
gives a sharp receiving-hole obstruction to an average-to-supremum
upgrade. These are complementary versions of the same contact mechanism.
All estimates below concern one fixed \(0<\sigma<2\) and fixed
\(d,\lambda,\Lambda\).

## ZEP1. A smooth homogeneous gauge and sharp normalization

Use the symmetric left-invariant homogeneous gauge
\[
 \rho(z,z')=
 \left(
 |t-t'|^{8/\sigma}+|v-v'|^8+
 \left|x-x'-{t-t'\over2}(v+v')\right|^{8/(1+\sigma)}
 \right)^{1/8}.                                      \tag{ZEP1.1}
\]
It is equivalent to NLB's max gauge, with fixed comparison constants.
It is \(C^2\) jointly away from the diagonal: all inner powers exceed
two at the coordinate axes, and the outer power is smooth away from
zero. Homogeneity and left invariance are exact.

The weighted blowup can be performed with this gauge and with pairs
attaining \(1-\varepsilon_n\) of the weighted supremum, where
\(\varepsilon_n\downarrow0\), in place of the half-maximizers in NLB.
The resulting ancient limit can then be normalized to satisfy
\[
 [u]_{C^\alpha_\rho((-\infty,0]\times\mathbb R^{2d})}\le1,\qquad
 u(0)=0,\quad u(z_*)=1,\quad \rho(0,z_*)=1,\quad t_*\le0. \tag{ZEP1.2}
\]
The sign may be changed to make the second value positive.

Here is the extra boundary-weight detail needed for the constant ONE.
With \(b(z)=\min(1,\inf_{y\notin E}\rho(z,y))\), the smooth gauge obeys
\[
 {b(z')\over b(z)}
   =1+O\!\left((\rho(z,z')/b(z))^\kappa\right),
 \qquad \kappa=\min(1,\sigma),                        \tag{ZEP1.3}
\]
whenever \(\rho(z,z')/b(z)\to0\). To see this, use left translation and
dilation to make \(\rho(z,y)=1\). A displacement of gauge size \(r\ll1\)
has Euclidean coordinates bounded by \(C r^\kappa\). The gauge is
uniformly Lipschitz on the resulting compact off-diagonal annulus, so
\(\rho(z',y)=1+O(r^\kappa)\). Undo the scaling and take infima over
the complement; the lower estimate is uniform over all such \(y\),
and the upper estimate follows from almost-minimizing \(y\). The cap
at one does not change the assertion.

For each fixed normalized compact set, its original points are within
\(O(r_n)\) of the selected pair while \(r_n/b_n\to0\). Consequently all
their weights divided by \(b_n\) tend to one. The weighted seminorm
bound, divided by the almost-maximizing pair amplitude, tends to
\(\rho(z,z')^\alpha\) exactly. FVO's local compactness and tail passage
are unchanged by an equivalent homogeneous gauge. This proves (ZEP1.2).
In particular, if the fixed-order estimate fails for every positive
exponent, such profiles exist for every sufficiently small \(\alpha>0\).

## ZEP2. The endpoint fibre theorem

Suppose \(u\) satisfies (ZEP1.2) and the homogeneous viscosity sandwich
\[
 M^-u\le Tu\le M^+u
\]
on \(t<0\), with a continuous trace at zero. Assume
\[
 0<\alpha\le\alpha_*:=\min(\sigma/2,1/2).
\]
Fix any smooth even compactly supported velocity cutoff \(\chi\) equal
to one near zero. There are vectors \(p_0,p_*\in\mathbb R^d\), satisfying
\[
 |p_0|+|p_*|\le C\alpha,                             \tag{ZEP2.1}
\]
such that
\[
 \begin{split}
 &\int_{\mathbb R^d}
 \left|u(0,0,w)-p_0\cdot w\,\chi(w)\right|
                 |w|^{-d-\sigma}\,dw\\
 &\quad+
 \int_{\mathbb R^d}
 \left|u(t_*,x_*,v_*+w)-1-p_*\cdot w\,\chi(w)\right|
                 |w|^{-d-\sigma}\,dw
 \le C\alpha.                                      \tag{ZEP2.2}
 \end{split}
\]
The constant depends only on the fixed structural data and the cutoff.
It does not depend on the profile, its exponent, or its normalized
second point. In particular,
\[
 \int |\delta_wu(0)|\,|w|^{-d-\sigma}\,dw+
 \int |\delta_wu(z_*)|\,|w|^{-d-\sigma}\,dw
                 \le C\alpha.                     \tag{ZEP2.3}
\]
These are actual absolute-integrability statements, not signed
principal-value identities.

## ZEP3. Lower touching cone and its integrable negative part

The sharp seminorm gives the global lower bound
\[
 u(z)\ge q(z):=1-\rho(z,z_*)^\alpha,\qquad q(0)=u(0)=0.
                                                        \tag{ZEP3.1}
\]
The normalized point \(z_*\) ranges over a fixed compact set, and is a
distance one from zero. Thus \(q\) is smooth enough on a fixed
neighborhood of zero, with
\[
 |Tq(0)|+|D_vq(0)|+\sup_{\text{that neighborhood}}|D_v^2q|
                                                        \le C\alpha. \tag{ZEP3.2}
\]
The same holds for the phase derivatives needed in the viscosity test.
Indeed, differentiating \(r^\alpha\) at \(r\) bounded away from zero
produces a factor \(\alpha\); derivatives of the gauge there are
uniformly bounded.

For small \(|w|\),
\[
 \delta_wu(0)\ge\delta_wq(0)\ge-C\alpha |w|^2.       \tag{ZEP3.3}
\]
For larger increments,
\[
 \rho((0,0,\pm w),z_*)\le C(1+|w|),
\]
and the elementary inequality
\[
 a^\alpha-1\le\alpha(\log a)a^\alpha\quad(a\ge1)
\]
shows that
\[
 (\delta_wu(0))^-\le C\alpha G(w),                  \tag{ZEP3.4}
\]
where \(G(w)\le C|w|^2\) near zero and
\[
 G(w)\le C(1+|w|)^{\sigma/2}\log(e+|w|)
\]
outside a fixed ball. This \(G\) belongs to
\(L^1(|w|^{-d-\sigma}\,dw)\). All constants are uniform for
\(\alpha\le\alpha_*\).

At the lower contact, insert \(q\) only for \(|w|<\eta\) and retain
the actual \(u\) outside. The viscosity supersolution inequality gives
\[
 Tq(0)\ge {2-\sigma\over2}
 \left(\lambda\int(\delta_wu_\eta)^+\,\nu(dw)
       -\Lambda\int(\delta_wu_\eta)^-\,\nu(dw)\right),
 \quad \nu(dw)=|w|^{-d-\sigma}\,dw.                 \tag{ZEP3.5}
\]
For every sufficiently small \(\eta\), the negative integral is at
most \(C\alpha\) by (ZEP3.3)--(ZEP3.4), also on the patched inner ball.
Equation (ZEP3.2) therefore bounds the positive integral by \(C\alpha\).
Since the true values are retained for \(|w|>\eta\), monotone convergence
of these exterior positive integrals as \(\eta\downarrow0\) proves
\[
                       \int|\delta_wu(0)|\,\nu(dw)\le C\alpha. \tag{ZEP3.6}
\]

The terminal-time interpretation of (ZEP3.5) is justified separately
below. No future extension of the ancient profile is required.

For the upper endpoint apply the same argument to \(1-u\), which is in
the same Pucci sandwich, using the lower cone
\[
 (1-u)(z)\ge1-\rho(z,0)^\alpha,
 \qquad (1-u)(z_*)=0.
 \]
All endpoint coordinates remain in a fixed compact set. This proves
the second term of (ZEP2.3).

## ZEP4. Compensated first differences and the terminal cap

Set \(p_0=D_vq(0)\). On a small ball where \(\chi=1\), Taylor's theorem
and the supporting lower cone give
\[
 g(w):=u(0,0,w)-p_0\cdot w\chi(w)\ge-C\alpha|w|^2.
\]
Away from that ball, the lower cone, the estimate
\(|p_0|\le C\alpha\), and the same logarithmic tail bound show
\[
                         \int g^-\,d\nu\le C\alpha.
\]
Evenness of \(\chi\) gives
\[
 g(w)+g(-w)=\delta_wu(0).
\]
Consequently
\[
 g^+(w)\le|\delta_wu(0)|+g^-(-w).
\]
Integration and (ZEP3.6) yield \(\int|g|\,d\nu\le C\alpha\).
Repeat for \(1-u\) at \(z_*\), changing the sign of its supporting
gradient to obtain \(p_*\). This proves (ZEP2.1)--(ZEP2.2).

Here is the promised terminal-cap argument. A continuous supersolution
on \(t<0\), with the stated integrable growth, satisfies its lower-test
inequality at \(t=0\) for tests touching relative to the past. Make a
given lower test \(\phi\) strict by subtracting a small smooth quadratic
penalty, and on a small backward cylinder use
\[
                   \phi_\epsilon=\phi-\epsilon/(-t).
\]
The minimum of \(u-\phi_\epsilon\) occurs at an interior time
\(t_\epsilon<0\) and at points approaching the terminal contact.
Indeed the added positive term in \(u-\phi_\epsilon\) diverges as
\(t\uparrow0\), while evaluation at \(t=-\sqrt\epsilon\) makes its
minimum tend to zero. Strictness excludes the other boundaries.
At the contact,
\[
 T\phi_\epsilon=T\phi-\epsilon/t_\epsilon^2.
\]
Thus the interior lower-test inequality implies
\[
 T\phi\ge M^-[\text{patched }\phi_\epsilon,u],
\]
after dropping the favorable nonnegative term
\(\epsilon/t_\epsilon^2\). The added constant needed to make the test
touch converges to zero: since \(u-\phi\ge0\),
\(\epsilon/(-t_\epsilon)\) is bounded by the vanishing minimum.
For a fixed small test radius the patched integral therefore converges
by continuity on compact receiving annuli and the integrable growth
tail. Let \(\epsilon\downarrow0\), then remove the strictifying penalty.
This gives the asserted terminal lower-test inequality. Negating the
function gives the upper-test version. No estimate on
\(\epsilon/t_\epsilon^2\) is needed.

## ZEP5. What the new structure does and does not settle

For every fixed receiving annulus \(r<|w|<R\), (ZEP2.2) gives
ordinary weighted or unweighted \(L^1\) convergence of the first fibre
to zero and the second fibre to one as \(\alpha\downarrow0\).
This is stronger than saying that half-relaxed limits lie in \([0,1]\).

There is a concrete exclusion: for sufficiently small structural
\(\alpha>0\), a sharp normalized pair cannot have
\[
                         (t_*,x_*)=(0,0).          \tag{ZEP5.1}
\]
In that case \(|v_*|=1\), and both conclusions concern the same function
of velocity. Choose a bounded set \(A\) of positive structural measure
away from both \(0\) and \(v_*\). On \(A\), both shifted Levy weights
are bounded above and below, and the affine corrections are \(O(\alpha)\).
Thus
\[
 \int_A|u(0,0,v)|\,dv+\int_A|u(0,0,v)-1|\,dv\le C\alpha,
\]
whereas the left side is at least \(|A|\). This is impossible for
sufficiently small \(\alpha\).

In fact, the linear-in-\(\alpha\) rate and the sharp seminorm ONE yield
the stronger structural separation
\[
                         |t_*|+|x_*|\ge c>0.         \tag{ZEP5.2}
\]
The separate derivation
sharp_fibre_purity_projected_separation_20261027a.md (QPS), by
/root/direct_hitting and reconstructed by the present author, proves this
as follows. On the common absolute-velocity annulus \(2<|a|<3\),
(ZEP2.2) gives average difference at least \(1-C\alpha\). The sharp
Holder estimate bounds every difference by
\([C_0(|t_*|+|x_*|)^{1/(1+\sigma)}]^\alpha\). Taking logarithms cancels
\(\alpha\), yielding a structural positive lower bound. A fixed
seminorm factor greater than one would destroy this cancellation;
ZEP1's sharp normalization is essential. The initial version's sentence
asserting no such lower bound was too pessimistic and is withdrawn.

This separation does not provide positive spacetime thickness for either
pure fibre, or a modulus on neighboring fibres. The remaining obligation
is a one-sided PDE transfer between the two macroscopically separated
actual fibres, retaining their \(O(\alpha)\) error. VFC6's narrow-hole
example still rules out deriving a supremum-flatness premise from the
same degenerating Holder modulus and averaged budget alone.

Accordingly this is a new constraint on endpoint-failure profiles,
not an endpoint Liouville theorem and not a resolution of the target.
