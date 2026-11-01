# Independent audit of the uncalibrated nearby-pair focal test

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_uncalibrated_near_pair_focal_test.md`, Git blob
`47cb0bfa2623012ef07feb850cd70f8bb4562f4c`.

**Verdict: PASS.** The construction is one actual lower-active coefficient
with a nonvanishing spatial Fourier subsequence at one terminal time,
despite `|n|<=2|m|^a`, for every `0<a<=sigma`. It deliberately lacks
both HSG's tied leading-mode separation and CMS's mark calibration.

The chosen first negative Fourier branch is `(-2R,+M)` and the second
positive branch at elapsed time `h_2` is `(+R,-M-Rh_2)`. Starting at
`(R,0)`, after the first waiting time `h_1`, intermediate wait
`delta=h_2-h_1`, and these two writes, the frequency is exactly

    (Xi,Eta)=(0,Rh_1+M-R delta-M-Rh_2)=(0,-2R delta).

With `delta` comparable to `M^(-sigma)`, the residual velocity frequency
is uniformly bounded because `R M^(-sigma)=R^(1-sigma/a)<=1`.
This remains valid at `a=sigma`; no vanishing residual is needed.

The first shell scale is `U=R^(1/(1+sigma))`, while `M=R^(1/a)>>U`.
The first natural wait is comparable to `U^(-sigma)` and supplies a
uniform positive first-channel factor. The next wait is comparable to
`M^(-sigma)=o(U^(-sigma))`; hence it stays inside the same active time
window when the first wait is restricted to an interior subinterval.
During that second wait the incoming velocity frequency is `M(1+o(1))`.
Both the shell rate and baseline heat factors therefore have the stated
uniform bounds. Integrating the two waiting intervals gives a lower
factor `c epsilon^2`, and the remaining free reward is bounded below.

The two shell families can be chosen recursively disjoint, with summable
velocity-C2 tails. Large Fourier frequencies do not enter that tail
bound. Every branch satisfies the growth condition, but the first has
`|m||w|` comparable to `M/U`, which diverges. All negative-cosine Fourier
words are nonnegative, so the selected word cannot be canceled.
The Lebesgue-decomposition argument consequently gives the claimed
positive singular spatial mass at the focus.

This audit makes no claim about time-integrated spatial occupation or
the unrestricted backward Holder problem.
