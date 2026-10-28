# Independent reconstruction of affine-clock critical graph exclusion

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `label_rigidity_affine_clock_extension.md` (ACT1--ACT5),
Git blob `a5b5a55a23991473f90a15d2e6e25f5ea0fef032`.
This includes the clarification defining the transformed field outside its
larger spatial regularity ball; the reviewer inspected that addition.

DEPENDENCIES INSPECTED: complete CHX and ICG notes, local blobs
`bb58c0655d632c0699c0adfedfcb3b70d8d68abc` and
`e9e7fd65d0bb522df7d6fc00ca3fd20c3872ddc0`, respectively.
The portions used here are CHX2--CHX4's conditional escape/terminal argument,
its localization convention, and ICG2--ICG5's cutoff-drift, random-initial-field,
clock and occupation interfaces. CHX6's compactness theorem is not needed.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct reconstruction of the projective
coordinates, global extension, transformed characteristics and truncation
drift, raw-normal handling, clock measurability, localization and occupation
conversion. No formal verifier or external peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: zero original physical-time occupation on
the stated local positive-clock velocity patches and transverse-critical
field patches. This does not supply those regularity patches for arbitrary
Borel conditional hyperplanes, nor does it prove avoidance at every fixed
ORIGINAL physical terminal time.

VERDICT: NO_GAP_FOUND in this scope.

## 1. Projective coordinates and a genuinely global usable velocity map

Invertibility of L and q(v)!=0 give

    (1,F(v))=L(1,v)/q(v).

The inverse chart is obtained by applying L^(-1) to (1,u) and dividing by
its first coordinate. That coordinate is nonzero near the chosen image,
so DF(v_0) is invertible. On a sufficiently small neighborhood, Taylor's
remainder has |R(h)|<=C|h|^2 and |DR(h)|<=C|h|.

Define the cutoff remainder only where the local chart is available and
extend it by zero outside its compact support. Its derivative, after
applying A^(-1), is uniformly O(rho), including the derivative of the
cutoff. Choosing rho small makes its global Lipschitz constant at most
one half. Thus F_ext has upper and lower distance bounds. Surjectivity
follows by solving h=A^(-1)(target-F(v_0))-A^(-1)cutoff_remainder(h)
with the contraction theorem on all of R^d. The derivative is everywhere
invertible, so this bijection is a global C2 diffeomorphism with bounded
inverse derivative. Its second derivatives are bounded because the
nonaffine part has compact support and the Taylor/cutoff bounds are uniform.

Only this extension, not the original projective chart across q=0, is
applied to actual exit overshoots. The extension agrees exactly with the
projective chart on the live velocity neighborhood.

## 2. Inverse-clock transport and the transformed density

On a live patch with 0<q_min<=q(V)<=q_max, the clock
r(t)=at+b.X_t is continuous and strictly increasing. Its elapsed inverse
is a family of stopping times up to the localized exit. The ordinary
absolutely continuous inverse rule gives dt/dr=1/q(V) almost everywhere.
The transformed position Y=Ct+DX consequently satisfies Y'=F(V)=U.

Stopped compensator substitution multiplies the original intensity by
1/q(v). The global change of jump variables
z=F_ext(v+w)-F_ext(v) supplies exactly the inverse Jacobian in ACT3.1.
Global bi-Lipschitz bounds imply |w| is comparable to |z|, and the inverse
Jacobian determinant is bounded above and below. Together with the bounded
positive clock factor, these give stable lower and upper bounds for ALL
transformed jumps, including the jump which exits the patch.

No independence or Markov property of the original future coefficient is
used: the old K is evaluated at its actual time-changed predictable history.

## 3. Most fragile step: the transformed small-cutoff drift

The transformed density is generally not even. Jump Itô calculus and change
of truncation give its decomposition with small transformed jumps compensated
and large transformed jumps kept as their actual finite sum. Its drift is

    B^h=(1/q(v)) PV integral 1_(|F_ext(v+w)-F_ext(v)|<=h)
                       [F_ext(v+w)-F_ext(v)]K(w)dw.

Indeed the original linear truncation correction DF_ext(v)w has zero
principal value over every symmetric annulus, since K is even; the original
symmetric-truncation drift itself is zero. This leaves exactly the displayed
expression. No absolute first moment of the large-jump tail is invoked.

Let A_v=DF_ext(v). Global lower distance bounds make every w in either the
actual cutoff region or {|A_v w|<=h} have size O(h). Taylor expansion gives
Delta F=A_v w+O(|w|^2). Therefore the two cutoff regions differ only where

    ||A_v w|-h|<=C h^2.

This is an ellipsoidal annulus of volume O(h^(d+1)), uniformly in the live
velocity. The linear integrand cancels exactly on the symmetric ellipsoid.
The Taylor remainder inside radius Ch integrates to C h^(2-sigma).
The annular linear error has bound

    C h * h^(-d-sigma) * h^(d+1)=C h^(2-sigma).

Multiplication by 1/q(v) preserves the bound. Thus ACT3.2 holds for every
0<sigma<2, including sigma=1. Treating the new density as merely an arbitrary
nonsymmetric stable kernel would not justify this cancellation.

At last-interval length delta and cutoff h=epsilon M delta^(1/sigma), its
integrated drift divided by the escape amplitude M delta^(1/sigma) is at
most C epsilon^(2-sigma)M^(1-sigma)delta^(1/sigma), which tends to zero
for each fixed M. The multidimensional CHX argument uses only the norm
of this drift, the small-jump second-moment bound, and the stable lower
channel. Consequently ICG2's modified escape proof extends to this vector
law with the same positive conditional probability gap.

## 4. Stopping, overshoots and the random initial clock offset

Start at a deterministic original time a and condition on an F_a-measurable
event locating the initial state inside one chosen base/velocity patch.
Conditioning on such an initial event preserves all future characteristic
bounds. Stop at the first patch exit or a fixed physical cap. The new elapsed
clock length is bounded above by q_max times that fixed physical duration.

At the clock endpoint retain the actual transformed velocity overshoot.
Attach independent symmetric stable velocity motion starting at that value
and integrate it to define Y afterward. No extra jump is inserted. The
resulting law on a deterministic longer new-clock interval has the same
uniform stable comparison and cutoff-drift bounds, using the original
transformed law before the stop and the new stable law after it. Its jump
compensator still has an absolutely continuous clock marginal, so there
is no jump at a fixed deterministic new-clock time.

The offset r_start, the affine clock evaluated at the localization start,
is known at new time zero. Thus the field
ell'(r_start+u,y), after the stated clamping, is a random field measurable
at initial time with a deterministic uniform y modulus. Freezing this field
at a deterministic terminal new time and an earlier ballistic center is
legal in the conditional escape proof: all its random parameters are
already in the earlier filtration. The final graph event is measurable
in the terminal left sigma algebra, since position is continuous and
velocity has no deterministic-time jump.

Choose product boxes with a larger spatial regularity ball and clamp the
clock into a compact interval contained in that patch. Defining the field
arbitrarily outside the larger ball makes it globally Borel; no global
Hölder assertion is required there. On the target event and the retained
small excursion, the ballistic center is inside the larger ball, where
the exact original field and its stated modulus are used. The source's
added sentence makes this local-extension convention explicit.

## 5. The transformed normal is normalized only where justified

The covector identity gives

    ell'.(1,U)=ell.(1,V)/q(V),

so the two graph equations are equivalent on the live patch. The original
normal is a unit vector, hence |ell'|>=s_L>0. On a constrained endpoint
with |U|<=B_U, c'=n'.U, and therefore

    |n'|>=s_L/sqrt(1+B_U^2)=kappa.

This does not assert n' is nonzero at arbitrary other base points. In the
escape proof, normalize the raw field at the ballistic center only if its
normal norm is at least kappa/2, and use fixed defaults otherwise. On the
target event with sufficiently small retained position excursion, the
critical modulus and the endpoint lower bound force the center norm to
be at least kappa/2. The defaults consequently cannot be active on that
intersection. The normalized graph error is then at most

    (2/kappa)(B_U+1)H |Y_endpoint-Y_center|^(1/(1+sigma)).

A sufficiently large fixed rare-jump amplitude M beats this error, because
the escape is linear in M and the error grows only as M^(1/(1+sigma)).
The uniform conditional probability gap and upward martingale convergence
exclude the transformed graph at each deterministic new-clock terminal
time on the compact target region. No global unit-normal extension through
zeros of n' is used or needed, and no uniform bound on c' in the clock
variable is required.

## 6. Occupation conversion and countable localization

Integrate the fixed-new-time exclusion over a deterministic clock horizon
and then restrict to the live interval. This gives zero new-clock graph
occupation. Since dr=q(V_t)dt there, the positive lower q bound gives zero
original physical-time graph occupation on the localized interval.

Rational initial physical times, compact base boxes with margins, physical
caps, and a countable family of small velocity neighborhoods cover the
stated open positive-clock patches. At every nonjump time in their interior,
cadlag velocity and continuous position supply an earlier rational starting
time for which one such localization remains live. Jump times have zero
Lebesgue time measure. Thus the countable exhaustion legitimately covers
the claimed physical occupation. Negative-clock patches are treated after
reversing the clock row, as stated.

A random original physical terminal time corresponds to a random new-clock
time. Zero probability at each deterministic NEW terminal time cannot be
substituted at that random time without more work. The source correctly
claims occupation exclusion only after integration and clock conversion;
it does not make the stronger fixed-original-terminal assertion.

ISSUES: no material gap found. The extra transverse critical regularity
and the nondegenerate local clock are explicit hypotheses. This result
does not regularize arbitrary Borel hyperplane fields or resolve the
unrestricted kinetic Hölder problem.
