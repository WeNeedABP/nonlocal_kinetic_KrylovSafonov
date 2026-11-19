# Independent audit: receiver-weighted logarithmic and power sources

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidates, both read in full:

- `../notes/root_receiver_weighted_relative_log_source.md`, frozen blob `bbca53f83c37f8be46bdf38c0aadc28d4f451c8c` (L).
- `../notes/root_receiver_weighted_power_source.md`, frozen blob `58694b27feab8f6f015cf683a92ea1c3e80d2e7d` (P).

**Verdict: NO_GAP_FOUND in the declared same-actual-law, finite-activity, legitimate-source scope.** L7–L15 and P2–P4 have the stated signs, carriers and coefficients. The semiconcave extension uses the precise fixed-row source-passage premises referenced by the candidates; a formal weak inequality for an arbitrary unrelated Borel row is not enough by itself. Neither result supplies a native parameter closure or an unweighted full receiver-loss bound at zero height.

## 1. Positive comparison input and entropy orientation

The input coupling version `41885f125ad21bfa9293d693ca9d3cd44e2a6a29` was written by this auditor; its current clarification is `509c2275b94f4739f12c04d90243fa63213e85c7`, with the original exact bytes preserved in `../versions/duality_source_relative_overlap_and_joint_colour_criterion_41885f1.md`. The revision explicitly states the original pure-jump characteristics and progressively reveals the added exponential survival, rather than revealing its threshold initially. The formulas used by the candidates are unchanged.

The common path submeasure is `xi_T Q=exp(-A_T)Q<=P`, with `A_T<infinity` Q-almost surely. Thus Q is absolutely continuous with respect to the constant-u reference P on this finite path horizon. The reference potential satisfies

    D_q psi=-int d(psi'-psi)nu,
    drift(xi psi)=-xi int d psi'nu,

where `d=u-q`, the receiver is literal, and `D_q=partial_t+v.grad_x+L_q`. These are identities on the same existing Q law. They contain neither a change to an independently selected reference-conditioned law nor a forward/reverse entropy interchange.

## 2. Logarithmic identity reconstructed

For `l(x)=x-1-log x`, direct algebra gives

    l(a)-l(b)-(b-1)log(a/b)=b l(a/b).

The right side is nonnegative for every positive a,b. For `Z=log(F/(m psi))`, the logarithmic source for F and the exact logarithmic equation for psi give the q-jump remainder

    -psi int q[l(r_F)-l(r_psi)
                     -(r_psi-1)log(r_F/r_psi)]nu
       =-int q psi' l(r_F/r_psi)nu.

For the finite perturbation, the product before killing contributes

    (1-Z)int d(psi'-psi)nu.

The killing derivative adds `-Z psi int d nu`, leaving exactly

    -(Z-1)int d psi'nu-psi int d nu.

This verifies every term and sign in L8. Integration retains all nonnegative costs and the signed deletion term. Since `E_Q xi_t psi_t<=b` and `a(t)>=0`, its source is bounded by `b int a`, giving precisely L9. In particular the genuine initial cost is `b log(F0/(m b))`; no rare reference mass is cancelled improperly.

On `Z<1`, the inequalities `F/m>=1` and `psi<=1` imply `psi>e^(-1)` and `F<e m`. The negative deletion part is exactly the displayed L_low, with no loss from the other region. For the stated one-sided selector,

    int d nu<=Delta R/(c_R epsilon F).

Using `psi'<=1<=e psi` at a low-region sender gives

    L_low<=e Delta/(c_R epsilon_min)
                                      E int xi psi R/F.

This is L14 with its exact Euler-number factor. Hence L15 follows when that factor is below one. Choosing a large rounding parameter changes the true source a, as the note explicitly retains.

## 3. Power identity reconstructed

For `Phi(f,g)=f^p g^(1-p)`, `0<p<1`, the tangent-plane gap is

    Phi(f,g)[p r_F+(1-p)r_psi-r_F^p r_psi^(1-p)]>=0.

This is the weighted arithmetic-geometric mean inequality at each original mark, so it gives the nonnegative J_p in P2 without any averaged coefficient or changed carrier. The F-source contributes `p a W_p-p W_p R/F`. The psi equation contributes

    -(1-p)W_p int d(r_psi-1)nu.

Adding the killing derivative `-W_p int d nu` gives exactly

    -(1-p)F^p psi^(-p)int d psi'nu
                         -p W_p int d nu.

All four costs in P3 therefore have the asserted favourable sign. Multiplication by `exp(-p int_0^t a)` cancels the sole source term and gives P4 with initial mass `F0^p b^(1-p)`. No floor or reference rarity factor has been discarded.

For positive regularized data, differentiating the normalized power expression at p=0 gives `psi log(F/(m psi))`. The derivative of its two positive deletion terms is the signed deletion/source combination in the log identity. This checks the claimed formal relation; P4 itself does not need an unproved uniform-in-p passage.

## 4. Fixed-row semiconcave passage

The referenced source-passage note `duality_same_row_semiconcave_source_passage.md`, blob `1a8d2f565af07108adc231acdea6e15f523a0f61`, has an independent challenge audit `e7e33c614041335970267ab7a6c159581aebb565`. Its usable setting is the current fixed-row construction: in forecast coordinates the constant upper operator commutes with fixed phase convolution, the finite perturbation has its stipulated integrable envelope and continuity/approximation properties, and the actual occupation is absolutely continuous. These hypotheses pay the sole perturbation commutator without changing q.

At fixed positive F and psi floors, apply that passage to the source equation before the log or concave-power chain rule. Uniform convergence pays bounded derivative factors; the nonnegative original reserve and jump remainders pass by Fatou on the actual occupation. A finite positive reference-time strip supplies bounded potential derivatives. Remove path and activity stops with the same source bounds. For L, the only negative cost is bounded by `Dpsi<=int d nu`, which is Q-integrable; all other costs are nonnegative. The terminal integrand obeys

    0<=psi log(F/(m psi))<=log(M/m)+1/e.

This proves the stated source extension in its fixed-stage scope. It would not justify applying a convolution argument to arbitrary predictable rows solely from finite expected activity; the candidates do not assert that broader extension.

## 5. Measurable terminal weights and vanishing source floors

The bounded reference martingale `psi(t,Z_t)=E_P[rho(Z_T)|F_t]` has its literal terminal limit `rho(Z_T)` P-almost surely. Because `exp(-A_T)Q<=P` and A_T is finite Q-almost surely, the same pathwise limit holds Q-almost surely. This supplies the terminal trace requested in L Section 5 as well as the one explicitly stated in P Section 3. The functions `psi log(F/(m psi))` and `F^p psi^(1-p)` extend continuously at psi=0, with value zero, and are bounded on their declared ranges. Positive endpoint regularizations and time strips can therefore be removed with bounded convergence at the endpoint and Fatou for the nonnegative costs.

For P, adding epsilon to F preserves the same source reserve because `a>=0`:

    D_q(F+epsilon)<=a(F+epsilon)-R.

The row q is not recomputed. The endpoint converges boundedly, and Fatou retains the extended limits of every nonnegative cost in P4. An infinite limiting weight on a positive reserve is excluded by the finite bound itself, rather than deleted by a convention. This is a legitimate vanishing-floor statement when the original source/actual-law passage through that horizon is already available. A singular focusing horizon still requires its separately proved continuation argument, exactly as P notes.

## 6. What is and is not paid

L retains the low-relative-height deletion term unless its displayed rounding-size condition absorbs it. P pays a positive receiver cost weighted by `F^p psi^(-p)`; this weight does not control the unweighted receiver loss when F is small. Both keep the genuine reference rarity and the original source action. These limitations are stated correctly. The new valid conclusion is a same-history relative source family with the actual conditioning current accounted for, not a completed communication or Hölder proof.
