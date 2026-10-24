# Whole audit of the one-affine-phase Holder theorem

**CANDIDATE_VERSION:** Complete `affine_phase_holder.md`, AHP1–AHP4,
frozen Git blob `4c437f08517bd8adf88128e41ea43fb78b45a4c7`.
The source was not edited during this review.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** The profile_reviewer worker read
and reconstructed the whole frozen AHP source, the whole new APO source,
both APO audit reports, the complete CB bridge, the actual-kernel XH
theorem, and the load-bearing NB2 and PH1–PH2 arguments. It reread the
complete SHF proof, SCP1's exact additive-excess interface, and TVB1–TVB3;
the unchanged SCP construction and estimates had already received this
worker's complete review. The author of AHP is root. Before freezing,
root described the intended actual-cutoff/PO consequence; this reviewer
did not write the AHP or APO proof or contribute a repair to either.
Reading the two prior APO reports was requested explicitly and is
disclosed: this is a separate whole reconstruction, not a blinded review
or formal verification. The review follows Section 9 of the unchanged
research procedure, blob `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

The child worker `potential_static_check` separately reconstructed the
complete frozen AHP1–AHP4 and APO1–APO6, with CB2–CB5 and NB2, and
reported NO_GAP_FOUND in the same scope. Its exact versions agreed with
the table below. It checked the cutoff floor algebra, backward law,
operational and band clocks, Fourier/joint-density argument, excursion
count and parameter order, null-set avoidance, likelihood support,
essential norms, leakage recurrence and tails. It inherited project
context and earlier dependency reviews and received the main reviewer's
concurrent findings before finishing; this additional reconstruction is
not represented as a blind review. It edited no files.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Spatial dimension one, every
`sigma=2s` in `(0,2)`, arbitrary fixed `0<lambda<=Lambda`, and kernels
`A(at+bx,v,w)|w|^(-1-sigma)` with one fixed normalized pair `(a,b)`,
arbitrary measurable increment-even A in `[lambda,Lambda]`. Constants
are uniform in the pair, the radial and base-velocity complexity of A,
and every microscopic cutoff. The solution and source can depend on
all variables. The classical domain is the stated local C1 regularity
in time and position and C2 regularity in velocity, with compact
continuity of these derivatives; receiving-velocity exterior data are
only bounded measurable. Both final data norms are essential norms.
The review does not cover a broader conditional-principal-value notion
of classical solution, dimension greater than one, arbitrary separate
measurable dependence on t and x, multiple/switching phases, a limiting
rough process, or a cutoff-uniform joint density. It does not resolve
the unrestricted target.

**VERDICT: NO_GAP_FOUND** in the complete stated proper-subclass theorem
and its process, source, scaling, covering and tail interfaces.

**ISSUES:** No mathematical gap requiring a source change was found.
The exact cutoff family matters: replacing its velocity-dependent a0
by a constant physical-time baseline, or using CB7's extremal-selector
kernel, would not be licensed by this proof. The source explicitly
avoids both substitutions.

## Most fragile step reconstructed: exact closure of the actual laws

Let `ell(v)=a+bv`. For nonzero ell, the displayed floor gives

    2^(n+u) <= |ell| < 2^(n+u+1),
    a0(v) = lambda |ell(v)| / 2^(n+u+1).

Consequently `lambda/2<=a0<=lambda`, including the separately assigned
zero value. The factor-two enlargement is fixed even when
`lambda=Lambda`; it never deteriorates with a receiving-set tolerance.

Under the kinetic Galilean map in AHP2.3,

    at+bx = at0+bx0 + r^sigma[(a+bv0)tau+br z],
    ell(v0+r zeta) = N(a'+b'zeta).

Here N is strictly positive: if b is nonzero then br is nonzero, and
if b is zero then `|a|=1`. With
`u'=u-log2(N)+j` chosen in `[0,1)`, direct substitution gives
`n'=n-j`. The new denominator is the old denominator divided by N,
whereas the old numerator is N times the new numerator. Thus the two
a0 coefficients are exactly equal. At ell zero their separate values
also agree. This checks the floor boundary convention as well as the
open bands. Uniformity in the logarithmic offset is indispensable.

The rescaled coefficient therefore has precisely the same custom form,
with cutoff `delta/r`, not just the same ellipticity bounds. This also
identifies the concrete law: rescaling operational time by `r^sigma`
and velocity increments by r turns the standard stable driver and its
finite marked proposal measure into the same drivers in normalized
coordinates; the acceptance function and positive clock transform by
the displayed formulas. No uniqueness theorem for an unspecified
rough martingale problem is being used.

For backward characteristics, the construction is made for the
time-reflected coefficient, rather than reversing a sample path in
law. With `t=t0-tau`, `x=x0+z`, and `v=-zeta`, the transport is
`dZ=zeta d tau`, the pair becomes `(-a,b)`, and the new scalar clock
is `-ell(-zeta)`. Absolute values preserve a0 exactly; reflecting
increments preserves evenness. Thus every backward and scaled
comparison in CB2–CB5 has an APO law with the same structural bounds.

## The new occupation dependency was checked as a whole

APO1 uses the allowed deterministic additive excess over a full stable
baseline. For a monotone globally bi-Lipschitz transport function, the
two intermediate velocities giving transport increments plus/minus pi
exist and have uniformly bounded, nonzero displacements. A two-jump
skeleton gives the exact plus/minus pi/2 accumulated phases. Conditioning
on all large proposals preserves the predictable centered small-jump
martingale; its conditional maximal bound controls the actual path
and hence the nonlinear phase through the Lipschitz upper constant.

Equal-mass restrictions retain the original future marginals. The
same-velocity coupling applies after these branches because the
transformed coefficient has no dependence on the accumulated transport
coordinate. The future phase discrepancy is bounded by the Lipschitz
constant times `H sup|Delta V|`; the meeting and maximum estimates
give cancellation for every bounded complex terminal function.
Rescaling replaces the transport function by
`[b(v0+r z)-b(v0)]/r`, preserving both bi-Lipschitz constants exactly.
This gives the Fourier operator estimate and the projected density,
without a differentiability or Taylor-error hypothesis on b.

The joint-density argument needs this full operator norm. At a fixed
cutoff the last *proposed* residual time leaves an independent additive
stable-containing interval, so the velocity endpoint has a density.
After disintegration, the L1 norm in velocity of its velocity-valued
Fourier density is the total variation bounded by the operator
estimate. Integrability in frequency and velocity then gives the
joint density by conditional Fourier inversion and uniqueness. This
does not assume independence of the two coordinates or a uniform joint
density bound.

APO2's actual law is a direct recursion in operational time. The
acceptance threshold `(A-a0)/a0` is nonnegative and bounded by
`2Lambda/lambda`, and the physical clock has derivative in
`[1/lambda,2/lambda]`. The inverse clock is continuous and strictly
increasing; only finitely many residual proposals occur on bounded
physical horizons. Substitution gives the exact coefficient a0 below
delta and A above it, zero symmetric-compensation drift, the bounded
classical-test formula, and strong Markov restarts in the state including
physical time. Borel discontinuities of a0 cause no ambiguity in the
pathwise clock integrals.

On a geometric velocity band, the orthogonal rotation has Jacobian one
and the increasing phase clock has derivative `|a+bV|`. Its transport
derivative is `epsilon/(a+bv)^2`. Affine continuation supplies the
global monotone bi-Lipschitz function used in APO1. The decisive identity

    dq_band/dq_oper = |ell(V)|/a0(V) = 1/c_J

is constant until band exit. It identifies the killed band law with
the explicitly constructed homogeneous evolution, while the physical
occupation weight is bounded by `1/d_J`. No positive physical clock
is needed outside the killed band.

For separated inner and outer bands, each completed excursion either
contains a larger jump or has a small-martingale displacement at least
eta. Disjoint stopped intervals and martingale isometry bound the sum
of squared increments by the total expected bracket. Selecting only
the intervals without a larger jump decreases a nonnegative sum;
it is not an illicit conditioning of the isometry. The larger-jump
compensator bounds the remaining count. This gives the stated expected
number of excursions including one unfinished interval. After removing
their first h clock units, the endpoint density costs
`C_J h^(-Q)|E|`; the fixed rotation and the entrance translation preserve
the receiving area. Summing conditional bounds costs the expected
excursion count.

The terminal velocity barrier applies to the actual custom process
through its bounded-test formula and the fixed bounds
`lambda/2,Lambda`. It does not require a constant physical-time
baseline. If a small resonance region occurs among bounded comparison
velocities, the unit-covector identity forces a structural lower bound
on `|b|`, so its velocity width is O(r). Away from resonance only
O(1+|log r|) bands occur; their endpoints can be discarded using the
same velocity-slab occupation bound. The choices r, then eta, then h,
then receiving area prove a true modulus for the *same* preselected
a0 and all offsets. They do not reselect a process for each set.

Finally, the countably many omitted velocity levels have zero occupation.
Closed-core exhaustions and separated excursions cover almost every
remaining time of a cadlag velocity path. On each excursion the
conditional joint endpoint density, bounded physical-clock weight,
rotation, and Fubini remove every spacetime null set. Countable union
gives APO6 from every deterministic start. This is qualitative joint
occupation absolute continuity, not an assertion of a joint endpoint
density at every physical time when b is nonzero.

## Actual support, source comparison and essential norms

CB2 is formulated for actual jump characteristics. Changing only the
finite part above a radius rho to a deterministic prescribed-jump
intensity gives its displayed likelihood. The lower bound lambda/2
bounds the intensity ratio, while the original large-jump rate is
bounded. Exponential jump-count moments justify the mean-one
likelihood even when the changed intensity vanishes outside its
windows. Under the changed measure the small-jump compensator is
unchanged, because the two jump channels have no common jumps.
Symmetry still cancels the finite-annulus compensators.

The prescribed event has fixed probability under the changed measure.
An unconditional small-martingale maximal bound under that measure
can therefore be made smaller than half this probability. On the
prescribed event the likelihood is bounded, which transfers a positive
support probability back to the actual law. Independence of the small
noise and that event is not assumed. In particular this argument is
valid for the operational-time construction even though it has no
asserted additive stable baseline in physical time. PH2 confinement
and PH1 large-fiber landing use only these same characteristics.

Choosing and clipping a Borel representative of A preserves the
equation almost everywhere. The nonzero linear phase map is a
surjection, so pulling back a null set in `(y,v,w)` gives a null set
in `(t,x,v,w)`; Fubini and local absolute second differences justify
the operator equality at almost every base. Extending in the variables
of A preserves the phase restriction.

Interior continuity promotes the essential bound on f to its
pointwise interior bound. Clipping the exterior values changes only
a joint null set and preserves the equation almost everywhere by
Fubini; these values are separated from compact comparison velocities.
For either sign, `g=1+/-f+H(t+1)` is nonnegative at every receiving
velocity and is an a.e. supersolution for the *original* coefficient.

Where the smooth velocity cutoff equals one, `G=chi g` has the same
transport derivative and `L_k G<=L_k g`. The difference between k and
the actual custom cutoff is even, uniformly bounded, and supported
on `|w|<delta`. The centered second difference gives the uniform-on-
compact error `C Lambda ||G_vv|| delta^(2-sigma)`. Its constant may
depend on the particular test. Adding `e_delta(t+1)` gives the a.e.
homogeneous supersolution for the actual law. APO6 removes its
exceptional base set from every stopped time integral.

Spatial and time extensions can be taken inside the fixed classical
margin; the velocity cutoff has support there. Consequently the stopped
jump formula needs no exterior derivatives. At a velocity exit, G
vanishes and the added time constant is nonnegative. These exit terms
are retained with the correct sign. The test-dependent error is sent
to zero before concluding a uniform oscillation statement; it is not
included as a hidden derivative norm in the final estimate.

## Complete covering, oscillation and tail conclusion

In CB3, the missing volume of a nearly full early cylinder gives a
small bad projection by Fubini. The APO modulus makes its expected
occupation small, PH2 controls exit, and PH1 gives a positive hitting
probability. CB2 connects every point in a forward stack to the same
interior hitting window. This uses the backward laws already checked
above, the actual strong Markov restart, and nonnegative stopped
supersolution comparison. The density threshold can be chosen before
the stack length.

CB4's doubling chain converts a high-density cylinder into a late
lower bound `c A r^p`. The support probability and exponent are
structural. Choosing the initial radius after the finite stack length
and enlargements keeps every path and comparison region strictly
inside the equation domain. A small late value therefore restricts
the radii of all high-level cylinders, including those whose forward
stack leaves the early cylinder.

The previously audited geometric stack theorem in CB5 consequently
applies without a new kernel hypothesis. The leakage is controlled
by that radius restriction, giving

    e_(k+1) <= a_m e_k + C b^k,  with a_m<1 and b<1.

The finite starting index and the elementary geometric recurrence are
uniform in the cutoff. They give the half-measure-to-point bound.
The selected sign of f supplies the requisite half-measure set for
G_delta. Letting delta tend to zero gives
`1+/-f>=c_*-H` on the later cylinder. For structural
`H<=c_*/2`, this is exactly the one-scale oscillation reduction.

NB2's clipping changes the source only, and every rescaled original
coefficient remains in the one-phase class. The nested-interval
velocity envelope controls the full receiving tail. Its clipping
error is estimated only at base velocities of radius one half, where
the changed receiving velocities are separated; the additional
factor one half in the scale ratio accounts for that restriction.
Choosing `0<beta<min(1,sigma)` sufficiently small controls both the
geometric tail sum and source rescaling. The resulting intrinsic
oscillation `C r^beta` is uniform at every interior center. The fixed
interior-cylinder placement and the Galilean Euclidean comparison
then give `alpha=beta/(1+sigma)` and the exact essential-norm estimate
in AHP4.1. None of these constants depends on `(a,b)` or A beyond the
stated ellipticity bounds.

## Source and hypothesis checks

The following Git blobs were checked against the actual source bytes.

| Source | Frozen blob | Role |
| --- | --- | --- |
| affine_phase_occupation.md | 71593f11664fcca8abe8ee32dc977b33d26ca108 | Whole APO1–APO6, newly reconstructed above |
| affine_phase_occupation_audit.md | e74cb880dfab27284f4af35d4c8fa8d1255a333b | First separate whole APO review, read with provenance disclosed |
| affine_phase_occupation_interface_audit.md | 561adf8d682def738b79e6f803883a99f50e326f | Second separate whole APO review, read with provenance disclosed |
| spatially_homogeneous_holder.md | 4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec | Whole actual-kernel comparison precedent |
| conditional_holder_bridge.md | 2cd23572809bca17986841017590f6810fba2d10 | Whole source read; CB2–CB5 directly used, CB7 selector explicitly not used |
| nonlocal_bridge.md | 98b0ccf67dd52113fa215e4a5e93707b4d44edf3 | NB2 complete tail and interior-covering proof |
| projected_hitting.md | 74d190becf40462d9a469b9a74a21972569cb871 | PH1–PH2 actual-characteristic hitting and confinement |
| spatially_homogeneous_fourier.md | e9de79a9fab9997e16dfa03e76c0e0ac93eed51e | Whole SHF proof reread; nonlinear replacement reconstructed in APO1 |
| scalar_coupling_probe.md | 45292c4a2feb92d0188446803beb88193493c48b | SCP1 interface reread; unchanged full proof previously reviewed in focusing_coupling_audit.md |
| terminal_velocity_barrier.md | 46ebd30b42b974c06cb65a1b933ec09c62d2e3bf | TVB1–TVB3 reread, including actual-law scope and integrated slab estimate |

The CB5 geometric theorem is used in the precise form already checked
in the repository's prior bridge audit; no new external regularity
theorem or unverified rough evolution is imported. The complete exact
target was checked against checkpoint.md. One affine phase is an
additional coefficient hypothesis, not a consequence of the original
target assumptions.
