# Independent audit of weighted forecast overlap and stopped source loss

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.

Source: `../notes/alternative_weighted_forecast_overlap_and_source_margin.md`,
WFM32 version 1, exact Git blob
`f43407fab16c3ccc23b3dbecd9362e0802275c02`.

Verdict: **NO_GAP_FOUND**. The complete WFM32 text was read and all
new measure-valued Fourier, receiving-weight, and horizon comparisons
were reconstructed independently. The complete NDF source and the
FCF/SHF/SFS sources were read at their cited versions. The auditor
previously independently checked SHF's full actual-law and first-exit
compensator proof in audit
`09674b32d36a88e327009b1dd26781bb572f9b34`.

## 1. NDF really supplies the velocity-retaining regularity used here

NDF bounds the total variation of the spatial Fourier transform as
a complex measure in terminal transformed velocity, uniformly over
initial states. Initial random positions contribute only Fourier
phases of modulus one. Thus the stated exponential majorant also
holds for the joint terminal law with any allowed initial mixture.
It is integrable against every fixed power of the frequency.

The measure-valued Fourier inversion is justified in TV norm. The
Fourier measure is TV-continuous in frequency: its difference is
bounded by the original expectation of the difference of the two
unit Fourier phases, which tends to zero by dominated convergence.
Its range therefore lies in a separable closed subspace of the
finite-measure Banach space, and the integrable TV majorant supplies
a genuine Bochner inverse transform. Multiplying by frequencies
gives bounded continuous spatial derivatives in that norm.

Testing against bounded terminal-velocity functions identifies the
inverse transform with the original joint law. Positivity holds
at every spatial point, not just almost everywhere: if a continuous
measure-valued density were negative against some nonnegative
continuous velocity test at one point, TV continuity would preserve
that negative value on a spatial neighborhood, contradicting positivity
of the original joint measure. Thus WFM2 is an A-density with a
positive measure in Y; it does not presume a velocity Lebesgue density.

The chart inverse is `V=(Y-X)/tau`, with tau positive in the stated
time range. Applying the scalar spatial Jacobian gives WFM3 exactly.
Both psi and its first derivatives are bounded, so differentiating
that formula uses only the TV bounds of the measure-valued density
and its spatial derivatives. All constants are uniform on a fixed
positive-time observation interval with the declared chart bounds.

## 2. Weighted support and overlap retain the correct dependencies

For each fixed open spatial ball the NDF tube argument supplies a
uniform positive ordinary spatial probability. Upper-row moments
allow restriction to a sufficiently large terminal velocity ball
for that support test, after which the positive minimum of psi
gives a uniform positive WEIGHTED mass. Alternatively the tube
itself can keep velocity in a compact set. This temporary compact
choice is only a proof of support and does not enter the later
receiver comparison.

Uniform spatial C1 bounds and positive mass on every fixed spatial
ball give the stated overlap by local compactness. If common masses
vanished, locally uniform density limits would still assign positive
mass to every such ball. Positivity of one continuous density on
an open ball and full support of the other force a smaller ball
where both are positive, contradicting vanishing overlap.

The argument is uniform for the two allowed rows even when they
differ, and for times in the fixed positive-time interval. The
fixed positive tag weights remain part of the measure and constants.
It proves `m_psi(T)>0` for each fixed T; it gives no favorable
small-T rate, just as the source states.

## 3. The receiver weight pays every original source velocity

For bounded u in B,
`|u-v|<=C_B sqrt(1+|v|^2)`. Combining this with the stable lower
bound proves WFM5 with exactly
`psi(v)=(1+|v|^2)^(-(d+sigma)/2)`. The point u=v is irrelevant to
Lebesgue integration. At a live sender the own hinge is strictly
above the stopping level, so continuity excludes a neighborhood of
zero marks from the bad-receiver set. The complete annular-count
and monotone-convergence proof of SHF therefore applies without a
source velocity restriction.

The bad-receiver compensator is evaluated at the same original time,
position, source velocity and receiving velocity as the source law.
Its lower bound is precisely c_B times the weighted original-position
occupation. Since at least one of the complementary hinges vanishes
at every common receiver, the two bad-receiver volumes sum to at
least |B|. Integrating against the common part proves WFM6--7 with
the stated constant and no omitted tail probability.

Removing dead paths from either conservative weighted occupation
costs at most its actual exit probability times T, because psi<=1.
The common part loses at most the sum of the removed masses. Thus
`m_psi(T)-T[p_h(T)+p_B(T)]<=C_B' p_h(T)`, which is exactly WFM8
after taking the positive part. Simultaneous height and source-box
exits remain counted as in SHF; this upper loss can double-count
them harmlessly and never omit them.

## 4. Net source and later horizons

The exact stopped Dynkin equality gives a deficit at least eta_h
on each height-exit event. The scalar selector's achieved positive
source debt is bounded by `D(T)+e_reg(T)`. Combining those facts
gives WFM9 and, after WFM8, WFM10. The signs and all source/birth
corrections are correct.

For one law constructed on a fixed maximal horizon, restricting to
an earlier time does not recompute its scalar selector: that selector
depends on current conditional curvature, not the terminal B term.
The forecast focus, fields, annulus, regularizer and honest stop
are unchanged. A height exit occurring by t retains its actual
stopped deficit at every later deterministic horizon T. This gives
WFM11 directly. Optional time selection alone likewise cannot erase
such a frozen deficit; the text makes no new quantitative random-time
duality assertion from that observation.

Consequently small-time continuity or an `o(T)` upper source bound
does not settle the gate without comparison to the actual positive
communication margin. The source correctly identifies WFM10 as a
necessary LOWER source margin on a hypothetical native counterfamily,
not as the missing incompatible upper bound. The unrestricted target
and the own-history source defect remain open.
