# Seventh interface audit: homogeneous profiles and un-killed transport

Date: 2026-11-03. Auditor: `/root`. These checks were performed during
the fixed window beginning 2026-11-02 20:09:12 UTC and ending
2026-11-03 04:09:12 UTC. The unrestricted target remains unresolved.

## 1. HPD: positive degree floor for scalar stationary homogeneous profiles

Source: `copy_homogeneous_profile_positive_degree_floor.md`, git blob
`bce0c588fe2736e07aa10a94633621902342516f`.
Verdict: **NO_GAP_FOUND in the stated auxiliary theorem**.

I reconstructed the proof rather than relying on its status line.
The independent entropy audit also covers the complete argument, and
the trace audit separately checks the external and extremum interfaces.

The only external regularity input was checked directly in the primary
paper, Chang-Lara--Davila, *Regularity for solutions of non local
parabolic equations*, [arXiv:1109.3247v2](https://arxiv.org/pdf/1109.3247),
Theorem 5.1, printed page 26. It treats the two extremal viscosity
inequalities with the local supremum norm and weighted time-continuous
L1 tail norm. For each fixed sigma in (0,2), choose sigma_0<sigma.
The source kernel normalization includes 2-sigma; changing the fixed
ellipticity interval absorbs it. No spatial translation invariance is
required for this theorem. On a positive velocity band, dividing the
stationary equation by v makes x the ordinary parabolic time, with
positive row bounds lambda/b and Lambda/a. On a negative band use -x.
The uniform sub-sigma growth and continuity give the needed weighted
tail continuity by dominated convergence, including across x=0.

For the centered lemma, the upper clipping outside the interval has
cost bounded by its stated tail excess. At the maximum of the clipped
function plus a small bump, every row sees a fixed negative contribution
from the half-measure low set. The smooth bump and bounded drift cost
only a fixed multiple of its amplitude. This proves a ONE-SCALE
oscillation reduction at every sigma. Its iteration is legal here
because the rescaled quadratic drift is O(r^(sigma+1)); it is not an
iteration with arbitrary bounded supercritical drift.

I checked both parts of the exterior-tail induction. The inner annuli
give O(eta). The far region gives

    C(K/M) r_j^(sigma-eta)
          + C[r_j^(sigma-eta)-r_j^sigma] <= C K/M+C eta.

Thus the normalization constants may be selected once, in the required
order, and the nested oscillation intervals can be maintained.

The homogeneous lift at x=1 gives exactly

    M^-F + z^2 F'/k <= gamma z F/k <= M^+F + z^2 F'/k.

Reflection of BOTH x and v gives the same formula on the other
half-plane. The centered lemma and the ordinary parabolic estimate
cover the entire kinetic unit sphere. The half-power growth bound
below sigma pays the large receivers in viscosity stability; at x=0
the unique mark that hits the origin has zero measure. No coefficient
compactness is being assumed.

The final degree-zero maximum argument was also checked directly.
A global maximum forces its whole velocity fiber to be constant.
Homogeneity and continuity then identify both nonzero velocity-axis
values with that maximum. Each half-plane profile has those same
limits at its two ends. Any nonconstant profile would have an attained
finite minimum, where the positive lower row contradicts its viscosity
inequality. The weak signs and nonzero normalization rule out the
remaining constant.

This excludes a global continuous, scalar, stationary, sign-changing
family of exact homogeneous profiles with degrees tending to zero.
It supplies no homogeneous-tangent reduction for the original problem
and no general kinetic regularity estimate. The degree-zero extremum
antecedents in MKF and the limitations of EEX are correctly identified.

## 2. ULT: microscopic local transport on the original un-killed law

Source: `entropy_unkilled_local_transport_from_critical_tail.md`, blob
`103722b652dda4f0341bdd6c8e1dfa28f1956588`.
Verdict: **NO_GAP_FOUND for 1<sigma<2, in the stated polynomial window**.

The observer is the fixed product pair

    (X+N_(B h^sigma), V+N_c),

and the immutable original label is retained throughout. The true
spatial half-noise debit is the difference of the SAME full-observer
risks at two amplitudes. Therefore its logarithmic integral telescopes
globally even though the response itself has a spatial cutoff.

VCW controls the HIDDEN velocity on that cutoff with weak exponent
q=1+sigma. This tail must not be attributed to the observed velocity,
which includes independent stable noise. For q>2, truncating at
L of order m^(-1/q) gives

    integral |V|^2 F <= C_Q (integral F)^(1-2/q),  0<=F<=4.

In the exact half-noise subtraction, the first perspective difference
is (b-A)(2I-b-A). Conditional orthogonality yields

    E chi (2I-b-A)^2 = 4 E chi (I-b)^2 - 3 E chi (A-b)^2.

Placing the velocity on this second factor produces the favorable
mixed bound h^(-1) r^a e^(1/2), where
a=(sigma-1)/(2(1+sigma)). The spatial cutoff term is not zero: after
integrating the second-noise score first it is bounded by
C_Q E|V|, which is finite in this order range. Its h-integral is O(H).

On a logarithmic block [A,2A], the global debit and monotonicity give
C A^(1/2) r(A)^(1-1/q). MCT therefore yields the summable block bound

    C_Q A^(-a) [log(e+A)/log log(e^e+A)]^(1-1/q).

The fixed-channel FCT law gives C_Q A^(-a). Summing the blocks is
uniform up to h=alpha^p for each fixed p, since this endpoint remains
inside the established sharp window for small enough alpha.

No velocity killing, replacement receiver label, or additional
change of law occurs in this argument. It proves uniform microscopic
absolute transport control in each fixed spatial observation window.
It does not give a macroscopic sign, a full observed-velocity critical
moment, or an estimate down to h=0 for an individual fixed alpha.
Its q>2 and global first-moment steps cannot simply be asserted at
sigma<=1. Any all-order extension must pay those two steps separately.

## 3. Research consequence

Both results reduce specific remaining interfaces. Neither alters the
actual-branch reveal cancellation in ARE or supplies the missing signed
macroscopic communication estimate. The current exact target and its
quantifiers remain unchanged.

## 4. Recovered stationary provenance and the discrete extension

After the complete inherited stationary theorem was located, its
ST1--6 argument was read in full. `../../stationary_holder.md`, blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`, already proves the scalar
stationary CLASSICAL estimate without homogeneity. The vector-velocity
planar extension is `../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
blob `ca515cb48068f2035f7e33d02cae35c98bcd2384`. Its fixed-set coarea
argument remains one-dimensional in the active position coordinate.
These are inherited proper-class theorems, not new results of this
window. HPD's provenance was corrected in version
`181e5251f4d9ec5830596c950295f8a30ade25ca`, with Sections 1--6 unchanged.

The new discrete formulation DHP, source
`copy_discrete_homogeneous_profile_degree_floor.md`, blob
`e9b708a549d2fa5b01c101b5caa11964c53dbcce`, was also reconstructed.
Verdict: **NO_GAP_FOUND in its bounded-discrete-period viscosity scope**.
Normalizing on 1<=r<=A gives the claimed uniform sub-sigma growth.
Ordinary parabolic compactness is used only at v!=0. The upper and
lower half-relaxed limits are respectively a subsolution and a
supersolution; no equality at the characteristic line is presumed.
Their zero-degree discrete invariance persists if a_n tends to a>1;
if a_n tends to one, integer powers give invariance at every dilation.
Their global extrema are therefore attained on a fixed compact annulus.

A constant extremal test saturates the entire velocity fiber. Upper
or lower semicontinuity upgrades the almost-everywhere saturation to
every point. Contracting the spatial coordinate while selecting any
fixed nonzero receiving velocity sends both saturated fibers to the
same axes, where the upper and lower limits coincide by ordinary
parabolic compactness. The resulting equality of maximum and minimum
contradicts the normalized weak signs. The proof does not invoke an
unproved Euler identity or compactness at zero velocity.

## 5. All-order compact-observation transport

Source: `entropy_all_order_local_observer_transport.md`, blob
`f61746e2cca023624e3abe92b6c7910f977de898`.
Verdict: **NO_GAP_FOUND** after reconstructing AOT1--5.

The additional observed-velocity cutoff has conditional likelihood
a_L(v)<=C c L^d |v|^(-d-sigma) for large v. Conditional independence
of the two observation noises lets this multiply VCW's local hidden
tail. The resulting weak exponent d+1+2sigma is strictly greater than
two for every sigma>0. It belongs to the HIDDEN velocity under this
weighted observation measure, not to the heavy observed velocity.

The fixed velocity cutoff is measurable in the fine channel and is
not differentiated by spatial transport. Thus the same exact debit,
weighted orthogonality, and logarithmic block argument as ULT apply.
The cutoff score term is now paid by sup_v |v| a_L(v)<infinity, so
there is no missing global first moment at sigma<=1. The resulting
microtail is uniform on each fixed compact observation window, without
a physical stop. Other row-current cutoff terms, dependence on the
velocity observation radius, and the macroscopic sign remain separate.

## 6. Actual source hazard versus the available deletion budget

Source: `trace_full_row_forced_fidelity_exit.md`, blob
`982ef28e96d2decbb1bde639ccf0f25a133f5433`.
Verdict: **NO_GAP_FOUND** in the positive hazard and its stated limitation.

The pre-stop mark intervals are predictable and stay away from zero.
Each selected actual jump makes the original post-jump profile error
at least 3K alpha, so it truly triggers fidelity loss. Compensation
includes the exit-causing mark, and optional sampling pays its POST
value. At a meeting, bounded active velocities keep the pair inside
the receiving tube for the displayed short interval unless it dies.
Predictable thinning to a deterministic rate pays the conditional
survival bound without conditioning the original row on future survival.

The resulting one-opportunity gain is exponential in minus K, whereas
the available lost-mass upper bound is proportional to 1/K. These
estimates do not contradict one another. The note correctly refrains
from treating the lower hazard as a completed communication gain.

The separate root CWT/UCR notes provide the sharp crossing-velocity
endpoint and a uniform restart bound without velocity stopping; their
independent receipts are recorded in the source index. The separate
CBL audit verifies the explicitly repaired binary normal lift, retaining
its nonzero correction and its unresolved tangency obligation.

## 7. Ancient homogeneous profiles: the confining eigenprofile argument

Source: `copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`, blob
`55b09fc9941a71545449124c5e140a7fb097cc11`.
Verdict: **NO_GAP_FOUND in the stated classical proper class**, after
reconstructing AHO1--6. The trace worker independently checked the
same complete argument.

The selfsimilar reduction has the correct signs:
U(-tau,x,v)=tau^(gamma/sigma)F(x/tau^(k/sigma),v/tau^(1/sigma))
gives the drift B=((k/sigma)y+z_1) partial_y+(z/sigma) dot grad_z
and the term -gamma F/sigma. The coordinate q=y+z_1 diagonalizes B.
Implicit differentiation of the displayed anisotropic rho gives
B rho^p=(p/sigma)rho^p(1-1/D). Its directional velocity derivatives
are uniform at scale rho. The small-mark centered estimate and the
large-mark positive-increment estimate give M^+rho^p<=C p rho^(p-sigma)
with the factor p retained; only the upper large-mark bound is used.

The exterior barriers rho^gamma-epsilon and rho^beta are therefore
strict supersolutions outside ONE structural compact. The comparison
uses the maximum of F/W, so the positive zeroth-order coefficient is
not incorrectly treated by a usual maximum principle. The delta
rho^beta term pays infinity before it is removed. Applying the same
comparison to -F anchors both extrema in that compact, forces a
fixed range, and bounds every receiving excess by
C gamma rho^beta log rho with beta<sigma.

The inherited scalar fixed-set crossing remains valid for the linear
confining drift. I checked the impulse response, both direction
margins, the conditional small-noise bound after fixing only the
large PROPOSAL configuration, and the area/compensator fixed-set hit
estimate. This is not a moving spacetime-set assertion.

Finally the compact test chi_y chi_z(M+eta-F), with eta=C gamma,
is globally nonnegative. At comparison bases its only unfavorable
receiving-cutoff contribution is the O(gamma) excess just paid.
The exact minimizing row and the test-dependent constant-small-jump
replacement give a legal Dynkin comparison. Starting at the attained
compact maximum or minimum contradicts the structural fixed-set
gain when gamma is small enough.

This proves a positive degree floor for sign-changing ancient
parabolic-homogeneous CLASSICAL profiles with one active position
coordinate and arbitrary velocity dimension, at every stable order.
It genuinely permits physical-time dependence. It does not prove a
general ancient Liouville theorem, an arbitrary-viscosity extension,
a discrete-log-time extension, or a homogeneous-tangent reduction for
the original sharp failure family. The unrestricted target is still open.

AHO7 was then checked in version `deac493c48f58a4eedffa7ce84dcab077b2ead56`.
Its one-sign argument is valid. For F>=0 satisfying
M^-F-BF+cF<=0 with c>0, minima of F+delta rho^beta cannot escape
the fixed Lyapunov compact. Removing delta gives an attained global
minimum, which must be zero. A nonzero positive fixed set would then
contradict the same actual fixed-set hitting comparison, now with a
favorable receiving-cutoff sign and zero source. Thus in the stated
classical scope every nonzero positive-degree eigenprofile has both
signs, and the small-degree exclusion applies to ALL nonzero ancient
homogeneous profiles. This strengthening does not extend the scope to
general ancient solutions or to arbitrary viscosity profiles.
