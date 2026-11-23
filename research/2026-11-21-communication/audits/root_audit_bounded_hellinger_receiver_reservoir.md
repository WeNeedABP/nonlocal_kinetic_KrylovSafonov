# Independent audit of BHR36

21 November 2026. Reviewer: `/root`. Source reviewed in full:
`../notes/current_bounded_reservoir_hellinger_receiver_bound.md`, Git
blob **7946d585cb3342d6067c8f38df5ac217958a5248**. The inherited actual
particle and forecast interfaces are the same ones already checked in
the CDR36 and GRC36 audits. This is a mathematical review of the written
argument, not a formal verification.

**Verdict: NO_GAP_FOUND, within the source's stated actual-law,
conservative-strip, and source-observer hypotheses.** This improves the
conditional receiver estimate. It does not establish communication or
the target regularity theorem.

## Checks that distinguish this estimate from CDR36

For `f_R(h)=Rh/(R+h)`, direct cancellation gives the stated concavity
debit and the sharper identity

    |f_R(h')-f_R(h)|^2 / D_R(h,h') = R^2/(R+h') <= R.

The value at `h'=h` follows by continuity. On `|a-1|<=1/2`, Young's
inequality absorbs half this debit; on the complementary region,
`|a-1|/(sqrt(a)-1)^2` is bounded. Hence H8 holds with a universal
constant for all positive a and nonnegative h,h'. This estimate allows
both upward and downward actual height jumps.

In the full product formula for `K f_R(H)`, the height jump remainder
is `-K_pre D_R`; H8 leaves at least half of that debit. The continuous
height quadratic term has the concave sign. The physical forecast is
constant along kinetic free flight and has no continuous martingale
part, so no additional continuous cross variation is omitted. A
decreasing finite variation part of H also has the favorable sign.

The identity

    integral (sqrt(K_post)-sqrt(K_pre))^2 k nu
       = L_k K - 2 sqrt(K) L_k sqrt(K)

uses the same original row on both sides; linear compensators cancel.
An absolute relative generator bound for K and a LOWER relative bound
for sqrt(K) suffice. The latter does not require the exponent of
sqrt(K) to be integrable. This is the substantive reason the positive
power restriction in CDR36 is absent here. At the specified scale,
`integral_s^t ((t-a)/e)^sigma da` is a structural constant. Conditional
mass comparison and bounded-reservoir localization therefore give
H11. The cap used to justify the actual semimartingale calculation is
not the chosen reservoir parameter R; increasing it retains the
nonnegative jump sum by conditional Fatou.

The selected physical subkernel is genuinely independent of its
receiving velocity after sender marking. The source exponent
`2(d+sigma)` pays the at most `d+sigma` forecast-ratio loss on the compact
receiving support. Thus H13 controls the weighting of every true jump
debit by `p_0 K_post`; it is not a substitution of a synthetic height
mark. H12 then pays the actual receiving first moment, including all
selected births. Comparability with the source observer uses precisely
`|V_tau-z|<=R_0 epsilon` and `t-tau<=Delta`.

For the lower source mass, `F=K J` has zero kinetic material derivative.
The one-third power lower generator bound follows by pairing the small
marks and discarding the nonnegative part on large marks. Its scale is
`epsilon^(-sigma)`. The inverse-square reservoir comparison has source
loss at most `2A/R`, not `2A/H`. This proves the denominator in H3 for
the SAME actual source observer as its numerator. For the past-known
choice `R=1+H_s+A Delta`, the two elementary bounds `w_R(H_s)>=1/4`
and `A Delta/R<=1` are valid. Random entrance data are conditioned on
before R and z are frozen.

The exponential alternative also checks: the displayed scalar
inequality follows from the logarithmic convexity remainder, and
`exp(-theta h) max(1,exp(-theta(h'-h)))<=1`. The full-row lower bound
for `L_k log F` uses paired small marks and the integrable logarithmic
large-mark loss. It is not an unproved absolute upper bound for a
Student power.

## Scope retained

H17 is an average in actual birth time. Two colors admit a common set
of good times only after using both average bounds and a sufficiently
large threshold. No pointwise-in-time conditional receiver bound is
claimed. The output is the birth position with frozen forecast z and
added Student noise. It is not the terminal physical position, a full
phase observation, or a spatial localization event. In particular this
audit does not replace the moving ambiguity denominator in NRL36 by
the source-output denominator in BHR36. All original stopping/exit
losses must be retained in a nonconservative application.
