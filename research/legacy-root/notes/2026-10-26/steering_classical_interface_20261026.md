# Actual classical-solution interface for the new steering protocols

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: written source/application check; author checked; independent review pending.
This closes an admissibility interface, not the outstanding spatial comparison.

## SCI1. Sources inspected and the simpler approximation

The following relevant arguments were read in full:

- CB7 of `conditional_holder_bridge.md`: explicit finite-perturbation
  construction, essential-norm repair, local classical convention.
- SK2--3 of `same_kernel_coupling_bridge.md`, frozen blob
  `8534bd3914824215dbe715243d7f41e839c21089`: a full additive stable
  baseline and the last PROPOSED jump proof of occupation absolute continuity.
- VM25.2 of `velocity_modulus_interpolation_20261025.md`, blob
  `5ac0e9e16884740a83678312b98953d597b4e08d`: the same original-kernel
  replacement and compact classical-test consistency.
- LTA1--5 and its complete separate audit, respectively blobs
  `cf326d07f7142ba1774f7650de70aa2f9098cf60` and
  `4943fff89db286b0d8183e5e94c08ddc4d81f2ae`: the essential exterior
  receiving-value check and exact stopped test interpretation.

The directional LTA construction is valid, but is unnecessary for the
present pair steering. We use SK2's simpler constant-small-jump replacement,
which keeps the original ellipticity constants exactly.

Write sigma=2s, nu(dw)=|w|^(-d-sigma)dw, and

    K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma),
    lambda<=k<=Lambda,    k(w)=k(-w).

After Borel/null-set repair as in SCI3, extend k by lambda outside a
compact comparison source region, and set for epsilon_cut>0

    k_epsilon=lambda+(k-lambda)1_{|w|>=epsilon_cut}.   (SCI1.1)

This is increment-even and lies between the SAME lambda,Lambda at every
nonzero w, including below the cutoff. It is not a pure jump cutoff.

## SCI2. Actual independent reference laws and source absolute continuity

Construct one original approximating path using a full additive symmetric
stable velocity process of intensity lambda nu, and independent proposals
of intensity

    (Lambda-lambda)1_{|w|>=epsilon_cut}nu(dw)dr.

Accept each proposal with probability (k-lambda)/(Lambda-lambda), using
the pre-proposal state and an independent uniform mark. If Lambda=lambda,
there are no proposals. The proposal rate is finite. Interlacing the
additive cadlag path, deterministic backward transport X'=-V, and these
finitely many measurable updates constructs the path for arbitrary Borel
base dependence. Two independent constructions give the product reference
P used by OCG/FWP, with no simultaneous coordinate jumps almost surely.
Admissible global extensions define the paths beyond the comparison
region; actual comparisons stop before the extension affects a source.

The centered additive kinetic endpoint after positive elapsed time h has
Fourier characteristic function

    exp(-lambda c_{d,sigma} integral_0^h
                                      |eta-r xi|^sigma dr).

For fixed h>0 its exponent is bounded below by a positive multiple of
|(xi,eta)|^sigma: rescale r=h u and minimize the integral of the nonzero
affine function |A-uB|^sigma on |A|^sigma+|B|^sigma=1. Fourier inversion
therefore gives an absolutely continuous additive kinetic endpoint.

Condition on the complete independent finite PROPOSAL schedule up to
a deterministic h, including its marks. Its last proposed time q is
strictly below h almost surely; q=0 if there was none. Conditional on
that schedule, the state just after q is determined by the additive
history through q. The remaining additive increment is independent and
has a positive-time kinetic density. Mixing proves absolute continuity
of the approximating endpoint from every initial point. Rejected proposals
must be included here; conditioning only on the last accepted jump would
not justify independence of the remaining additive noise.

Tonelli gives spacetime occupation absolute continuity, also after
restricting to times before any comparison stop. The same assertion holds
jointly for the independent pair, although its individual marginals suffice.
No density bound uniform in epsilon_cut is claimed or needed here.

For each fixed steering width l, all OCG/FWP additions have finite bounded
total rate and bounded ratio to this full-stable K_epsilon. Their compatible
marked likelihoods define Q absolutely continuously with respect to P,
as in audited RLM/RTC. Every pathwise zero-occupation property under P
therefore holds under Q. This remains true with the flags, common stopping,
and observation event of the actual controlled construction.

Alternatively, the actual controlled paths can be interlaced directly
with an additional finite dominating proposal clock for all reset types.
The predictable state/flag updates are measurable and finite in number.
The compatible current-mark splitting identifies the original and added
channels. This is the explicit finite-perturbation realization used in
the geometry proofs; it does not invoke a raw limiting Borel-generator
martingale problem. A bounded-rate proposal recursion, or its absolutely
convergent insertion series, fixes this finite-perturbation law.

## SCI3. Essential norms and exact exterior values

Use the repository's explicit classical convention: local C1 regularity
in t,x and C2 regularity in v, with derivatives continuous on compact
interior sets, and bounded measurable exterior velocity values. Put
M=||f||_{L-infinity(D)} and H=||h||_{L-infinity(Q)}, both essential.
If M=0, interior continuity already gives f=0 in the target interior.

Interior continuity makes |f|<=M pointwise in the classical equation
region. Clip exterior values to [-M,M]. This changes f only on a joint
Lebesgue-null set and preserves the equation at almost every source
base by Fubini: for almost every (t,x), the changed receiving velocities
form a null set, and for compact interior base velocities they are
separated from the singular diagonal. The interior values and derivatives
are unchanged. Borel versions and even clipping of the coefficient to
[lambda,Lambda] similarly preserve the collision equation almost
everywhere, by Fubini and the local absolute second-difference bound.
No pointwise equation preservation on exceptional bases is asserted.

SCI2 makes these exceptional source bases invisible to P occupation,
and Q<<P makes them invisible under every finite steering law as well.
Thus the original drift bound uses H, not a pointwise bound on an
arbitrary representative of h. Normalized gap processes may be taken
between zero and one pointwise after the exterior clipping.

To justify the exact stopped formula without adding a spurious fixed tail
source, choose a smooth velocity cutoff chi equal to one near B_{3/4}
and supported inside B_1. Apply the classical jump formula to G=chi f
with suitable outer x,t cutoffs, which equal one before the comparison
stop. At a velocity exit jump restore the actual terminal value f by
adding f-G at that receiving velocity. There is at most one such exit
correction. Its receiving support is separated from the alive source
velocities, so it is a finite-rate bounded-jump compensator. At an alive
base, G=f and

    L_epsilon f-L_epsilon G
       =integral (f-G)(t,x,v+w)K_epsilon(t,x,v,v+w)dw.

Every receiver where f-G is nonzero lies outside the alive velocity
region, hence is an exit receiver. Its compensator cancels the displayed
difference exactly. Continuous exits use G=f. The resulting stopped
drift is the ACTUAL L_epsilon f, with no added O(M) velocity-tail error.
The identical construction with f^2 proves the exact square identity.

This distinction matters for SRE/OCG/FWP: adding a fixed O(M) source
and then trying to send the near-extremal gap to zero would not be valid.
Here the exterior correction is exact, and only the vanishing small-jump
consistency error remains.

For completeness, any joint exterior null set is also invisible to
separated receiving jumps: the receiving kernel has Lebesgue density in
v', and the exceptional (t,x) sections are invisible by source occupation
absolute continuity. Tonelli applied to the Levy-system compensator gives
zero expected receiving count. This is not terminal absolute continuity
at arbitrary stopping times.

## SCI4. Uniform compact consistency and the order of parameters

At alive source velocities in B_{3/4}, choose epsilon_cut<1/16 so all
changed small receivers stay inside a common compact classical velocity
neighborhood. Symmetry and the centered second difference give

    |(L_epsilon-L_K)f(t,x,v)|
       <=C_{d,sigma}(Lambda-lambda)
         ||D_v^2 f||_{compact} epsilon_cut^(2-sigma)
       =:e_f(epsilon_cut)->0,                        (SCI4.1)

uniformly over the compact comparison times and positions. There is no
coefficient differentiation or comparison at neighboring bases. The same
calculation works for f^2 when needed for a global classical test.

The exact original classical PDE and SCI3 therefore imply an actual
approximating backward drift bounded in absolute value by

    eta=H+e_f(epsilon_cut)

for the normalized f, at almost every occupied source base. The stopped
optional and square identities used by OCG/FWP and RLM/RTC are now valid
from every interior starting point, with all exit overshoots retained.

For a quantitative near-extremal application, prescribe a permissible
upper bound delta_bar including a positive consistency allowance. Choose
the spatial width l as a function of delta_bar according to SLR1 or SLR2.
Only then choose epsilon_cut small enough that e_f(epsilon_cut)T_star
fits that allowance. All geometry and likelihood constants are independent
of epsilon_cut and of the Hessian norm; the latter only determines how
small this individual approximation parameter must be. There is no
circular definition of l through an error chosen afterward.

Because SCI1 keeps a full stable lower bound, no forbidden receiving
balls need be removed from the steering marks. OCG8/FWP8's pure-cutoff
exclusion rules are an optional alternative for models with admitted-mark
restrictions; they are unnecessary for this actual instantiation.

No passage to a limiting rough stochastic process is needed. If the
missing same-record spatial estimate is proved uniformly for this explicit
constant-small-jump subclass, choose the individual consistency parameter
as above and apply the controlled comparisons directly to the original
classical solution. The remaining analytic obligation is the spatial
estimate itself and its oscillation-to-target application, not existence
or essential-source admissibility of these approximating paths.
