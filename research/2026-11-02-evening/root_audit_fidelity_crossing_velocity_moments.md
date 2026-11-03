# Audit of individual velocity moments at fidelity-surviving crossings

Date: 2026-11-03. Auditor: `/root`.
Source: `trace_fidelity_crossing_velocity_moments.md`, blob
`d3093f9291e9c7f3aafd4e7fb1900a94d6a20348`.
Verdict: **NO_GAP_FOUND in FCV1--4 with the stated order and cutoff scopes**.

UCR's conditional count potential applies at the first genuine
individual velocity exit even when that exit has an unbounded
overshoot. Multiplication by the actual probability of reaching this
exit therefore gives the weak-sigma tail for individual, and hence
common, velocities at surviving crossings. The first-exit event is
measurable at the restart; no future marked event is compensated.
Individual-stop nonmeeting follows by conditioning on that entire
path and using the other path's deterministic-time atomlessness.
Even adding one possible endpoint visit would give the same bound.

Layer cake gives every positive crossing-velocity moment below sigma.
For sigma>1 the first moments pay the marked linear tubes uniformly
over their nearby levels. Their uniform integrability is stronger
than a first-moment assertion: the marked clock is bounded by the
product of the original maximal velocity and the UCR linear clock.
For each 1<p<sigma, choose a Holder exponent sufficiently close to
one that its required velocity moment remains below sigma; the
conjugate clock moment is paid by UCR's exponential estimate.

The compact-threshold algebra was reconstructed directly. Above both
velocities the average-tag vector is exactly (Bbar W^2/2,0).
Between them, the length intersecting [-L,L] is at most min(|W|,2L),
and the relevant endpoint magnitude is at most L+|W|. Thus the
whole average-tag contribution is bounded by C_L Bbar W^2, without
an extra common-velocity factor. The difference-tag contribution
keeps the explicit factor |DeltaB||W|(1+|v|+|v'|); it is not erased.

For the same fidelity-alive posterior, the difference term vanishes
on equal labels and is paid by the marked opposite-color tube. The
same-color and opposite-color quadratic terms are paid directly by
the actual martingale product formula with a bounded primitive of
the compact spatial mollifier. For sigma>1, every 1<p<sigma is
available for its endpoint and stochastic-integral moments, so no
global second velocity moment is being used.

The compact support of the spatial observation is essential to this
particular proof: all its pair levels stay inside the same-time
fidelity-clearance tube. A Gaussian remainder would not be paid by
an unconditional second stable moment. The source explicitly avoids
that step. The local observed second moment used for disintegration
is furnished by VCW/LVM on compact spatial windows when sigma>1.

The conclusion is a uniform full-tail binary moment-matrix product
estimate at fixed fidelity threshold K and sigma>1. That killed
matrix is not automatically a Hessian. The source/convex correction,
its true death faces, an old-chart transfer, and EMD's different
nonlinear entropy weight remain separate obligations. No favorable
macroscopic sign or unrestricted target theorem follows from this audit.
