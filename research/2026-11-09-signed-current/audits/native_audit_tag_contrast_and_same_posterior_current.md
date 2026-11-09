# Independent audit of the tag-contrast current diagnostic

Date: 2026-11-09 UTC. Auditor: `/root/native_regularization`.
Source: `../notes/tag_covariance_energy_can_miss_the_same_posterior_current.md`,
blob `33abaf14d4f6ae062ab570eb3d5300e274212905` (TCM).
Verdict: **NO_GAP_FOUND in the frozen-prior scope**.

The common row uses the deterministic original tag only as a function
of the source velocity. It is one measurable, increment-even row with
fixed bounds, rather than two tag-dependent physical laws. Its color
zero nonconstant numerator vanishes exactly. Thus
`A_0=m`, `A_1=m+epsilon b/u`, and
`Cov(I,q|O)=epsilon(1-u)b` on each active shell are correct.

The odd Fourier modes of the fine bit lie at multiples of m_N.
Multiplication by `cos(n_j v)` creates its leading low mode with
amplitude one half and otherwise only modes of size at least m_N/2.
At the lower age `delta_N`, the high-frequency damping parameter is
`delta_N m_N^sigma=2^(N sigma)`. The stated sup, time-derivative, and
velocity-derivative remainders follow by summing the Fourier series
after polynomial factors are absorbed in a weaker exponential.
Constants may depend on the fixed kappa and sigma. For the finite
initial N values the positive fixed-time stable semigroup also bounds
u away from zero and one; no uniform lower bound independent of
kappa is required or claimed.

Normalized Haar integration of the leading `cos^2` mode is one half.
Hence the coefficient in TCM8 is exactly
`epsilon^2 2^(-p)/8`, and differentiating it gives
`kappa epsilon^2 2^(-p)n_j^sigma/4`. The changes in R and U are
exponentially small with the displayed derivative remainder; they
are not discarded by pretending those weights are fixed.

The mark normalization is independent of age:

    Z=int min(|z|^2,1)|z|^(-1-sigma)dz
       =2/(2-sigma)+2/sigma.

On the j-th age interval, both `tau n_j^sigma` and the ratio
`|w|/tau^(1/sigma)` on J_j stay in fixed compact positive ranges.
Thus its normalized mark mass has a fixed positive lower bound.
Integrating the leading observation derivative on each disjoint age
interval gives a fixed positive contribution. Summing proves the
linear N lower bound. The uniform error integrates to
`C exp(-c 2^(N sigma))`, since the normalized mark measure has mass
one. Bounded endpoint values of the normalized potential then force
the correspondingly large moving-mark action. All shell families are
finite in each example.

For the same posterior, TCM6 gives the full real-mark bounds

    |delta_w^2 u|<=C exp(-c tau m_N^sigma)
                            min(m_N^2|w|^2,1),
    e_w<=C exp(-2c tau m_N^sigma)
                            min(m_N^2|w|^2,1).

Their stable integral is `C_sigma m_N^sigma`. The bounded covariance
and conditional row, together with any fixed retained floor square,
therefore give TCM13 after age integration. This estimate includes
the negative-square contribution outside the chosen shells and the
whole large-mark tail. It is not merely an estimate of the positive
part on the active shells.

Finally the stable approximate identity recovers the deterministic
fine bit almost everywhere. Dominated convergence gives both zero
fine Bayes risk and zero fine monomial overlap, as stated in TCM14.

The construction establishes that a large diagonal observation action
of the quadratic tag-contrast labels need not measure a large action
of the actual same posterior in the paired current. It does not give
a time marginal of the row's forward evolution, a native folded field,
or a small native transport/collision ledger. No conclusion about
CSM's curvature-selected action, a full signed native identity, or
the target Hölder theorem follows from this frozen example.

