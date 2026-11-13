# Independent audit of uniform fixed-floor bounded predictors

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within the stated auxiliary scope.

Exact source audited:
- BTR-U v1, blob **b965ec43a5ee8f53ea12e429c5f7c73ece36f049**,
  intended path
  research/2026-11-13-continuation/notes/uniform_fixed_floor_bounded_predictor_approximation.md.

This audit certifies the uniform finite dictionary at fixed positive
observation parameters and the native bit-to-SAME-U replacement in
the exact reproducer residual. It does not certify the remaining
\((U-\Phi)\)-row covariance or a target resolution.

## 1. Exact sources and conventions

I read the complete frozen BTR-U source and independently reconstructed
its arguments against:
- BTR v1, 701e3a868a5ce6d18a5b363f59aeb35094ea7d26, especially the
  saturated predictor class, finite-model ballistic envelope, and
  exact residual BTR10;
- JBP v1, 8435117a14ed78899841d99957ccb64c3d01d5e1;
- SPC v1, 1e1b06e24fc87de902e1325ee228a517ba72051d;
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
- the previously checked NLA v2
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and NGB v2
  2c07b3240b5265ba83bfe59e03f373e114d57ef8 interfaces;
- STB v2, 8a30f8d9d82ae97508e65ba65730ba696582dc91, only for the
  elementary path-moment method identified in BTR-U.

The measure is the ORIGINAL common-time product-born population,
weighted by \(g(V)h(F)/a_0\), with
\(F=X+\tau V+\epsilon Z,\ D=V-Y\).
The old Student natural law is used only for the explicit endpoint
comparison in the native replacement step. No new conservative law
is silently identified with the subexponential weighted measure.

## 2. Uniform compact phase mass and observed smoothness

On the fixed buffered physical strip after the first-source interval,
the positive original source mass is preserved by the conservative
original continuation. Its upper mass is bounded as well.

For \(0<\beta_0<\min(1,\sigma)\), the original EVEN bounded row gives:
a square-integrable small compensated martingale with uniformly bounded
bracket on a fixed horizon, and a uniformly bounded large-jump
\(\beta_0\)-moment. Subadditivity for \(\beta_0\le1\), the maximal
small-martingale bound, and the initial Student moment give a uniform
velocity maximal \(\beta_0\)-moment. The kinetic identity \(X'=V\)
and the compact or already bounded-moment true birth positions give
the stated spatial moment. Thus one fixed phase ball contains at
least half the uniform positive total mass.

The exact observed densities are
\[
 p_i(f,d)={h(f)\over a_0}\int
    g(v)\rho(v-d)\varphi_\epsilon(f-x-\tau v)M_{t,i}(dx,dv).
\]
At fixed positive epsilon, every fixed \(f,d\) derivative is bounded
uniformly by the total mass: the derivatives of h, rho and the
Gaussian are bounded. No derivative of the actual transition law
or physical row is taken.

On an output box, restricting the parent integral to the common
phase ball gives a strictly positive lower bound for \(p_0+p_1\).
All relevant arguments of g, rho and the Gaussian are then in
fixed compact sets. This proves the claimed native-index-independent
compact Lipschitz and higher derivative bounds for \(u=p_1/(p_0+p_1)\).

The observed tightness bounds also check directly:
h suppresses \(|F|\), and the split
\(|D|>R\Rightarrow |V|>R/2\) or \(|Y|>R/2\) is paid by g and the
fixed rho tail. High original spatial or velocity moments are not
needed for these bounds.

## 3. Uniform finite dictionary

On the selected output box, tensor Bernstein approximation gives
the uniform error \(C L_{R,\epsilon}R/\sqrt N\) for every posterior
in the common compact Lipschitz class.
The coefficients are sampled values in [0,1].
After quantization within [0,1], the nonnegative Bernstein weights
and their sum-one property bound the extra error by the mesh size.

There are finitely many quantized coefficient vectors.
Extending these polynomials globally and applying one fixed smooth
saturation close to clipping gives a finite collection of [0,1]-valued
smooth predictors. Their error outside the box is bounded by its
uniformly small measure, irrespective of polynomial growth there.
Choosing the box, degree, mesh and saturation tolerance in that order
proves BTU6 for the unnormalized finite weighted measure as stated.
The total masses have a uniform upper bound, so converting a compact
uniform error to an absolute squared L2 tolerance is legitimate.

The dictionary is fixed independently of alpha and the classical
index after the positive floor, Gaussian epsilon, approximation
tolerance and buffered strip have been fixed.
Its potentially large size is not hidden in a vanishing native
parameter; every one of its finite coefficients and derivative
constants is then a fixed number.

The conditional-mean Pythagorean identity gives
\(B_{\rm full}\le E_{\mathcal D}\le B_{\rm full}+\delta\).
For the finite family, its individual ballistic risks have the
fixed-stage original-generator derivative bounds of BTR.
Their minimum is locally Lipschitz and has an active-model envelope
derivative almost everywhere. At a differentiability point, different
active models have the same derivative; a fixed tie rule is measurable.
Thus there is no derivative of a learned coefficient vector to estimate.

Only approximation on the buffered fine face is required.
The same fixed dictionary can be used along the entire
source-to-fine characteristic, including its zero initial population
and the literal positive source loss. No compact posterior lower
bound near the zero population is needed for this latter use.

## 4. Frozen residual and its noise-averaged majorant

For the product ground
\(G(v)=g(v)h(x+\tau v+\epsilon Z)\), the first two logarithmic
velocity derivatives and relative small translations are bounded
uniformly on the fixed horizon. The original row is bounded and
increment-even, so its true small natural drift is bounded as well.

Every fixed saturated polynomial has first two velocity derivatives
bounded by a fixed polynomial in \((f,d)\). In the compensated
small integral, translations with \(|w|\le1\) change these variables
by at most a structural fixed amount; Taylor's formula therefore
gives the same polynomial bound for \(L_{\widehat Q}^{sm}\widehat\Phi\).

The frozen Gevrey H kernel has a uniformly bounded L1 norm.
Since \(\Phi\in[0,1]\), its H-convolution term is uniformly bounded.
Consequently the exact residual
\[
 \mathfrak D_v\widehat\Phi
 =L_{\widehat Q}^{sm}\widehat\Phi(v)
  -\int[\widehat\Phi(v+w)-\widehat\Phi(v)]H_v(w)\,dw
\]
obeys BTU8. The same frozen row is used in both terms; there is
no differentiated row and no omitted canonical drift.

For the noise average, one may bound
\[
 (1+|f|+|d|)^k
 \le C(1+|f|)^k(1+|v|)^k(1+|Y|)^k.
\]
The factor h absorbs the f polynomial, and
\(g(v)(1+|v|)^k\le C_k g_S(v)\) because the subexponential g
decays faster than any Student tail.
The fixed rho has all moments. Gaussian Z then integrates to one
after the h supremum is taken.
This proves BTU9 uniformly in x,v and the finite dictionary.

The field U and bit I depend only on the physical parent once the
actual tag is included. They do not depend on the newly sampled Y,Z.
Thus \(|I-U|\) factors outside the noise average, giving BTU10.
No independence between the bit, the physical row and the posterior
is assumed or needed.

## 5. The old Student comparison and native order

For the SAME original product source and complete continuation,
GSR's bounded-potential likelihood gives, at each endpoint,
\[
 g_S(V)\,dM^{orig}\le C\,dM^{g_S}.
\]
The constant is uniform on the fixed physical horizon.
This is the precise comparison needed for BTU10; it does not
identify the new observation posterior with an old one.

NLA supplies the SAME harmonic field U and its absolute native
fidelity under that actual Student natural cohort.
Integrating over the finite source/physical/horizon strip yields
BTU11. The same step is legal for a bounded Bellman field only
when its corresponding same-law absolute fidelity has been supplied,
as the source explicitly requires.

The pointwise majorant is uniform over the FINITE dictionary,
so it also applies to its measurable active minimizer without
multiplying by the number of models or differentiating a model choice.
This proves BTU12 with a fixed constant \(C_{\mathcal D}\).

The specified order is essential and valid:
fix the positive observation parameters and the finite logarithmic
range, choose the dictionary, remove classical/exit errors at fixed
alpha, then send alpha to zero with that dictionary held fixed.
Only afterward may the observation/dictionary parameters be refined.
No uniformity as epsilon tends to zero or the dictionary grows
has been asserted. This prevents the forbidden use of an uncontrolled
j-dependent derivative constant against a native error.

## 6. Audit conclusion and retained obligation

**NO_GAP_FOUND** in BTR-U v1's auxiliary conclusions.

The result removes an avoidable approximation/order obstacle and
legitimately replaces the immutable bit by the SAME native U in
the frozen residual at a fixed finite predictor stage.

It leaves the exact term
\[
 E_{\mathcal N}[(U-\Phi)\mathfrak D_V\widehat\Phi]
\]
unpaid, together with the retained physical small square and full
large receiving loss in the BTR ledger. Conditional posterior
orthogonality does not automatically cancel that term because the
frozen row and hidden parent remain correlated after observation.
No target resolution follows from this audit.
