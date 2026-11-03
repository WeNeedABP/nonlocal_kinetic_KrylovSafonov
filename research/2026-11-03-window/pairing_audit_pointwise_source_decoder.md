# Independent audit of the pointwise actual source decoder floor

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Verdict: **NO_GAP_FOUND in the stated observed-posterior scope.**
No exact-position graph exclusion or unrestricted target resolution is asserted.

## PQA1. Exact material checked

Read completely and reconstructed:

- PSD, `alternative_pointwise_source_decoder_and_relative_copy.md`,
  blob `04fdc67572e5be662960468a7ecfe35b4db82a0d`.
- DNT, `root_all_dimensional_source_tail_necessity.md`,
  blob `b03474f06ad209e237b2ab54cdbfab64bd58df4a`,
  and its independent audit,
  `alternative_audit_all_dimensional_source_tail_necessity.md`,
  blob `7d1085860b95ff6316ad27584d09d6550811680f`.

The earlier MSD proof was independently reconstructed in
`pairing_audit_multiscale_source_decoder.md`,
blob `0979b2acb86ef62ef215b87ad118473b1ff12983`.
PSD strengthens its observation assumptions and improves its selected
output-mass square to a pointwise posterior bound. It does not extend
that conclusion to arbitrary future-selected subpopulations.

I independently opened the primary publisher PDF of Bogdan and
Grzywny, *Heat kernel of fractional Laplacian in cones*, DOI
10.4064/cm118-2-1:
https://www.impan.pl/shop/en/publication/transaction/download/product/88050 .
Equations (2)--(5), printed pages 367--368, provide exactly the
whole-space Fourier normalization, scaling and two-sided isotropic
stable density bound used here. The Gaussian-subordinator dimension
shift in DNT reconstructs the required first and second derivative
bounds; no cone estimate is used.

## PQA2. The relative generator estimate and actual focal law

For a kernel with tail exponent \(\beta\le\sigma\), the inner region
\(|w|\le|z|/2\) is paid by the tail Hessian bound:
\[
 |\delta_w^2g(z)|\le C |w|^2 |z|^{-2}g(z).
\]
In the outer region, each shifted density has integral bounded by
\(C|z|^{-d-\sigma}\int g\le Cg(z)\); the unshifted term is
smaller. The compact-base case uses the bounded Hessian and the
positive lower bound of \(g\). This proves the ABSOLUTE
second-difference estimate PSD6, including \(\beta=\sigma\).

Scaling gives the exact factor \(a^\sigma\ell^{-\sigma}\) in PSD7.
For the focal coordinate
\[
 Y_s^t=X_s+(t-s)V_s,
\]
the physical transport cancels, while its jump is \((t-s)w\).
Evenness converts its original generator into one half of the second
difference. Hence \(|L f_s|\le c_s f_s\), for the strictly positive
observed kernel \(f_s=g_\ell(y-Y_s^t)\). Bounded-test stopped Dynkin
and deterministic Gronwall give PSD10 conditionally on each genuine
starting history. Removing the stops uses boundedness of the kernel
and its deterministic integrated generator bound. An initial
velocity moment is unnecessary.

This comparison is entirely after the independent copy. It never
asserts that the physical conditional terminal law has a density or
that conditioning on an output preserves an even row.

## PQA3. Weighted terminal excursions are paid correctly

For
\[
 F_a=\chi((V_a-v_0)/r)\,g_\ell(y-Y_a^t),
\]
the small-mark simultaneous second difference has bound
\(C r^{-2}f_a |w|^2\), because \((t-a)r/\ell\le\epsilon\).
The cross derivative is included in this estimate. In the large-mark
region,
\[
 f(z+(t-a)w)+f(z-(t-a)w)+2f(z)
\]
is bounded after integration by the absolute second-difference
estimate plus \(4f(z)\) times the finite tail intensity. The result is
\[
 |L F_a|\le C r^{-\sigma} f_a .
\]
Starting from \(F_s=0\) and using the relative focal comparison gives
PSD12 in the SAME observed density. Thus no ordinary excursion
probability is multiplied afterward by an uncontrolled likelihood.

At a genuine marked source, the POSTvelocity is \(V_{\rm pre}+W\).
Uniform-ball anti-concentration is used at fixed \(y,e(y),b(y)\)
before the output lower bound is inserted. The source-to-output
kernel is bounded below relatively for every mark. Subtracting the
weighted terminal excursion retains every later source and residual
jump in the true future. With \(h=\epsilon\ell/r\) and
\(r\ge\ell^{1/(1+\sigma)}\), all three losses
\(hr/\ell\), \(h^{1+\sigma}\ell^{-\sigma}\), and \(h r^{-\sigma}\)
are bounded by a small structural power of \(\epsilon\).

Averaging the true PREhistory uses the constant source compensator.
It produces the ordinary deterministic-time history law, and the
ordinary upper focal bound compares its focal kernel to \(p_t(y)\).
This is the exact source-cohort estimate PSD17; no independently
chosen source restart law is substituted.

## PQA4. The weighted factorial recursion retains POSTvalues

Let \(n_a\) count sources in the final window. At a source, the
product formula for \(n_a f_a\) contains \(f_{\rm POST}\), not
\(f_{\rm PRE}\); for \(n_a(n_a-1)f_a\), the count increment is
\(2n_{\rm PRE}\), again multiplied by \(f_{\rm POST}\).
The remaining generator contributions are \(n_{\rm PRE}L f\) and
\(n_{\rm PRE}(n_{\rm PRE}-1)Lf\). The mark displacement bound
\(f_{\rm POST}\le e^{C\epsilon}f_{\rm PRE}\) therefore gives exactly
PSD18.

Gronwall, followed by the lower ordinary focal bound, yields
\[
 E[N_J(N_J-1)g_\ell(y-X_t)]
 \le C(\nu_r h)^2p_t(y).
\]
The elementary count inequality then turns the source-counted miss
lower bound into an ordinary endpoint miss. Since
\(\nu_r h=C\epsilon\ell r^{-1-\sigma}\le C\epsilon\), the quadratic
count loss is absorbed. This verifies
\[
 P(|e(Q)\cdot V_t-b(Q)|>c r\mid Q=y)
 \ge c\ell r^{-1-\sigma}.
\]

The separate marking for each radius changes no endpoint law. A
countable dense set of radii suffices before layer cake, and bounded
convergence makes the clipped posterior loss continuous in direction
and center. Countable approximate minimizers therefore justify the
robust infimum. The resulting floor is
\[
 D(y)\ge c\Psi_\sigma(\ell),\qquad
 \Psi_\sigma(\ell)=
 \begin{cases}
 \ell,&0<\sigma<1,\\
 \ell\log(1/\ell),&\sigma=1,\\
 \ell^{2/(1+\sigma)},&1<\sigma<2.
 \end{cases}
\]
All inverse powers under the ordinary output measure follow directly.
No second moment is needed for this clipped-loss statement.

## PQA5. The relative source-age corollary also reconstructs

For an even bounded source, centered Taylor expansion contributes
\(b_2u^2/\ell^2\), with the relative factor \(e^{CBu/\ell}\).
Comparing both actual POST and ordinary futures from the same
PREhistory contributes \(u^{1+\sigma}/\ell^\sigma\).
The immutable initial color is PREhistory-measurable, so the
colorwise relative comparison is legitimate.

The seed contributes exactly the ordinary color law. Averaging true
lags against \(\eta^{-1}e^{-u/\eta}\) and using
\(u^{1+\sigma}\le T^\sigma u\) gives PSD23 under precisely PSD22:
\[
 |q_\eta^i-p_t^i|
 \le C\left[b_2\eta^2/\ell^2+
                  \eta^{1+\sigma}/\ell^\sigma\right]p_t^i.
\]
This works in all dimensions and all stable orders for the specified
heavy kernel, including the exact matched stable spatial copy.
It is a fixed-copy result with its explicit age restriction.
Neither the four-face copy current nor its regression velocity is
removed by this relative likelihood estimate.

## PQA6. Limits retained

The proof uses the actual original predictable row and genuine
finite-rate markings, and includes all actual POSTfutures. It
requires no full-phase density and no artificial Markov selection.

The ordinary output-posterior floor can be destroyed by a terminal
cap or an arbitrary future selection unless its retained source
price is supplied. Also \(\Psi_\sigma(\ell)\) still vanishes as
\(\ell\downarrow0\). There is no uniform noisy approximation rate
for an arbitrary exact-position Borel decoder. Accordingly the note
does not prove no wholegraph, same-clock communication, a favorable
information-current sign, or the full Hölder target.
