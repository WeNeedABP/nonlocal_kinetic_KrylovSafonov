# Independent audit of the pre-current frame and fixed birth carrier

Date: 19 November 2026 UTC. Auditor: `/root/kinetic_mollification`.

Candidate read completely:
`../notes/challenge_precurrent_alive_frame_and_fixed_birth_carrier.md`,
frozen blob `2a0e722fd93c537ff5de89abc5c92e11671144bd`.
The complete F1--F7 input `32e1a4957bc5cf07352ae829217f1745716d6db2`
and complete SM `53de48491cca197fec21a7b1fc1d045650522173` were
reopened during the preceding audit `9429942b2bf5dd53e868ba84b4f08348cba476b6`.
The actual-clock Palm and Stein realization inputs were read completely
for the clock-band reconstruction, including SDR
`ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4` and band note
`1b70c4423dee1a631c938fa7a1dbc771107a183f`.

Result: **NO_GAP_FOUND in the two separately stated auxiliary scopes.**

## Full inserted current and its correct scale

The pre-current alive condition is measurable before the inserted
common-clock mark. Under the deterministic-clock Palm construction it
does not reweight the incoming histories by a state-dependent clock
intensity. The theorem averages those histories and their past clocks;
it does not condition the PTC estimate on a complete realized past clock.

For every incoming history, the current increment density is a bounded
tilt of a centered Gaussian whose variance lies between structural
multiples of q u. Enlarging that Gaussian variance once gives the
common upper comparison A2 with a constant uniform in the incoming
history. Integrating this inequality against the actual incoming
posterior gives a structural upper domination by its convolution with
one independent comparison Gaussian. This is a domination, not a claim
that the actual innovation is independent of the incoming velocity.

The inherited epsilon-scale slab bound is preserved under that
comparison convolution. Its scalar Gaussian marginal separately gives
the sqrt(q u) scale with exponent one. Since gamma<1, choosing the
better of the two bounds gives exactly the max scale in A3. The
Gaussian inversion and Schur argument gives A4 for every actual L2
label, including a label depending on the current innovation. No
current-survival restriction or O(epsilon) moment was inserted.

## Physical alive forecasts and one fixed denominator

On the different physical alive cohort, the exact displacement bound
for r<=2h is the sum of h and r times the same small-mark supremum;
it is at most `3h[epsilon+sup|M_small|]`. Dividing by delta gives A6.
The Student comparison survives every fixed positive convolution.
All-order moments pay its upper polynomial likelihood, and the honest
survival/good-driver intersection pays its lower likelihood. Thus both
sides of A5 use precisely the SAME birth carrier H_a, pointwise at
every output, uniformly in the independent fixed heat variance a.

The two reciprocal inequalities in A8 have the correct directions.
Relative first and second derivatives of the Student kernel survive
positive convolution and birth mixing, giving the explicit delta
losses in A9. The prospective weight H_a^(-1/2) is consequently not
treated as a translation-invariant Fourier factor.

The candidate keeps the two populations separate: a large full
current can move the forecast far beyond delta, whereas A5 uses the
physical cohort that has not yet had its killing jump. It also keeps
the moving-variance derivative, source faces and repeated-cohort
costs. There is no hidden common-past-clock conditional estimate or
nonlinear moving-lag frame assertion.
