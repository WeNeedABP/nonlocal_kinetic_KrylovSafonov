# Independent audit of OCC28

Date: 2026-11-18 UTC. Reviewer: /root.
Source: `../notes/material_optional_phase_approach_and_crossing_capacity.md`,
version 2, blob `00fbd8098b5e1de5db9ad162782bb52ec5c7c87c`.

Verdict: **NO_GAP_FOUND in the stated auxiliary stopping-time estimates
and conditional coupling criterion.** No successful coupling or target
resolution is supplied.

I independently reconstructed the deficit inequality. If both own hinges
are active, the nonnegative barrier gives W0<=D0 and W1>=1-D1, so the
sharp phase modulus implies D0+D1>=1-(1+C alpha)r^alpha-error.
If a hinge is inactive, its deficit is delta; this is exactly why the
minimum with delta in OCC3 is necessary. The two deficits remain bounded
nonnegative supermartingales only under a coupling whose joint filtration
preserves both native submartingale properties, as explicitly required.
Optional sampling then proves OCC5 and its conditional version OCC6.
True exits are retained, and the asserted approach event is before them.

For r=exp(-M), expansion of (1+C alpha)exp(-alpha M) gives the stated
limit (M-C)alpha, while delta/alpha tends to infinity. Exact phase equality
uses a0+a1<=delta directly and yields OCC8 without a modulus limit.
The proposed transfer to a coupled Skorokhod limit is explicitly conditional
on common time changes and the requisite exit control; it does not assert
that such a limit has already been constructed.

The crossing example b(t,x)=1_{tx>0} indeed has opposite constant values
on x=t and x=-t for t!=0, and therefore disproves only the bare Borel
crossing inference. The full stable and native hypotheses are not claimed
for that example. OCC9 is the ordinary one-dimensional change of variables
on the stated isolated transverse monotone neighborhoods; its factor
|V0-V1|/(2 epsilon), its continuous path weight, and its localization are
all retained. It supplies no free comparison with ordinary occupation.

Version 2 adds a separate fixed-terminal criterion, which I also checked.
After an admitted stopping time S, each actual conditional terminal law
has its own marginal deficit bound. Any coupling of these two terminal
marginals preserves their deficit integrals. On its alive phase diagonal,
the pointwise sum is at least delta. Integration proves OCC10 without
requiring an adapted realization of that NEW terminal coupling. The
equivalent common-submeasure statement avoids a measurable selection
premise. A newly chosen random meeting time still needs the admitted
joint-filtration hypothesis used earlier.

The remaining obligation is correctly stated: actual terminal overlap or
adapted phase coupling from the crossing states, or vertical invariance at
the genuine crossing law. This audit does not infer any of these from
stopping-time fidelity. The version-1 source and audit are preserved.
