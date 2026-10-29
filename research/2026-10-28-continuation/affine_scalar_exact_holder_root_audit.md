# Root reconstruction of the one-affine-argument Holder theorem

Date: 2026-10-28. Auditor: `/root`.
Source read in full: `affine_scalar_exact_holder.md`, blob
`057585e7da4b220762ed0883627d86c75bc4adcd` (ASC).
Verdict: **NO_GAP_FOUND** in the new interface, conditional on the
repository's explicitly cited sharp-failure, classical-realization and
label reductions. This is written mathematical scrutiny, not formal
verification or a claim about arbitrary spacetime coefficients.

The root previously reconstructed NDF and authored XIH, read its full
independent interface audit, and has now read VCF in full, including
the small tube-radius clarification in source
`d2c2767aaffa207150a5a540854c49a80cc118ef`. The scalar autonomous
interface and its independent review were also inspected. The checks
below concern the additional vector-clock and uniform-class obligations.

## 1. The class and the quantifiers

The extra hypothesis is exactly one affine scalar spacetime argument,
`kappa(a t+b dot x,v,w)`. It does not allow an additional independent
time argument when b is nonzero. When b=0, XIH applies. Otherwise a
simultaneous orthogonal rotation of space, velocity and increments and
absorption of |b| into kappa give `k(x1+c t,v,w)`. The balls and
ellipticity constants are unchanged. Different members of a hypothetical
failure sequence may be normalized by different rotations; no common
physical direction has to be retained before this normalization.

Under a kinetic dilation the ratio of time to position scaling is 1/r,
independent of the fractional order. This verifies ASC1.3. One must
allow the new c to diverge. The two subsequences treated in ASC cover
all possibilities. Constants in a contradiction for a finite limiting
c may depend on that c, because the proof only needs a positive
contradiction for that subsequence. Excluding every failure sequence,
including the divergent case, is what gives a structural estimate
uniform over the original a and b. A numerical exponent does not follow.

## 2. Original coefficients and the actual limiting law

The global extension is a function of Y=x1+c t and v. The image of the
needed original equation region in (Y,v) is where its Borel
representative is retained; outside it one may use the fixed baseline.
There is no need to preserve the original coefficient at phase bases
where the stopped classical equation is never used. Equation/source
null sets are paid by the finite-interlacing phase density, not by a
repair depending separately on t and x. Replacing small increments and
subtracting the fixed even J preserve the affine class.

The XIH marked-channel construction supplies residual raw laws
converging to each Q_alpha. A diagonal of THESE laws can approximate
the final LSP law Q in the weak topology on tagged path space. This
does not identify Q's coefficient as affine or assert that Q is Markov.
Both properties are used only for the raw laws, while actual stable
characteristics and label visibility are supplied by the previously
audited limiting construction. Replacing V by -V changes the backward
transport sign without changing the permitted affine coefficient class.

At t0, full tagged phase support gives positive mass for both tags in
the same small box. One can choose all box faces to have zero limiting
state mass. The absence of fixed-time velocity jumps then makes state
evaluation and this restriction continuous almost surely. The event is
measurable at the restart time; it is not a conditioning on a future
survival event. The raw future Markov families are therefore preserved.

## 3. Finite c: exact arrival measures, rather than dominated measures

The velocity ball may be centered at `(1-c)e1` however large this finite
center is. The actual support theorem permits this choice at the fixed
restart time, and only positive mass is needed. In this ball the clock
speed c+v1 is bounded above and below. The derivative of

    F(v)=(1/(c+v1),v_perp/(c+v1))

is invertible, with the explicit inverse recorded in ASC. On a compact
subball the required derivative bounds are uniform along c_n to c.
Predictable time substitution divides the ORIGINAL jump compensator
by c_n+v1; increment evenness and positive stable lower bounds survive.
Its dependence is only on the clock plane and velocity, so VCF's
common velocity continuation is legitimate.

For a fixed plane the unrestricted hit does not depend on the chosen
killing radius. Fubini can thus choose one radius avoiding atoms of
the prefix maximum for almost every plane under both tagged sublaws.
The values of Y at velocity jumps form a countable set for every path;
another Fubini step removes almost every potential endpoint jump.

The false-survival check is substantive. A surviving approximating
prefix has a clock derivative uniformly bounded between m and M.
Uniform convergence of integrated positions forces the limiting prefix
to have the same two-sided increment bounds and to reach the same
plane. It is consequently its first hit. Skorokhod convergence keeps
the limiting velocities in the closed ball on this prefix. With the
endpoint jump excluded, failure to remain in the open ball would force
the prefix maximum to equal the selected radius. That event was removed.
Conversely a strictly surviving limiting prefix has a strict velocity
margin and a transversal clock crossing, giving convergence of its
arrival time, transverse position and survival indicator. A deterministic
terminal buffer covers every surviving arrival. No general first-hit
or first-exit continuity theorem is being silently invoked.

Thus the exact killed tagged arrival measures converge at almost every
plane. VCF's polynomially integrable Fourier majorant passes to their
limits and gives smooth densities in the FULL arrival vector (time and
transverse position). An upper domination bound alone would not give
this conclusion.

## 4. Visibility and support on the same arrival plane

The limiting actual paths, prior to killing, have a bi-Lipschitz
time-to-plane map. Ordinary one-dimensional substitution transfers the
dt-times-law visibility identity to dy-times-law. This only claims
visibility for almost every plane, which is exactly what the preceding
limit argument supplies. It does not evaluate an exceptional trace at
a preselected stopping time.

The vector support assertion also uses all d velocity coordinates.
For a fixed positive clock length, the arrival map obtained by keeping
an interior velocity is U0+l F(v), a local diffeomorphism. A small
common starting box and a short initial transition leave a common
open ball in the reachable arrival vectors. For an arbitrarily small
open target within this ball the transition may be chosen sufficiently
short and the actual velocity tube sufficiently thin. The finite-jump
tube lemma, valid for any predictable stable law, pays a positive
conditional probability while remaining inside the killing ball.
Uniformity on compact smaller starting boxes, or integration of the
positive conditional probability, gives positive mass for either tag.
This is full support on the same open arrival ball, not just nonzero
total mass or separate supports. Continuous mutually singular tagged
densities cannot both have that property.

## 5. Divergent c and the fixed-time confined law

For either sign of large c, the clock z=t+X1/c is increasing on the
fixed velocity ball. Its velocity kernel factor c/(c+v1) stays between
2/3 and 2. The additive vector F_c in VCF3 has a uniformly invertible
Jacobian and bounded Hessian, so the Fourier estimates are independent
of c. Starting clock offsets tend uniformly to zero on the compact
initial box.

On a surviving prefix, the inverse clock time differs from z by
O(1/|c|); positions then differ from their values at z by the same
order with the fixed velocity bound. Generic-radius selection, the
Skorokhod prefix-supremum property at deterministic continuity times,
and the same false-survival check identify the limit as exactly
`1_{sup_(t0<=r<=z)|V_r|<R}` times the tagged fixed-time position law.
Choosing the radius by Fubini only needs this conclusion for almost
every z. It does not require convergence of exit times. The confined
law inherits label visibility by restriction and has smooth spatial
density by the uniform Fourier estimate. Actual thin tubes to a
common open position ball pay the needed overlap, giving the second
contradiction.

Both cases close the stated proper-class theorem. In d=1 it includes
all autonomous kernels, with time-dependent solutions allowed. In
higher dimensions it allows one affine spacetime argument. Arbitrary
independent dependence on all t and x remains unresolved.
