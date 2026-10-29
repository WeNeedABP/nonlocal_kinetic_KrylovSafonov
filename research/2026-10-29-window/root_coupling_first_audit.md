# Root reconstruction of the coupling obstructions and direct-contact bridge

Date: 2026-10-29. Reviewer: /root, distinct from /root/coupling.
Review mode: written reconstruction, not formal verification.

CANDIDATE_VERSION: coupling_fixed_shape_full_obstruction.md (9223a58ee2472fcbed2762dc04d492b334932300); coupling_normalized_shape_compactness_obstruction.md (14782ba1b105e72c61d614ca985b0be505bbbab6); coupling_strict_log_direct_contact_bridge.md (49b7303f79564984f8c4d074bf2cfcc0ab49f9a8).
SCOPE_CHECKED_AND_NOT_CHECKED: all new FSO/NCO/SDC arguments, against the exact SLP, PCS, PPB and GMO definitions; DCB1--6 was read in full and its contact/sign/time comparison reconstructed. The existing one-particle SCI realization used by DCB6 is retained as an explicit inherited construction, not freshly re-audited here. No numerical profile, arbitrary-contrast existence, or singular-rate paired process is certified.
VERDICT: NO_GAP_FOUND within this scope.

## Fixed shapes and normalized curvature

A bounded continuous nonconstant function on the whole real line cannot be midpoint concave. Thus one fixed finite ratio and one mark interval give a strictly positive centered increment of g=psi_0 composed with theta. Its positive stable integral P is nonzero and finite. The baseline centered log integral is absolutely finite. Hence the adverse safe residual is at least (Lambda-lambda)(A P-J).

At that fixed ratio, the negative part of any selected second difference divided by |mark|^sigma is bounded: small marks are quadratic, large marks have a bounded negative part. The favorable reflection term has the same finite linear-in-A lower bound; so does transport. This proves the claimed obstruction for all sufficiently large amplitudes. The global-minimum oscillation inequality handles the remaining bounded amplitudes, including a minimum at the glued endpoint of the angular profile. A constant angular correction cannot provide strict negativity at the minimum z=0.

For NCO, normalizing by oscillation yields functions with minimum zero, maximum one and uniformly bounded second derivative. Periodicity bounds their first derivatives, and C¹ compactness preserves a nonconstant limiting shape. The positive centered interval persists uniformly, as do the favorable-control bounds. GMO forces oscillations to diverge with contrast. The resulting residual lower bound contradicts success at the fixed finite ratio. Thus the normalized curvature must diverge along any successful high-contrast sequence.

The statements concern the displayed SAFE operator: they do not claim an actual pair of kernel rows realizes its adverse bound at all states, and they are not PDE counterexamples.

## Strict log profile to the exact d=1 classical estimate

I read SLP in full, including its compact-ratio exponential expansion and its separate exact far-tail estimate. A strict smooth log profile produces a power alpha<min(1,sigma) and a global power margin. The tail calculation does not interchange alpha->0 and ratio->infinity.

For the reflected homogeneous cost, periodic equality of both f and f' at the glued endpoints gives the same Y derivative from both sides:
F_Y(0,W)=-(f'(1)/(1+sigma))sign(W)|W|^(alpha-1-sigma).
The W derivatives through order two extend continuously for W!=0. At W=0,Y!=0, the exponents 1+sigma>1 and 2(1+sigma)>2 give the required regularity. The cost is comparable to (|Y|^(1/(1+sigma))+|W|)^alpha.

The backward contact convention Y=x0-x1, W=v1-v0 gives Y'=W. Exact selected/synchronous/residual marginals and central symmetry pay the coordinate compensators; reflection's different truncation affects only an integrable odd annulus. At Y=0 the selected destinations are 0 and 2W and their rates are finite at the fixed nonzero contact.

DCB's velocity cutoff keeps every contact away from its transition region. The continuous extremal envelopes repair the essential-norm issue before selecting pointwise rows. At the doubled contact the exact marginal inequality gives 0<=-A c rho^(alpha-sigma)+C, while positivity gives A a rho^alpha<2. Since alpha<sigma these contradict for fixed structural A. The time modulus uses only the already available finite-proposal ONE-particle process, sending its small-jump cutoff to zero for each fixed classical solution.

MOST_FRAGILE_STEP_RECONSTRUCTED: no paired process is evolved toward its singular diagonal. An instantaneous joint measure at one nonzero contact is enough for the classical comparison. Therefore the saved generic requirement to construct a singular-rate paired process is unnecessary for this direct-contact implication.

## Corrected remaining obligation

For this d=1 route, the missing theorem is existence and all-ratio certification of a strict smooth projective log profile at the desired structural tuple. Profile and margin may depend only on that tuple. The needed multidimensional cost remains a separate obligation. No new unrestricted parameter regime has been proved.

