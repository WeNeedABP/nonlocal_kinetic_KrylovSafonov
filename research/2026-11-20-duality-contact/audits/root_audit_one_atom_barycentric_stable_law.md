# Independent audit of OAC35

20 November 2026. Reviewer: `/root`.
Reviewed exact note `envelope_one_atom_barycentric_stable_center_law.md`,
blob `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`.
**Verdict: NO_GAP_FOUND in the explicitly stated auxiliary global scope.**
This is an independent mathematical reconstruction, not formal verification
and not a resolution of the unrestricted target or its native application.

## 1. Convex geometry and legal active arrays

I checked the penalty derivatives directly. For
`s=sqrt(1+|u|^2)` and `psi=s-log(1+s)`, its tangential and radial
Hessian eigenvalues are respectively `1/(1+s)` and `1/[s(1+s)]`.
Thus it is strictly convex and globally Lipschitz, while its difference
from its linear recession tends to minus infinity. The conjugate has
exactly the open unit ball as its effective domain.

Under the note's GLOBAL `0<=F<=M` hypothesis,
`q*−M<=(q+F)*<=q*` proves the asserted uniform interior normal margin
on each compact center/time set. That margin, not merely a formal
Caratheodory argument, pays attainment and compactness of the genuine
contact arrays. Zero-weight padding stays in the same compact.
The finite convex minorant satisfies `q<=Gamma<=q+F`, so
`0<=K=Gamma−q<=F` exactly.

At a genuine contact the differentiable obstacle fixes every supporting
normal. An active representation then fixes the normal at its mean,
which proves phase C1 regularity of Gamma. Common vertical translations
and the global velocity Hessian bound give the asserted velocity C1,1
bound. Boundedness of K and its semiconvexity give global phase Lipschitz
regularity. The free-flow differentiation uses fixed competitors and
the exact transported penalty, so it applies along finite-jump path
segments without selecting or differentiating a moving contact.

## 2. The stable row and the full-tail cancellation

For a jump moving only atom i, the center mark is `u=theta_i w`.
Changing variables in `|w|^(−d−sigma)dw` gives the power
`theta_i^sigma`, with no further theta multiplier in the center rate.
The sum of at most N powers of weights summing to one gives exactly
the note's lambda_* and Lambda_* in both ranges sigma<=1 and sigma>=1.

The identity O14 follows from the literal candidate gap, and summing it
after pairing retains all original rows and all nonnegative gaps.
For sigma<=1 it would be false to split the two penalty operators into
separate integrals. O18 correctly keeps their combined integrand.

I checked O19--24 using the triangle inequality for s and
`s(z+b)+s(z−b)>=2|b|`. The two leading linear tails cancel for EACH atom
under its own row. The remaining upper bound is logarithmic in |w| and
integrable at infinity for every positive sigma. Jensen and the actual
penalty variance bound control the atom-weighted logarithms by
`log(2+(q(z)+K(z))/c)`. On a compact center region this is the stated
`C_U c[1+log(1+K/c)]` price.

The reverse inequalities give an absolute logarithmic majorant on any
local active-array compact, including weights tending to zero. The
first-order support equality cancels the small-mark linear term of G_i,
leaving a quadratic bound. These facts justify continuity of the full
array gap integral and lower semicontinuity of its minimum cost.

## 3. The compatible row and the actual-law passage

The scalar inequality O25 is valid on both signs of the centered
increment. Its factor one half from the paired generator yields exactly
the curvature coefficient lambda_*/4 and C_eta in O26. The constructed
row has the stated structural positive lower and upper bounds and is
continuous at every fixed nonzero mark. It is explicitly a different
row from the original pulled mixture.

The center cutoff r corresponds to the original cutoff r/theta_i.
I independently split weights at theta_i=r. For larger weights the
omitted term is bounded by `C r^(2−sigma) theta_i^(sigma−1)`;
for smaller weights it is bounded by C theta_i. This gives O27 with
`gamma=min(1,2−sigma)>0`, so no small-weight gap is hidden.

Finite-annulus thinning, the even-row zero drift, stable upper bounds,
and continuity of the full test generator justify the tight
martingale-problem limit used in O8. The monotone truncated contact
cost is lower semicontinuous, and compact minimizing arrays justify
its increase to ell. The note obtains a conditional supermartingale
before applying optional stopping. Its bounded K and source and
integrable increasing cost make it class D. This avoids an unproved
convergence of exit times and retains the true jump-exit value.

## 4. Label records and the precise limitation

The predictable marking O32 has exactly the pulled-mixture proportions.
Since the actual continuous row divided by that mixture is bounded,
jump compensation pays the literal original gap and the candidate
label increments with the constants in O33 and O37. For the squared
label increment `theta_i^2<=theta_i` is the needed inequality.
The selected post-jump mean has the additional term S in O38.
The argument never charges S to the original label budget.

The result is auxiliary: the global nonnegative bounded field, its
global finite-stage regularity, and its source inequality are real
hypotheses. A native expanding source box alone supplies none of their
global versions. Nor does compactness depending on M supply a uniform
native contact compact. The final section correctly retains the
globalization, original-tail, and reselection obligations.

The independently checked conclusion is a full stable center law with
an all-order combined penalty price and paid original candidate work.
It is not a new original law for the selected contact mean and does not
close the communication step.
