# A bounded one-sided reference potential with a paid native source

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **BRP**.
Status: new auxiliary potential and native source/age interface;
independent audit requested. No heterogeneous-current closure is claimed.

ODP supplies a one-sided logarithmic reference potential with a good
native face. Its color derivatives and logarithmic density ratio are
not bounded, so BSC's absolute source payment does not automatically
transfer to it. The bounded correction below keeps joint concavity
and makes that source transfer explicit after a fixed color regularizer.

All parameters in this note are independent of the classical index.
The exact target and its coefficient class remain unchanged.

## 1. Definition and a quantitative concavity range

Let P_0,P_1,Q be nonnegative densities, P=P_0+P_1, and suppose
\[
Q\ge cP,\qquad 0<c\le1.
\tag{BRP1}
\]
The total masses may be finite and equal when a statistical
interpretation is desired. Concavity and the local derivative
claims do not require equality of the masses.

Fix 0<p<1, a>0, and write
\[
u=P_1/P,\quad U=u(1-u),\quad H(u)=U^p,\quad r=Q/P.
\]
At positive triples define
\[
f(r)=1+\gamma-\gamma r^{-a},\qquad
\Psi(P_0,P_1,Q)=P H(u)f(r).
\tag{BRP2}
\]
Choose
\[
0<\gamma<
 \frac{c^a(a+1)(1-p)}
 {(a+1)(1-p)(1-c^a)+pa}.
\tag{BRP3}
\]
Then f is bounded above and bounded strictly below on r>=c:
\[
0<f(c)\le f(r)\le1+\gamma.
\tag{BRP4}
\]

To verify the positivity as well as concavity, note that BRP3
implies
\[
(a+1)(1-p)[(1+\gamma)c^a-\gamma]>pa\gamma>0.
\tag{BRP5}
\]
For a linear raw-density direction put
\[
b=(\delta P_1-u\,\delta P)/P,\qquad
d=\delta P/P-\delta Q/Q.
\]
The perspective calculation gives exactly
\[
D^2\Psi/P
 =H''f\,b^2-2H'rf'\,bd+Hr^2f''\,d^2.
\tag{BRP6}
\]
Here
\[
-H''=p(1-p)U^{p-2}(1-2u)^2+2pU^{p-1},
\qquad
\frac{H(-H'')}{(H')^2}\ge\frac{1-p}{p}
\tag{BRP7}
\]
when H' is nonzero; at u=1/2 the mixed term vanishes.

Also
\[
f'=\gamma a r^{-a-1}>0,\qquad
f''=-\gamma a(a+1)r^{-a-2}<0.
\]
The determinant condition for the negative Hessian follows from
\[
\frac{f(-f'')}{(f')^2}
 =\frac{a+1}{\gamma a}f(r)r^a
 \ge\frac{p}{1-p},
\tag{BRP8}
\]
with a strict margin under BRP3. The minimum is at r=c.
Thus Psi is jointly concave on the convex cone BRP1. It is
homogeneous of degree one. The boundedness in BRP4 makes its
continuous extension at zero colors and zero total P immediate:
set Psi=0 at P=0. These properties remain valid at the boundary.

For example, taking a=1 makes the condition completely explicit:
\[
\gamma<
 \frac{2c(1-p)}{2(1-p)(1-c)+p}.
\]
No restriction on a physical ellipticity ratio has been introduced.
This is only a restriction on freely chosen potential parameters.

## 2. Fixed color regularization preserves concavity

Let 0<eta<=1/2 and set
\[
u_\eta=(1-\eta)u+\eta/2,\qquad
H_\eta(u)=[u_\eta(1-u_\eta)]^p,\qquad
\Psi_\eta=P H_\eta(u)f(Q/P).
\tag{BRP9}
\]
Equivalently replace the two raw colors by their positive linear
mix
\[
P_{i,\eta}=(1-\eta)P_i+\eta P/2,
\]
which leaves P unchanged. Hence Psi_eta is still jointly concave
and homogeneous on the same cone. In BRP7 the factors (1-eta)
in the first and second derivatives cancel in the ratio, giving
the same concavity range.

The unregularized and regularized powers satisfy
\[
u_\eta(1-u_\eta)
 =(1-\eta)^2U+\eta(2-\eta)/4.
\tag{BRP10}
\]
Therefore
\[
(1-\eta)^{2p}U^p
 \le H_\eta(u)\le U^p+(\eta/2)^p.
\tag{BRP11}
\]
For total P mass M and Brier risk R=int PU,
\[
f(c)(1-\eta)^{2p}4^{1-p}R
 \le\int\Psi_\eta
 \le C\,[M^{1-p}R^p+\eta^p M].
\tag{BRP12}
\]
The upper inequality uses concavity of z^p and Holder/Jensen.
In particular both native faces remain: a positive coarse Brier
face gives a positive coarse potential, while the CBF fine risk
C/z gives C(z^{-p}+eta^p). Original birth and horizon coordinates
may be treated as part of the observation; no fiber mass is divided out.

## 3. Uniform derivatives and a global variation estimate

Let h_i=H_eta+(i-u)H_eta'. The exact raw-density derivatives are
\[
\partial_{P_i}\Psi_\eta=h_i f-H_\eta\,r f',
 \qquad
\partial_Q\Psi_\eta=H_\eta f'.
\tag{BRP13}
\]
On r>=c, the quantities f, rf' and f' are bounded by constants
depending only on c,a,gamma. Since u_eta stays in
[eta/2,1-eta/2],
\[
|H_\eta'|\le C_p\eta^{p-1},\qquad
0\le H_\eta\le4^{-p}.
\]
Consequently
\[
|\partial_{P_i}\Psi_\eta|\le C\eta^{p-1},
 \qquad |\partial_Q\Psi_\eta|\le C.
\tag{BRP14}
\]
Unlike the logarithmic correction, no unbounded log(P/Q)
appears. These estimates are uniform even when Q/P tends to infinity.

For any two triples Y,Y' in the cone, integrating the derivative
on their straight segment proves
\[
\left|\int\Psi_\eta(Y')-\int\Psi_\eta(Y)\right|
 \le C\eta^{p-1}
   \sum_{i=0}^1\|P_i'-P_i\|_1+C\|Q'-Q\|_1.
\tag{BRP15}
\]
The boundary case follows by positive approximation and the
bounded gradient estimate. All norms are full variation masses.

A convenient reference map is
\[
Q={\cal K}P,\qquad
{\cal K}=c\,{\rm Id}+(1-c)K,
\tag{BRP16}
\]
where K is any positive mass-preserving linear kernel on the
observation space. It gives BRP1 for EVERY positive population,
not just the current one. Its variation is an L1 contraction.
The derivative of the composite functional with respect to P_i is
\[
\partial_{P_i}\Psi_\eta+
 {\cal K}^*(\partial_Q\Psi_\eta),
\tag{BRP17}
\]
bounded by C eta^(p-1). If K varies, its additional derivative is
\[
(1-c)\int(\partial_Q\Psi_\eta)(\partial K)P.
\tag{BRP18}
\]
That term is explicit and is not paid by BRP15 merely because
the static reference dominates P.

## 4. The entire BSC source and age variation are now paid

Use precisely the immutable-bit BSC ballistic mixture and its
actual common output:
\[
P_i=\Xi_{h,i}(L-\tau){\cal H}_\tau,\qquad
Q={\cal K}P .
\]
Let B_i be its literal product-source output and D_i its recent
death output. BSC17 proves
\[
\sum_i\|D_i-B_i\|_1\le C h/\tau,\qquad h\le\tau.
\tag{BRP19}
\]
Take the induced source of Q to be the SAME positive linear
reference map applied to the uncolored source. Then BRP14--17
give, at the current triple,
\[
|{\cal S}_{\Psi_\eta}|
 \le C\eta^{p-1}h/\tau .
\tag{BRP20}
\]
Both source populations remain literal. There is no posterior
refit to a different law and no replacement of B by the ordinary
ballistic output. This bound concerns the complete source.

At fixed physical age and copy age, BSC's explicit count identity
gives E|partial_h W_h|<=2. The same composite derivative bound gives
\[
|\partial_h\!\int\Psi_\eta|\le C\eta^{p-1}.
\tag{BRP21}
\]
For h(tau)=epsilon_* tau^M, M>=1, integration therefore yields
\[
\int_{\tau_f}^{L}\big(
 |{\cal S}_{\Psi_\eta}|
 +|h'(\tau)\partial_h\!\int\Psi_\eta|
 \big)d\tau
 \le C_M\,\eta^{p-1}\epsilon_*.
\tag{BRP22}
\]
This is uniform in the positive fine floor. If K depends on tau,
BRP18 is additional and still has to be proved integrable.
When K is fixed, no such explicit reference-kernel derivative occurs;
the reference population's physical/copy evolution is still part
of its exact generator ledger.

The regularizer eta is CONSTANT on the differentiated
characteristic. Choose eta=alpha^k, k>0, and
epsilon_*=alpha^a_*, with a_*>k(1-p). Then BRP22 tends to zero
and BRP12 has the native fine bound
\[
C[\log(1/\alpha)^{-p}+\alpha^{kp}]
\]
at a polynomial fine floor. These choices are made at fixed
alpha before the original classical/true-exit limits.

## 5. Native field variation and exact limits of this interface

For the live-field completion in LFC, P is unchanged when only
the field F varies. The success-density variation is the pushed
actual dB^(F,g), while the failure-density variation has the
opposite sign. Because the reference depends on uncolored P,
it has no contribution from this field-only variation.
BRP14 consequently pays that drift term by
\[
C\eta^{p-1}
 E^g\int W_h\,d|B^{F,g}|
 \le C\eta^{p-1}\alpha\Phi_\sigma(\alpha)+o_j(1)
\tag{BRP23}
\]
using the audited NMS rate, with eta fixed before j tends to infinity.

This is only the actual BV field term. A physical jump changing
F simultaneously with the output has a distinct jump cross
term, as LFC explains. BRP23 neither omits that term nor proves
its absorption by a new potential. The literal extended source
also retains its live-field receiving error. A use of Psi_eta
in that full live-field current must verify those terms separately.

Joint concavity supplies a full supporting-plane defect
\[
\nabla\Psi_\eta(Y')\cdot Y-\Psi_\eta(Y)\ge0
\]
for triples in the cone, and hence the correct entropy sign
under a COMMON Markov flow of all three components. The
actual copied physical components can have different
conditional incoming rows. Their remainder is exactly the
heterogeneous sender term in ODP15, with Psi_eta in place
of Phi. It is not controlled by joint concavity.

Thus BRP provides a bounded, degree-one, one-sided-reference
potential with native faces and an explicit absolute BSC
source/age payment. It also pays the same-law field BV term
when that completion is used. It supplies no estimate of the
remaining original even-row covariance, no spatial density
bound, and no resolution of the target.

## 6. Provenance and next action

ODP, one_sided_density_reference_concave_power_potential.md,
2429ceb94d046220dae172e51c0ea92b53479684, suggested the
one-sided reference cone. Its logarithmic correction and
unbounded source derivatives are different from BRP2.

CMN, research/2026-11-09-signed-current/notes/
conditional_marginal_tensor_potential_and_fine_face.md,
7f96b16c3936fb297c9f8263bb946223730e0f36, already studies
positive binary potentials with two-sided comparable
references. The specific bounded one-sided correction,
concavity threshold and source payment above are the
present derivation.

Exact native dependencies are BSC v2
88882729ae4723847f06e644d59d3a4c33dbae9e and audit
4bdbd5f7e7609284732428b9ffec2901aa2f424a; CBF
938529b7a5bb5f0cd8a5a514b8c591de0e652fa2; NMS
dd50b8948b8b2512961c1e24f83f2c74c042882b and audit
7046edaa8e95cac95fa1aa56986cde156482ef55.
LFC df1a5eba2e069c9084e513f7fdac5e80701ea37e is a
concurrent exact current draft; BRP23 asserts only its
explicit field-only derivative calculation, not a new
audit of that whole current.

Next action: choose and audit an actual reference evolution,
then estimate the complete heterogeneous-row remainder
with the nonnegative full-jump defect still retained.
Written and preserved through the functioning GitHub
connector after the local executor outage.
