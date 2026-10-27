# Independent audit of the local kinetic viscosity Pucci bridge

Audited source: local_kinetic_viscosity_pucci_bridge_20261026b.md, Git blob
04ffb067a9eeee263f6c70ec7e6af0c090d9b868.

Verdict: **NO_GAP_FOUND in the additional bridge and one-sided Liouville argument**, conditional on the explicitly cited Hao--Zhang diffusion estimates and geometric ink-spots theorem. This audit does not independently reprove that entire paper. The source establishes a local second-order viscosity statement; its combination with the separately audited weighted blowup covers only orders sufficiently close to two.

Provenance: the author proposed the group inf-convolution bridge. This reviewer independently reconstructed it, supplied the smooth spectral Pucci minimizer used in VP3, and authored the companion weighted nonlocal blowup. Thus this is a separate mathematical audit with disclosed contribution overlap, not a blind review.

## AVP1. Source check

I opened the primary full text, [Hao--Zhang, arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1), and checked the hypotheses and formulas of Theorems 2.8/2.10, Definition 2.11, Lemmas 2.12--2.14, Lemma 4.3, and the complete proofs of Lemma 4.4 and Theorem 4.5. The published PDE statements use strong solutions. The bridge correctly does not cite them as viscosity results.

The required external inputs are uniform occupation bounds for progressively measurable elliptic diffusion matrices, uniform hitting bounds for linked sets, and the geometric level-set covering argument. Zero velocity drift is sufficient throughout. Consequently no coefficient regularity, fixed feedback law, or convergence of selected diffusions is required in the new approximation argument.

## AVP2. Exact analytic reconstruction

1. Under the stated group law, pulling back by a fixed left translation sends both \(T=\partial_t+v\cdot\nabla_x\) and \(D_v\) to themselves. The quotient
   \(y\circ z^{-1}=(y_t-t,y_x-x-t(y_v-v),y_v-v)\)
   has the correct orientation. A minimizing translate in the inf-convolution remains admissible on a neighborhood of a contact point; a lower test for the infimum is therefore a lower test for that translate.
2. On compact pairs, the Euclidean Hessian in \(z\) of the squared quotient norm is bounded above. The infimum is consequently fully Euclidean semiconcave. At an Alexandrov point the second-order expansion, reduced by an arbitrarily small positive quadratic, is a lower test. This proves the required differential inequality almost everywhere.
3. For fixed convolution parameter \(\epsilon\), Euclidean smoothing preserves a common upper Hessian bound. Differentiation of the Hessian measure gives almost-everywhere convergence of the mollified Hessians to the Alexandrov Hessian; the singular part has zero Lebesgue density almost everywhere. The first derivatives also converge almost everywhere. Thus the positive residual tends to zero pointwise almost everywhere.
4. This positive residual has a common bound for fixed \(\epsilon\): the transport derivative is controlled by the local Lipschitz constant, positive Hessian eigenvalues are bounded above, and negative eigenvalues lower \(\mathcal P^-\). Dominated convergence therefore gives the asserted convergence in every finite \(L^p\). No false \(L^p\) convergence of the full Hessian or concavity/Jensen interchange is used.
5. For each eigenvalue \(h\), the smooth spectral choice incurs error
   \[
   \frac{\Lambda-\lambda}{2}
   \left(|h|-\frac{h^2}{\sqrt{h^2+\tau^2}}\right)
   \in[0,(\Lambda-\lambda)\tau/2].
   \]
   It retains the exact ellipticity interval. Smooth compact extension of the coefficients gives a nonexplosive kinetic diffusion, so there is no hidden measurable-feedback existence premise.

## AVP3. Error transfer and oscillation

Stopped Itô has the correct direction:
\[
 u(z_0)\ge
 \mathbb P(T_E<\tau_O)\inf_Eu
 -\mathbb E\int_0^{T_E\wedge\tau_O}(r_\delta+C\tau)(Z_s)\,ds.
\]
Nonnegativity discards the other stopped endpoints. The time span bounds the stopping time, and the uniform occupation estimate controls the positive error independently of the particular smooth coefficient. One may therefore pass the approximation parameters sequentially without identifying a limiting process.

The transferred inequalities suffice for the source's level-set proof: its subsequent steps use set geometry, positive scalar normalization, and those inequalities, rather than an additional differential identity. For a Pucci-class function with outer oscillation \(D=M-m\), at least one of \(u-m,M-u\) exceeds \(D/2\) on half the later test cylinder. Weak Harnack then lifts that same function by \(cD\) on the entire earlier cylinder, reducing the earlier oscillation by \(1-c\). Both functions are legitimate lower Pucci supersolutions. A linear equation common to the two signs is unnecessary.

## AVP4. One-sided time geometry, checked separately

The nonlocal blowup needs an ancient Liouville conclusion. A symmetric-cylinder estimate alone would leave this step unjustified.

In the level-set construction the starting times are bounded below respectively by \(-2\), \(-m-2\), and
\[
 t_z+r^2-2(r2^j)^2>-9
\]
for the critical-density sources, stacks, and final-scale dyadic sources. Moving only the final early source to \([-S-1,-S]\), \(S\ge m+10\), preserves the required future interior target and uniform finite geometry. Its constants may change structurally; the critical-density parameter determining the choice of \(m\) does not depend on this last source.

For every process actually used, deterministic time starts at or after \(-S-1\) and increases thereafter. Replacing an outer domain by its intersection with \(\{t>-S-1-\eta\}\) leaves the corresponding hitting and exit events exactly unchanged. This is why the probability constants are uniform as \(\eta\downarrow0\). It is not an assertion that the geometric link's distance from the new earlier boundary remains uniform.

After translating by \(S+1\), the contracted cylinder is the anchored forward box \(E_1\); all reachable domains fit in a structural \(E_A\), apart from an arbitrarily small earlier-time margin. The final source explicitly normalizes by extrema on the enlarged box and then removes that margin by compact continuity. This qualification is necessary: extrema on \(E_A\) alone need not make the approximating supersolutions nonnegative just before its earliest time. The author and this reviewer identified this same point during review; it is repaired in the frozen source.

Applying the anchored oscillation contraction repeatedly at one fixed earliest time gives the claimed exponent
\[
 \alpha_0=-\log(1-c)/\log A>0.
\]
For growth \(O(R^\alpha)\), \(\alpha<\alpha_0\), the oscillation on each fixed forward box is zero after letting the outer radius tend to infinity. Starting strictly inside the future halfspace supplies the arbitrarily small earlier margin at every scale. The map \(w(t,x,v)=u(-t,-x,v)\) converts the forward-parabolic ancient Pucci sandwich to the audited backward-parabolic class and preserves kinetic growth. Continuity handles the finite time cap.

## AVP5. Scope

The bridge supplies the continuous-viscosity, one-sided Liouville input required by near_local_weighted_holder_blowup_20261026b.md; it does not merely appeal to a strong-solution estimate for a nonsmooth limit. The external local diffusion estimates remain clearly named inputs. The combination gives a near-local result, subject to the companion audit and an explicit conversion to the original normalization. It establishes neither regularity at every \(0<\sigma<2\) nor a counterexample at the remaining orders.
