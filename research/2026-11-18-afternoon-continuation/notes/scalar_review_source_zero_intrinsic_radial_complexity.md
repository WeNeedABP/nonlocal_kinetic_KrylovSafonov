# SC-SFI30-A3 — Independent audit of the source-zero intrinsic selected-law obstruction

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated complete auxiliary theorem.**

The authoritative source is SFI30 v3, `1744163b4e499fb4534182780e6b8bd007e0935a`, `forecast_source_zero_future_intrinsic_radial_complexity.md`, using corrected VHC30 v4 `de5789506a5626b469f09ccf44da39394e3f965b`. The complete primary CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d` was fetched and read for this correction. Its smoothing function is \(\psi(s)=s/\sqrt{1+s^2}\), not tanh.

**Correction of the previous audit:** audit `9414e6c1dc31a4a5d1a96dfbc45ee71abe7f5517` correctly checked the earlier tanh-variant construction but missed its inaccurate identification as the saved CPB law. That exact-law identification is withdrawn for the earlier source. The old source and review remain preserved. This review independently checks the corrected actual selector and every place its properties enter; it is not merely a citation change.

The complete first version `b8ba0625d976598ec81c75a10d56182598c2826a` and v2 `2ee67a41ec2b43a6f49b7941942b8e35a7b66b5f` were previously read. The v3 diff preserves the inverse, original scalar equation, frequency recursion and Gram/nuclear proof. Supporting sources include SAR30 `8cc1992a150418414842b15addabd6b91b76966a`, RSP30 v3 `3981eb7e5e3cf4273c845b1ce9ba6d405eae1881`, and PMG30 v2 `9fee6962ccaf2e9264a0d6c44c5f846420d67a7e`. The reviewer contributed the Gram/nuclear interface before independently checking its use in the complete field construction. This is a mathematical audit, not formal verification.

## 1. Exact original equation and uniform quantifiers

The mean-zero supported forcing f_n has a legitimate periodic stable inverse. On the two Fourier bands near plus/minus n, the multiplier difference has the stated n^{r-3}|k minus/plus n| bound; rapid decay of the cutoff coefficients controls the complementary bands, including the nonzero low frequencies. The same argument is valid through r=3. It gives the required bounds on h_n, h_n' and h_n''' and the complete-mark curvature estimate from min(w^2,n^{-2}).

The sum F_N stays supported away from the zeros of cos v. The geometric condition K/L_0^(2-sigma)<=1/2 controls it uniformly in N. Therefore the scalar quotient defining k_N extends smoothly by zero in its numerator off that support, and a sufficiently large fixed base frequency places k_N inside the original interval [lambda,Lambda]. Substituting the exact inverse identity gives TH_N+k_N L_sigma H_N=0 at every velocity and every time in the whole strip. This is the declared backward convention; no one-time material jet or nonzero source is substituted.

The field and its time derivative, absolute curvature and velocity Lipschitz bound are all uniformly controlled after the finite sums. The nonzero G alpha background keeps both raw and corrected heights positive and below 1/4 for a sufficiently small alpha independent of N. The entire frequency sequence can be chosen independently of alpha. The final common integer rescaling in v2 preserves all frequency ratios and the ratio D_j/n_j in the Gram recursion, while improving the inverse-forcing smallness and the initial-layer bound. There is no circular dependence on a final invariant law or density.

## 2. Exact saved selector and actual clock

The selector uses alpha^2/(1+t)^2, so its argument is exactly (1+t)^2 times the normalized curvature. This factor lies between one and four on the full strip and is retained in the signs and derivative estimates. The selected row has the fixed expanded interval [lambda/2,Lambda+lambda/2]. Since H_N is everywhere between zero and 1/4, its actual folded height equals H_N exactly. CPB1 therefore gives this precise rational-psi row. Comparing it with the ORIGINAL scalar row and using s psi(s)>=|s|-1 gives precisely the lambda/4 absolute-curvature reserve and the displayed regularization error. The inequality follows directly from psi(s)=s/sqrt(1+s^2); no exponential saturation estimate is involved.

Subtracting C_reg alpha^2 t changes no second difference and therefore changes no selected mark. Its drift identity is exact, and the complete clock is nonnegative, bounded above by C alpha^2 and below by lambda A_H/4. Every stable receiving mark is retained, including the large tail. The homogeneous source-zero identity belongs to the raw H_N; the harmless deterministic correction is correctly distinguished from it.

The actual-law construction by constant-lower-row small marks, finite proposals, and compactness is valid for each finite smooth field. Bounded-row jump estimates give tightness and conservativeness. The paired small-mark error tends to zero on every compact Euclidean and kinetic smooth test; the full generators are continuous in the state for the finite smooth fields. Thus the limit solves the selected full-row problem without a uniqueness or invariant-law assumption. All subsequent estimates use this unchanged law starting at zero.

## 3. Plateau signs and the important higher-mode derivative bound

The globally bounded columns have the correct inverse sign convention: f_j averages m minus q, not q minus m. The inner plateau is chosen so both true velocity receivers stay in the region where the cutoff equals one. The C2 inverse error contributes at most C sum_l c_l/n_l after division by w^2. Its sum is uniformly small for large base frequency. The own cosine mode dominates lower modes, higher-mode tails and the fixed slow cosine, with the displayed structural choices. Multiplication by (1+t)^2 preserves its sign and only improves the minimum magnitude. For the corrected rational psi, require the remaining normalized argument to exceed tau/sqrt(1-tau^2), where tau=31/32. Enlarging the fixed structural C_* achieves this before choosing the base frequency. Hence the robust plus/minus 0.9 phase arcs give the same uniform tau margin.

For the column derivative, lower modes use the h_n''' bound; higher modes instead use h_n' divided by the current band's w^2. The resulting high-mode sum is c_l n_j^2/n_l, whose geometric ratio is K/L_0. This is summable uniformly in the FINAL number of modes. Summing all high-mode C3 approximation errors would have been invalid; the source explicitly avoids that step. The corrected derivative psi'(s)=(1+s^2)^(-3/2) is positive and at most one. Thus the resulting global Lipschitz bound C_L c_j n_j is exactly the input required for the recursive projection argument. VHC's canonical-reference lower bound also persists: its two arguments stay in a fixed bounded interval, on which this derivative has a fixed strictly positive lower bound. No tanh-specific rate or derivative identity is used there.

## 4. Per-time actual Gram innovations

RSP v3 supplies the genuine finite Haar-increment channel, the conditional full-future quiet probability and the complete count-moment lower bound. Its compact-inner path event keeps all true left-limit senders and receiving states inside the plateau, and its complement is subtracted on the original law. No killed or conditioned law is introduced.

At each fixed target time, the earlier Gram determinant and trace give the stated smallest-eigenvalue bound and projection coefficient estimate. Combining them with the uniform column Lipschitz bounds gives D_j. A larger next integer frequency makes the true marked refresh separate the new column from that deterministic target-time predictor. The predictor is a predictable sending observable when evaluated at earlier pre-mark states; it is not a random future state or a changed continuation. Induction gives the actual one-time innovation bound throughout the fixed interval [T_0/2,T_0]. The bands are disjoint by the prescribed large successive ratios.

## 5. Intrinsic mixed budget with arbitrary history and time dependence

The orthonormal Gram--Schmidt residuals pair with the column operator to give trace norm at least (Lambda/2)sqrt(eta) N. Removing the common column direction costs at most (Lambda/2)sqrt(N). At EACH physical time, phase centering kills the arbitrary deterministic baseline and the column projection kills the arbitrary radius-independent angular feature.

The Hilbert part factors into two Hilbert--Schmidt maps with norms B sqrt(N) and at most R, including actual-history features. Jensen on the disjoint logarithmic bands gives the exact remainder Hilbert--Schmidt norm, and its finite-rank trace norm costs only sqrt(N). The resulting lower bound therefore applies to every proposed Hilbert space and alternative actual-law factorization, even with arbitrary physical-time dependence. It is not an incorrectly frozen factorization on a time-averaged measure.

On small bands, GMR's capped logarithmic weight is at least M w^sigma, and the GMI and deterministic-envelope weights dominate the same logarithmic-square quantity. Thus the intrinsic actual remainder conclusion follows, including deterministic centering. The finite-error qualification for the angular L2 representative is correct; infinite budgets already satisfy the claimed lower bound.

## Exact scope

This theorem rigorously closes the loophole that the previous obstruction used only snapshot fields, a nonzero original source, a stationary-prior substitution, or one particular canonical reference. The source-zero equation, saved selector, full future law, every physical mark, and all alternative bounded angular/Hilbert references are now present.

The separated normalized anchors and complementary two-color occupation are still absent. The fields remain one positive near-constant height, and their ORIGINAL scalar rows belong to a restricted class with regularity results. The theorem therefore refutes only an attempted intrinsic selected-row budget derived from the listed one-color future hypotheses. It does not refute the repository's Holder target or supply its missing communication theorem.
