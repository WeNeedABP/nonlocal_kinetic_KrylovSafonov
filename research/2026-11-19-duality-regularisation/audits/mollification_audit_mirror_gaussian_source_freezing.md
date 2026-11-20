# Independent audit: source freezing on the mirror Gaussian carrier

Date: 2026-11-19. Auditor: kinetic-mollification workstream.

Candidate: `notes/duality_mirror_gaussian_source_freezing.md`,
blob `6b85d200869d86f5cbca269169c408f7b0778c4c`.

Complete supporting sources read: the original logarithmic source-freezing
theorem `7550048d9589a9076fed0208ce08f53d25b799b0`; its random Gaussian
leverage extension `a48791003474bfaa7613c26a05aea724baad88e6`; and the
positive matrix Brier source `9f6b30714c5459e2fba91c0d312930702b77895d`.
The random-leverage source audit is
`c7a6c76a0cdf21faa814d6bc46d93e05aca6245a`.

## Verdict

**NO_GAP_FOUND** in the declared fixed-positive-amplitude, same-original-law
scope. M10 pays the coherent-root-square to literal PRE-current-feature
replacement on the exact mirror carrier, including the actual pre/post
root jump. It does not provide a coarse-face lower bound or a parameter
closure.

## Checks

* With heat covariance \(b[\Gamma+q(1-s)D_rD_r^T]\), actual covariance
  is twice that matrix. Woodbury gives the literal carrier
  \[
   \frac1{2b}\frac{q\ell_0}{1+q(1-s)\ell_0},
   \qquad \ell_0=\|D_r^T\Gamma^{-1}D_r\|.
  \]
  Thus M1, M3, and the factor \(1/(2b)\) are exact. This equals half
  the upper carrier in the companion exponential-feature note when
  its \(\ell_b=\ell_0/b\) is used.

* Integration over the complete fraction yields
  \((2b)^{-1}\log(1+q\ell_0)\). Integration against
  \(q^{-1-a}dq\) gives
  \((2b)^{-1}\ell_0^a\pi/[a\sin(\pi a)]\).
  Both mark tails are integrable and retained. The strictly future
  Gramian excludes the Palm current mark; the one-point inverse
  moments therefore yield the true expected mass \(CT/(bh)\).

* The pathwise domination in M7 is valid for every fraction, including
  both endpoint limits. The deterministic complete-mark weight is
  \((2b)^{-1}\log(1+Cq h^{-1/a})\). It is bounded by \(C/b\) times
  the previously audited logarithmic weight: the elementary inequality
  \[
   \log(1+x)\leq\int_0^1\log(1+xs)\,ds/s
  \]
  follows by differentiating both sides and using
  \(\log(1+x)\geq x/(1+x)\).

* Complete-clock conditional Jensen is used before honest source
  conditioning. On the good clock event the random factor is bounded;
  that future event is dropped before applying the source inequality.
  On the bad event bounded roots and the inverse-Gramian tail pay
  \(C K_hW_1/b\) by Cauchy--Schwarz. No independence of the source and
  future clock is asserted or needed.

* The post-to-future root increment and actual pre/post root jump are
  separate terms. The latter uses the original reverse-capacity
  domination and its moment consequence. Thus the reference is the
  actual pre-current feature, not a feature evaluated at a newly
  interpolated state.

* Before Cauchy--Schwarz, the squared difference bound has a single
  factor \(b^{-1}\), and the true carrier mass has the same factor.
  Their square roots produce the displayed \(b^{-1}\) in M10.
  The lag integration yields \(\sqrt{Th}\), and the logarithmic power
  is \(1+(1-a)/(2a)\). Hence the estimate is summable in dyadic \(h\)
  for every specified \(b>0\).

* The alternate normalization M11 is explicitly separated. Its total
  mass is \(b^{a-1}\) times the unscaled leverage mass, whereas a crude
  honest-source estimate costs \(b^{-1}\). Their square-root product
  explains the permissible bound \(b^{a/2-1}\); it is not substituted
  for the literal normalization.

* Common-channel contraction and bounded perspective derivatives give
  the Brier and \(E_2\) comparisons. The mass-sensitive perspective
  \(R\log(eM/R)\) has a concave continuity modulus; changing the total
  feature mass is also paid, because its derivative in \(M\) is
  \(R/M\leq1/4\). The total weighted band mass \(CT/b\) is retained.
  Additional logarithms preserve dyadic summability.

The source bounds and constants retain their full original horizon.
In particular a rectangle with lag up to \(R\) needs the fields and
source through \(T+R\); no cap of the terminal target is supplied by
this audit.
