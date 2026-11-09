# Independent audit: finite-carrier curvature selection

Date: 2026-11-09 UTC. Reviewer: /root/coefficient_potential.
Source: "all_mark_static_selection_with_finite_proposal_rate.md",
blob a2f9c82251cc4c9b50a1e82a15d1ad8b2b947bff.

Verdict: **NO_GAP_FOUND in the stated static experiment scope.**

The reviewer authored the underlying SCE experiment and supplied
its likelihood/score discussion. The new capped-selector algebra,
radial power, finite-carrier construction and derivative were
reconstructed independently here. No complete native derivative
or target result is endorsed.

## Checks

For \(a>0\),
\[
2cd-\alpha c^2/a\le(a/\alpha)d^2.
\]
Subtracting \((a+c_0)e\), using \(e\ge d^2\), and
\(a\le M_0\) gives exactly
\(T-\alpha G\le M_0(\alpha^{-1}-1)d^2\).
The zero-\(a\) case has \(c=0\), \(T\le0\).
The identity
\[
T_+-\min(T_+/G,\alpha)G=(T-\alpha G)_+
\]
is valid also when \(T\le0\), with the displayed zero convention.

The local relative score bound supplies
\(|d|\le C_{\rm sc}U|w|^2/r^2\) only on \(|w|\le\epsilon r\),
which is exactly the support of the lost action. Integrating
\[
r^{-4}\{(\epsilon r)^2s^{1-\sigma}-s^{3-\sigma}\}
\]
over \(0<s<\epsilon r\) gives
\(2\epsilon^{4-\sigma}r^{-\sigma}/[(2-\sigma)(4-\sigma)]\).
This checks the coefficient and improved power in FSCAP6.
The conversion \(U^2\le U/4\) is in the favorable direction.

The deterministic proposal carrier has the finite mass in FSCAP7.
The adaptive thinning probability is in \([0,1]\). Its
conditioning variables are the fixed observed readout and past
retained history; the thinning does not inspect the latent phase.
Both acceptance and rejection flags are revealed. Hence the
retained intensities have total rate \(M\widetilde p\), independent
of the latent tag at the same history, and the common likelihood
factor cancels exactly as in SCE. Finitely many carrier events
occur on every finite operational interval, so no limiting
infinite-history construction is being assumed.

The coefficient reweighting of each finite history is positive
and independent of the readout after removing its common factor.
Thus the conditional posterior retains the same copy curvature
score. The joint output/history density need not retain it;
the source explicitly preserves that distinction.

Since \(\widetilde p\le T_+/G\), its tag Hellinger action is
bounded by the SCE action on the SAME current history. The
conditional affinity risk floor is therefore uniform in
\(\epsilon\). The ordinary finite-rate posterior jump identity
is \(-\partial_s\mathcal R=E\int\widetilde pG\,d\nu\).
Subtracting it from the current positive part and integrating
FSCAP6 gives precisely FSCAP10, including both signs.

## Retained limitation

The finite carrier removes SCE's infinite-history existence
issue. It does not turn the learning derivative into the native
copy derivative. Changes of the selector, carrier, common
likelihood factor and posterior populations remain in that
derivative. The source does not infer that their sum is favorable.
The critical \(\tau^{-1}\) remainder, although it has an arbitrarily
small coefficient, has not been integrated against an unjustified
native fine-trace rate.
