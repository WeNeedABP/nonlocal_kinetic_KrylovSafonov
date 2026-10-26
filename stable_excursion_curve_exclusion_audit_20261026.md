# Independent audit and prior-result comparison for SEC

Date: 2026-10-26. Reviewer: `/root/clock_variance`.

Frozen source: `stable_excursion_curve_exclusion_20261026.md`, SHA1
`36aa36b1e3292c4072512d1dd9d3a9ffdcd09164`.
Complete source read. **NO_GAP_FOUND in SEC1--3's stated scope.**
The reviewer did not author SEC or participate in its excursion proof.
Prior discussion with its author concerned the different CCR locality
obstruction and the exact live/dead completion hypotheses.

SEC is a direct alternative proof of a restricted occupation exclusion.
For the original full-class laws and their live stopped histories, its
graph conclusion is already implied by the stronger saved TAB6 estimate;
it should not be counted as a new general singular-support advance.

## Reconstruction

The post-stopping-time upper jump bound and the quadratic-variation
bound for increments below r/16 give the conditional persistence estimate
by the union bound and conditional Doob inequality. Increment evenness
removes drift from the separated symmetric annuli. Retained stopping
jumps and subsequent freezing preserve those bounds.

For a launch at scale r, the uniform persistence interval c_0 r^sigma
keeps the velocity within r/4 of its post-jump value with probability at
least one half. A compatible Holder target moves by at most r/4. A
monotone target cannot catch a launch on the opposite side on this good
event. In both cases the target stays a positive distance away from
the velocity and its left limits, which justifies the lower bound on
the capped return time.

Each selected annulus has finite intensity. Launches from the target
can therefore be enumerated as stopping times, and their expected number
is bounded below by c r^(-sigma) times the live target occupation.
The pre-jump indicator is predictable; replacing V_- by V in a time
integral changes nothing. A later selected launch, at any scale, must
occur at or after the earlier return defined using both values and
left limits. Hence the open excursion intervals, including across
disjoint annuli, are disjoint. Their capped lengths sum to at most T.
Conditional expectation and Tonelli then give a fixed positive lower
contribution per annulus times the same occupation. The finite sum
followed by its infinite-annulus limit forces that occupation to zero.
Applying the argument on consecutive dyadic time subintervals covers
the full horizon; no assertion at the single terminal time is needed.

For a deterministic absolutely continuous graph, locality of the
derivative of X-gamma on its zero set gives V=gamma' at almost every
occupied time. This proves the listed graph corollaries. The proof
does not apply to random targets driven by the same noise or to an
arbitrary singular support, as the candidate explicitly states.

## Stronger previously saved graph estimate

The reviewer fetched and read the COMPLETE GitHub source
`terminal_affine_barrier.md`, frozen SHA1
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`.
Its independent complete audit is indexed at
`terminal_affine_barrier_audit.md`, SHA1
`529d2f51b0a15b689ec3491a262a765b19c80666`.
The present reviewer relies on that audit for the scalar barrier
construction, and directly checked TAB's projection and occupation
statements in the complete source.

TAB6.1 gives, for arbitrary deterministic Borel moving spatial centers,

    E int_0^T 1_{|X_t-gamma(t)|<r} dt
       <= C min(T, r^(sigma alpha) T^(1-alpha(1+sigma))),

after decreasing the structural alpha so alpha(1+sigma)<1. It includes
the full class for all sigma in (0,2), with no regularity of gamma.
Its stopped/live version follows by discarding nonnegative exit terms.
Sending r to zero already excludes every specified deterministic graph,
including all of SEC3's graph classes. This still excludes neither
arbitrary singular sets nor random path graphs.

Even the absence of large jumps in an abstract retained-jump law does
not create an essential new graph case. Extend its retained kernel by
lambda |w|^(-1-sigma) for |w|>R_*. For TAB's nonnegative test F, the
added large-jump operator obeys L_big F>=-q F, where
q=int_(|w|>R_*)lambda |w|^(-1-sigma)dw<infinity. Thus

    (partial_t+v partial_x+L_retained)F <= q F.

Multiplication by exp(-qt) restores the stopped supermartingale test.
The terminal slab estimate acquires only exp(qT), which does not affect
zero graph occupation as r tends to zero. Dead frozen histories must
still be excluded from the claimed occupation; neither proof makes a
lower-ellipticity claim on those histories.

SEC remains a useful elementary excursion argument and highlights the
actual jump-law input. Its support exclusions should be reported as an
alternative proof, with this prior stronger result visible.
