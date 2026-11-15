# Root audit: complete fixed-time lag trace and horizon faces

Date: 2026-11-15 UTC. Reviewer: /root.

CANDIDATE_VERSION: LFT v1, `notes/lag_complete_fixed_time_trace_and_true_horizon_faces.md`, Git blob `5b3979cf091ec0a29cfd6c6c19b10036bfb16e1d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction by the root agent of the worker's assembled formulas. Root suggested the affine covariance check and requested a test for tautological cancellation; the worker derived the complete four-moment identity, edge formulas and cutoff estimate. This is not formal verification or an external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: All LFT1--23, their fixed-label and fixed-positive-prefix conventions, full reference tails, true horizon geometry and relation to IRA/RKR. No estimate of the unpaid spatial flux, full marked aggregation, or unrestricted target is supplied. IRA, IAG, KDL, NGM and RKR exact source statements and relevant matching audits were read; their longer inherited native-law construction is a stated dependency rather than re-proved here.

VERDICT: NO_GAP_FOUND at the stated exact-interface and horizon-cutoff scope.

## Most fragile steps reconstructed

At fixed physical t and output F, `W=(F-X-epsilon Z)/tau` has derivative `-W/tau`. Differentiating `g(V) k(W) K_(A tau)(W-V)/(z tau^d)` therefore has exactly three grouped contributions: normalization `Kcal/(tau z)`, lower-age deletion `-ell_a/(tau z)`, and `-div_F(W Kcal)`. The factor A cancels against the lower-age denominator. The divergence includes both the Jacobian and the terminal-ground derivative; neither is omitted.

Writing `J=(1-2u)w_q+u^2 v_q`, with `u=n/p`, its four partial derivatives in `(p,n,v_q,w_q)` are `(2u c,-2c,u^2,1-2u)`. Their latent test is `Psi=Q(I-u)^2-2c(I-u)`. Differentiating in F gives both flux terms in LFT7. Conditional centering of `Q(I-u)-c` and `I-u` is essential; it proves invariance under addition of any observed velocity `b(F)` and shows why the second coefficient-response covariance cannot be removed. The KDL bit bound controls the full lower-face test, rather than only its first summand.

For the y flux, integration of `div_y(y K_a)=sigma p_a` with the actual terminal factor gives `T_Q[y]=-sigma H_Q/(tau z)-D_(k,Q)/tau`. Because p already includes 1/z, the covariance flux has no extra normalization. For Q=1, this is precisely the original terminal reaction identity, consistent with RFM13.

## Horizon geometry and signs

At fixed t, the lag interval is `[max(tau_f,T_--t),T_+-t]`. Its upper edge gives B_+, its lower horizon portion gives -B_-, and its constant-lag portion gives -F_fine. The integration factor obeys `omega'/omega=-1/(tau z)-c_0`. These facts give every sign in LFT14.

With a compact horizon cutoff, differentiating `psi(t+tau)` at fixed t gives the term `-int omega psi' J_Q` on the right side of LFT15. The pointwise comparison `J_Q<=Lambda R` and the measure identity `dt d tau=dT d tau` convert this term to the existing fine budget with multiplier `tau z exp(-c_0 tau)`. On `tau<=delta`, this multiplier is at most `delta log(tau_*/delta)` when z(delta)>=1. LFT18 correctly bounds the side contribution only; restricting the whole identity to a slab retains its coarse lag face.

At fixed tau the original forward law has `partial_t r=S-J+T_1[V]`. The original physical current is the same one as IRA11, not a surrogate output generator. Integrating it over the actual slanted region gives B_+-B_- and no fine face; the initial population is zero. Combining this with the lag identity cancels exactly the two horizon sides and retains the fine face in LFT21.

Finally substitute `J=C r+(sigma+1)L_a/(2tau z)-D-slack`. The desired RKR10 bound is equivalent to `F_fine>=int omega S+Delta-E_native`, where Delta is the nonnegative integrated slack. The equivalence is exact. Thus the calculation cannot be used to claim an additional favorable square or a new lower fine estimate.

## Legality and limits

At every positive lag floor the exact stable reference kernel and terminal k have uniform relative output derivative bounds. Their mixture preserves those bounds, including conditional ratios. The confined W moments and bounded `|V|g(V)` pay the displayed W and V flux integrals under the finite parent law. Positive floors and then cutoff removal justify the integrations; no uniform zero-floor gradient bound is asserted. The fixed-t derivation never differentiates Q_t. Its physical-time analogue is used only for the immutable bit with Q=1. Infinite stable mark aggregation is explicitly excluded.

The next independent obligation is an estimate of the native V flux or of a genuinely new signed combination. The exact identity and the paid horizon-side term do not discharge it.
