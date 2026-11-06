# Independent audit of quantitative time-dependent monotone overlap

Date: 2026-11-05. Reviewer: /root/native_overlap.

CANDIDATE_VERSION:
\`../notes/root_time_dependent_monotone_overlap.md\`,
Git blob \`81dc97abe0ed01f21a1f1b5b7e54acbaff241b48\`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Complete written reconstruction by a separate agent. The Gaussian
covariance, Fourier estimate, random measure passage, monotone
pushforward estimate, and proximal receiver constants were checked
from the displayed definitions. This is not formal verification.

VERDICT: **NO_GAP_FOUND in the stated deterministic time-dependent
scalar proper class.**

The audit does not establish overlap for an x-dependent native
selector or resolve the target.

## 1. The Gaussian coordinate and all covariance cases

With \`h_t=min(t/a,1)\`, \`Z=B_a\`, and \`R_t=B_t-h_t Z\`,
the covariance of each R_t with Z is zero. Joint Gaussianity makes
the full continuous residual path independent of Z. This remains
true for every a chosen later from the family constants.

For t<a,

    U_t=R_t/h_t=a B_t/t-B_a,
    Var(U_t)=a^2/t-a.

For 0<s<t<=a, subtraction gives
\`Var(U_t-U_s)=a^2(1/s-1/t)\`. This is at least t-s because
\`a^2/(st)>=1\`. For s<a<t, the bridge piece and post-a Brownian
piece are independent, so the variance is
\`a^2/s-a+t-a\`. Its difference from t-s is
\`(a-s)^2/s>=0\`. For a<=s<t it is exactly t-s. Endpoint cases agree
by continuity. Thus TMO2 holds uniformly in a, including as the
chosen a becomes small.

The singular behavior of U_t near zero is harmless here. The
derivative measure has total mass at most 2GT; Fourier interchanges
at any fixed frequency are therefore finite, and the integrated
variance estimate below is integrable at the time diagonal.

## 2. Stieltjes derivative and Fourier second moment

For bounded g, its positive deterministic Stieltjes kernel mu_t has
mass at most 2G. Its pushforward under

    y -> (y-c-R_t)/h_t

is exactly the derivative in z of
\`g(t,c+R_t+h_t z)\`. There is no omitted Jacobian multiplier:
when mu_t=dy the pushforward is h_t dz. Integrating the Stieltjes
increment formula on (u,v] proves TMO4 by Tonelli.

Expanding the square of the Fourier transform gives a deterministic
phase of modulus one times

    exp[-xi^2 Var(U_t-U_s)/2].

The kernel mu_t may depend arbitrarily and measurably on time, but
is deterministic and therefore independent of this Gaussian phase.
Bounding the two masses by 2G and using the covariance estimate
gives TMO5.

For the stated Fourier convention,

    integral_R exp[-xi^2 r/2] dxi=sqrt(2pi) r^(-1/2),

and

    integral_0^T integral_0^T |t-s|^(-1/2) dsdt
       =(8/3)T^(3/2).

After the Plancherel factor (2pi)^(-1), the resulting constant is
\`(16/3)sqrt(2/pi)\`, which is below the chosen C_*=16. Thus the
displayed upper constant is valid.

Finite expected Fourier L2 norm makes that norm finite almost
surely. A finite measure with square-integrable Fourier transform
has an L2 density, by Plancherel or Gaussian mollification followed
by weak L2 compactness. Hence the RANDOM derivative measure itself
is absolutely continuous almost surely. This avoids the invalid
inference from absolute continuity of its expectation alone.

Right continuity of A_R follows by dominated convergence from the
right continuity and boundedness of g(t,.). Its Stieltjes derivative
therefore identifies A_R up to its constant, and the L2 derivative
gives local absolute continuity of A_R. Clamping the center argument
and localizing to bounded residual paths and bounded z intervals
correctly extends that statement to uniform local bounds on g.

## 3. Qualitative domination without strict increase

Under the two unbounded limits in TMO7, subtract the integrable
value at z=0. For z increasing to plus infinity, the resulting
integrands are nonnegative, increase, and tend to infinity for
almost every positive time. Monotone convergence yields the
positive infinite limit of A_R; the negative side is identical.

Thus A_R is a continuous nondecreasing surjection. It can have
plateaus. Local absolute continuity implies the null-set property
for A_R itself. Consequently a positive-measure Borel set in its
range cannot have a null inverse image. The everywhere positive
Gaussian density then assigns it positive conditional probability.

This proves Lebesgue << endpoint law. It does not assert the reverse
absolute continuity, and it permits atoms or other singular mass.
The absolutely continuous part of the endpoint law has a density
positive almost everywhere: otherwise remove a supporting null
set of its singular part from a positive-measure zero-density set
to contradict Lebesgue << law. The qualitative common-component
conclusion follows.

## 4. Uniform range, good residual event, and image losses

The order of choices in Section 4 has no circular dependence.
C_0, C_in, M determine Z_* and R_* first; the local bound G on that
range is then fixed; only then is a chosen. On the good residual
event and |z|<=Z_*, all original center arguments lie inside
[-R_*,R_*], so the clamped and original maps agree there.

At z=Z_*, the tail arguments are at least C_0, while the prefix
integral is bounded below by -aG. The negative endpoint is symmetric.
The two separate inequalities
\`a<=T/4\` and \`a<=TV/(4G)\` imply

    (T-a)V-aG>=TV/2=X+J,

so TMO11 covers the entire target interval [-J,J].

Also \`sup|R|<=2sup|B|\`. Doob's L2 inequality gives the stated
probability bound 16T/M^2=1/4. Markov's inequality with
\`L_2=8 C_*G^2T^(3/2)\` discards at most another 1/8. Thus the good
event has probability at least 5/8, and using p_good=1/2 is safe.

For a good residual path, the area formula gives

    |A_R({D_R>K_*} intersect [-Z_*,Z_*])|
       <=integral_(D_R>K_*) D_R dz
       <=||D_R||_2^2/K_*<=J/4.

Images of the set D_R=0 have zero measure by the area formula, and
images of the null nondifferentiability set have zero measure by
absolute continuity. Except for these image sets and countably
many plateau values, almost every target point has a unique
regular preimage with 0<D_R<=K_*. The pushforward of Gaussian mass
from this good preimage set has density at least m_*/K_*.

This can also be phrased entirely as a good pushforward submeasure,
so it does not require asserting an absolutely continuous inverse
for a noninjective map. Jointly measurable density versions of that
submeasure give the measurable bad-image sets used in TMO12--13.

The contribution from |z|<=Z_* is a genuine submeasure of the
conditional ORIGINAL endpoint law, because original and clamped
maps agree there on the good residual event. Averaging therefore
bounds the density of the absolutely continuous part of the actual
law from below. For each selector the expected bad-image measure is
at most J/4. The two-selector estimate then has exactly the stated
constant:

    (m_*/K_*)[2J(1/2)-J/4-J/4]
       =m_* J/(2K_*)>0.

No equality of the two selector-dependent good events is required.

## 5. Receiver L1 bounds and proximal selection constants

Nonnegativity and a finite L1 bound on [-R,R] give a finite competitor
in [-1,1] of height at most K and competitors in each of
[2V,2V+1] and [-2V-1,-2V] of height at most K. The assumed
R>=max(1,2V+1) contains these intervals. Harmless strict enlargement
of K removes any attainment issue for an averaged bound.

The objective psi_t(v)+b(v-c)^2 is lower semicontinuous, coercive,
and finite somewhere. Comparing a minimizer with the central
competitor gives

    |v-c|<=sqrt(K/b)+|c|+1,

which is TMO15. It bounds all minimizers uniformly on each compact
center range. The two minimizing inequalities give monotonicity of
the entire graph; a measurable extreme selection is available.
A right-continuous selection changes other choices only on the
countable ambiguity set at each fixed time. Positive-time Gaussian
center marginals do not charge that set in ordinary-time occupation.

For c>=C_0 and a hypothetical v<=V, the objective is at least
b(c-V)^2. Because C_0>=2V+2, the positive competitor has cost at
most K+b(c-2V)^2. Their difference is

    b(2cV-3V^2)-K,

which is strictly positive for the displayed
\`C_0=2V+2+(K+1)/(bV)\`. Here V>0 because J>0. The negative side
is symmetric. Therefore TMO9 and the required finite local bound
G follow with constants uniform in time and in the admitted
profiles.

The stated receiver premise is required at almost every time for
these spatially independent profiles. A selected CML fiber at one
good time does not supply that premise, and the candidate does
not claim otherwise.

## 6. Native feedback limitation

The second-moment calculation requires deterministic Stieltjes
kernels mu_t, or at least kernels independent of the residual
Gaussian coordinates with the appropriate conditional structure.
For g(t,X^z_t,c), the path X^z depends on the Gaussian perturbation
parameter and residual. The kernels then cannot be removed from
the Gaussian expectation in TMO5. Pointwise monotonicity in c is
not enough to restore that estimate.

PWS supplies an actual quadratic-prox spatial-feedback obstruction
to a generic version without the full native source premise.
TMO preserves this distinction and proves neither the native
feedback estimate nor a family-limit replacement for it.

ISSUES: no material gap found in the reviewed proper-class proof.

