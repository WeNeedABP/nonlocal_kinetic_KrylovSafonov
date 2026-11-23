# ACI30 — The exact angular contact interface and its off-contact source

**18 November 2026. Status: auxiliary identities and a comparison
diagnostic; independent audit requested.** HAO/HMC supply new occupation
estimates for angular coefficient features. This note checks precisely
how a full measurable radial row can be replaced by an angular row on
a given test, and what happens to the source when one passes to a
phase convex envelope.

The resulting off-contact comparison has a barycentrically transported
source. It does not retain the original source multiplied by a contact
indicator. No kinetic ABP estimate or unrestricted Hölder resolution is
claimed.

Sources: HAO30 v2 \`1ea2739e3064b519b0eebe5ff54d780806b3b267\`;
HMC30 \`184e39a61669320a86be09b4da6d97b60743d16f\`;
the earlier local-ABP applicability check ASC
\`597b7a7e4caa00927dc96026bb6837629023bf57\`.
The present use of HAO is a new reason to inspect this interface, not
an import of a local ABP theorem into the nonlocal setting.

## 1. Exact angular replacement and the radial-cancellation defect

Let \(u\) be a bounded classical test at a fixed sending point \(z\).
Assume its paired increments are absolutely integrable against the
stable kernel, as in the declared classical domain. For each direction
\(\omega\), define
\[
 P_\omega=\frac12\int_0^\infty(\delta_{r\omega}^2u)_+
                                  r^{-1-\sigma}dr,\qquad
 N_\omega=\frac12\int_0^\infty(\delta_{r\omega}^2u)_-
                                  r^{-1-\sigma}dr,
\]
\[
 J_\omega=P_\omega-N_\omega,\qquad
 \ell_\omega=\frac12\int_0^\infty
             q(r,\omega)\delta_{r\omega}^2u\,r^{-1-\sigma}dr .
 \tag{1}
\]
Here the true row is increment even and
\(\lambda\le q\le\Lambda\). Its directional value belongs to
\[
 \lambda P_\omega-\Lambda N_\omega
       \le\ell_\omega
       \le\Lambda P_\omega-\lambda N_\omega .
\]

There is a measurable even angular coefficient
\(a_{\rm eff}(\omega)\in[\lambda,\Lambda]\) such that
\[
 \boxed{\quad
 |\ell_\omega-a_{\rm eff}(\omega)J_\omega|
       \le(\Lambda-\lambda)\min(P_\omega,N_\omega).
 \quad}                                                       \tag{2}
\]
For \(J_\omega\ne0\), take \(\ell_\omega/J_\omega\) clipped to
\([\lambda,\Lambda]\). For \(J_\omega=0\), any fixed admissible
coefficient works. The formulas are measurable; the two endpoint
integrals and the original row are even in \(\omega\).

For example, if \(J_\omega\ge0\), the angular interval is
\([\lambda J_\omega,\Lambda J_\omega]\). The possible excess below
its lower endpoint and above its upper endpoint are both at most
\((\Lambda-\lambda)N_\omega\). The case \(J_\omega\le0\) follows
by exchanging positive and negative parts. This proves (2).

After angular integration,
\[
 L_qu=L_{a_{\rm eff}}u+\mathcal R_u,\qquad
 |\mathcal R_u|\le(\Lambda-\lambda)\mathcal C_u,
 \quad
 \mathcal C_u:=\int_{\mathbb S^{d-1}}
                         \min(P_\omega,N_\omega)d\omega .
 \tag{3}
\]
Thus a test whose radial second differences have one sign on each
ray admits EXACT angular replacement. More generally (3) isolates
the precise radial-sign-cancellation source. Boundedness of \(u\)
alone does not bound \(\mathcal C_u\) structurally at small radii.

This is an equation identity for the original test. It is not a
claim that the original full-row process has become an angular
process with the same law.

## 2. What a velocity-only envelope loses

Let \(\Gamma(t,x,v)\) be the convex envelope in velocity only, and
suppose it is differentiable at a point with an active representation
\[
 v=\sum_j\theta_jv_j,\qquad
 \Gamma(t,x,v)=\sum_j\theta_ju(t,x,v_j).
\]
At an interior smooth active contact,
\(\partial_vu(t,x,v_j)\) agrees with the envelope's velocity slope.
The spatial gradients need not agree. The envelope derivative gives
the exact material identity
\[
 T\Gamma(t,x,v)=
 \sum_j\theta_jTu(t,x,v_j)
 +\sum_j\theta_j(v-v_j)\cdot\nabla_xu(t,x,v_j).
 \tag{4}
\]
The last sum is a genuine transport commutator. Neither ellipticity
nor the velocity-convex contact condition controls it. In particular
one cannot derive a kinetic supersolution for this envelope by
applying the elliptic convex-envelope argument at each fixed \(x\).

## 3. A full phase envelope removes that commutator

Now let \(K\subset\mathbb R^{2d}\) be a compact convex phase set.
Let \(\Gamma(t,\cdot)\) be the convex envelope of \(u(t,\cdot)\) on
\(K\). At a point \(z=(x,v)\), assume the following explicitly:

- \(\Gamma\) has the time and phase derivatives used below;
- there is an attained finite active representation
  \(z=\sum_j\theta_jz_j\), with positive weights summing to one;
- every \(z_j=(x_j,v_j)\) is an interior smooth contact, and one common
  supporting affine function touches \(u\) there;
- for some \(r_0>0\), all points \(z_j\pm(0,w)\) and
  \(z\pm(0,w)\) with \(|w|<r_0\) stay in \(K\).

The finite representation can be taken with at most \(2d+1\) points
when the usual convex-envelope attainment conditions hold. The
following identities only use the displayed active representation.

Write the common supporting gradient as \((p_x,p_v)\).
At every active contact \(\nabla_xu(z_j)=p_x\). The ordinary envelope
theorem, at the assumed differentiability point, gives
\(\partial_t\Gamma=\sum_j\theta_j\partial_tu(z_j)\).
Since \(v=\sum_j\theta_jv_j\),
\[
 \boxed{\qquad T\Gamma(t,z)=\sum_j\theta_jTu(t,z_j).\qquad}
 \tag{5}
\]
Thus full phase convexification removes the commutator in (4).

For every allowed small velocity mark, convexity and contact give
\[
 0\le\delta_w^2\Gamma(z_j)\le\delta_w^2u(z_j),
 \qquad
 \delta_w^2\Gamma(z)
       \le\sum_j\theta_j\delta_w^2\Gamma(z_j).
 \tag{6}
\]
The second inequality is Jensen at each shifted barycenter, using
equality at the unshifted active representation.
The first also bounds the relevant envelope increment by a classical
\(O(|w|^2)\) increment, so the small stable integrals here are finite.

Suppose the ORIGINAL full-row inequality holds at each active contact:
\[
 Tu(z_j)\ge L_{q_j}u(z_j)-F(z_j),\qquad F\ge0,\qquad
 \lambda\le q_j\le\Lambda,
\]
and let \(\|u\|_\infty\le M\) on all required true receivers.
The true large-mark part satisfies
\[
 L_{q_j}^{|w|\ge r_0}u(z_j)
          \ge-C_{d,\sigma}\Lambda M r_0^{-\sigma}.
\]
Combining this with (5)–(6) gives the exact off-contact comparison
\[
 \boxed{\quad
 T\Gamma(z)\ge
   \lambda L_\sigma^{|w|<r_0}\Gamma(z)
   -\sum_j\theta_jF(z_j)
   -C_{d,\sigma}\Lambda M r_0^{-\sigma}.
 \quad}                                                       \tag{7}
\]
No original large receiver has been dropped.

If a full constant-row generator is desired, extend \(\Gamma\)
boundedly in velocity, keeping its values on the displayed small
receivers. The tail of that extension costs another
\(C\lambda M r_0^{-\sigma}\). This yields the corresponding full
constant-row comparison with the SAME barycentric source. Such an
extension and any regularization needed for a classical Dynkin test
remain explicit parts of a later ABP argument.

## 4. The barycentric source is not supported on the contact set

Equation (7) uses values \(F(z_j)\) at the active contacts.
It does NOT use \(F(z)\) at the current noncontact point.
Replacing the average by \(F(z)1_{\{u=\Gamma\}}(z)\) is false.

Here is a bounded smooth exact calibration in one spatial dimension.
Choose \(0<a<1\) and a smooth function
\(\phi:[-1,1]\to[0,1]\) with \(\phi(\pm a)=1\), with
\(\phi=0\) on a nonempty central interval, and with its only maxima
in separated neighborhoods of \(-a\) and \(a\). Take
\[
 u(t,x,v)=-t\phi(x),\qquad t>0.
 \tag{8}
\]
It is independent of velocity, so for EVERY admissible full stable row
\[
 L_qu=0,\qquad Tu=-\phi(x)-tv\phi'(x).
 \tag{9}
\]
On a fixed bounded velocity comparison box this is a classical
bounded-source equation. On the central interval both \(u\) and
its original source are identically zero.

The full phase convex envelope on the phase box is independent of
velocity. Between the two maxima its value is exactly
\[
 \Gamma(t,x,v)=-t:
\]
the constant \(-t\) is a convex minorant, and the two equal contact
values force every convex minorant to lie below that constant on
their segment. Consequently, throughout the central noncontact
strip,
\[
 T\Gamma=-1,\qquad L_\sigma\Gamma=0,\qquad F(z)=0 .
 \tag{10}
\]
The negative material derivative comes from the source values at
the two active contacts, where \(\phi=1\) and \(\phi'=0\).
This is exactly the barycentric term in (7), and contradicts the
proposed contact-indicator replacement at the noncontact point.

This example only diagnoses that pointwise localization step.
It does not refute a more elaborate geometric integral ABP estimate
that keeps the contact map, its Jacobian, boundary faces, and the
actual transported source.

## 5. What remains for a usable HAO contact argument

The valid angular replacement is (2)–(3). The valid full phase
envelope comparison is (7). Their use in an unrestricted proof still
requires a quantitative estimate for the barycentrically transported
contact source, together with the envelope regularization and true
time/space/velocity boundary faces.

HAO controls occupation of a source at the CURRENT physical phase.
It does not by itself control values pulled back to a selected active
contact elsewhere in phase space. The contact correspondence changes
that source and can spread it across a whole noncontact region, as
(8)–(10) show. A justified geometric bound for this change is the
remaining ABP gate; merely knowing that the original contact set is
small or that the test has one-sign radial increments does not
supply it.

The unrestricted exact target remains open.
