# Root review of SER32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/receiving_same_time_endpoint_records_velocity_anchor_gate.md`,
Git blob `ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f` (version 1.1).
Verdict: **NO_GAP_FOUND in the record theorem and stated native gate.**

The reviewer read the complete note and its SXF input, and checked
the use of RFP/NDF's uniform common spatial component. This is an
exclusion of a specified sharp-native anchor geometry for sigma<1,
not a proof of the original velocity or joint Holder estimate.

The map from an actual mark to its predicted free endpoint is affine
with Jacobian (h-t)^d. The target ball away from all prequiet senders
keeps the physical mark in a fixed annulus, so its label density is
bounded below by b_* h^(-d). A finite reserved subchannel can be
thinned from the actual compensator without changing the complete
row. It need not itself be even. The prequiet/no-previous-tag estimate
is an unconditional union bound; it does not incorrectly assert
evenness after conditioning away a tag.

Stopping at the first tag includes the actual postjump U and the
full old-contact receiving gap. Multiplication by C_src therefore
pays the literal original receiver height plus its original penalty.
Taking submeasures and joining over the same (t,y) preserves both
source marginals. At zero birth, both mass and the prior source
duration contain eta h, so the normalized height has neither a
1/eta nor a 1/h loss. Nonzero birth still has that denominator.

The two received velocities are different, with their exact
difference controlled by pre-receipt positions. Freezing each
future along its own actual ballistic line gives the SAME terminal
free center y and the SAME elapsed time. NDF is used after scaling
about that center; it is not used to absorb an order-h positional
offset with an order-h^(1+1/sigma) noise width. Honest height,
deviation, domain and terminal-velocity failures are separately
subtracted from the original future marginals.

The parameter chronology is valid: H precedes L and the metric;
eta and the velocity cap are then small; the finite SXF source
constants are fixed before h is made small. Source accumulated
after receipt is multiplied by the actual packet mass. At final
time, the metric's focus removes the x-v cross term, so a common
center position and close terminal center velocities give the
stated close ORIGINAL contacts. No contact image is presumed to
preserve Lebesgue measure.

The final contradiction compares the unit sharp modulus with
the two original small field heights, in the prescribed classical
then small-alpha order. Version 1.1 correctly separates a repairable
terminal modulus constant from the missing zero-birth/source
normalization for a velocity-only blowup. General sharp anchors can
have a spatial gap outside the proved narrow cone; no full target
conclusion follows without a further normalization or receiving step.
