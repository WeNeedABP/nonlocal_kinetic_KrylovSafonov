# Independent audit of the randomized genuine-clock stopping comparison

**SC-TSC30-A1, 18 November 2026.**
Auditor: /root/repository_identity.
Source audited: TSC30 v2, blob
\`efe661a8d7eb89386d03aa78879d24ce9ef96ef9\`,
intended source path
\`communication_true_stopping_comparison_randomized_clock_gate.md\`.

**Verdict: NO_GAP_FOUND in the new gate-removal comparison as stated in v2.**
This audit does not certify the remaining full-current amplification or the unrestricted Hölder target.

The auditor read TSC30 v1 completely, independently checked the estimates, requested two exact scope repairs, and fetched v2 to verify both changes. NMC30, MHA30, and NAC30 were also read completely; LDS30 v2 had already been independently audited.

## 1. The clock is genuinely defined before the new gate

The clock is carried by the original law up to its existing true stop \(S_0\). It does not depend on the new independent \(U\), an output, a terminal horizon, or a minimizing decision. Therefore adding \(U\sim\mathrm{Uniform}[\kappa,2\kappa]\) at birth preserves the original predictable jump compensator.

The MHA clock has the required first moment, including its true final overshoot:
\[
 C=K+J_++J_-+g(B_{\rm opt}+B_{\rm pred}),
 \qquad EC_{S_0}\le C\alpha(1+\log A).
\]
The optional and predictable Bregman-work terms are separately increasing and separately have the same finite expectation by positive compensation. Their sum is not a replacement of one endpoint by the other.

The record bound, \(C<2\kappa<g\), implies \(|H|<2\kappa\) only for live senders. The source correctly retains arbitrary actual values \(C'\), \(H'\) at a stopping mark.

## 2. Positive-time atomlessness requires the stated extra premise

Randomizing the threshold eliminates a deterministic-time atom due to a continuous crossing: conditional on the entire original path, such a crossing at a fixed time requires the independent continuously distributed \(U\) to equal one clock value.

It would not eliminate an arbitrary deterministic-time jump of an otherwise unrestricted adapted increasing clock. The requested v2 repair explicitly assumes that every positive-time jump of \(C\) occurs at an original marked jump. This holds for MHA: \(K\) and \(B_{\rm pred}\) are continuous, and record jumps and \(B_{\rm opt}\) jumps occur at actual marks. Their compensator has physical \(dt\), so the probability of a mark at a fixed deterministic positive time is zero.

Thus the new positive-time gate-removal population has no atoms. A continuous singular removal measure is still permitted; the proof does not incorrectly infer an \(L^1\) density in time.

## 3. The actual live optimizer displacement is uniform

For \(u(s)=s_+^{q-1}\), \(q>2\), convexity gives
\[
 0\le u(s)-u(s-\zeta C)\le\zeta C\,u'(s).
\]
On the live sending law \(C\le2\kappa\), the augmented own gradient therefore lies between
\[
 u(s)
 \quad\hbox{and}\quad
 u(s)+2b\kappa Z_1u'(s)\le u(s+2b\kappa Z_1).
\]
The nonnegative taper and observation weights preserve these inequalities after integration.

Comparing the augmented constrained gradient at the base optimizer shifted by \(\pm2b\kappa Z_1\), and clipping to the common decision interval, gives
\[
 |a^{(b)}-a^{(0)}|\le2b\kappa Z_1.
\]
The constrained endpoint signs are correct. When one color is absent the same bracketing works; when the entire live population is zero, the explicitly common decision convention removes the irrelevant nonuniqueness.

This proof concerns the actual live prior only. It does not use an ordinary-time posterior estimate under \(dK\).

## 4. Complete receiving values are paid without clipping

For any actual negative receiving height, the mean-value estimate in the decision variable gives
\[
 |\ell(a^{(b)},H')-\ell(a^{(0)},H')|
 \le Cb\kappa Z_1
       (1+O'/g)^m(1+O')^{q-1}.
\]
For \(H'\ge g\), the actual taper makes both losses zero. No artificial receiver restriction is needed.

The Pareto mixture satisfies
\[
 P(s,C')\le C(C')^\chi s_+^{q-\chi}
\]
uniformly in the finite cutoff. Consequently the added receiving loss is at most
\[
 Cb(C')^\chi(1+O'/g)^m(1+O')^{q-\chi}.
\]
These are pointwise bounds independent of the outputwise decision except through its already bounded displacement or fixed compact range. Integrating the actual receiving observation density therefore uses exactly
\[
 \int G_r(y-\Xi')\,dy=1.
\]
No posterior normalization or inverse-kernel estimate is inserted.

Monotonicity gives \(C_S\le C_{S_0}\), including the final actual jump. The raw receiving polynomial has a bounded square moment by the stated original-law assumption. For \(2\chi\le1\),
\[
 E[C_S^\chi R(O_S)]
 \le (EC_S^{2\chi})^{1/2}(ER(O_S)^2)^{1/2}
 \le C(EC_S)^\chi
 \le Cm_C^\chi.
\]
Thus the full positive-time new-gate signed-removal difference is bounded by
\[
 Cb_{\max}[\kappa Z_1+m_C^\chi].
\]
There is at most one actual new-gate death per path.

## 5. The initial population atom is handled by its exact finite secant

At birth, the raw pre-gate prior need not obey \(C\le2\kappa\). Therefore the live displacement proof cannot automatically represent the initial removal secant at a post-gate decision. This was the second requested repair.

Version 2 instead uses the exact identity
\[
 D_b^{\rm initial}-D_0^{\rm initial}
 =Q_{\rm pre}-Q_{\rm post},
\]
where each \(Q\) is the optimized augmented excess for that actual population. Testing each augmentation at its own base optimizer, then using the same fractional-clock and raw-moment estimate, gives
\[
 0\le Q_{\rm pre},Q_{\rm post}\le Cb\,m_C^\chi.
\]
The absolute initial signed-removal difference is therefore bounded by \(Cb\,m_C^\chi\), with a changed constant. This proof retains both actual finite secants and requires no interpolation through an unbounded receiving population.

Version 2 also explicitly leaves any pre-existing population atom with its original exact finite secant. It does not claim that a current live minimizing decision represents every old stopping atom. A deterministic terminal removal can be estimated directly as an endpoint excess by the same static bound.

## 6. The survival-weight product rule has the correct receiving endpoint

Averaging only over \(U\) gives the actual survival weight
\[
 w(C)=1\ (C<\kappa),\quad
 w(C)=(2\kappa-C)/\kappa\ (\kappa\le C<2\kappa),\quad
 w(C)=0\ (C\ge2\kappa).
\]
At a jump, the product rule reads
\[
 \Delta(wL)=w_-\Delta L+L'\Delta w.
\]
The removed term therefore uses the **full post-mark** loss \(L'\), exactly as the source states. Its continuous finite-variation part uses the current loss against \(dw^c\). This confirms the endpoint in the estimates above.

For the positive-time gate, the expected population curves are atomless after the independent threshold average. The continuous envelope chain rule at each risk's own optimizer is therefore the correct interface, including a possible continuous singular death measure. The source's finite-age, finite-output and state localizations make the initial calculation legitimate; the stated moment bounds pay the true receiving limits.

## 7. Parameter payment

Under
\[
 \kappa=\alpha A^c,\quad
 \epsilon=\alpha^{r_{\rm trim}},\quad
 0<c,r_{\rm trim}<1,\quad
 N\kappa\le\epsilon/8,
\]
one has
\[
 \kappa Z_1\le C\kappa N^{1-\chi}
 \le C\kappa^\chi\epsilon^{1-\chi}.
\]
Both this quantity and \(m_C^\chi\), with \(m_C\le C\alpha(1+\log A)\), contain a strictly positive power of \(\alpha\). Since \(A=o(\log(1/\alpha))\), every fixed maximal age multiplier \(e^{CA}\) is paid.

The same reasoning bounds the live displacement relative to the trim:
\[
 b_{\max}\kappa Z_1/\epsilon
 \le Ce^{CA}(\kappa/\epsilon)^\chi\to0.
\]
A fixed age weight and a bounded terminal-horizon integration only introduce another fixed \(e^{CA}\) factor. Hence the comparison does not require an integrable age exponent for this particular signed-removal estimate.

## 8. What this audit certifies

The new randomized-gate removal difference is paid with complete genuine receivers, including the initial population atom by its separate exact argument. The source correctly distinguishes the original and newly added stops, retains possible old finite secants, and does not clip \(C'\) to the live bound.

This result alone does not compare the entire frozen-height receiving reserve or prove that the added native current dominates the taper's own current. Those are separate mathematical questions. No unrestricted Hölder conclusion follows from this audit.

## Frozen sources read

- TSC30 v1: \`e17e36590bb247eb8bc89279225f15bf9423be58\`.
- TSC30 v2, audited publication version: \`efe661a8d7eb89386d03aa78879d24ce9ef96ef9\`.
- NMC30: \`1d891b6a702d19a8ee362958e56a98bf8cf05385\`.
- MHA30: \`620e683e610a89420df4ab919f4f9122a00ad652\`.
- NAC30: \`80d622fa635bf9a0ae336bf34f0a515d6bea29bb\`.
- LDS30 v2: \`8e0eee66b4c41121506040b40890c4be270a79b4\`.
