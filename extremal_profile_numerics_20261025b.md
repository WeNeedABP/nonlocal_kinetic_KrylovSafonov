# Time-dependent extremal profile diagnostics

Written 25 October 2026 by `/root/extremal_profiles`. Status: executed
floating-point diagnostics, with an exact description of the discrete model.
**No small-defect continuum profile, counterexample, or regularity theorem
was obtained.** A subsequent audit identified an intrinsic finite-support
killing obstruction: the positive rates and nonzero residuals are forced
in part by the discretization, so they are not useful evidence against
the unrestricted whole-space profile mechanism. The computations test
time-dependent feedbacks; they
do not reopen the already excluded stationary d1 mechanism as a theorem claim.

## EPX1. Why these two probes were run

`approximate_profile_bridge.md` supplies a sufficient approximate-focusing
profile criterion. Its stationary d1 premise is already excluded by
`stationary_crossing_gap.md`; `harmonic_energy_gap.md` excludes single
time harmonics, and `finite_harmonic_gap.md` retains degree-dependent
constants. The question tested here is whether unrestricted temporal
degrees of freedom give a visible small-defect family, or whether a
particular admissible feedback can maintain subexponential amplitude in
logarithmic time. Neither test assumes that scalar Fourier coefficients
of a general extremal solution obey independent equations.

## EPX2. Exact finite-state model

Use d=1, sigma=1 for the saved runs, lambda=1, and Lambda=10 or50 (with
Lambda=1 as a constant-kernel check). Put

    B=((1+sigma)x+sigma v)/sigma * partial_x
        +(v/sigma)*partial_v.

The underlying continuous profile generator would be A=-B+L. On the
square [-R,R]^2, use equally spaced interior x and v nodes with mesh h;
values at and beyond the boundary are zero. Approximate -B by directional
upwind generator rows with nonnegative off-diagonal entries. The periodic
time-profile problem adds -partial_q on a period-P circle, approximated
by the directed nearest-neighbor generator of rate n_q/P. n_q=1 omits
this temporal derivative and is only a stationary comparison.

For radial steps r_l=l h, let

    D_l U=U(x,v+r_l)+U(x,v-r_l)-2U(x,v),
    w_l=integral_((l-1/2)h)^((l+1/2)h) r^(-1-sigma) dr.

Add (h/2)^(2-sigma)/((2-sigma)h^2) to w_1 for the subgrid quadratic
approximation. The final tail is exactly -2U times
integral_((n-3/2)h)^infinity r^(-1-sigma)dr for this discrete zero
extension. Thus the full finite row is

    A_k U = D U + sum_l w_l k_l D_l U,
    lambda <= k_l <= Lambda,

where D includes upwind drift and, when applicable, time. A single k_l
multiplies both signs of a radial jump. The discrete coefficients are
therefore increment-even. There is no introduced velocity drift in the
collision part. This is an approximation of the continuous operator,
not an exact restriction of it to smooth test functions.

Let a0=(lambda+Lambda)/2 and Delta=(Lambda-lambda)/2. At a fixed array U,
the attainable row values form the exact interval [m-hat,m+hat], where

    m = D U+a0 sum_l w_l D_l U,
    hat = Delta sum_l w_l |D_l U|.

The coefficient

    k_l=a0+Delta*theta*sign(D_l U),
    theta=clamp(-m/hat,-1,1)

realizes the projection of0 onto this interval (with theta=0 if hat=0).
Consequently the exact discrete sandwich residual is

    max(m-hat,-m-hat,0).

The recomputed selected generator has nonnegative
off-diagonal entries and nonpositive row sums. Validation reuses the construction routines and is a floating-point
consistency check, not an independent discretization. It confirms
the interval projection identity to floating-point error below2e-13 on
the tested arrays, with exact stored anchor and range constraints.

## EPX3. Periodic profile policy iteration

`extremal_profile_policy_probe_20261025b.py` constrains U to[-1,1] and
fixes U(0,+0.5,0)=1, U(0,-0.5,0)=-1 on grids containing these nodes.
For each selected admissible policy k, a HiGHS linear program minimizes e
subject to |A_k U|<=e. Reselect k rowwise and repeat. This is alternating
optimization. Each LP is a fixed-policy problem; its dual does **not**
give a lower bound over all policies. No global minimizer is certified. Numerical histories have small upward
steps (up to about1.33e-6 in these runs); the saved array is the terminal
candidate, not necessarily the best incumbent.

Representative terminal residuals are:

| n_q | spatial/velocity nodes n | R | P | Lambda | maximum residual |
|---:|---:|---:|---:|---:|---:|
|1|13|3|4|10|3.17563617|
|4|13|3|4|10|3.16640480|
|16|13|3|4|10|3.13598951|
|32|13|3|4|10|3.11668127|
|1|13|3|4|50|3.15694591|
|4|13|3|4|50|3.15322513|
|16|13|3|4|50|3.13319910|
|1|25|3|4|10|2.17137405|
|1|49|3|4|10|1.72148131|
|1|25|6|4|10|2.93823310|

The finite support already forces a nonzero residual; see EPX5 below.
Temporal complexity changed the candidate residual only modestly in this
set of runs. Spatial refinement changed it substantially, showing that
the coarse-grid values cannot be treated as continuum estimates. No
residual approaching zero was found. Failure of this local numerical
search is not a proof that a profile family does not exist.

Every run is saved as `extremal_profile_q*_20261025b.json`, with its final
array in the matching `.npy`. The q4/n9 preliminary run uses anchors at
+/-0.75 because that mesh lacks +/-0.5; it is deliberately excluded from
the comparison table. Validation is reproducible with
`extremal_profile_validate_20261025b.py` and its saved JSON output.

## EPX4. A genuine time-dependent greedy feedback

`extremal_profile_slow_flow_20261025b.py` evolves, on the same x,v grid,

    partial_q U = C(U),
    C(U)=projection of0 onto [A^-U,A^+U].

At every node and time this value is realized by an admissible even
radial coefficient. C chooses the smallest instantaneous absolute
generator value. It is not proved to minimize later oscillation decay
over all admissible controls. An explicit Euler step satisfies the
discrete maximum principle under

    dt*(max drift outgoing rate+2 Lambda sum_l w_l) <=1.

The script uses a strict CFL factor0.6. Since C is positively homogeneous,
normalizing the array after each step separates its direction from the
exact product of the numerical amplitude factors. The log amplitude is
saved rather than allowing numerical underflow. This normalization is
part of the numerical bookkeeping and does not add a forcing term to
the unnormalized finite-state evolution. Recent slopes of the discrete
log amplitude differ from generator eigenvalues by an Euler correction.
The repaired report therefore includes the instantaneous generator decay
rate and its own sandwich/greedy-eigen residual separately. Initial
reports with the earlier ambiguous eigen label are preserved under
`*_initial_reporting.json`; the same five parameter choices were rerun
for corrected reports, with unchanged evolution.

The following late-time slopes are least-squares fits of minus log
amplitude over the last quarter of the recorded interval [0,20]:

| n | R | Lambda | fitted log-time decay rate |
|---:|---:|---:|---:|
|25|3|1|3.03788|
|25|3|10|2.52588|
|25|3|50|1.47950|
|49|3|10|2.66165|
|49|6|10|1.92051|

These runs showed positive exponential numerical decay. Such decay at
a rate at least the tail killing constant is automatic on this finite
support model, so it is not a test against subpower whole-space focusing. The n49/R3/Lambda10 shape had not settled to
a fixed normalized array at time20; its fitted rate must not be called
an eigenvalue. All time records and final arrays are saved as
`extremal_slow_*_20261025b.json` and matching `.npy` files.

## EPX5. Exact finite-support obstruction and limits

The audit by `/root/extremal_profiles/audit_profile_numerics` identified
an intrinsic obstruction to the intended diagnostic. Let

    kappa=2 lambda ((n-3/2)h)^(-sigma)/sigma >0.

Every row has killing at least kappa from the zero-exterior radial tail.
At a global maximum U_i=1 all internal generator increments are
nonpositive, so A^+U_i<=-kappa. At a global minimum U_j=-1 the analogous
A^-U_j>=kappa. Therefore the two-anchor policy problem necessarily has

    e >= kappa

for EVERY policy and temporal grid, independently of optimization.
For the CFL explicit evolution, positivity and row sums at most -kappa
likewise give

    ||U_(l+1)||_infinity <= (1-kappa dt)||U_l||_infinity.

Thus positive exponential numerical decay has an automatic finite-support
explanation. The full problem allows profile support to grow, so this
obstruction does not exclude its approximate profiles. It also shows
why a fixed-support negative search must not be advertised as evidence
of regularity. This newly identified failure of the diagnostic is the
main mathematical conclusion of this branch.


Upwind drift and upwind periodic time both add artificial diffusion;
the radial quadrature and zero exterior impose additional approximation
errors. No continuum interpolation residual was bounded. The support
radius is finite, the initial shapes and contrasts are a small finite
sample, and the controls are greedy or locally optimized. No finite
enumeration over the full kernel class has occurred. None of these data
is evidence of a proved lower bound for the exact target exponent.

A substantive reason to reopen this probe would be a concrete admissible
feedback with a rate decreasing toward zero while mesh, time-step,
support-radius, and local-oscillation checks remain stable. That would
still require constructing smooth actual profiles and checking the
full-strip source and every-exponent quantifiers before a target
counterexample could be claimed. The present runs supply no such signal.
