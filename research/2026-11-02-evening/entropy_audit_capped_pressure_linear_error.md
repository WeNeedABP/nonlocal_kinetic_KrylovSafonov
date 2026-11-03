# Independent audit: chronological pressure cap and linear profile error

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `trace_capped_pressure_linear_profile_error.md`, blob
`4a3b45c3036e1b1dc37c97e480671caf08e71184`.
Outcome: **NO_GAP_FOUND** in PCP1--4 in their stated scalar scope.

## Conditional clock and cap

The bounded primitive F and velocity test Z satisfy the actual stopped
product identity with positive transport `g(D)W^2` before the genuine
velocity exit. Starting that identity at any pair stopping time theta
leaves two endpoint products of magnitude at most `B_R` and drift at
most `T A_R`. The stochastic integral has a bounded integrand and the
bounded bracket rate from PET, so its conditional expectation is zero.
This proves the conditional future budget `K_R=2B_R+T A_R` uniformly
in g. The actual post-exit endpoint is kept.

At successive levels `2n K_R`, the continuous clock has no overshoot.
Conditional Markov inequality bounds the probability of another
`2K_R` increase by `1/2`. Iteration proves the advertised geometric
tail, and integration of that tail proves PCP1.4. This is a conditional
potential bound followed by a tail estimate; it is not an assertion
that the untruncated clock is pathwise bounded.

For the capped continuous clock, the precise duality is valid with
only the terminal L1 error. One rigorous verification uses its inverse
levels `tau_u=inf{t:C_t>=u}`: each is a stopping time, and optional
sampling of the uniformly integrable martingale
`E[|e_T||F_t^pair]`, followed by Tonelli in `0<=u<=K`, gives
`E integral E[|e_T||F_t^pair]dC_t=E[|e_T| C_T]`.
Continuity removes any ambiguity between pre-jump and post-jump values
at countably many martingale jumps. Jensen then gives PCP2.2. No
future-conditioned compensation is used.

The original sharp-family terminal L1 estimate includes its overshoot.
For pure initial normalization this can also be seen by conditioning on
I: the martingale mean converts each absolute error into twice its
wrong-side overshoot, which the stated MRP/STE bound pays at order alpha.
PCP uses that established original-profile estimate and does not replace
M by a clipped martingale.

## Pressure and limits

Integrating the synchronized Gaussian observation in PCP3.1 produces
exactly the kernel defining A. Its total mass is therefore
`(1/2)E min(A_T,K)`. The cap is a pair-history restriction and need not
factor into two one-particle posterior restrictions. The candidate
explicitly preserves this distinction.

The L1 pressure estimate follows immediately from the clock identity.
At each fixed profile, the cap is dominated by the untruncated positive
pressure, so PET's already audited compactness and Gaussian localization
argument transfers the recorded M marks to the fixed continuous U.
Joint extraction of capped and uncapped measures preserves domination.
The alive compact phase region and Gaussian observation tails provide
mass tightness, and the exact finite-observation mass difference is
`(1/2)E(A_T-K)_+`. This proves PCP3.4 with the stated exponential tail.
The opposite-color variant is legal because its tag is measurable at
time zero. A fixed positive pressure lower bound is an additional
premise, accurately stated rather than supplied by this lemma.

At a common position and opposite labels, the triangle inequality gives
`1-|v-v'|^alpha <= |U(v)-i|+|U(v')-i'|` whenever `|v-v'|<1`.
Consequently PCP4.1 and its fixed-delta limiting bound are correct.
There is no omitted square-root loss here: the capped clock has already
paid L1 fidelity directly.

## Remaining scope

The result is a positive retained pressure submeasure with small error
of the ORIGINAL continuous profile. Its chronological cap does not by
itself give a normal physical or Minty subcurrent, identify a crossing
limit, or pay inverse velocity gaps. The candidate states these points
correctly. A logarithmic inverse-gap consequence can be obtained from
the displayed inequality, but mere logarithmic integrability is not a
new scope gain over the cited BPT subquadratic pressure bound. Any use
in the target proof must retain the actual fidelity constant, cap and
geometric lower mass.
