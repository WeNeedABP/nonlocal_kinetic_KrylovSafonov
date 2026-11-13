# Independent audit: pointwise harmonic recent fidelity and tight-clock potential transfer

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Candidate: HPT v1, notes/pointwise_harmonic_recent_fidelity_and_tight_clock_potential_transfer.md.
Exact Git blob: 58c0ca3bff86cb10b14414d3a658d63b5d6dd98f.
Verdict: **NO_GAP_FOUND at the stated aggregate scalar-clock scope.**
This is an auxiliary comparison audit, not a resolution of the common flux or target.

## 1. Sources and actual chronology reconstructed

I read HPT completely, against the already read NLA v2
(a0b78dd9cf86ae5c47327a3028c7754b878fd8e9), HVR
(39f5d7e13dbbb32466bbae912a7c1c5a05834c14), HSF
(b8ba41dbaba041e45205784d955c6bd6b9aab4ea), HPA
(51a5fcb9f517c62ea3155d1cd1c2315f6646427c), and GAC v2
(369338011ea2f0a62edd4920776cbb9245f73264). I independently
audited HSF and HPA earlier; their audit blobs are respectively
62a87276ce33460a7484647abb46ee3316c71e83 and
d7acd1328e5bb31a967205067c6a6ea31daf102e.

The law is unchanged throughout HPT. The original birth S and immutable
bit I belong to the initial/stopped filtration. For deterministic elapsed
c with S+c before the reward support, S+c is a stopping time and the
seeded weight L_h(c) is measurable there. No later reset timestamp is
revealed to the output, and no new conditional physical law is asserted.

## 2. The pointwise estimate is exact, including the binary step

For I=0, |U-I|=U=E[Y|F_(S+c)]; for I=1,
|U-I|=1-U=E[1-Y|F_(S+c)]. Thus in both cases

  |U-I|=E[|Y-I| | F_(S+c)].

Multiplication by the nonnegative adapted L_h(c) and the tower property
prove HPT2, not merely a Jensen inequality. The final-count pathwise
bound L_h(c)<=h^(-1)(1+N_H/a) then proves HPT3 uniformly in c.
The terminal count is the SAME future count controlled by NLA's counted
reward estimate. This is the place where an incoming-count estimate
alone would not suffice; HPT uses the correct final count.

Separately, integrating the literal exponential age kernels first gives
int L_h(c)dc<=h+N_H/a. This recovers HPT4 with its linear D bound and
no 1/h loss. HPT does not replace that integrated estimate in the fine
budget. At c=0 the weight equals one, giving the sharper coarse error.

These are expectations over the full normalized source cohort, including
S. There is no division by a birth-fiber mass. They do not imply a bound
uniform in the conditional birth fiber, and HPT explicitly preserves that
restriction.

## 3. Uniform potential and full endpoint bookkeeping

HVR's true-variance/immutable-risk comparison costs at most twice the
recent absolute error. BSC's colored output comparison costs Ch/tau.
Their SAME-law combination gives HPT5 and the uniform bound

  delta=2D/h+Ch/tau_min

on the S-integrated scalar E_(h,L). The initial product identity is exact
because the initial receiver is eta. This verifies HPT6, including all
eligible L and c=L-tau in the common pre-reward strip. It is a value
bound, not a variation bound.

On Good_K the actual integrating factor W satisfies W(L)=1,
W'=-qW, q=A+Gamma>=0, and W<=exp(K) mathcal G. Classical-stage
continuity/BV permits integration by parts:

  int_[r,L] W dE=E(L)-W(r)E(r)+int_r^L qWE.

The coefficient integral is exactly int qW=W(r)-1. Consequently

  |int W dE|<=delta[1+W(r)+W(r)-1]=2delta W(r),
  int Wq|E|<=delta[W(r)-1].

These are HPT9--10. Both endpoints have been retained. No derivative of
A and no total variation of E is used. Signed E is permitted. If the
ledger contains dE-qE dt, the interior term cancels exactly, as HPT says.
This justifies the additional A|E| pairing missing from the earlier
L1-only potential estimate. It is valid only for scalar horizon clocks
after the source/output integration; unbounded fiberwise clocks remain
outside the statement.

## 4. Conditional comparison and order of limits

Multiplication of dB<=qB dt+de+dE by W cancels qB and yields HPT12.
Since W<=exp(K) mathcal G, the nonnegative error retains its required
location amplification. The signed potential costs the uniform
2exp(K)G_max delta, rather than an asserted positive small measure.

Averaging HPT12 with dz/[H(Z)G(z)] gives unit total weight. The fine term
is exp(K)/H(Z) times the original integrated logarithmic budget, while
the error and potential terms keep their displayed bounds. Restricting
to Good_K only reduces the nonnegative fine integral. The common horizon
strip has bounded length. On its complement, bounded coarse mass and
tightness of the A integrals give the stated final K limit. Thus the order
alpha to zero for fixed K, followed by K to infinity, is correct.

At h=alpha^(1/2), tau_min>=alpha^(1/8), and G_max<=alpha^(-delta_*)
with delta_*<=1/8, the two amplified powers are
alpha^(1/2-delta_*) and alpha^(3/8-delta_*). Both vanish, with the
weaker displayed bounds alpha^(3/8) and alpha^(1/4). The HSF restriction
delta_*<=theta_*/2 continues to pay the separate color-flux error. Native
classical/cutoff errors are removed at fixed alpha,h,tau_min first.

## 5. Conclusion and precise remaining obligation

HPT supplies a valid pointwise scalar-potential estimate and the exact
integrating-factor extension needed to transfer a proved current bound
through HSF's finite-age identity even with a tight rough scalar clock.
It fixes a bookkeeping limitation without estimating the unresolved
common-velocity/fresh-receiver covariance. No new source sign, physical
occupation density, conditional birth-fiber estimate, or target theorem
follows from the audited result alone.
