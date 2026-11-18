# SC-LVO-RSP30-A1 — Independent audit of genuine marked phase refresh and slow-predictor separation

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated original-law lemmas.**

Sources read in full: LVO30 `a8109ded0588cddb0ccd0b7205248b1bae4ef728`, `communication_localized_oscillatory_dynkin_and_real_mark_phase_refresh.md`; RSP30 v3 `3981eb7e5e3cf4273c845b1ce9ba6d405eae1881`, `communication_real_mark_slow_predictor_separation.md`. RSP v2 `bd2cf5a11ce06e0574337b3f9755cf226a58d074` was checked first; v3 incorporates the compact-inner-event repair requested independently by root and this reviewer. The global count proof is unchanged.

## 1. Full-row maximal estimate and localized Dynkin calculation

The actual conditional maximal estimate follows by splitting at r/2, counting all larger marks, and applying the square-martingale maximal inequality to all remaining compensated marks. The upper bracket is C U h r^(2-sigma), and evenness cancels the annular change of truncation drift. This proof needs no large-jump first moment, including sigma<=1, and remains valid after an arbitrary real stopping time under the full post-mark history.

The exact product formula for chi cos^2(n e dot v) has the stated B_(2,n) term and the complete receiving-cutoff cross term. The latter is absolutely bounded by the radial integral of min(r,1)min(nr,1)r^(-1-sigma). Splitting at 1/n and 1 gives respectively the bounded, logarithmic, and n^(sigma-1) regimes. All large marks contribute a finite retained term. The ellipticity constants and bounded endpoint terms therefore give LVO(8) with the displayed n^(-sigma)[1+T k_sigma(n)] error. The integrated two-sign statement is not incorrectly promoted to a pointwise-time variance assertion.

## 2. Actual finite channel and complete future

The proposed constant increment density on 2pi/n<|w|<4pi/n lies below the original stable lower density. Independent thinning of actual jumps realizes that channel without changing the phase process. Its rate is a fixed structural constant times n^sigma. Each of its two uniform increment intervals has exactly one period, so receiving phase is Haar-uniform conditional on every actual sender. The full residual row and all later marks are unchanged.

At a real marked birth, the receiving arc is a legitimate marked observable. The later quiet event is bounded by the conditional maximal estimate after the real mark, and only then is the remaining birth/arc observable compensated. This order is correct. A deterministic channel intensity supplies the first and second factorial count moments directly; independence of residual paths from the flags is neither used nor implied.

LVO's factorial estimate for the probability of at least one successful record is valid. RSP instead uses the exact inequality S<=N 1_A and Cauchy--Schwarz, which gives the displayed positive structural constant. Both methods retain the full genuine future and all stopping jumps.

## 3. Fixed-target slow predictor and local plateau

For each fixed target t, g_t is deterministic, even if it was chosen using the deterministic law at that target. Thus g_t evaluated at a true pre-mark state is predictable. Choosing the opposite receiving arc keeps its Haar mass equal to beta for every sender. The selected mark and the successful future move velocity by at most (4pi+delta)/n from that pre-mark state. The assumed Lipschitz inequality therefore leaves the claimed 3tau/4 endpoint gap. No time derivative of g_t or slowly varying projection hypothesis is needed.

The local version requires both the pre-mark left limit and final state to lie inside the interval where the sign and Lipschitz assertions hold. RSP v3 correctly uses sup_{s<=t}|V_s-V_0|<=r_*/2, so all those values and their connecting segment lie in a compact subset of the open interval. The original maximal estimate controls the complement with the correspondingly adjusted structural constant. Subtracting that probability from the unconditional successful-record event is valid; it is not conditioning on survival or changing the compensator. This repair avoids relying on a boundary value of a merely Borel predictor at a possible left-limit boundary point.

## 4. Gram interface and limits

The stated Gram determinant and trace bounds imply the smallest eigenvalue bound eta^(j-1)/e. The best projection has L2 norm at most one because the new column is globally bounded by one; hence its coefficient and local Lipschitz bounds are exactly those displayed. The recursive frequency choice is deterministic and independent of the final observation law. The argument runs separately at each target time, so the subsequent nuclear argument may preserve arbitrary physical-time dependence of the deterministic radial profiles.

The lemmas assert positive probability for robust oscillatory arcs or for separation from a sufficiently slow deterministic predictor. They do not imply a density for the actual velocity law, spatial communication, or a target counterexample. Their application to a homogeneous source field still requires that field's original equation, robust selected-column signs, global bounds, and frequency-uniform local derivative estimates to be checked separately.
