# Independent reconstruction of sharp-anchor clipping and the first-jump comparison

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Reviewed source: `sharp_anchor_clipping_first_jump_overlap_20261027a.md`,
final reviewed hash `06e93a032756658298c0e8f779edc670be95fe0f`.
The initial full reconstruction used
`e6ab97513e4de0a414889b3df5d8614ca370c676`; the sole later change
clarifies the residual additive baseline as described in A2 below.

**Verdict:** no substantive gap found in SAC1–SAC4 within their stated
classical-process interface. The result is an overlap **upper** bound.
No lower bound or resolution of the target follows. This review is a
written mathematical reconstruction, not formal verification.

## A1. The factor alpha in the tail is real

The two anchors give both inequalities
\(1-\rho(z,z_*)^\alpha\le u(z)\le\rho(z,0)^\alpha\).
Thus the upper and lower clipping errors are each bounded by the same
positive excess over \(B_R=(4C_0R)^\alpha\). On the equation box the
clipping is inactive for \(|v|\le2R\), with a strict margin.

At a base \(|v|\le R\), an altered receiver requires \(|j|>2R\).
For such jumps,

\[
 \frac{R+|v+j|}{4R}\le\frac{|j|}{2R}.
\]

Use \((r^\alpha-1)_+\le\alpha r^{\alpha_0}(\log r)_+\), then scale
\(j=R\zeta\). The resulting radial integral is bounded by a constant
times

\[
 \alpha R^{\alpha-\sigma}
 \int_2^\infty s^{\alpha_0-1-\sigma}\log(s/2)\,ds.
\]

It is finite uniformly for the displayed fixed \(\alpha_0<\sigma\).
Consequently SAC1.5 and the exterior-extremal perturbation in SAC1.6
are valid. Estimating the whole growth instead of this excess would
lose precisely the claimed factor alpha.

Affine normalization gives range \([0,1]\), endpoint defects
\((B_R-1)/(2B_R-1)\), and source \(H_R/(2B_R-1)\). TVA/TRC preserves
the exact source bound before the final affine rescaling. Its possible
\(o(1)\) range error is removed by that rescaling. At a terminal anchor,
continuity allows a negative-time approximation chosen to have error
smaller than any prescribed multiple of alpha; no future equation is
needed.

## A2. The actual stopped process and the sign

For the actual TVA kernels, finite upper-rate proposals above their
chosen cutoff are interlaced with an additive state-independent jump
process. Splitting off the independent finite channel is therefore a
direct construction, rather than an invocation of a rough martingale
problem existence theorem.

The final source includes the following precision for a general finite channel
\(J\): its residual additive measure is \(\lambda\nu-J\). This is a
positive state-independent Lévy measure and is enough for the same
construction. It need not be *exactly stable* near zero for every finite
\(J\). The annular channel actually used in SAC4 vanishes near zero,
so even that stronger near-zero description holds there. The clarification
does not change any estimate.

Along backwards physical time, the full generator on the solution is
\(-T+L\), hence \((-T+L)f=-h\). Stopping at the first independent
channel time, the residual exit, or the deterministic horizon gives
\(E f(Z_\rho)\le f(z_0)+HT\). The spatial stop is inside a region
where the receiving function is defined; velocity overshoots retain
their actual nonnegative values.

Before the first channel event the two constructed paths coincide.
Conditioning on the entire residual path leaves an independent
exponential clock of density \(q e^{-qs}\) and an independent mark
of law \(J(w)dw/q\). Their factors cancel, proving SAC3.3 after
discarding the other nonnegative terminal contributions. Simultaneous
events have probability zero. The formula is for the **first** event,
so no unproved all-mark summation or likelihood estimate enters.

## A3. Common physical-time occupation

For \(|v|\le V_{\max}\) and
\(2V_{\max}+1<|a|<2V_{\max}+2\), the increment \(a-v\) lies in the
annulus of SAC4. Its fixed positive density yields the same receiving
mean \(m(t,x)\) for every pre-exit velocity. Applying SAC3.3 to \(f\)
and \(1-f\) uses exactly the same residual kernel, with opposite sources.

If \(\eta=\nu_0\wedge\nu_1\), then \(0\le m\le1\) gives

\[
 \eta(\mathbb R^{1+d})
 =\int m\,d\eta+\int(1-m)\,d\eta
 \le\int m\,d\nu_0+\int(1-m)\,d\nu_1.
\]

This proves SAC4.2 on **physical** \((t,x)\); different starting times
are allowed because elapsed clocks are not identified. Averaging
initial velocities is valid by linearity of these expectations. The
discount remains part of each measure and is comparable to one only
on a fixed horizon.

The linear \(O(\alpha)\) bound for a fixed clipping box is supported.
The residual process still has the all-scale lower bound
\(\lambda/2\). A positive structural overlap lower bound for these
actual laws remains the unproved obligation.
