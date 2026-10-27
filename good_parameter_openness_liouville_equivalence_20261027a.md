# Good-parameter openness and the exact Liouville equivalence

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: written consequence of TVA and the existing FVO blowup, with
proof details below. It does not assert closedness or all-order coverage.

Inputs: two_sided_classical_viscosity_approximation_20261027a.md (TVA),
fixed_order_viscosity_liouville_openness_20261027.md (FVO), and the
kinetic geometry/weighted normalization in
near_local_weighted_holder_blowup_20261026b.md (NLB). The full original
problem remains launch_message.txt.

## GPO1. Definition of the good parameter set

Fix \(d\ge1\), and let
\[
 \mathcal P=\{(\sigma,\lambda,\Lambda):
       0<\sigma<2,\ 0<\lambda\le\Lambda<\infty\}.
\]
The relative topology is used at \(\lambda=\Lambda\).
Let \(\mathcal G\subset\mathcal P\) consist of triples for which some
positive kinetic Holder exponent and a finite coefficient-uniform
constant hold for bounded classical solutions on fixed interior kinetic
cylinders, with the full receiving-velocity strip and bounded source.
The normalized operator is
\[
 L_{\sigma,k}u={2-\sigma\over2}
      \int \delta_j u\,k(z,j)|j|^{-d-\sigma}\,dj,
 \qquad \lambda\le k\le\Lambda,\quad k(z,j)=k(z,-j).
\]
All constants may depend on this triple and \(d\), as allowed in the
target. The usual fixed-cylinder versions are equivalent by a finite
cover and kinetic dilation.

This definition also agrees with existence of SOME Euclidean exponent
in the exact target. On bounded phase sets, for small kinetic distance
\(r=d_\sigma(z,z')\), Euclidean distance is at most
\(C r^{\min(1,\sigma)}\). Conversely
\[
 d_\sigma(z,z')\le C|z-z'|^{1/(1+\sigma)}.
\]
Thus a positive exponent in either metric gives a positive exponent in
the other, with an explicitly possibly smaller value. The fixed factor
\(2-\sigma\) is absorbed into the allowed ellipticity dependencies or a
fixed time rescaling; it changes none of the existence assertions here.

## GPO2. Equivalence with an ancient viscosity Liouville theorem

For \(p=(\sigma,\lambda,\Lambda)\), consider:

**VNL(\(p,\alpha\)).** Every continuous function on
\((-\infty,0]\times\mathbb R^{2d}\), with continuous terminal trace,
satisfying the patched nonlocal viscosity sandwich
\[
 M^-_{\sigma,\lambda,\Lambda}u\le Tu
                      \le M^+_{\sigma,\lambda,\Lambda}u
\]
on \(t<0\), and
\[
 \sup_{\substack{-R^\sigma\le t\le0\\
                 |x|\le R^{1+\sigma},\ |v|\le R}}
 |u(t,x,v)|\le C_u(1+R^\alpha)
 \quad(R\ge1),
\]
is constant.

Then
\[
 p\in\mathcal G
 \quad\Longleftrightarrow\quad
 \text{VNL}(p,\alpha)\text{ holds for some }
             0<\alpha<\min(1,\sigma).                 \tag{GPO2.1}
\]

For the forward implication, let \(\beta>0\) be a kinetic exponent of
the classical estimate and choose
\(0<\alpha<\min(\beta,\sigma,1)\). TVA transfers the estimate to bounded
continuous viscosity sandwiches, retaining both source signs and the
whole-velocity bound. Clip an ancient function at amplitude \(C'R^\alpha\)
on the radius-\(R\) time/spatial strip, leaving all values at
\(|v|\le2R\) unchanged. On \(|v|\le R\) its viscosity inequalities
change by at most \(CR^{\alpha-\sigma}\), because the modified receiving
increments have size at least \(cR\), while the original growth is
\(O(R^\alpha+|j|^\alpha)\). The clipped bound is \(CR^\alpha\).
After dilation, the source contributes the same scale \(CR^\alpha\).
The transferred estimate gives oscillation on each fixed inner compact
cylinder at most \(CR^{\alpha-\beta}\), which tends to zero.
Take larger \(R\) and use overlapping cylinders to obtain constancy on
\(t<0\); continuity treats the terminal cap. This is precisely TVA7.

For the reverse implication use FVO with the constant order sequence
\(\sigma_n=\sigma\). If the classical \(C^\alpha\) bound failed, its
weighted blowup produces a nonconstant ancient continuous viscosity
function with growth \(O(R^\alpha)\). The nonlocal tails are retained
through the limit by the estimates in FVO3. This contradicts VNL.
No use of a two-sided classical approximation is needed in this
direction.

This equivalence concerns existence of a positive exponent. It does not
identify the optimal exponent, nor assert that a Liouville theorem with
one exponent transfers every larger exponent.

## GPO3. Joint openness in order and ellipticity bounds

The set \(\mathcal G\) is open in \(\mathcal P\).

Let \(p_0=(\sigma_0,\lambda_0,\Lambda_0)\in\mathcal G\).
By GPO2 choose an exponent
\[
 0<\alpha<\min(1,\sigma_0)
\]
for which VNL(\(p_0,\alpha\)) holds. If no neighborhood of \(p_0\)
had a uniform classical \(C^\alpha\) bound, choose
\[
 p_n=(\sigma_n,\lambda_n,\Lambda_n)\to p_0
\]
and normalized bounded classical solutions whose inner seminorms
diverge. Restrict to one compact order interval
\([\sigma_-,\sigma_+]\subset(0,2)\), with \(\alpha<\sigma_-\), and one
compact ellipticity range
\[
 0<c\le\lambda_n\le\Lambda_n\le C<\infty.
\]

The weighted seminorm maximization and exact kinetic scaling in FVO2
are unchanged. The blowups are uniformly locally \(C^\alpha\) in the
varying kinetic distances, have amplitudes normalized to one at two
points a distance one apart, and have a common Euclidean modulus on
each compact set. Their sources tend uniformly to zero. A subsequence
converges locally uniformly to a nonconstant ancient limit.

For each small patched test radius \(\eta\), the smooth inner test
integrals converge by domination using \(\sigma_+<2\) and the bounded
ellipticity range. On the annulus \(\eta\le|j|\le R\), local uniform
convergence, \(\sigma_n\to\sigma_0\), \(\lambda_n\to\lambda_0\), and
\(\Lambda_n\to\Lambda_0\) pass the extremal integrand directly. The
large-tail estimate is uniformly
\[
 C R^{\alpha-\sigma_-}+o_n(1),
\]
exactly as in FVO3; then let \(R\to\infty\). Consequently the limit lies
in the viscosity sandwich for \(p_0\), and has growth \(O(R^\alpha)\).
VNL(\(p_0,\alpha\)) contradicts its normalized nonconstancy.

This proves a stronger local assertion: near each good triple there
is one exponent \(\alpha>0\) and one finite estimate constant working
uniformly throughout a parameter neighborhood.

In particular, a good triple tolerates a small worsening of its
ellipticity bounds (smaller lower bound and larger upper bound), not
only small changes in order. The amount of this tolerance is
existential unless further quantitative information is supplied.

## GPO4. What is still needed at a lower endpoint

The near-local theorem supplies a nonempty upper-order band in
\(\mathcal G\) for each fixed ellipticity pair. GPO3 permits local
continuation, but a positive lower endpoint can remain outside
\(\mathcal G\). The proof gives no uniform lower bound on the exponents
or uniform upper bound on the constants along a sequence approaching
that endpoint.

A proved viscosity Liouville theorem at the endpoint, for any one
positive growth exponent below the order, would remove that endpoint.
Alternatively a common positive Holder exponent with uniform constants
on a convergent sequence of good triples would provide the natural
quantitative endpoint input. Neither premise is established here.

Failure at a fixed triple can be translated, for every sufficiently small
positive \(\alpha\), into a nonconstant ancient continuous viscosity
profile with \(O(R^\alpha)\) growth by FVO's weighted blowup. Taking
\(\alpha\downarrow0\) does not automatically give a continuous bounded
ancient profile: the local moduli \(r^\alpha\) cease to be equicontinuous.
A claim of endpoint closure must resolve that loss, or use a separate
one-sided growth/hitting argument.
