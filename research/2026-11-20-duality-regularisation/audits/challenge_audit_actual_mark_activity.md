# Independent audit of actual mark activity

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: KAB34,
`../notes/duality_actual_mark_activity_from_killed_velocity.md`,
exact **b88122786d7bc91edce5396bae95fadb0e4fb1ba**.

VERDICT: **NO_GAP_FOUND** in the fixed live-core/box and actual
source scope. The reviewer authored the KVC input, read the full
candidate and FHC/OHC/DCC sources, and independently derived the
same activity bounds while writing JOC34. This is an independent
verification of the new consequence, not a second independent
proof of KVC's input theorem.

KVC's bracket is the actual compensated killed-jump square. Its
nonexit part is exactly the original |w|^2 q rate, giving KAB1.
Every surviving mark has size at most 2V_*. The complementary
exiting marks in that ball cost at most 4V_*^2 times the true
single-exit count. Adding the bracket constant 9 and this exit
constant 4 gives the displayed 13 in KAB3. Scaling an initial
subprobability multiplies both terms by its mass.

For every larger mark the actual receiver exits. Since beta<1,
the subadditive power inequality gives
|w|^beta<=|V_tau|^beta+|V_pre|^beta. The literal coercive field
bounds the first term. Compensation of the true first jump exit
therefore gives KAB6, including all receiving values. Continuous
exits only enlarge the available stopped-height budget. The
earlier-horizon factor 1/Delta follows because the exit value
remains frozen for at least Delta in the resource occupation.

The small-annulus and large-tail estimates KAB8 follow by division
by rho^2 and R^beta, respectively. No unweighted infinite small-
jump rate is bounded. All constants depend on the fixed live
velocity radius or box; they are uniform only in the enlarged
finite row upper bound. Diffusion mass at mark zero, time
concentration, a limiting path law, and expanded-box uniformity
are correctly left unresolved.
