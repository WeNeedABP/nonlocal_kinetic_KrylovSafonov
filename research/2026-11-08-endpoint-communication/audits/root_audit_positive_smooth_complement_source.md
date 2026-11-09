# Root audit: a positive smooth complementary source

Date: 2026-11-09 UTC. Reviewer: `/root`.

Reviewed `notes/positive_smoothed_core_complement_source.md` in full. The frozen version is `176e26ec590b4dd831d8177e4dd8cd16b7e81a69`, abbreviation SCS. The earlier PSC abbreviation was changed solely to avoid a collision with an existing source. The root proposed seeking absorption by a positive source and discussed the core/refit problem; the contraction, exact complementary kernel and coercive refit inequalities were derived by `/root/cohort_decoder`. This audit discloses that discussion and does not claim independence from the research direction.

## Checks

For `H=B R`, Taylor's remainder and relative stable-kernel derivatives give `|D^m L_(q,<=R)p_H| <= C ||q|| R^(2-sigma)H^(-2-m)p_H`. Integration of the second differences gives zero mass. Dividing by the full stable measure costs `B^(sigma-2)`, which can be made small for every fixed `sigma<2`.

Choose the fixed source rate `f=c lambda_* H^(-sigma)` first with c small, and B large thereafter. The kernel `h[q]=f p_H-r[q]` is then positive, even, has constant mass f, and is at most half the original stable lower floor. Its first and second relative receiving derivatives have scale H. The map `q=k+omega h[q]/nu` is a contraction on the stated closed row interval and maps that interval to itself. Its fixed point is predictable by iteration. It is the complete row of the actual finite-channel exponential tilt, not a separately constructed replacement continuation. The deterministic count compensator gives the exact second moment `exp(omega^2 f t)`; its possibly large size is retained.

The native TSC control follows from the strict drift margin for a pointwise row addition at most `lambda_*/2`, as in MAS. It is a direct estimate on this complete row. It does not rely on small variation of the likelihood at small R.

For the same weighted incoming prior, `G=P-R/f` and `(1-delta)P_i<=G_i<=(1+delta)P_i` hold componentwise. The birth relative scores are valid at scale `max(H,tau^(1/sigma))` and give an integrable normalized birth current. They are not asserted for positive-age descendants.

The exact identities were rederived with all signs: zero tagged masses of R give `T_sm=-Err_R(b)=f[Err_G(b)-Err_P(b)]`, while common additive convolution gives `Err_P(b)=r+D_P`. Thus `S_h=-omega f D_P-omega T_sm`, and the directed equation is `D E=T_k+S_h=T_q`. It would be an error to add the same source a second time to `T_q`.

The signed receiving bound gives `|T_sm|<=kappa_sm(r+D_P)`. More sharply, monotonicity and homogeneity of the binary Bayes-risk perspective yield `r_G>=(1-delta)r_P`, while the exact true-birth refit is `Err_G(b)=r_G+R_G`. Combining these identities proves SCS27 with all three terms and with coefficient `omega f` on the genuine receiving refit. The diagonal logarithmic identity then has the sign in SCS28 and retains the actual distinct physical-time endpoints.

## Scope and verdict

**NO GAP FOUND in SCS's stated auxiliary construction and estimates.** It gives an admissible complete actual row, a smooth TRUE birth on that row, and a source that pays the receiving refit at its full source rate while costing only the smaller positive clock `kappa_sm`. The original unsmoothed core difference and original complementary tail remain. The note does not prove the comparison from the original current to the smooth birth current, and it does not resolve the target.

