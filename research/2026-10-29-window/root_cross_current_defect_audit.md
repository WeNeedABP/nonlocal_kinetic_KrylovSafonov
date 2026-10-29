# Audit of the cross-current bound and focusing defect diagnostic

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND at the stated auxiliary/diagnostic scope.**

Sources read in full:

- CCD, `coupling_cross_current_integrability_and_defect.md`,
  `42f17fa58d28f910787dd53f6095a645b3133dbe`.
- MI, `../../moment_interaction.md`,
  `eac872ed9584705971170a3f79db6be08550a871`.

## 1. Full stable compact-weight currents

For smooth compact zeta and v zeta, centered second differences are
bounded by C min(1,|w|^2); the full stable operator is therefore bounded
on each test. Weighted moment sources have finite total variation,
without a velocity moment or jump truncation. The positive matrix
has |j|<=R m and E<=R^2 m. Time endpoint traces cost finite measures.

MI's exact interaction identity
I'=integral(m E-j^2)+integral G0 j+integral M g1
then bounds the determinant of every positive spacetime convolution.
Its proof and source/endpoint constants were reconstructed. Compact
velocity weights meet the same hypotheses as the killed compact
measure in MI; killing is not needed here.

For the convolved UNWEIGHTED velocity measure eta, the identity
det M=(1/2) integral integral (v-w)^2 zeta(v)zeta(w) eta(dv)eta(dw)
is exact. With zeta=psi1+psi2, the two opposite cross terms and their
factor 1/2 give det M>=gap^2 p1 p2. Thus the uniform mollified
crossproduct bound follows. Ordinary density products are L1 by
Fatou where those densities exist. This does not give either
individual L2 density or uniform integrability of the crossproduct.

If a spatial tag is already readable, the actual tagged moment
equation gives the stated tagged source identity by conditioning.
No distributional product rule for an arbitrary rough tag is used.

## 2. The focusing example is explicit and correctly scoped

For X=t Z+t|t| W/2 and V=Z+|t|W, X'=V at all times.
The Jacobian from (Z,W) to (X,V) has absolute determinant |t|^2/2.
Its inverse is Z=2x/t-v and W=2(v-x/t)/|t|, giving CCD4.2.
Consequently phase L^(1+delta) is integrable exactly throughout
the asserted range delta<1/2. Spatial density scales as |t|^-1,
so its q-th power integrates near zero for every q<2.

The velocity supports remain in disjoint positive/negative compact
intervals. Tests equal to one on each entire branch velocity range
have zero derivative along those paths and yield exact zero
strip-current sources. Other moment sources are the displayed
bounded acceleration source; their absolute domination is valid.

For the two independent unnormalized branch copies,
D'=Z1-Z0+|t|(W1-W0) lies in [7/2,13/2], and D has the sign of t.
The smoothed cross-rank derivative is the nonnegative exact
cross-current expression. Every pair crosses the complete step
once, so its total mass is m0 m1; it is supported in a time
interval of size O(epsilon). Its weak limit is therefore
m0 m1 delta_0. Changing variables s=D_t also gives precisely
the two bounds in CCD5.3 for the mollified cross density.
The zero pointwise product does not pay that positive limit.

This example refutes the intermediate renormalization inference
even with low phase power, low spatial power and controlled
current sources. It has bounded acceleration instead of stable
jumps, a deterministic focus atom, no full tagged support and
no prescribed common fresh birth. It is not an admissible
target law or a counterexample to a theorem using those
additional actual-law hypotheses. Excluding a singular
interaction defect under those hypotheses remains open.
