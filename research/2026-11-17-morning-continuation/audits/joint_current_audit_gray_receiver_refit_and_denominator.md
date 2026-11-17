# Independent audit of GRD27 gray receiving and posterior refit

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`,
GRD27 v1, blob `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`.
Result: **NO_GAP_FOUND** at the declared auxiliary-ledger scope.

The true gray receiver belongs to the full interval `[delta,1-delta]`;
its endpoint cannot be replaced by delta after a jump. Restricting the
nonnegative stopped-endpoint fidelity to gray receivers gives GRD1 and
Markov's inequality gives precisely GRD2. The separately paid first
good-component flip does not remove gray overshoots. Its additional
O(alpha) mass remains negligible against a fixed polynomial-log fine
integrating factor, as stated.

Conditioning a receiving bit on its OWN observation gives
`E[(I-u)^2|Y]=r(1-r)+(r-u)^2`, proving GRD3. The ordinary posterior u
and receiving posterior r are not interchangeable. At a time atom the
first variation must be integrated along the actual density segment;
the written theta-secant retains this. Testing receiving Bayes risk by
the same classifier f and applying `(a+b)^2<=2a^2+2b^2` gives GRD4.
The direct sharp-modulus Gaussian error is indeed of order
`R^(2alpha)` times receiving mass, with approximation and outside-box
errors retained before the fixed-alpha passage. It need not be small
at the proposed polynomial-log widths.

The physical jump first variation is `e_+^2-e_-^2`, and the same
receiving sink is `-e_+^2`. Their joint term is exactly `-e_-^2`,
including the original tag and common Gaussian noise. Expanding a
non-killed jump gives GRD6 with the stated sign. No conditional
orthogonality eliminates its q-weighted cross term for an arbitrary
latent/history-dependent sender row.

For GRD8, on `|xi|<=H/8` every own sender within H/8 of the receiver
lies within H/4 of the observation, whereas every opposite sender is
at least 7H/8 away. Thus the two likelihood bounds have exponents
`-H^2/32` and `-49H^2/128`; their ratio, squared, gives the displayed
`m^(-2) exp(-cH^2)` term. The complementary Gaussian tail supplies
the other term. The lemma explicitly requires OWN local mass; support
separation supplies only its opposite-color premise.

The static three-location diagnostic is exact. The two equal ordinary
atoms give the logistic posterior GRD10. At the color-zero receiver
2+epsilon xi this posterior tends to one, so the ordinary debit tends
to m, while the receiver's own Bayes risk is zero and its field error
is m delta. The prescribed field values admit the asserted alpha-Hölder
extension, since all three pairwise constraints hold in the metric
`|x-y|^alpha`. This is a diagnostic of the stated numerical/geometric
inference, not a common-row native example; the note explicitly retains
that limitation.

Finally GRD12 keeps the actual sender, same spatial coordinate, full
velocity receiver and original row. No spatial density is presumed.
It is precisely the additional flow structure absent from the static
test. A full kinetic Gaussian posterior can draw mass from different
spatial positions, so it does not supply a same-X receiving comparison
by itself. Neither a denominator bound nor a hazard-weighted sender
loss estimate is proved in the note or inferred by this audit.
