# Scalar worker audit of native decoder transfer

Date: 2026-11-08. Reviewer: `/root/scalar_endpoint`.
Source reviewed: `../notes/cohort_native_decoder_finite_clock_transfer.md`.
Exact source blob: `6a2d2cf0e311817e47a958b811053b9b48d06058`.

**Audit result:** NO_GAP_FOUND in DCT1–19 under the stated OEG/QPS/QOC inputs, and in the optional DCT20 ancestral extension conditional on its explicitly stated weighted input. This is an independent written reconstruction, not formal verification. It covers a specific spatial decoder and shrinking source ages, not arbitrary-test comparison, fixed-age overlap, or an unobserved velocity carrier.

## 1. Sources checked

Besides reading the entire DCT source, I inspected the exact OEG Galilean envelope definitions, physical-coordinate curvature statements, range/moment and native-gap sections; QPS's actual independent-source split and finite-proposal construction; and QOC's global nonnegative correction and actual conditional receiving ledger.

Their materialized hashes agree with the claimed inputs:

- OEG: `071c35ad2341df54ff0f8a12f5eabbf892149953`.
- QPS: `cce1a32869d96a2932e4f4aefadfd079130d4699`.
- QOC: `617affca3c5a2a761eb3aa143c6b5f3201bb4f9b`.

The OEG penalty parameter \(b\) is not the intensity of the literal additive core. The latter remains between fixed stable bounds, so the uniform OEG phase moments and velocity tail invoked in DCT10 do not acquire an extra factor \(b\).

## 2. Deterministic buffer

For a nonnegative \(L\)-semiconcave function, the upper support at \(x\), evaluated a distance \(\rho\) opposite a supergradient \(p\), gives
\[
 0\le u(x)-\rho|p|+\tfrac L2\rho^2.
\]
At \(\rho=\sqrt{2u(x)/L}\), this is the claimed
\(|p|\le\sqrt{2Lu(x)}\), provided that ball lies in the region. If \(u(x)=0\), let \(\rho\downarrow0\). Substitution into the same upper support yields DCT4.

At \(u(x)\le\delta/16\) and \(|z|\le\sqrt{\delta/(8L)}\), the two square-root terms in DCT4 are each at most \(\sqrt\delta/4\); their square is \(\delta/4\). The gradient-estimation ball is no larger than the same buffer. Thus the nested thresholds and constants in DCT5 are correct.

The inf envelope \(H_n\), and separately \(1-G_n\), have physical-\(x\) semiconcavity \(2\alpha b\). A pure physical-\(x\) increment is a pure first-coordinate Galilean increment. The fixed correction has a uniformly bounded upper \(x\)-Hessian. Averaging over \(B_R\) preserves both nonnegativity and the upper second-difference inequality. Hence \(L=C_T\alpha b\), independent of \(R\), is valid on the uncut buffered region. The source does not incorrectly extend this statement through the distant cutoff.

## 3. Old-law receiving risk

The even pairing for the integrable kernel \(J\) uses the original corrected values:
\[
 \int J(w)U_i(v+w)\,dw
 \le C[U_i(v)+W_i(v)+\alpha q(x,v)].
\]
For \(|v|\le R\) and \(c\in B_R\), the normalized ball density is at most \(CR^\sigma J(c-v)\). QOC11 and the polynomial moment bound therefore pay the integrated mean. Markov at the smaller threshold \(\delta/16\) gives the first DCT10 term, and the actual stable upper velocity tail gives \(R^{-\sigma}\). Outside the valid region the bound uses genuine exit probability. It does not assign a raw deficit bound to a changed stopped reference law.

The exact inequality \(u_0+u_1\ge\delta\) makes the two \(\delta/4\) low sets disjoint. Therefore one common decoder can indeed be prescribed on both sets.

## 4. Palm coupling and clocks

The independent source channel is an actual jump channel. Inserting a point at \(s\) changes future acceptance decisions. DCT retains those decisions and only uses the exact translation on the event of **no background finite proposal** after \(s\). On that event the remaining core is additive, so the endpoint shift is exactly \((uw,w)\), with \(u=t-s\).

An old endpoint outside the nested bad set has sufficient physical buffer. The deterministic estimate makes the inserted endpoint's decoder exactly correct when \(uB_g\le\ell_*\). Thus its error is bounded by the old bad indicator plus the complementary clock event. Intersecting the old indicator with the no-clock event only decreases its expectation; there is no replacement of the original reference law by a conditional one.

The age integrals are correct, including the initial strip:
\[
 h^{-1}\int_0^{\min(h,t)}u\,du\le h/2,\qquad
 h^{-1}\int_0^{\min(h,t)}1\,du\le1.
\]
The independent background clock costs at most \(\Lambda_ru\). Causal factors and alive indicators are discarded only in a positive upper bound. Hence DCT12–13 retain the original actual path, its source mark, and its genuine exits.

For a general age density, splitting at \(h_*\) gives the displayed mean-age clock cost and age-tail error. There is no unjustified damping formula for an arbitrary density.

## 5. Parameter order and optional ancestry

Using \(\delta/\alpha\to D_{b,T}/2\), the spatial buffer condition is exactly \(b h^2 B_g^2\lesssim D_{b,T}\), with a strict margin chosen before the native limits. The simultaneous requirements \(hr^{-\sigma}\to0\) and \(b h^2/\log b\to0\) are correctly retained. With \(r=b^{-a}\), \(h=r^B\), the stated strict conditions \(a>(2-\sigma)^{-1}\), \(B>\sigma\), and \(2aB>1\) imply both. Optimizing \(R\) produces the displayed logarithmic risk without a Hölder loss.

For the optional ancestral extension, on the no-background-proposal event the prebirth background source count is exactly the background terminal count. On its complement, independence of future proposals from the prebirth history gives the asserted exponential-moment multiplier. The weighted old risk is paid by DCT20 and its stated weighted moments/exit assumptions. This is a conditional extension in this audit; I do not replace those inputs by the unweighted QOC budget.

## 6. Scope retained

The conclusion transfers one buffered spatial decoder at source ages tied to the finite-proposal clock. It does not produce a common component between two distinct tag laws. Its error remains much larger than \(h\) in the proposed regime, so division by \(h\) would require another argument. The source explicitly preserves that limitation.

No reviewed source bytes were changed.
