# Independent audit of uniform affine forecast charts

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.

Source: `../notes/root_uniform_affine_forecast_chart_selection.md`,
UFC32 version 1, exact Git blob
`0824c99fb2cdc2892cfbbfee2130ed18bfbd4368`.

Verdict: **NO_GAP_FOUND** in the algebraic, uniform NDF, and conditional
proper-class closure interface stated in that source. This audit does not
assert that unrestricted original rows are affine forecast rows, and
does not replace the separately stated proper-class PDE corollary.

The auditor read the complete UFC32 source and independently reconstructed
its changes of variables and constants. The complete NDF proof
`research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
blob `0f184cb691962419934f90accfa723bed27e1a36`, was reread, including
its actual common Markov family premise, fixed receiving minorant,
terminal-velocity measure comparison, and Fourier composition. The complete
XIH source `position_independent_exact_holder.md`, blob
`94d5aba1342b871016686e06c4137afea11b685e`, and its independent audit,
blob `c7f67091f5850bac927673bf26b7548d2c4cdea8`, were also read in full.

## 1. Exact coefficient class under normalization

Substituting the original Galilean dilation directly into
`b x+(c-bt)v` cancels both terms proportional to `b v0 r^sigma t'`.
The remaining phase equals the fixed offset plus
`r L [b' x'+(c'-b't')v']`, exactly as in UFC1. The quantity
`L=|c-bt0|+|b|r^sigma` is strictly positive: its vanishing would force
`b=c=0`. The new scalar parameters have absolute sum one. The transformed
mark is `r w'`; the stable scaling cancels the time factor, so the original
multiplier bounds and increment evenness remain unchanged. Neither a
convergent representative of q nor continuity near `b'=0` is used.

The sign reversal of time changes the affine coefficient to `c+bt`.
An additional time shift only changes c and does not leave the class.
Thus the research-time formula applies to the actual sharp-profile
stages, including their time shifts and Galilean centers.

## 2. Fixed blocks and all signs of the focus parameter

For `|b|<=1/8`, the lower estimate `|c+bt|>=1/4` holds on the whole
strip `[1,5]`. Otherwise the unique possible focus is `-c/b`, and one
of `[1,2]` and `[4,5]` is at distance at least one from it. This gives
the asserted lower bound `1/8`; the upper bound five is immediate.
The proof handles a focus outside or inside the intervening strip and
either sign of tau on the selected block.

The two-choice subsequence argument is valid separately at each inner
classical limit and at the outer alpha limit. Both choices are closed
fixed intervals. Passing to these subsequences loses none of the
failure-profile, marked-channel, or source identities already converging
in the XIH reduction. No continuous choice of a good block is needed.

## 3. Full semimartingale generator and uniform constants

On a good block, differentiating `Y=bX+tau V` with `X'=-V` gives
`dY=tau dV`, while differentiating `A=X/tau` gives
`dA=-Y tau^-2 dt`. These are exact identities, including `b=0` and
negative tau. The increasing clock `dr=tau^-2 dt` therefore gives
the kinetic drift `-Y` in the A coordinate.

For every mark, `eta=tau w` transforms the stable measure by
`nu(dw)=|tau|^sigma nu(deta)`. Combining this with `dt=tau^2 dr`
gives UFC5 with the factor `|tau|^(sigma+2)`. Reflection for negative
tau preserves increment evenness. Symmetric truncations remain
symmetric, so changing the truncation radius does not introduce drift.
This argument does not ask for an absolutely convergent first moment
of either the small marks or the outer stable tail.

The transformed lower and upper constants in UFC6 follow immediately.
Starting the clock at the left block endpoint and observing in its
latter half gives elapsed time at least `(1/2)/25=1/50` and at most
`1/(1/8)^2=64`. Recovering `X=tau A` multiplies spatial Fourier
frequencies by tau and spatial derivatives by the corresponding fixed
Jacobian factors. Its absolute value lies between `1/8` and five.
Thus the claimed Fourier majorants and derivative bounds are uniform
over all normalized affine parameters.

## 4. Actual families, exceptional sets, and the receiving channel

At a fixed classical stage the full small-mark baseline is additive,
and the remaining marks are accepted by a Borel function of `(t,Y,w)`.
On the good block Y consequently has one autonomous, time-inhomogeneous
Markov family, common to every initial A and to both initial tags.
The transformed cutoff may depend on time through tau; NDF only needs
the full stable bounds and the actual consistent velocity family, so
this is harmless. A formal projected generator by itself would not
suffice; the stated finite-interlacing construction supplies the family.

For the proper-class application, the coefficient must be extended and
repaired in its own `(t,Y,w)` coordinates, as required by UFC's warning
against a spatial cutoff. A velocity-dependent extension would also
break the class when `b!=0`. This is avoidable: the linear phase map
`(x,v) -> b x+tau v` has rank d at every time because b and tau cannot
both vanish. The original class representative can be repaired on its
phase sections and extended by the even baseline outside the needed
phase/time region. Finite-stage kinetic phase absolute continuity pays
the remaining joint equation/source exceptional sets, exactly as in
XIH; it is not necessary to repair the coefficient on those sets.

Removing the one fixed integrable original receiving channel J leaves
the multiplier `q(t,Y,w)-J(w)/nu(w)`. It retains the same phase-only
dependence and the residual positive lower bound. The original marked
channel, count process, no-channel likelihood, and full source filtration
therefore remain those of XIH4. The time change changes the description
of this removed channel but not the fact that the residual full row is
independent of A. NDF is applied to that actual residual family before
any weak limit.

Conditioning at the beginning of the block fixes an arbitrary initial
law for `(A,Y,I)` while retaining this same future coefficient. NDF's
complex-kernel total-variation estimate is uniform in the initial
velocity, and the initial spatial coordinate contributes only a unit
Fourier phase. No tag-dependent replacement or reoptimization of the
future law occurs.

## 5. Passage to the spatial-label contradiction

For each selected block the tagged original position Fourier transforms
have a common integrable stretched-exponential majorant, with every
fixed polynomial weight also integrable. Positions are continuous in
the original actual-law compactness argument, so their evaluations
pass at every deterministic time in the block, in both limits.
Fourier inversion yields continuous, indeed smooth, limiting tagged
spatial densities there. No Markov property, velocity density, or phase
density of the limiting law is inferred.

XIH's actual marked-channel source/classification reduction supplies
spatial segregation for almost every positive time. Its actual tagged
full-support statement applies at every positive deterministic time.
One can therefore choose a time in the positive-length latter half of
the fixed good block where segregation holds. The original XIH
continuity-plus-full-support contradiction applies verbatim at that
time. Its argument does not require uniform density estimates all the
way to time zero or across a focus.

All other hypotheses of the sharp-failure reduction remain inputs to
the separate PDE corollary. In particular, UFC does not prove that a
general measurable phase row admits one affine forecast representation,
or that FCF32's endogenous source defect is small. Those are separate
questions, and the unrestricted target remains open.
