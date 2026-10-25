# Whole-note audit of bounded-clock killing

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** in BCK1--3 within the stated auxiliary scope.
This is an independent LLM mathematical review, not formal verification
or external expert certification. No projected occupation or original
Holder theorem is certified.

## BKA1. Sources and review provenance

I read all of `bounded_clock_killing_20261025b.md`, frozen Git blob
`8036772ec1bf841ae098536149058ddace8bae69`. I previously read and
independently audited the complete TTC, LTB, and CCS dependencies, whose
source blobs are respectively
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`,
`7aa3f460d998b45104addb522d2fe085391c19ee`, and
`490b50db8b957cee4918349b89425c83233226df`.

During review I requested an explicit iid-initial-state hypothesis:
identical own-state update rules alone do not imply conditional iid.
The author inserted the inherited CCS1/LTB6 initial-state and noise
independence assumptions before the final hash above was recorded.
I also clarified the all-restart-state uniformity needed for the
conditional renewal statement; the author made restart-position
uniformity explicit before this final hash was recorded. I did not modify the candidate.
The review is not blind; its intended use and previous research context
were available.

## BKA2. Clock-measurable common death preserves the product

Conditional on the full common clock, each coordinate trajectory before
death is the same measurable own-state construction from its independent
initial state and independent Gaussian marks. The time tau_* is then
deterministic. Applying this same deterministic time of cemetery entry
separately to the conditionally independent paths preserves conditional
iid of the entire killed paths.

At a fixed time the conditional surviving law has the form

    mu_t^S=1_{tau_*>t} pi_t^S,

with pi_t^S a probability law when alive. Therefore its N-fold product
contains the factor `1_{tau_*>t}^N=1_{tau_*>t}`, which is also the actual
joint survival indicator. There is no product-mass discrepancy. The
argument depends on death being clock-measurable. A common spatial exit
or first-coordinate mark-dependent exit would not permit this inference.

The q>1 clock has rate
`c_sigma integral_1^infinity q^(-1-sigma/2)dq=2c_sigma/sigma`, as stated.
It is finite and independent of a. Before that first event all q<=1 marks
are retained; their physical magnitudes need not be bounded by one.

## BKA3. Moment and operational-time bounds

For every retained q, the frozen map has `|T^(a,q)(z)|<=L|z|` and is odd.
Thus its increment is centered at fixed q and has second moment at most
L^2q. Integration gives exactly the bound in BCK1.1:

    c_sigma L^2 integral_0^1 q^(-sigma/2)dq
       =c_sigma L^2/(1-sigma/2).

For infinite activity the zero-mean statement is understood through the
symmetric compensated, square-integrable martingale. It does not require
absolute summability of first moments near zero. The generator of v^2
for the killed process is at most this retained variance rate minus
`Q_*v^2`. Localization and Dynkin prove BCK1.2 from bounded initial
velocity. No omitted q>1 velocity moment enters.

The retained clock sum up to the killing time is bounded by the same sum
up to deterministic T. Campbell's formula gives its expectation
`c_sigma T integral_0^1 q^(-sigma/2)dq`, proving BCK1.3. The finiteness
uses exactly sigma<2.

## BKA4. Pair pressure with this common killing

For the pair test `Theta_delta(D)A`, the retained simultaneous increment
has conditional mean zero: positions do not jump and each marginal
velocity increment is centered at fixed q. Killing sends the pair test
to zero at rate Q_*, so its collision/killing generator is exactly
`-Q_*Theta_delta(D)A`. There is no factor two in that killing rate.
The transport derivative is `phi_delta(D)A^2`.

The primitive Theta_delta can be chosen bounded by one uniformly in
delta. The endpoint and killing terms in Dynkin are therefore controlled
by the two killed first moments, hence by BCK1.2 and Cauchy--Schwarz.
The retained second-moment bound justifies velocity localization of this
linear test. This proves the uniform pair pressure estimate.

Given the clock, the surviving law has mass zero or one and the pair
still has its product law. Expanding the posterior variance and integrating
the two spatial Gaussians therefore gives exactly the CCS2 identity
between `integral m^2 S_v dx` and one half the conditional pair pressure.
The term `integral m S_v dx` is bounded by the single-coordinate second
moment. This establishes BCK2.1. The common stopping causes no error
because its indicator is deterministic under this particular conditioning.

## BKA5. Bounded entropy and the removed clock tail

At every live q event, positions and hence each local smoothed spatial
mass m are unchanged. Its N-sample entropy update is the simultaneous
mark update used in TTC/LTB/CCS. The full q compensator therefore has the
favorable dissipation `-c_beta N^(sigma/2)D_e`.

At a single q>1, both the pre-event and full post-event entropy lie in
`[0,m/kappa]`. Their difference has absolute value at most m/kappa.
Consequently deleting q>1 costs at most `Q_*m/kappa` in the compensator.
The actual death transition contributes `-Q_*Phi_e<=0`. This proves
BCK2.2 with a structural mass error, uniformly in e and a.

There is no partially surviving local mass at this death event: the
whole conditional law becomes zero. Thus the finite-event local-mass
TV repair needed in CCS is unnecessary here. Small-q compensation and
positive-spatial-smoothing transport are justified by the same fixed-e
O(q) increment and moment bounds checked in CCS. The pointwise density
coercivity is unchanged. Its physical-time transport hypothesis is still
unproved and is not supplied by a bounded entropy endpoint.

## BKA6. Renewal and scope

For a single full LTB marginal, successive q>1 events form an exogenous
finite-rate Poisson sequence. Between two such events, the trajectory is
exactly a BCK reference segment, with its initial state and physical time
reset to the state and time after the preceding event. Future clock and
Gaussian marks are independent of the past. If the path is already
stopped on leaving the comparison box, an exit-causing event contributes
no subsequent segment.

The number of segments before time T is at most one plus the number of
q>1 events before T. Its expectation is at most `1+Q_*T`. Therefore a
projected occupation modulus uniform over all possible restart states
in the comparison box (positions as well as bounded velocities), time
offsets, and allowed horizons transfers to the stopped full marginal,
with this finite factor. This is the uniformity required by the referenced
occupation bridge. A fresh conditional-iid ensemble can be constructed
at each restart; no common spatial exit of the original ensemble is used
to prove the pressure identity.

Finally, a deleted q>1 scalar jump changes a bounded test by at most
twice its sup norm, so the bounded finite-rate perturbation estimate
`2Q_*||phi||_infinity` is correct. It does not change the independent
small-clock consistency error from LTB3.

The note thus supplies a valid alternative reference law with finite
expected physical and operational time, moment and pressure bounds,
bounded entropy tail payment, and a conditional renewal interface.
It does not bound posterior information across smoothing scales or prove
the missing signed transport estimate. The original target remains open.
