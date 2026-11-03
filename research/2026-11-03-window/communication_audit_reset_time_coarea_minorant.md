# Independent audit of the time-erased actual reset minorant

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated time-erased scope**.

Complete frozen source:
alternative_reset_time_coarea_minorant.md (RTC),
02c6a364cb7de2cd241869dbb33a5e6c15329d2e.
The completed genuine reset channel RSC was already independently
audited at b3e36907824075263398e3104cde262d2a70e309,
receipt 566b06d1441ecd03752ba06ddb24ce0a2f92c5fb.

## ARC1. The no-source prefix law is exact

A unit-jump source count with constant predictable intensity
\(\lambda_0\) has conditional no-event probability
\(e^{-\lambda_0(h-u)}\) after a known history at time \(u\).
Equivalently,
\[
 Z_u=e^{\lambda_0u}1_{\{N_u=0\}}
\]
is a bounded martingale on a fixed finite interval.
This proves that \(Q_h=Z_hP\) is a probability and that its prefix
density at every earlier \(u\) is \(Z_u\).

First-source compensation for a bounded predictable PREhistory test
then gives RTC4. Including the genuine mark kernel gives RTC5:
inside the retained precone the POSTvelocity law is precisely
\(g_0(z)dz\). This is an identity of first-source prefixes. It
does not assert independence of the source count from the entire
physical velocity path.

The comparison event in the integrand is the no-source cone
survival up to the sampling time. A reset may itself leave the
cone; it is still included. No postreset survival flag has been
mistakenly attached to the actual endpoint law.

## ARC2. Cone persistence is paid by the actual row

For an initial velocity in \([a,b]\), the distance to either
boundary of \((a/2,2b)\) is at least \(a/2\).
The original conditional stable maximal estimate therefore gives
an \(O(h a^{-\sigma})\) exit probability. Multiplication by the
bounded likelihood \(e^{\lambda_0h}1_{\{N_h=0\}}\) gives the
corresponding no-source bound and hence survival probability at
least one half for a fixed small structural \(h_0\).

This calculation does not apply an even-row estimate to the
non-even source-removed generator. It first uses the ORIGINAL
even row, then its actual no-source likelihood.

## ARC3. The coarea constants and lower-submeasure convention are correct

On a no-source path before cone exit, \(X\) is absolutely
continuous and its derivative lies between \(a/2\) and \(2b\)
almost everywhere. Its monotone time-to-position map therefore
pushes \(\lambda_0e^{-\lambda_0u}du\) to a density at most
\(2\lambda_0/a\).

If that no-source path survives through \(h\), its position range
contains \([x+ah/4,x+ah/2]\). The same inverse change of variables
has density at least
\(\lambda_0e^{-\lambda_0h}/(2b)\) on this interval.
Averaging over a survival event of probability at least one half
gives the displayed lower constant \(1/(4b)\).

The condition of surviving through all of \(h\) is used only to
select a lower submeasure of the auxiliary no-source integral.
It is not transferred to the original path after the sampled
reset. Multiplication by the actual POSTtarget \(g_0\) is exact.

For initial positions in a box of diameter at most \(ah/8\), the
intersection interval has length at least \(ah/8\), as claimed.
All these statements erase the physical reset time.

## ARC4. Renewal, drift and label scopes remain distinct

For an actual Markov realization, the first-source decomposition
has the original future \(P_{r,t}\) after the genuine reset at
physical time \(r\). In a history-dependent law the same prefix
formula uses its actual conditional future. No common state-only
future is inferred without the Markov premise.

The source-removed canonical generator has residual jump kernel
\(K-\lambda_0\Gamma_v\) and the additional drift
\[
 -\lambda_0\int_{|w|\le1}w\,\Gamma_v(dw).
\]
This is exactly what results from subtracting the UNCOMPENSATED
finite generator \(\lambda_0(J-\mathrm{Id})\) from the original
symmetrically compensated operator. It is finite and has the
sign in RTC8. No unavailable full first moment is used at low
stable order.

For a static spatial label, \(X\) is continuous at a source and
\(I\) is retained in the initial filtration. Compensation thus
does transfer the ordinary identity \(I=\chi(X_t)\) to source
positions. The erased minorant then gives the stated static-label
exclusion. For a moving label \(\chi(t,x)\), compensation retains
the physical time and does not justify the same argument.

The separate actual full-row calibration
communication_reset_clock_synchronization_calibration.md,
486a170e7eb8e0252f20f7be450ac31178f346df, gives erased overlap of
order \(h\) but complete time-phase overlap at most of order
\(h^2\). It is compatible with RTC and quantitatively confirms
its stated synchronization limitation. Neither note excludes a
smaller positive component at a fixed structural time.
