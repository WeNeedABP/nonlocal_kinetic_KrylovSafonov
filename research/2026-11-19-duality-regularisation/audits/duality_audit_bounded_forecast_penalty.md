# Independent audit: bounded forecast penalty and full receiving gap

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/mollification_bounded_forecast_penalty.md`,
Git blob `93fb2b9698fe9fad00468b372387195b72d4a11d`.

Result: **NO_GAP_FOUND in the bounded-penalty source lemma and its
declared stopped-law scope.** The low-height/contact restriction is
essential. No global attainment or relative-cohort conclusion has
been inferred from the bounded penalty.

## 1. Penalty and contact confinement

The radial and tangential eigenvalues of the Hessian of
`Phi(z)=1-exp(-|z|^2)` have absolute value at most two. Together with
`0<=Phi<=1`, this gives exactly
`|delta_w^2 Phi|<=2 min(|w|^2,1)`. Scaling and radial integration
give (B2), with both endpoint denominators and the full stable tail.

A minimizing sequence below `bc_*` has velocity in the fixed ball
`|v-v0|<R/2`; its quadratic output cost also bounds the contact
forecast coordinate. Compactness and classical continuity therefore
give attainment at every such low point. The strict inequality remains
strict at the minimizer because its objective is the given value
below the threshold. Inverting the explicit penalty gives (B5).

The output semiconcavity and square-root metric inequalities use
almost-minimizers and do not require global attainment. On compact
subsets of the low strip, contacts are uniformly compact and the
classical time derivative is uniformly bounded on the relevant set.
This gives the local time-Lipschitz regularity asserted in the source.

## 2. Full literal gaps and widened reserve

The simultaneous contact shift `(a*,v*) -> (a*+cw,v*+w)` keeps the
original receiving position fixed. Adding its two literal competitor
gaps gives precisely `a=d+E-G`, with `G=G_w+G_(-w)>=0`.
Boundedness of the penalty makes this nonnegative gap integrable on
the large tail. At Alexandrov points the paired identity and the
original classical second differences make its small-mark integral
finite; semiconcavity gives the corresponding local `L1` passage.

For the widened selector, the initial scalar bound is

    q_* a-kd <=-(lambda/2)|a|-lambda G
                                  +Lambda E_+-lambda E_-.

Using `|d|<=|a|+G+E_++E_-` gives (B9). The unused negative part
indeed remains favorable: the difference from the displayed desired
bound is at most `-3lambda E_-/4`. The paired-generator factor then
gives exactly the coefficients of (B10).

Thus the full original receiving gap, not only its signed difference
from the penalty, is legitimately paid for this bounded construction.
Its contacts remain the selected original contacts; they have not
been identified with the physical path's hidden velocity.

## 3. Smoothing and honest stopping

Two points in the mollifier support differ by at most `2eta` in the
square-root metric. Averaging the comparison and applying Jensen gives
`sqrt(U(y-xi))<=sqrt(V_eta(y))+2eta`. The numerical choices in Section 5
therefore put every sampled output below `bc_*/4`, strictly inside
the attained-contact region. A fixed original source buffer must cover
those contacts, as required in the statement.

The SCM Jensen debit is the same one as before, with
`A_Q=c(t)^2/(2delta)`. It retains the averaged complete receiving gaps.
The source equation is used only on the buffered low strip, where its
time and spatial regularity are available. Full exterior values remain
in the nonlocal jump term; no equation is required at those receivers.

The conservative coefficient is constructed before the honest low-height
or source exit, and it is unchanged afterward. Stopped Dynkin retains
the actual exit height, including a jump overshoot. This is the
conditional stopped-law use asserted in (B13); removing that stop or
asserting global envelope time regularity would require additional work.

## 4. Powers and raw native scaling

At a low threshold proportional to `b`, division of the linear source
`T b R^(-sigma)` by that threshold gives the loss certificate
`C T R^(-sigma)`. The powers in (B15) therefore give exactly the
stated small accumulated source and shrinking contact radius, while
the probability loss has exponent `1-a sigma<1`. The source correctly
does not call this a loss negligible relative to every rare common
population.

For the raw native fields, dividing the entire objective in (B16) by
`alpha` is exact. Both penalty costs and the original source carry
one alpha factor. The complete receiving gap and each paired curvature
also scale linearly.

The smoothing homogeneity is most transparently checked before applying
the bound: convolving `alpha U` gives `alpha V`, and its exact Jensen
defect is `alpha` times the normalized defect. In the square-root metric
formula this corresponds to scaling the metric mollifier radius by
`sqrt(alpha)` along with the height and semiconcavity coefficient.
Likewise a sign regularization intended to scale linearly must use its
correspondingly scaled epsilon. No artificial `alpha^(sigma/p)` power
is needed for this bounded penalty.

The extension to subcritical unbounded original fields retains the
stated growth, full-receiver integrability, source buffer, and true-exit
class-D requirements. The raw source still contains `alpha A0`; dividing
by a raw native gap cancels alpha. These remaining obligations are not
removed by the improved regularization.
