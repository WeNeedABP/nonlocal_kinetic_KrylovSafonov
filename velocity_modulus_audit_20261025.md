# Whole audit of the velocity-modulus interpolation reduction

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `velocity_modulus_interpolation_20261025.md`, Git blob
`5ac0e9e16884740a83678312b98953d597b4e08d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned LLM reviewer, continuing
in a review context after audits of two other auxiliary packets. The parent
provided the frozen version and requested this complete audit without a
candidate verdict. I read the full VM25 packet and rechecked its actual
source hash. Earlier in this same review session I read `SUMMARY.md` first,
the complete research procedure, and the checkpoint with the verbatim exact
target. I revisited the relevant current index entries, re-read SK2--SK3
and the necessary CB7 sections, and independently reconstructed the stable
estimates, localization, rectangle and absorption. No child audit or formal
verification is claimed. Preliminary findings were communicated to the
parent and author; neither supplied an argument used to fill a gap.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete VM25.1--VM25.4, in every dimension,
for the stated local C1(t,x)/C2(v) classical domain with compact-continuous
derivatives, bounded measurable exterior velocities, and essential source
and solution norms. The conclusion is an interpolation implication given
a finite uniform velocity C^beta seminorm on the larger region. This audit
does not prove a structural bound on that seminorm, a rough limiting-process
theorem, or the unrestricted target Holder estimate.

VERDICT: **NO_GAP_FOUND**.

ISSUES: No material issue found. The following reconstruction makes explicit
the time margin, fixed-b a priori finiteness, own-exit convention and order
of limits on which the written argument relies. Those conditions are met
by the candidate; no source change is required.

## Time geometry and finite initial seminorms

Throughout, 1/2<=r<R<=3/4, b in [-1/4,0), and ell=R-r. The closures
of all Q_r^b lie in the compact region

    [-3/4,b] times closed B_(3/4) times closed B_(3/4),

which is strictly inside the classical domain. In particular the omitted
lower time face t=-r is not an actual regularity boundary. For each fixed
b, the continuous local x and v derivatives are bounded on this compact
set. Since the balls are convex, a mean-value bound along line segments
therefore makes X_(3/4) and V_(3/4) finite, including arbitrarily close
spatial or velocity pairs. No uniform derivative bound as b increases
to zero is asserted or needed.

The time nesting in the characteristic step is also valid. If t>-r and
h<=c ell with c<=1, then

    t-h > -r-c(R-r) >= -R.

The full stopped interval [t-h,t] therefore lies in (-R,b]. This verifies
that every use of X_R and V_R is at one of their allowed times, even when
t is arbitrarily close to -r. The choice b>=-1/4 simply keeps all the
nested time regions nonempty. Uniformity of the final estimates does not
depend on this particular upper-endpoint lower bound.

## Actual law, essential norms and the stopped comparison

The source files checked for this interface were:

- `same_kernel_coupling_bridge.md`, blob
  `8534bd3914824215dbe715243d7f41e839c21089`, especially SK2--SK3.
- `conditional_holder_bridge.md`, blob
  `2cd23572809bca17986841017590f6810fba2d10`, CB7's specified classical
  domain, explicit cutoff construction and essential-norm clipping argument.

Both hashes were checked against the current bytes. The use here is of
the actual-kernel SK comparison, not of CB7's unrelated extremal-selector
or projected-occupation premise.

Interior continuity makes |f|<=M pointwise at every comparison point.
Clipping the exterior values into [-M,M] leaves the interior values and
derivatives unchanged. By Fubini the collision integral changes only at
a joint-null set of bases: for almost every (t,x), the exceptional receiving
velocities have zero measure, and their separation from a compact interior
base velocity makes the altered tail absolutely integrable. Borel repair,
even symmetrization and clipping of the coefficient likewise preserve the
operator at almost every base. These operations are not being asserted to
preserve the equation at every exceptional base.

With 0<=chi<=1, chi=1 on B_(7/8), and support strictly in B1, G=chi f
is bounded by M and all its nonzero velocity values belong to the classical
region. At bases in B_(3/4), G=f and TG=Tf. The difference of the two
collision operators is a separated velocity tail, bounded by C Lambda M.
Replacing the actual coefficient by lambda only on |w|<delta costs at most

    C (Lambda-lambda) ||D_v^2 G||_(compact) delta^(2-sigma),

using evenness and the quadratic centered-difference bound. The displayed
C Lambda variant in VM25 is a valid upper bound. For fixed b and comparison
geometry the derivative bound is finite, and this error tends to zero.

For each fixed delta the backward law is explicitly constructible using
a full lambda-stable additive velocity process, independent finite proposals
with intensity (Lambda-lambda)1_(|w|>=delta)nu(dw)dt, and acceptance ratio
(k_delta-lambda)/(Lambda-lambda). The zero residual case Lambda=lambda
needs no proposals. Between them the backward spatial drift is -V.
Acceptance may depend on every current state coordinate; no coefficient
continuity is used.

The qualitative occupation absolute continuity needed to discard the
exceptional set can also be checked directly. The additive kinetic endpoint
characteristic exponent over any fixed positive duration h has the form

    lambda c_(d,sigma) integral_0^h |eta +/- (h-r)xi|^sigma dr.

On the unit sphere in (xi,eta) this continuous expression has a positive
minimum: a nonzero affine function cannot vanish for almost every r in a
nontrivial interval. Homogeneity then gives an integrable characteristic
function and an endpoint density. Condition on the complete independent
finite proposal configuration up to h, including marks. Its last proposed
time q is almost surely strictly below h. The state at q depends only on
the additive path through q; subsequent additive increments are independent
and have a positive-duration kinetic density. Mixing over the past and the
proposal configuration proves endpoint absolute continuity for the full
cutoff law from every deterministic start. Using the last accepted time
instead would not justify this independence; VM25 correctly uses the last
proposed time.

Tonelli gives joint spacetime occupation absolute continuity. Stopped
occupation before the marginal's own exit is dominated by the full
occupation, so it also avoids all the exceptional bases for Lebesgue-a.e.
elapsed time, from every deterministic start. A possible exceptional
starting point contributes no time atom to the source integral.

Choose smooth outer time and x cutoffs equal to one on the compact stopped
geometry. For fixed b their supports fit strictly inside (-1,0) and B1;
velocity jumps do not change x. The resulting bounded classical test has
no exterior regularity difficulty. Its stopped jump formula up to
zeta=h wedge tau gives the claimed comparison with (H_0+e_delta)h. This
uses one actual marginal law and its own exit only. No joint coupling
filtration, nonadapted stopping time, or exit conditioning is involved.

## Uniform exit and moment estimates reconstructed

Let N_s=V_s-v for the globally admissible cutoff extension. For a threshold
rho>0 split velocity jumps at a fixed multiple of rho. The expected count
of larger jumps up to time h is at most C Lambda h rho^(-sigma). The
remaining compensated jump martingale has quadratic expectation at most
C Lambda h rho^(2-sigma). The Doob maximal estimate gives the same bound
C Lambda h rho^(-sigma) for a displacement of order rho. Symmetry cancels
all finite-annulus drift terms when the compensation threshold is changed.
This remains true for sigma<=1; no first moment of the far tail is used.
Hence, with structural constants,

    P(sup_(s<=h)|N_s|>=rho) <= min(1,C h rho^(-sigma)).

Tail integration gives

    E sup_(s<=h)|N_s|^p <= C_p h^(p/sigma),  0<p<sigma,

uniformly in delta, the coefficient and the starting point. This supplies
all maximal/moment assertions needed in VM25 without an external theorem.

At a starting point with spatial and velocity margins at least ell/2,
before the first velocity exit one has |V_s|<=R and thus
|X_s-x|<=Rh. If c is fixed sufficiently small in h<=c ell, the spatial
boundary cannot be reached before velocity exit. Such a velocity exit
requires |N|>=ell/2, so the preceding tail bound gives exactly VM25.4,
with an allowed structural multiplicative constant. Exit overshoots are
retained and charged to the same event.

For the unrestricted extended law,

    X_h-x+hv = -integral_0^h N_s ds.

Therefore its alpha moment is at most
h^alpha E sup |N_s|^alpha <= C h^(alpha+alpha/sigma).
Both beta and alpha are strictly below sigma, and
alpha+alpha/sigma=beta/sigma. The velocity beta moment has the same
power h^(beta/sigma).

On {tau>h}, both actual endpoint coordinates lie in B_R, and the reference
point (x-hv,v) does too. At time t-h>-R, use X_R and V_R by separating
one spatial change and one velocity change. Restricting the two moment
expectations to survival can only decrease them. On {tau<=h}, the stopped
G value and deterministic reference f value each have modulus at most M,
so the difference costs at most 2M. Thus the stopped comparison yields
VM25.5 with an additional e_delta h. Every other bound is uniform in delta,
so letting delta decrease removes that term for the fixed original test,
pair, duration and compact region. No convergence of sample paths, kernels
or endpoint distributions is required.

## Most fragile interpolation step reconstructed: rectangle and absorption

Take x,x+a and v in B_r. With h=epsilon |a|^(sigma/(1+sigma)) and
w=a/h, one has

    |w|=epsilon^(-1)|a|^(1/(1+sigma)),
    x+a-h(v+w)=x-hv.

When |w|<=ell/4, the shifted velocity remains at distance at least
3ell/4 from the boundary of B_R. The two starting x coordinates have
margin at least ell. Taking h<=c ell also places their deterministic
reference x coordinates in B_R, and the time-margin check above places
t-h in (-R,b]. Thus both characteristic comparisons and both velocity
comparisons in the exact four-term rectangle use permitted points.

The two velocity changes cost 2V_R epsilon^(-beta)|a|^alpha. Each
characteristic estimate gives

    C(V_R+X_R) epsilon^(beta/sigma)|a|^alpha
      + C epsilon(M+H)(1+ell^(-sigma))
          |a|^(sigma/(1+sigma)).

After division by |a|^alpha, the last power is
|a|^((sigma-beta)/(1+sigma))<=1 for |a|<=1 because beta<sigma.
This gives VM25.6 with its exact exponents and no hidden spatial-modulus
assumption other than the finite a priori X_R used in the absorption.

The stated threshold

    min(1,(epsilon ell/4)^(1+sigma),
          (c ell/epsilon)^((1+sigma)/sigma))

ensures both restrictions. For larger separations the boundedness bound
2M a_threshold^(-alpha) has ell powers beta and beta/sigma, in addition
to a constant. Both exponents are less than 1 under the stated beta range.
The source-exit term has ell exponent sigma. Therefore all are bounded
by the deliberately larger power ell^(-(2+sigma)), with epsilon-dependent
constants. This treatment also covers pairs with |a|>1, since the
threshold is at most one.

Choose epsilon once so C epsilon^(beta/sigma)<=theta. The result is

    X_r <= theta X_R + C_theta V_R
                  + C_theta ell^(-(2+sigma))(M+H).

All constants remain independent of b. For
r_n=3/4-2^(-n-2), the gap r_(n+1)-r_n is exactly 2^(-n-3).
Iterating N times gives a remainder theta^N X_(r_N). For the fixed b
this tends to zero because X_(r_N)<=X_(3/4)<infinity, as established
before any uniform estimate was attempted. The error series has ratio
theta 2^(2+sigma), which is less than 1/2 under the specified choice
theta<2^(-(3+sigma)). Also V_(r_N)<=V_(3/4)<=mathcal V_beta.
This proves VM25.8 without assuming the desired spatial estimate.

Only after this absorption is completed does b increase to zero. For any
fixed t<0, some b<0 contains it; the same bound applies there. The
possibly unbounded derivative norms as b approaches zero have already
disappeared with e_delta and with the theta^N remainder. This order of
limits is valid and essential to the claimed uniform constant.

## Time modulus and joint norm

The identical nesting argument starting at radius 5/8 gives a spatial
seminorm bound on that larger region, with constants depending only on
the same structural data. To compare t>s in (-1/2,0), choose the
characteristic estimate with inner radius 1/2 and outer radius 5/8.
For h=t-s below a fixed small margin, its deterministic reference point
x-hv stays inside B_(5/8). The previous bound then gives

    |f(t,x,v)-f(s,x,v)|
      <= C(M+H+mathcal V_beta)(h^(beta/sigma)+h^alpha+h).

Here s>-1/2 ensures there is also no lower time-boundary issue. Since
beta/sigma>alpha and 1>alpha, the right side is bounded by the desired
constant times h^alpha for 0<h<=1. Larger time differences use 2M.
The given velocity beta estimate implies an alpha estimate locally,
and the spatial estimate has exponent alpha. Applying a three-coordinate
triangle inequality at intermediate points in the same product region
proves the full Euclidean C^alpha seminorm; the supremum part is bounded
by M. No argument is dimension-specific.

## Dependency and target scope

The actual-process and essential-norm interfaces used from SK2--SK3 and
CB7 were reconstructed above, including the finite residual construction,
last-proposal independence, own-exit domination, cutoff test and fixed-test
limit. No result from a projected-occupation or coupling-contraction
hypothesis is used. The elementary stable upper estimates use only
increment evenness and the upper ellipticity bound.

The required velocity seminorm is a uniform supremum over the indicated
t,x and velocity pairs. An averaged estimate, convergence along typical
paths, or the earlier first-phase-capture bound is not that premise.
VM25 correctly proves only that supplying this uniform velocity estimate
would produce the joint estimate. It supplies no structural estimate for
mathcal V_beta itself, and the unrestricted target remains unresolved.
