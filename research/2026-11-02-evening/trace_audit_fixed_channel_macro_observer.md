# Independent audit of the fixed-channel full macro-observer trace

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `copy_fixed_channel_macro_observer_trace.md`, Git blob
`412dd41615e0aff975131697069184ca021bcfa5`.
Verdict: **NO_GAP_FOUND** in FCT1--5 with its explicitly residual law Q.
No spatial-only trace, monotonicity in h, or full-phase energy transfer is
certified by this audit.

## Exact inherited interfaces checked

The audit fetched and read TCR1--4 at
`ccecb74f87b8266b7c765b329549250ba84bb4ab`, LSP1--2 at
`fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, and MRP1,5--7 at
`24bf43568433987c8b6f000bae1ca60d227d8b25`. These supply the original
continuous U martingale, its separate first-order clipped error and
overshoot bounds, the clipped continuous BV source, and finite even
channel removal. The candidate correctly attributes these to inherited
results and claims only the retained-velocity observation application.

## Reconstructed argument

1. **One actual change of law.** With J=eta q, the selected count has
   constant compensator eta dt. The bounded density martingale
   `exp(eta t)1_(L_t=0)` preserves the entire initial tagged law. Removal
   of selected jumps changes the compensator to K-J and keeps its stable
   lower floor, zero symmetric-truncation drift and original transport.
   Evenness pays the truncated drift; no first moment at infinity is
   needed. Independence of future residual controls is nowhere used.

2. **The first-event receiver formula is exact.** Optional sampling of
   the ORIGINAL P martingale at the first selected POSTjump gives its
   absolute error bounded by `E_P|M_T-I|`. Compensating the predictable
   first-event flag produces `1_(L_(t-)=0)J(w)dt dw`. For an F_t-measurable
   receiver test, the density identity is
   `E_P[1_(L_t=0)H_t]=exp(-eta t)E_Q H_t`. This proves FCT5 with the
   fixed discount and all marks retained. Clipping and removal of that
   fixed discount give FCT6.

3. **The original U under Q has a paid drift.** The density product
   changes its jump drift by exactly `-L_J U`; the continuous martingale
   part, if present, has no covariation with the pure-jump density.
   Receiver and prevalue triangle inequalities make the total expected
   variation O(alpha). They also justify absolute integrability of the
   finite-J integral before its unbounded U formula is used. The new
   martingale has the same pathwise bracket as the original process
   after subtracting this continuous drift; bounded likelihood and the
   original bracket estimate make it square integrable. The clipped
   source B transforms in the same way and remains O(alpha) in expected
   total variation. Thus FCT does not silently call U a Q martingale.

4. **The separation and classifier constants close.** Put
   `p=1+sigma`, `theta=min(log(1/h),1/alpha)` and
   `epsilon=alpha theta/(16p)`. Since epsilon<=1/(16p), the sharp
   same-velocity spatial modulus gives level-set distance at least
   `c exp(-4p epsilon/alpha)=c exp(-theta/4)>=c h^(1/4)`.
   If the actual receiving error is at most epsilon and the spatial
   displacement is less than a third of this distance, the nearest-set
   classifier is correct. FCT6 bounds the integrated first bad event
   by C alpha/epsilon; the stated delta moment bounds the second by
   C h^(3delta/4). Their sum is C/theta in both logarithmic regimes.
   The proof uses a union bound, so dependence of G_x and G_v causes no
   conditional-independence error. The observed velocity is retained
   throughout, and physical time is an exact observed coordinate.

5. **The scope of the gain is correctly limited.** The single Q and J
   work for every h. Their constants may depend on that fixed channel
   and T but not alpha. The result gives C/S up to S=1/alpha and C alpha
   below that scale. The integral of 1/S in logarithmic scale still
   diverges. No projected-to-full debit transfer or monotone macro
   observation family is inferred. Every later live-color equation
   must retain K-J and the paid source stated in FCT7--9.

This is a valid quantitative trace on a concretely paid residual law.
Its use in a pressure or copied-current argument must keep that law
distinct from P, exactly as the candidate requires.
