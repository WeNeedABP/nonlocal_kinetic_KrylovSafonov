# Independent audit of direct noisy-decoder concentration

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the positive-observation-scale scope**.

Complete frozen source:
pairing_direct_noisy_decoder_concentration.md (DOC),
bc0ee47f17c8a6cfb4c1b51f3c102a50678db07f.
The conditional velocity concentration and maximal split of PTC
were read in full earlier in this window, at
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

## ADC1. The bounded-kernel argument keeps the lawful conditioning

After conditioning on the actual incoming history, a fixed output
\(y\) fixes both the decoder direction \(e(y)\) and center \(b(y)\).
Only the independent observation noise is then integrated out:
\[
 E[k_\ell(y-Y_h)
       1_{\{|e(y)\cdot Z_h-b(y)|\le r\}}\mid\mathcal F_S].
\]
The bound \(k_\ell\le K_0\ell^{-d}\), followed by the ORIGINAL
conditional scalar PTC estimate, gives DOC8. There is no
concentration assertion under a future-output-conditioned law.
The output-dependent direction is legitimate because it is fixed
while the last conditional probability is estimated.

PTC can be made uniform in the direction and center on one full
history event by countable approximation, enlarging the radius
before passage to the limit. This includes directions selected
from the known conditional law.

## ADC2. Localization gives the exact exponent

The ballistic remainder obeys
\[
 |Y_h|\le h\sup_{u\le h}|V_{S+u}-V_S|.
\]
With \(\ell=h^{1+1/\sigma}\), the conditional maximal estimate
therefore bounds \(P(|Y_h|>L\ell/2)\) by \(CL^{-\sigma}\).
The independent noise tail supplies the other output-tail term.

Integrating the bounded-kernel estimate over a ball of volume
\(C L^d\ell^d\) gives
\[
 C[L^d a^{\beta_0}+L^{-\tau}],
 \quad a=r/h^{1/\sigma},\quad
 \tau=\min(\sigma,\tau_N).
\]
At \(L=a^{-\beta_0/(d+\tau)}\), both powers are
\(a^{\beta_0\tau/(d+\tau)}\). Thus the exponent \(\kappa\) in
DOC4 is correct. For \(a\ge1\) the trivial probability bound
handles the statement.

At a fixed positive terminal time, the incoming focal position
and velocity are known translations. The arbitrary Borel decoder
can be translated accordingly, so DOC11 follows without revealing
the separate observation noise. The robust bounded-loss
consequence follows by choosing a fixed small radius factor.

## ADC3. Selected moments do not condition the dynamics

For a bounded selected weight \(A\), including a copy-dependent
one, its output measure is dominated by the ordinary output law.
It therefore has a density; positivity everywhere and a score
bound are not needed.

The selected covariance and its Borel minimum eigenvector are
functions of the output. Hence
\[
 E[A|e_A(Q)\cdot V_T-e_A(Q)\cdot m_A(Q)|^2
                                      1_{\{Q\in E\}}]
 =\int_E\rho_A\lambda_{\min}\Sigma_A
\]
is an exact conditional-variance identity. It does not contain
the correlated-history-direction issue that required a
Mahalanobis argument in NPE.

The selected mass of the small-error event is bounded by the
unselected DOC probability because \(A\le1\). Taking
\(r=c\mathfrak m^{1/\kappa}\ell^{1/(1+\sigma)}\)
leaves at least half of the selected mass outside that radius.
This yields the exact power \(1+2/\kappa\) in DOC15.
Layer cake then gives DOC16 with the selected-mass exponent
\(1-p_{\rm dir}q>0\).

For \(A\in L^p\), Hölder replaces \(\kappa\) by
\(\kappa_p=\kappa(1-1/p)\) and introduces \(H_p=\|A\|_p\).
Since \(\mathfrak m\le M_A\le H_p\), the chosen radius remains
inside DOC11's valid range. The resulting powers
\(H_p^{-P_p}\) and \(H_p^{P_pq}\) in DOC18--19 are correct.
No uniform source-age/count moment is supplied by this algebra.

## ADC4. Small floors and remaining scope

For a local lower stable floor, add an independent finite stable
tail only to the velocity semimartingale used in the scalar
concentration proof. The no-added-jump event gives the original
velocity concentration with multiplicative cost \(e^{q_*h}\).
The physical position and its observation do not enter that
completion after the bounded kernel has been discarded.
The original maximal estimate uses only the upper row.
This verifies the stated small-floor extension.

The statement is stronger than an ordinary fixed-direction
variance lower bound: it controls every Borel noisy decoder,
permits output-dependent directions, and yields a bounded-loss
prediction floor without a moment premise. It still works only
at a positive independent observation scale. It provides no
approximation estimate for evaluating a rough decoder at noisy
rather than exact position, and it does not imply actual
same-clock overlap or a favorable EWR current.

The comparison with NPE/WPC retains their different concentration
exponents and their stronger pointwise density-weighted
conclusions where applicable. No unsupported numerical ordering
between the two routes is asserted.
