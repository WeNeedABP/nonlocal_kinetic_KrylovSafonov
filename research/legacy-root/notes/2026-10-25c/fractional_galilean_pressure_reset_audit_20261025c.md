# Audit: fractional actual Galilean reset pressure

Date: 2026-10-25. Independent reviewer:
/root/phase_selection/audit_pas/audit_cantor. Candidate author:
/root/solution_overlap. This is mathematical scrutiny, not formal
verification. No source or shared index was edited.

## Frozen provenance and verdict

The complete source read was fractional_galilean_pressure_reset_20261025c.md,
Git blob e2d6723dab11f87cf9b7fcc5e4bf9878e3ce2981, SHA256
7c6b75addfbe111a5877ac2a37de13ac7fb0c4f820cf639cde8fa7be06b7862a.

The full current GPR and GJB sources were reread:

| Dependency | Git blob | SHA256 |
|---|---|---|
| galilean_pressure_reset_20261025c.md | ed41a1c8b265c86e03874266e47f0781dd485d62 | 6d3ba0dd0c731ce59c03b1558921d53a6ead12623a0c418589dfa9bc05f93ce3 |
| galilean_record_joint_bv_20261025c.md | c3a18a06820a839d5be8eda531e5ba3be6fc829a | ee4e62e5e37b505c200e5c83ab3418924ef524a73407898f1219d965158c9d46 |
| capped_reset_linear_energy_20261025c.md | 904587d099a0406943af82a1ac6e2aa88ba6ee34 | c367560d66a3fa2dd8c489fe469146ac01a8d178d21096ed65566d1d76d93f7d |

CLR0--3's cap and energy interfaces were reread. These sources retain
the versions covered by the earlier full independent reviews:
galilean_pressure_reset_audit_20261025c.md, SHA256
6401ca85d4ec9f7c1ff0a2ba048ead44c6c743c1c095b644881d92a3cf44ea03;
galilean_record_joint_bv_audit_20261025c.md, SHA256
ec23eaf31939162bbf0905df7ada1b8db322c92fcaaad1f1a9b18f3afbbe4554;
capped_reset_linear_energy_audit_20261025c.md, SHA256
78b54241aa28700edde3ea48e72751620c4fb6b7d072fb03e2e8ca12cd3ebb35.

The full OPI, SVB, and VS dependencies were fetched and reconstructed
in this review session at repository commit
d6bad21a0c0023af9102b8f5b9270936961c94df, from
lukasniebel/nonlocal_kinetic_KrylovSafonov:

| Source | Returned Git blob |
|---|---|
| odd_power_interaction_20261025.md | 97f4aa8f35cfdefe05679692ab2ec09e51225576 |
| sublinear_velocity_barrier_20261025.md | 151c350cd656a8dbadee88bc50f1bc9d625b7c50 |
| velocity_slab.md | 3f65b913c359299715b94c7002dc9d2f8d9a5619 |

**Verdict: NO_GAP_FOUND within the actual-law scope stated.**
The fractional pressure \(|V-u|^{1+\beta}\), for
\(p_0<\beta<\min(1,\sigma)\), gives the asserted uniform ray BV
density, joint phase BV, actual reset record, and conditional crossing
minorant. The existing likelihood cap applies with the same numerical
rate and density-ratio bounds.

No zero-exponent endpoint, conditional-clock overlap estimate, or
target Hölder theorem follows. The source explicitly preserves those
limitations.

## 1. Shifted inverse budget and the actual pressure clock

For fixed external receiving parameter \(u\in[-r,r]\), the process
\(V-u\) has the same predictable even jump compensator as \(V\).
Its initial size is bounded by the original velocity bound plus \(r\).
VS/SVB therefore supply the same inverse occupation estimate uniformly
in \(u\), before any additional bounded stop.

For \(\sigma\leq1\), VS supplies \(p_0<\sigma\); for \(\sigma>1\),
SVB supplies \(p_0<1\). In both cases
\(\kappa_0=\sigma-p_0>\sigma-\beta=:s_*>0\).
The stronger inverse exponent pays the smaller one by
\((|z|+\varepsilon)^{-s_*}\leq
1+(|z|+\varepsilon)^{-\kappa_0}\).
The resulting constant is uniform over the bounded range of \(u\),
the regularizer, and the microscopic coefficients.

These barrier estimates concern the original full compensator before
the stop. They remain valid for a cap or source exit by optional
stopping and retained overshoots. They do not require a full lower
bound for a generator obtained after deleting killing jumps.

With \(H\) the GPR probability density, \(D=R+r\), and \(p=1+\beta\),
\[
 j_p=q\,a(t)|v-u|^pH(u)/D^p
\]
has total rate at most \(q\) while the source is active. Moreover,
\[
 \frac{j_p}{K}
 \leq \frac{q\|H\|_\infty}{\lambda D^p}
           |v-u|^{p+1+\sigma}
 \leq \frac{q\|H\|_\infty D^{1+\sigma}}{\lambda}=A.
\]
Thus the asserted density ratio is unchanged by the fractional
power. This added mechanism need not itself be increment-even;
the comparison uses the original even law and the controlled
nonnegative finite-rate addition.

The survival factor uses the total actual hazard
\[
 h_p(t,v)=q\,a(t)D^{-p}\int|v-u'|^pH(u')\,du'.
\]
It is independent of the external parameter \(u\) in the ray test
and independent of the regularization parameter. Changing the
test does not change the underlying reset law.

## 2. The regularized Dynkin identity and its limit

For \(0<\beta<1\),
\[
 h_\varepsilon(z)=z(z^2+\varepsilon^2)^{(\beta-1)/2}
\]
is smooth, odd, increasing, and strictly concave on the positive
half-line. OPI's increment-by-increment sign includes jumps across
zero; the stable upper bound gives
\[
 |\mathcal Lh_\varepsilon(V-u)|
 \leq C(|V-u|+\varepsilon)^{-s_*}.
\]
The far tail is integrable because \(\beta<\sigma\).
The shifted inverse budget consequently controls its expected
time integral uniformly in \(u,\varepsilon\).

Apply stopped Dynkin and integration by parts in the deterministic
BV clock test to
\(\xi_t\psi(t)F(X_t-ut)h_\varepsilon(V_t-u)\),
with \(F\) smooth and compactly supported. The physical transport
term is
\[
 \xi_t\psi(t)F'(X_t-ut)
 (V_t-u)^2((V_t-u)^2+\varepsilon^2)^{(\beta-1)/2}.
\]
The collision term is controlled by the preceding inverse budget
times \(\|F\|_\infty\|\psi\|_\infty\).
Before the stop, \(|h_\varepsilon(V-u)|\leq D^\beta\).
This pays the BV clock variation and the hazard term
\(-h_p\xi_t\psi Fh_\varepsilon\).

The stopping endpoint is not replaced by the pre-jump state.
Since \(|h_\varepsilon(z)|\leq|z|^\beta\), its expectation is
uniformly bounded by the stable Lyapunov moment of order
strictly between \(\beta\) and \(\sigma\). That higher moment
also justifies uniform integrability while velocity localization
is removed, including overshoots. The initial endpoint is bounded
by the fixed initial velocity geometry.

Thus, for every \(F\) with \(\|F\|_\infty\leq1\), the transport
measure paired with \(F'\) is bounded uniformly by
\[
 C(\|\psi\|_\infty+\operatorname{TV}\psi).
\]
The integral norm of \(\psi\), appearing in the bounded hazard
term, is absorbed using the fixed time horizon \(T\).
This proves a uniform finite-measure bound for the distributional
spatial derivative of each regularized transport measure.

As \(\varepsilon\downarrow0\), the nonnegative weight increases to
\(|V-u|^{1+\beta}\) and is bounded before the stop by \(D^p\).
For signed \(\psi\), total-variation convergence of the resulting
spatial measures follows from the bound
\[
 \|M_\varepsilon-M^p\|_{\rm TV}
 \leq\mathbb E\int_0^\tau
 |\psi(t)|\,\bigl||V_t-u|^p
 -(V_t-u)^2((V_t-u)^2+\varepsilon^2)^{(\beta-1)/2}\bigr|dt
 \longrightarrow0.
\]
The same domination works after integration over \(u\).

Mollifying these finite spatial measures gives functions with
uniform total variation and \(L^1\) norm. They vanish at infinity,
so their supremum is bounded by their total variation. BV
compactness identifies the limit as a BV density with the
asserted \(L^\infty\) and derivative bounds. Its \(L^1\) norm is
at most \(D^p\|\psi\|_{L^1}\).
This passage does not differentiate the rough kernel or an
unavailable velocity density.

## 3. Exact record law, crossing, and cap loss

The first-reset hazard representation gives
\[
 \zeta_p(y,u)=\frac q{D^p}H(u)m^p_{u,a}(y).
\]
The mark is biased by \(|v-u|^pH(u)\); it is not an independent
fresh \(H\)-sample. Every receiving mark at an active reset must
be admitted, as inherited from the repaired GPR stopping rule.

On the asserted actual crossing event, the map \(t\mapsto X_t-ut\)
is absolutely continuous, strictly increasing, and covers \(I\)
for every \(u\in[-r,r]\), with derivative at least \(c_*-r\).
The monotone coarea identity gives
\[
 \int |V-u|^p1_E(X_t-ut)\,dt
 =\int_E|V_{t(y)}-u|^{p-1}dy
 \geq(c_*-r)^\beta|E|.
\]
The lower gate, survival, and event-probability bounds therefore
give exactly
\[
 c_p=qD^{-p}e^{-qT}a_*(c_*-r)^\beta p_G.
\]
This is conditional on the actual crossing geometry stated in
GPR; no universal crossing event for arbitrary cylinders is added.

CLR applies with added rate bound \(J=q\) and the displayed \(A\).
Its source-defined likelihood has second moment at most
\(e^{AqT}\). Stopping the addition when the likelihood first
reaches \(C_{\rm cap}\), including the triggering jump, gives a
bounded density at most \((1+A)C_{\rm cap}\) and exceptional
mass at most \(e^{AqT}/C_{\rm cap}\).

In the compatible marked construction, stopping before the first
reset is a functional of the original pre-reset path and its
marks. Retaining a reset which itself triggers the cap admits
all external receiving marks at that event. Consequently the
capped successful record is a submeasure of the uncapped record,
with removed mass at most \(\varepsilon_{\rm cap}\).
The removed density need not factor in \(u\).
Removing at most that mass from each of two measures dominating
\(c_p1_IH\,dydu\) leaves common mass at least
\[
 c_p|I|-2\varepsilon_{\rm cap}.
\]
The same bounded likelihood and finite added rate preserve CLR's
linear near-extremal gap and energy estimates under its backward
Dynkin hypotheses.

## 4. Joint receiving-parameter BV and clock orientation

The external parameter derivative is legitimate because \(p>1\)
and \(|v-u|^p\) is continuously differentiable even at \(v=u\).
Differentiating under the finite path-time integral gives
\[
 \partial_u|V-u|^p=-p\,\operatorname{sgn}(V-u)|V-u|^\beta,
 \qquad
 \partial_u\delta_{X-ut}=t\,\partial_y\delta_{X-ut}.
\]
Thus, as joint distributions in \((y,u)\),
\[
 \partial_um^p_{u,\psi}
 =-pN^\beta_{u,\psi}+\partial_y m^p_{u,t\psi},
\]
where \(\|N^\beta_{u,\psi}\|_{\rm TV}
\leq D^\beta\|\psi\|_{L^1}\).
The positive sign before the spatial derivative is correct.
Also
\(\operatorname{TV}(t\psi)\leq
T\operatorname{TV}\psi+\|\psi\|_{L^1}\).
Integrating these uniform bounds over the finite receiving interval,
together with the ray BV bound, proves joint BV.

The source cylinder bounds \(X\), \(t\), and \(u\), so the record's
spatial support is in a fixed compact interval. Multiplication by
bounded BV \(H\) is justified by smooth approximation: the new
term is bounded by that interval length, the uniform essential
bound of \(m\), and \(\operatorname{TV}H\). Lower semicontinuity
gives the product BV bound. The zero-extension/trace convention
is exactly that of GJB. If boundary traces are present, they are
included in the BV variation of the zero extension.

For a pre-reset cap, the stopping functional and total hazard
remain independent of the external \(u\). The same stopped
Dynkin and parameter differentiation arguments therefore apply;
merely knowing submeasure domination would not by itself imply
BV, but the candidate uses the stronger stopped-path representation.

For backward elapsed time \(r\) from physical start \(s_i\), the
record is \(Y=X-us\), \(s=s_i-r\), \(dX=-V\,dr\).
Then \(dY/dr=-(V-u)\), reversing the transport/coarea orientation
without changing the absolute estimates. The parameter identity
uses \(s\psi\) in place of \(t\psi\), bounded by
\(\sup|s|\operatorname{TV}\psi+\|\psi\|_{L^1}\).
Both labels must use the same absolute physical coordinate.
Separate elapsed clocks cannot be identified.

## 5. Tangency factor and exact limitations

For the deterministic path \(X_t=x_i+ct\), the change of variables
\(y=x_i+(c-u)t\) has Jacobian \(|c-u|\). Hence the record density
has exactly the factor
\[
 \frac q{D^p}H(u)|c-u|^\beta
 a(t_i)\xi(t_i)\,1_{\{t_i\ {\rm in\ the\ clock\ interval}\}},
 \qquad t_i=(y-x_i)/(c-u).
\]
Both the gate and survival factor are retained. At \(u=c\) the
pressure vanishes; the formula is asserted away from that tangent
parameter. The improved exponent does not remove tangential
degeneracy.

At formal \(\beta=0\), the sign test has a collision charge of
inverse order \(\sigma\), outside the inverse exponent supplied
by the positive barrier \(p_0\). The current absolute-value proof
therefore does not justify that endpoint. It also does not
disprove any separate signed cancellation mechanism.

The record regularity and common measure are linear path-law
statements. They do not bound the number of mixture components,
force affinity of conditional physical clocks, or identify a
free-transport image with the actual noisy process after reset.
The actual-energy-to-clock comparison in GPR remains open.
No repair is required.
