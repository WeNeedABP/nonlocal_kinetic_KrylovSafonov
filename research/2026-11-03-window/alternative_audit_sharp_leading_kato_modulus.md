# Independent audit of the leading coefficient in the Kato modulus

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND in the stated upper and conditional sharpness scopes.**
The complete frozen target is
`communication_sharp_leading_kato_modulus.md`,
`a5f7a40c9a48854db4cb92f3ca12b0ea196fcfb5` (SLM).
The preceding quantified modulus and counterfamily were independently
checked in `alternative_audit_quantitative_kato_modulus.md`
(`e174203e457cc5c90c8e1f490f059839a2c8b0bb`) and
`alternative_audit_superlog_endpoint_counterfamily.md`
(`ede28f764edf4c68094a8403a1cd8e838c065a98`).

## 1. The exact exponent step adds no hidden inverse deficit

At deficit `q_j=1-delta_j`, the original coefficient interpolation
and exact reference Jensen produce approximation order
`1-(1-theta)q_j`. For `0<theta<1` and `q_j>0`, this is strictly
below one. QKM's second-increment analytic lemma applies at that
exact order, including an integer velocity exponent. Hence the
step `q_(j+1)=(1-theta)q_j` is valid without weakening the exponent.

The only varying radial denominator in the interpolation is
`1/(sigma q_j)`. The small-mark square integral has denominator
`2delta_j sigma-sigma`, uniformly separated from zero by the
fixed initial exponent. Converting the low-action Cauchy estimate
from `sqrt(b)` to `b^q_j` costs a bounded power of the local
margin, uniformly in `q_j`. The original large-mark exterior
is also paid by a fixed margin power. Reference Jensen has
constant one.

The second-increment dyadic denominators stay separated from
zero at the two endpoints `delta>=delta0` and
`2/sigma-delta>=2/sigma-1`. The spatial denominator has an
even larger fixed gap. In particular no first-derivative
Holder constant near velocity exponent one is introduced.
There is therefore exactly one potentially diverging factor
`q_j^(-1)` in the norm recurrence used for the leading term.

## 2. Polynomial buffers affect only the lower-order exponent

The proposed gap allocation `m_j=c/(j+1)^2` is summable. Its
explicit nested cylinders retain a fixed positive final margin
around the target, and their initial enlargement can be chosen
inside the already proved initial-regularity region.

All localization costs in the checked QKM proof remain fixed
powers of `m_j^(-1)`: the receiving radius, actual exit rate,
fixed derivative orders of the additive kernel, and coarse time
`u_j=c m_j^(2+sigma)`. The same finite subdivision at each
step suffices. Thus their total logarithmic cost through step
`n` is `O(n log(n+1))`, not a hidden quadratic cost.

The final time comparison uses a single fixed noninteger
velocity exponent below `sigma`, separated from the known
second-increment exponent after a fixed index. Its embedding
constant is independent of subsequent indices. The common
target cutoff has a fixed margin in the limiting cylinder.
The coarse-time comparison now costs only a polynomial in `n`.
No extra deficit factor appears in this final conversion to
the full Euclidean exponent.

## 3. The retained leading coefficient is exact

Write `lambda_theta=-log(1-theta)`. Then
`q_j=q0 exp(-lambda_theta j)` and

    sum_(j<n) log(q_j^(-1))
      =n log(q0^(-1))+lambda_theta n(n-1)/2.

The accumulated budget powers satisfy
`sum_j q_j=q0/theta<1/(2theta)` and are absorbed in the fixed
coarse polynomial in `1+B`. All other iteration logarithms
are `O(n log(n+1))`. Consequently the norm at exponent
`alpha_*(1-q_n)` has logarithm bounded by

    lambda_theta n^2/2+O(n log(n+1))

in addition to the fixed data/budget factor.

For separation `varrho`, choosing `q_n log(e/varrho)<=1` gives
`n=log log(e/varrho)/lambda_theta+O(1)`. The loss from the
slightly smaller Holder exponent is bounded by a fixed constant.
Substitution yields the leading coefficient

    c_theta=1/[2|log(1-theta)|]

in front of the squared log-log term, with only the displayed
`O(T log(e+T))` remainder. Absorbing that remainder into any
positive multiple of `T^2` proves the asserted estimate for
every coefficient strictly larger than `c_theta`. The note
correctly does not claim a constant-prefactor estimate at the
exact critical coefficient without its remainder.

## 4. The counterfamilies establish precisely the stated sharpness range

SKE allows `a<min(1-theta,d/sigma)` and any lower coefficient
strictly below `1/(2|log a|)`. Under
`(1-theta)sigma<=d`, one can take `a` arbitrarily close to
`1-theta` from below. This is valid even at equality: the
actual chosen `a` still makes the velocity singularity integrable.
Thus for any proposed coefficient smaller than `c_theta`,
one fixed admissible `a` and one fixed SKE envelope coefficient
produce a larger leading squared-log-log term.

The corresponding family retains the same prescribed strict
ellipticity contrast. Its one fixed budget-normalizing kinetic
dilation and data normalization change only constant factors
and lower-order linear log-log terms. Passing from the profile
parameter `r` to the actual spatial separation likewise changes
`log log` by a fixed additive constant. The leading coefficient
is unchanged, so the ratio to the proposed smaller modulus
diverges along that family.

This proves the threshold interpretation claimed by SLM:
sufficiency above `c_theta` and failure below it in the displayed
dimension/order/power range. It does not identify the exact
critical lower-order modulus. When `(1-theta)sigma>d`, the
available lower construction approaches only
`1/[2 log(sigma/d)]`; the note explicitly leaves the gap to
the general upper coefficient open.

All these statements concern the added uniform-in-start
reference-Kato class. The unrestricted authoritative positive-
exponent target remains unresolved.
