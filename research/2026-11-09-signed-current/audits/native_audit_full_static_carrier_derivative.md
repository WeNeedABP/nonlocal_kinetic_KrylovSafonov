# Independent audit: full static carrier derivative

Date: 2026-11-09 UTC. Auditor: native_regularization.
Source: notes/full_static_carrier_derivative_and_mark_scale_cancellation.md.
Audited blob: **8882c3ca93bfbea0643286a2c078d75c2a564963** (FCD v2).
Verdict: **NO_GAP_FOUND in the stated scope**.

The auditor authored the inherited FSCAP cap lemma; that dependence
is disclosed. The full-channel derivative and mark-scale cancellation
in FCD were independently reconstructed here. The source's v1,
52ba93e625f3094af6af8083de64e197b3be0e73, described the complete
history law as unchanged. The auditor requested the precise ancillary
mark qualification: the count/flag experiment is unchanged, while
revealed mark values have a radius-dependent tag-independent law.
The corrected v2 makes this distinction; no formula was changed.

## Exact checks

For one full-carrier proposal, the squared-loss reduction is G_H/M:
success has probability a/M and posterior shift c/a, while failure
has probability (M-a)/M and shift -c/(M-a). Multiplication by
proposal rate M alpha gives alpha G_H. Hence partial_s Q=-A.

Adding an independent infinitesimal static Poisson population gives
the signed intensity derivative -s E integral(dot_alpha G_H).
The inserted proposal can be placed last because the full carrier
is independent of the output/latent state and the likelihood
factors commute conditional on the static hidden phase. The
positive and negative variations have finite total mass and bounded
loss; continuity in finite-channel total variation justifies the
signed derivative. This argument would not apply unchanged to an
adaptive, output-dependent selector.

The radial alpha is continuous at the moving boundary. Its
derivative is -2(a'/a)alpha 1_(|w|<a), with no surface atom.
This proves FCD5 with the displayed positive small-mark term.
For s=kappa a^sigma the ratio 2s(a'/a)/s' is exactly 2/sigma;
the same factor holds for s=c tau at fixed epsilon. The extra
variable-epsilon term in FCD7 has the correct sign and factor.

The no-proposal branch has probability exp(-Lambda), independent
of both the output and latent phase. Its posterior is the original
one, so A is at least exp(-Lambda) times the original weighted gain.
Combining this fact with FSCAP yields FCD9. Solving the exact
derivative for A gives FCD10; the small-mark action has not been
absorbed into the quartic remainder.

The one-flag information gain is at most its current risk, hence
G_H<=M U_H. Polar integration gives the precise upper bound in
FCD11 and its unfavorable epsilon^(-sigma) power.

When q is independent of the mark, G_H is independent of the
revealed mark even after conditioning on the complete history:
the mark values carry no latent information. The ratio of the
inner carrier mass to its whole mass is
[(2-sigma)^(-1)] /
[(2-sigma)^(-1)+sigma^(-1)] = sigma/2.
Thus A_<=(sigma/2)A and the entire learning/carrier term cancels.
The total informative proposal count is fixed when s a^(-sigma)
is fixed. This is exact Blackwell equivalence up to ancillary
marks, rather than equality of full marked-record laws.

## Scope

The result is an exact derivative for the STATIC full channel.
The original physical row, prior, copy work, and current are not
interchanged with a different posterior population. The surviving
copy derivative and small-mark action remain explicit. No
unrestricted native signed-current estimate or impossibility
claim follows from the cancellation example. In particular it
does not negate the separate factorized-row theorem.

