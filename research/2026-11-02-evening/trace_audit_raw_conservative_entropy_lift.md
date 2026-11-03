# Independent audit of the raw conservative compact-entropy lift

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Source: `root_raw_conservative_compact_entropy_lift.md`,
Git blob `eb9003f8eedcd66969e6aed7b2ac5f5315ce7c5a`.
Disposition: **NO_GAP_FOUND in RCC1--8's stated auxiliary scope.**
No born-history/positive-subcurrent identification or target closure is
included in this disposition.

## 1. Moment potential, extension, and endpoint scope

The two conservative moment equations, finite first position moment,
and uniform velocity moments give the displayed distributional hinge
Hessian. Its positivity is exactly the integral of
`(v,-1) tensor (v,-1)` against the positive phase law. The spatial
integration constants vanish at minus infinity under those moments.

Free extension from each TRUE endpoint law preserves both moment
equations without an artificial moment face. It keeps the mass,
first velocity moment, and second velocity moment bounded; the first
position moment stays finite on every finite enlarged time interval.
Free streaming can create spatial atoms outside the actual slab. The
final source correctly limits C1 regularity and the continuous forward
map to the actual nonatomic slab, using the global convex resolvent
for the extension. No exterior nonatomicity is assumed.

Narrow continuity and uniform integrability of the velocity first
moment give weak continuity of rho and j. At an actual nonatomic
spatial point their cumulative functions are jointly continuous, so
the actual-slab C1 assertion is justified. Convolution of the extended
convex potential has derivative matrix at least the identity after
adding the identity map. Its bounded displacement gives a global
smooth bijection, with inverse Lipschitz constant one. In the limit
the maximal-monotone resolvent is the appropriate global object;
forward gradients converge uniformly on actual-slab compact sets.

## 2. Compact entropy derivatives with unbounded velocity

I reconstructed both adjugate formulas RCC5. The first pair numerator
is the entropy secant times pi. The second is the affine interpolant
of eta at zero: if one endpoint v has nonzero eta, then |v|<=L_eta and

    [v eta(w)-w eta(v)]/(v-w)
           =eta(v)-v[eta(v)-eta(w)]/(v-w).

This proves the stated bound even when w is arbitrarily large. When
both endpoint values vanish the expression is zero. The diagonal
extension is consistent and irrelevant before taking the pair limit.
Together with `|j|<=sqrt(rho P)<=(rho+P)/2`, these estimates prove
RCC8 without any velocity cutoff.

On actual-slab chart images the limiting entropy potential is the
actual cumulative entropy composed with the inverse. Across exterior
free-stream fibers the final note uses the synchronized Lipschitz
extension, rather than assigning an arbitrary ordinary CDF value.

## 3. Threshold integration pays the entire symmetric horizontal part

Expanding `[[P,-j],[-j,rho]] (rho_<a,j_<a)` gives RCC10 with its
displayed second-component sign. For v>w, its three threshold pieces
are exactly zero, `W(v,-1)`, and `(W^2,0)`. On the straddling interval,
intersection with [-L,L] has length at most min(W,2L), and the upper
endpoint obeys |v|<=L+W. Hence

    W(|v|+1) min(W,2L) <= (L+1+2L) W^2.

This proves RCC11 with no absolute first-gap cost and no mean-velocity
factor. The identity part uses `rho+sqrt(rho P)<=C J`. The conclusion
is the bounded TWO-dimensional base projection of horizontal variation,
after threshold integration; a joint density in base and threshold
does not follow and is not used.

The synchronization qualification is essential. A different physical
tag inside only the current would replace this symmetric expression
by the old asymmetric tag numerator. Restriction AFTER the common
convolution or after the chart push avoids that substitution.

## 4. Normality, source signs, and true faces

For the original even bounded-jump row the hinge generator is
nonnegative, and integrating over threshold gives precisely one-half
of the squared jump bracket. Thus the vertical component is a finite
negative measure on each retained slab and threshold strip. Its
threshold derivative need not itself be a finite measure for the
infinite small-jump row. RCC13 obtains the finite divergence from the
FULL weak phase equation, retaining Q, and does not claim such a
separate derivative bound.

Bounded threshold primitives justify that equation without assuming a
first velocity moment of Q. The law's stated first velocity moment
pays transport, Q is tested by a bounded function, and the original
bounded-jump generator permits the usual cutoff removal.

The base-only chart preserves the vertical sign and variation. The
zero-current boundary push has no chart derivative. Restricting the
commonly smoothed full current to the actual slab produces the stated
convolved endpoint measures, whose threshold masses are bounded by
2LM. Actual endpoint continuity and the actual-slab forward-map
continuity identify their genuine limits. Source atoms, when allowed
by the chosen one-sided convention, have to remain explicit faces.
The LMT/PCT application has no such time atoms in its finite source.

The local normal bounds and uniform convergence of the inverse maps
pay the straight-homotopy flat error. This proves actual physical
pushback of the limiting lift. It is not a direct-push theorem for an
arbitrary nonsmooth forward gradient, and does not assert uniqueness
of all possible lifted subsequences.

## 5. Product rule and application

The horizontal base bound allows chart-only mollifications of a fixed
Lipschitz compact entropy potential to pass against its horizontal
variation. Its threshold derivative is zero. The full normal-current
product rule is therefore legitimate, and uniform convergence of the
potentials together with convergence of BOTH current and boundary
passes the whole positive-scale work. Direct matrix cancellation gives
RCC15, with no omitted cemetery or extra source term.

For the LMT and PCT laws the signed finite phase source has zero mass
and momentum, while the actual source chronology pays the stated
moments. Fixed-h source-density bounds supply A_eta. The original-row
current has the same horizontal part as the enhanced-row current and
differs by its explicit finite vertical annular correction. The latter
has finite divergence because the annular first absolute mark moment
is finite; it retains its actual phase source. This difference is not
a mass-additive positive-subcurrent relation.

All fixed-h conclusions and genuine faces are paid. Uniform-in-h
entropy Lipschitz constants, an arbitrary chart transition, and the
born-only current's geometric source-history identification remain
outside the theorem, as stated.
