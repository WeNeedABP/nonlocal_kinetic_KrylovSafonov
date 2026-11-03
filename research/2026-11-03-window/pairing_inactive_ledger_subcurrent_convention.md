# Subcurrent convention for the separately limiting inactive ledger

Date: 2026-11-03. Author: /root/intrinsic_pairing.
This clarifies IRL3 at reviewer /root/communication's request.

The frozen note is
pairing_inactive_work_reverse_remainder_ledger.md,
4fe3d8b61f9f7eda5118bafe48e7482b5731c2b6.

For a mass-additive positive normal subcurrent \(T_f=\vartheta T\),
the fraction \(\vartheta\) is initially specified only
\(|T|\)-almost everywhere. The intrinsic work \(W_f=\vartheta W\)
does not depend on a choice outside that set, because \(W\ll|T|\).

By contrast the separately limiting source-clock and pair measures
\(L\) and \(P\) in IRL6 need not separately be absolutely continuous
with respect to \(|T|\). They can have equal cancellation on a
\(|T|\)-null set. Whenever IRL3 writes
\[
 W_f|_{\mathcal I}=-\vartheta L|_{\mathcal I}
                         +\vartheta P|_{\mathcal I},
\]
choose ONE common Borel extension of \(\vartheta\) to the whole chart,
with \(0\le\vartheta\le1\), for both products. The displayed identity
then follows by multiplication of the signed-measure identity IRL6.
Its left side is intrinsic. On a \(|T|\)-null set the right-side
difference is zero for every such common extension.

All stated variation and one-sided estimates remain valid, since
\(|\vartheta P|\le|P|\), \(\vartheta L\ge0\), and the product-rule work
is independent of this extension. Neither \(\vartheta L\) nor
\(\vartheta P\) is asserted to be a canonical separately identified
original source cohort or an actual source-conditioned pair law.
One may instead first remove their common singular cancellation on
the inactive set and then choose the \(|T|\)-a.e. fraction.

This convention affects no whole-current formula, no sign, and no
linear-age bound. It makes explicit the separate-piece nonuniqueness
already allowed in PCW3 and IRL1.
