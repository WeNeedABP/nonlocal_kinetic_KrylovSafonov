# Independent audit of the conditional two-sided count gap

Date: 2026-11-14 UTC. Reviewer: /root.
Candidate: NCG v1, `notes/conditional_two_sided_gap_pays_normalized_final_counts.md`, exact blob `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.

This is a written mathematical reconstruction, not formal verification. The proposed conditional mechanism was suggested by the reviewer, while the author supplied the full construction and proof; the present review checks that written version independently of the suggestion.

The complement construction is a valid lower envelope for the SAME reward. At every annular stage the zero control gives V^-<=U<=V^+, all fields lie in [0,A], and the reward terms cancel in Psi. The factor one-half in the control generator and the margin |b|<=r/2 give the remaining r/4 coercivity in NCG4. The positive terminal Psi is either zero at H or is discarded with the correct sign at earlier endpoints.

The finite channel outside the control annulus cannot simply be omitted. NCG retains its full natural-rate error, uses bounded fields, and removes it at fixed channel scale and fixed changed law by dominated convergence. Full-mark Fatou then supplies the limiting absolute centered curvature. The uniform conclusion concerns the resulting bound; it is not an interchange of the expanding annuli with a moving channel scale.

The normalized count tilt has a structural compensator: gamma-1=c/(1+kappa), while the whole channel rate is at most C kappa. Its coefficient perturbation remains within r/2. Multiplying the entire even channel, including its companion, preserves the admissible original-even structure. The finite marked likelihood is mean one at every fixed scale. The inequality log gamma>=c/[2(1+kappa)] gives the exact normalized exponential count bound after applying NCG4 under that one changed law. Arbitrary fixed polynomial moments follow from exponential domination.

For the postevent potential, conditional expectation after each actual event gives

    E sum W_K(R_k,Z_(R_k)) = E int (N_s-N_t) K(s,Z_s)ds.

This is a genuine receiving identity and is bounded by the normalized final-count estimate. It is a statement about the future integral W_K, not about instantaneous receiving K. A subsequent age kernel chosen at the event is permitted because W_K is a nonnegative supermartingale and the kernel has mass at most one. A future-path-selected kernel would not be covered.

No gap found in NCG v1 at its conditional auxiliary scope. It strengthens PCB's source-averaged estimate to a pointwise same-reward gap and conditional exponential normalized count work. It does not enlarge or renew the control margin, transfer to a constant-reference future outside that margin, or remove an inverse-age cost for instantaneous work.
