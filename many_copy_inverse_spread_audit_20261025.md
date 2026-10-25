# Whole audit of positive-age inverse spread

Reviewer: `/root/backward_coupling`, 2026-10-25.

Source: `many_copy_inverse_spread_smoothing_20261025.md`, frozen Git blob
`00e47c80172e9eecdcae32c0cd429446c9d24b56`, MIS1–MIS3 in full.

Verdict: **NO_GAP_FOUND in the stated full-stable, fixed-population scope**.
Current spatial-rank membership, retained or killed laws, and the target
Holder estimate are not covered.

I read the entire source and reconstructed each step after completing the
whole CLE review. I had independently derived the same inverse-exponential
corollary on receiving the author's message; this overlapping calculation
and the shared MLS/CLE context are disclosed.

For `F=exp(-eta Phi)`, its gradient is `-eta F grad Phi`. Therefore the
linear compensation term in `LF` cancels exactly with that in
`-eta F L Phi`, leaving the stated exponential jump remainder. CLE2
bounds that remainder by `C Lambda eta^2 N R^(-sigma)`, while MLS gives
the negative term `-eta c lambda N R^(-sigma)`. A sufficiently small
structural eta, also within CLE2's exponential range, gives MIS1.1.

For every fixed positive epsilon the test is nonnegative, bounded, C2,
and has globally bounded derivatives and stable generator. Actual Dynkin
therefore applies without endpoint moment assumptions on the initial
configuration. The generator is predictable even for path-dependent
coefficients. Its expectation is integrable on finite intervals, so
`y_epsilon` is absolutely continuous. Jensen with exponent
`1+sigma/eta` gives exactly the differential inequality in MIS2.
Integrating it yields the displayed ODE bound and its positive-time
estimate independent of epsilon and the initial distribution. The test
increases as epsilon decreases; monotone convergence (or the stated
Fatou argument) proves MIS2.2, including absence of exact full coincidence
at every positive time.

Finally the entropy variational inequality for the nonnegative variable
`Z=(log R_0)^-` gives
`eta E_Q Z <= D(Q||P)+log E_P exp(eta Z)`. Truncating Z first makes the
argument legitimate without prior integrability; MIS2.2 bounds the
exponential moment by `1+C t^(-eta/sigma)`, and monotone convergence
then proves MIS3.1. Conditioning on an event gives entropy `log(1/p)`;
weighting a fixed partition gives its Shannon entropy. These operations
do not introduce independence after conditioning.

Thus a fixed population observed after a positive base age has the
asserted negative logarithmic endpoint control. Positive terminal log
integrability is a separate requirement and is correctly retained.
Selecting new blocks by spatial ranks is not a fixed-population
conditioning operation, and its rearrangement terms remain unpaid.
No correction was requested.
