# Independent audit of the all-dimensional weighted posterior barrier

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the stated actual full-row scope.**

Audited source:

- `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  blob `c465ab198d25b3592c4e65e8d1080c038608efbc` (WPD), read completely.
- PSD1--3 in
  `alternative_pointwise_source_decoder_and_relative_copy.md`,
  `04fdc67572e5be662960468a7ecfe35b4db82a0d`.
- HBC1--6 in
  `root_heavy_copy_barrier_and_scalar_covariance.md`,
  `4f19565f5a4abd27e15548aa88d5fdd66694fb47`.
- The finite-divergence compensated-integrability input is Serre,
  arXiv:1803.02641v3, Theorem 2.2, printed page 6, as checked in the
  HBC source ledger and its independent audit
  `0713b57eec5f55b23e751801fbe33999cddff5f1`.

## AWP1. The local argument uses the actual row and no velocity moment

For \(F_s(x,v)=w(v)g_\ell(y-x-(t-s)v)\), \(w=(1+|v|^2)^{-1}\),
\((\partial_s+v\cdot\nabla_x)F_s=0\) exactly. The factor \(w\)
does not depend on time or position. Its first two logarithmic
relative derivative bounds are uniform, as are the corresponding
scaled bounds for the positive copy kernel. Thus on shifts of size
at most \(2r\), under \(r\le r_*\) and \((t-s)r/\ell\le\epsilon\),
both \(F_s\) comparability and its relative Hessian bound are valid.

I reconstructed the truncated HBC barrier. At the zero set of
\(A_r(v)=\phi((e\cdot v-b)/r)\), a fixed portion of \(B_r\) has
\(A_r(v+z)=1\), while all integrands are nonnegative. This yields
\(c r^{-\sigma}\). For a neighboring scalar coordinate, compare
the two smooth tests while keeping the same receiver row; integrating
the third derivative difference over \(B_r\) gives
\(C|e\cdot(v-v_0)|r^{-1-\sigma}\). On the complement of this fixed
neighborhood, \(A_r\) has a positive minimum and the ordinary
truncated generator bound absorbs the negative part. There is no
derivative or translation of the coefficient field.

The local product cross term is bounded by
\[
 C F_s(1+(t-s)/\ell)r^{-1}
       \int_{|z|\le r}|z|^2\nu(dz)
 \le C(r+\epsilon)r^{-\sigma}F_s.
\]
Choosing \(r_*,\epsilon\) small gives WPD10. Bounded absolute
derivatives of the focal tests at each fixed \(\ell,r\), together
with the transport cancellation, justify the actual Dynkin formulas
by localization without assuming an initial velocity moment.

## AWP2. The far-arrival comparison is valid at one receiver

For each receiving velocity \(v'\), one of
\(A_r(v'+4ar e)\), \(A_r(v'-4ar e)\) equals one. The relative local
variation of \(F_s\) therefore supplies the displayed two-term
inequality. For \(|z|>2r\), both translated marks have magnitude
greater than \(r\) and comparable to \(|z|\). Translating the mark
integral has unit Jacobian. The upper row bound before translation
and the full lower bound afterward compare these integrals at the
SAME actual receiver. No symmetry between two different receiver
rows, no change of physical future, and no derivative of the row
is involved.

The annulus \(r<|z|\le2r\) is controlled by local comparability of
\(F_s\), hence by \(C r^{-\sigma}F_s\). Positivity of the left side
allows any smaller coefficient \(\theta\le c_J\). This reconstructs
WPD11--12, including the linear factor \(\theta\) in the annular
error. The full lower floor, including large marks, is genuinely
used here.

Writing \(L=L_{\le r}+J_{>r}-q_{>r}\), one obtains
\[
 L(FA)\ge\theta LF+c_1r^{-\sigma}F-C_1r^{-\sigma}FA,
 \qquad LF\ge-C_Pr^{-\sigma}F .
\]
The constants \(c_1,C_1,C_P\) can be chosen uniformly while
\(\theta\) is decreased within a fixed initial range. Thus the
subsequent choice \(\theta(C_1+C_P)\le c_1/2\) is legitimate.
The proof never asserts the generally false upper relative bound
\(LF\le C F\) for the product weight.

## AWP3. Ratio comparison, all directions, and exact scale

The expectation \(P(s)>0\) is continuous on a compact recent
interval, so its minimum is positive for each fixed output and
parameter set. The ratio \(R=D/P\) is absolutely continuous.
On \(\{R\le\theta\}\),
\[
 R'\ge(\theta-R)P'/P+c_1r^{-\sigma}
                       -C_1r^{-\sigma}R
      \ge(c_1/2)r^{-\sigma}.
\]
An absolutely continuous function satisfying this sublevel
inequality cannot cross downward through \(\theta\). Starting
with \(R\ge0\) therefore proves WPD17, including when the initial
ratio is already above \(\theta\).

For \(r\ge\ell^{1/(1+\sigma)}\), the choice
\(h=\epsilon\ell/r\) has \(hr^{-\sigma}\le\epsilon\).
The stated age condition supplies the entire interval. Taking
\(\epsilon\) smaller selects the linear branch. This proves the
tail lower bound relative to the ACTUAL terminal weighted output
density, without any terminal-weight independence assumption.

Layer cake integrates \(\ell r^{-\sigma}\,dr\) between the natural
lower scale and a fixed upper scale. It gives exactly
\(\ell\), \(\ell\log(1/\ell)\), or
\(\ell^{2/(1+\sigma)}\) in the three stated regimes.
For the clipped continuous loss, a countable dense set of
\((e,b)\) extends to all parameters by dominated convergence.
The weighted posterior has finite second moments because
\(|v|^2w(v)\le1\). Centering at its mean and selecting a minimum
eigendirection therefore proves the matrix floor in all dimensions.

The conditional incoming-history version uses the same pointwise
row inequalities on the available future interval. No Markov
restriction beyond the stated predictable actual row is introduced.

## AWP4. Tensor divergence and all true faces

The positive tensor has trace exactly the ordinary observed density,
not merely a comparable function. Its row flux is
\(v_j\phi_i(v)\), with \(\phi_0=w\), \(\phi_i=v_iw\).
All these fluxes are bounded; all \(\phi_i\) have bounded first two
derivatives. The stable upper row therefore gives a uniform absolute
bound for \(L\phi_i\), with no relative-source assertion.

Convolution in position commutes with the actual distributional
balance. After zero extension in time, the two true endpoint
columns appear as finite measures. Their mass is bounded because
\(w\) and \(v_iw\) are bounded. Spatial cutoff errors are bounded by
\(C/R\) times the finite tensor trace mass. This supplies the
finite-divergence/full-space hypotheses for the cited tensor theorem.

The determinant identity is
\(\det M_\ell=\rho_w^{d+1}\det\Sigma_w\).
The pointwise minimum-eigenvalue floor gives
\((\det\Sigma_w)^{1/d}\ge c\Psi_\sigma(\ell)\), so the maximal
exponent \(1+1/d\) in WPD5 follows with the stated reciprocal scale.
For the thickening criterion, every original point in \(E\)
contributes a fixed copy mass inside its spatial \(\ell\)-thickening.
Hölder with exponent \(1+1/d\) then gives exactly WPD21.

## AWP5. Scope retained

This is a new dynamic weighted conclusion for the specific positive
weight \((1+|v|^2)^{-1}\), in every dimension and without initial
moments. It does not follow from a false general vector
reweighting lemma. Large-mark lower comparability is indispensable
to the proof as written.

The integrability bound diverges as \(\ell\downarrow0\). It does
not imply unobserved phase or spatial absolute continuity, positive
same-calendar-time overlap, a sign for EWR, or resolution of the
unrestricted Hölder target. These limitations in WPD are correct.

