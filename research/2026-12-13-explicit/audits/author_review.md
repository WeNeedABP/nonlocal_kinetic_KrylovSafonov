# Review record for explicit sufficient conditions

## What was verified

The [paper with the chart](../proof/explicit.pdf) combines three
manuscripts in the order below, each with its own numbering. This
record separates the verdicts on the specific source versions from
the resulting claims. The reviewers were AI agents in the same
session. These are written mathematical reviews. No formal proof
checker or external human referee certified the results.

The [packet](../audit_packet.md) contains the exact target and initial
source identifiers. The [pairing addendum](../proof/pairing.tex) and
its [calculation](../code/verify_pairing.py) were frozen separately
after that packet. All claims refer to the interior classical
convention of [O, §1](../../2026-12-13-characterization/proof/overlap.tex).
In particular the usual continuous first time and spatial derivatives
and two continuous velocity derivatives locally suffice. Merely assuming
existence of pointwise principal values without the classical regularity
is outside the review. The proofs use essential data bounds, the full
exterior, increment evenness at the sender and the Euclidean norm.
No constants may depend on the individual rule or solution.

## Part I

[Covariance proof](../proof/covariance.tex), Git blob
`ad71c79f6a7d9f51d3033fca6318699820d52a4b`.
The [whole-proof](covariance_full.md), [arithmetic](covariance_scalar.md)
and [stress](covariance_stress.md) readings all found **GAP_FOUND** in
the original version and **NO_GAP_FOUND** in the revised one.

The [first draft](../versions/covariance_v1.tex), blob
`713a54ebb319509a93fb8e8014cd27774953f122`,
and its [packet](../versions/audit_packet_v1.md), blob
`036c32a13c9e85aee56da83361721b0c18a1e736`,
are retained for comparison. The first invalid inference is in the
early-time part of the Fourier source estimate in §5. The split at
$r^{\sigma/2}$ leaves a power $\sigma(N+3/2)-d(p+1)$, possibly negative
by more than the available exponent. The corrected split at $r^\sigma$
retains $r^\sigma/t\le1$ in the upper region and gives
$(2N+1)\sigma-d(p+1)>0$ in the lower one. This repairs projection and
the conclusions using it. The argument before §5 is unaffected.

At a maximizing covariance the determinant is constant under shear,
so the transport derivative drops out. Varying the velocity entry
instead gives the Gamma comparison. At large proposal caps this
controls $r_v$ but could in principle miss concentration in position.
The one-sided shear estimate is integrated backwards. The resulting
$n$ separated frequency regions cost order $n$ while one broad Gaussian
allows only $O(n^{2k})$. Choose $n$ before passing to the sequence limit.
This verifies the uniformity step for fixed $k<1/[4(1+s)]$.
The strict scalar bound holds at the limiting $k$, hence also just
below it. Equality in $2s(R-1)\le1$ is included.

## Stronger dimension-free estimate

[Pairing proof](../proof/pairing.tex), Git blob
`68effa225ebdb986dab1d1876d67c7fbceef3fa4`,
and [verifier](../code/verify_pairing.py), blob
`fdc23f9e5a5b131543c158c281952738aa06b741`.
See the [whole-proof](pairing_full.md) and [stress](pairing_stress.md)
reviews of the addendum. Both report **NO_GAP_FOUND** using Part I.

The translation exchange is performed on the same positive smoothed
function $m$ at both endpoints. No receiver symmetry of the multiplier
is used. Cauchy–Schwarz yields $\sqrt{1-H^2}$ for the absolute difference
and the tangent gives $4P\le 2H-H^2$. For $c=6/5$ the lower bound
$A\ge7/10>1/c^2$ permits replacing $a$ by $c$ in the large-mark cost.
If $\delta(y)=(1+y)^{-k}-H(y)$, the potential loss from the negative
$\delta(4y)$ term is charged to the original integrated tangent. Its
remaining contribution combines with the positive $\delta(y)$ term to give

$$
 (2c-2)\int_0^T\delta\,d\nu-\frac{c4^s}{2}\int_0^{4T}\delta\,d\nu\le0.
$$

Both signs and both cutoffs matter. The new strict scalar comparison
implies dissipation for $R-1\le(4-s)/(6s)$. The rest of the proof
uses the revised version of Part I, with unchanged strict growth
exponent and restriction to a fixed tuple.

## Reproducibility

From the dated research directory, run the following with Python 3.8+
using only the standard library.

~~~sh
python3 -B code/verify_scalar.py
python3 -B code/independent_scalar.py
python3 -B code/verify_pairing.py
python3 -B code/independent_pairing.py
~~~

The independent implementations are preserved as written. Their
docstrings refer to the original working paths. Each calculation
uses exact fractions. In both rows the transformed coefficients of
degrees 1 through 100 are positive and the constant term vanishes.

| Test | Direct degree | Newton differences | Independent multiplication |
| --- | ---: | --- | --- |
| Part I | 80 | [Output](../code/scalar_result.txt) | [Output](../code/independent_result.txt) |
| Addendum | 84 | [Output](../code/pairing_result.txt) | [Output](../code/independent_pairing_result.txt) |

The two methods have identical coefficient digests within each row.
The claims do not rely on a finite grid of sampled orders. The
[Gaussian projection note](../notes/strong_ratio.md) and
[preliminary moment calculation](../notes/scalar_opt.md) are
exploratory material outside these verdicts. The particular rotation
bound needed for the theorem is proved in Part I.

## Part II

[Directional entropy proof](../proof/directional.tex), Git blob
`7cd2df06801c74e9c5bf5323f1379fde931e310d`.
[Whole-proof](directional_full.md) and [stress](directional_stress.md)
reviews report **NO_GAP_FOUND**. Links in the first report have been
adjusted for its new folder. The [earlier version of the argument](../proof/large_order.md),
blob `777ff384fc4d4368b3be7ab49a45531af9143571`,
gives $1-s\le1/(16dR)$ and has [separate](upper_review.md)
[reviews](upper_stress.md). Their conclusions are specific to that version.

The change of variables in the entropy comparison in §5 is for almost
every clock $u$. At the null endpoint $u=0$ keep the initial Gaussian
term separately. One can substitute in the full two-variable integral,
finite at a fixed proposal rate, before absorbing the coefficient.
For one fixed tuple, take $q>1$ sufficiently close to one for every
constraint including $pd(1-1/q)<2$. In (9) the margin after rounding is
at least $0.21(R-1)+0.07>0$. Thus equality in $5d(2R-1)(1-s)\le1$
still gives strict absorption. The final $L^q$ frequency gain has
exponent $(q-1)^2/q^2>0$, however small. In both parts, the selected
broad flight gives positive mass on each fixed set of positive measure
in the observation band. This is used after obtaining strong compactness.

## Returning to the original question

The required direction of [O, Theorem 1](../../2026-12-13-characterization/proof/overlap.tex)
uses starts at rest a unit distance apart with a common deterministic
rule. The observation records the uniform time as well as position.
The annular proposal restriction is internal to that reduction. The
resulting PDE estimate is uniform over the full measurable class.
[Openness](../../2026-12-13-thresholds/proof/thresholds.tex) implies
the actual critical ratio is strictly larger than the explicit bound.
For the intersection use $x=R-3/2>0$. The two sufficient intervals
meet exactly when $30dx(1+x)\le 2+3x$, which holds in particular
at $x=1/(15d)$. Neither sharpness of the bound nor connectedness of
the set of failing orders follows.

To rebuild the combined paper, run pdfLaTeX twice on each of
covariance.tex, pairing.tex, directional.tex and then explicit.tex
from the proof directory. The chart and elementary consequences are
in the combined introduction. The source hashes and separate PDF
hashes are in the [index](../SOURCE_INDEX.md).
