# Independent audit: fixed angular shape with variable amplitude

Date: 2026-10-28. Author: /root/final_coupling_audit/log_power_check.
Audited source: `coupling_pair_fixed_shape_amplitude_obstruction.md`.
Status: accepted for the stated family A psi_0 with A>=0 and
psi_0(1)=psi_0(-1)>min psi_0. No claim about boundary-minimum shapes
or contrast-dependent angular shapes is obtained.

The strict boundary gap ensures that a global minimizer of psi_0 is
at a finite ratio z_m. Outside a fixed ratio interval the angular
value is at least m+gamma/2. Comparing H_A there with H_A(z_m)
therefore confines all global minimizers for sufficiently large A.
For the bounded remaining amplitudes, the estimate
log S(z_*)<=A osc(psi_0) supplies a second uniform compact bound.
Their union confines every minimizer, without any uniqueness or
continuous selection assumption.

At a minimizer, all jump increments are nonnegative, reflection is
zero, and transport is beta z_* S(z_*)^sigma. Compact confinement
thus gives a fixed lower transport bound -C_T independently of A.

The comparison with z_m gives
psi_0(theta(z_*))<=m+log S(z_m)/A. For sufficiently large A this is
at most m+gamma/4. A fixed sufficiently large mark interval [R,2R]
sends both z_*+/-S(z_*)eta beyond the compact region, uniformly in
all possible z_*. R can also be chosen so that the destination
absolute values are at least |z_*|; monotonicity of S in |z| then
makes the radial logarithmic increments nonnegative. Each total
increment is at least A gamma/4. Its integral over that fixed mark
interval is c_1 A with c_1>0.

For amplitudes in a fixed bounded interval, the uniform far-tail
bound from the global-minimum obstruction gives a fixed positive
lower bound c_0 for the residual integral. Taking the large-amplitude
threshold A_0>=1, the two estimates combine explicitly with

    c=min(c_1/2, c_0/(1+A_0))>0

to give a lower bound c(1+A). Hence every safe action at a minimizer
has value at least -C_T+(Lambda-lambda)c(1+A). Strict negativity
requires Lambda-lambda<C_T/c. The coefficient lambda of the
selected jumps does not enter this necessary bound because all
those jumps are nonnegative at the tested state.

The proof correctly concludes a finite residual-coefficient ceiling
for amplitude-only scaling of this fixed shape. It does not exclude
changing the shape or moving its minimum toward the glued endpoint
as contrast grows, and does not obstruct the original PDE directly.
