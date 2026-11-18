# Independent audit of matching logarithmic material tests

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.

Reviewed source: `notes/native_uniform_log_score_material_transport.md`,
NUT31 v2, Git blob `0e5e21bdc202c6d480e0237768b1288a84c3af6e`.

**Verdict: NO_GAP_FOUND at the stated matching-tag scope.** The conclusion
is a signed material estimate on the original CPB/NFC laws. It does not
pay a zero-noise mismatched score or common log odds on both tags, and
does not establish the remaining spatial coefficient-current sign.

## 1. Sources and each-tag lower bounds

I read the complete NUT31 v2 source and checked it against the complete
RWT31 v3 proof, NSH31 v2, the previously audited RSD31 v2, and FSO31 v3.
The unweighted RSD estimate is available: the original curvature and
clipped-fidelity budgets give `integral bar e_* <= C_M alpha`; multiplying
by h was never required for that pointwise receiver estimate. A good
base can therefore be selected using this stronger error.

The full stable kernel lower bound applies separately to each tag,
because both live weighted tag masses have a fixed positive lower
bound. With `p=2(d+sigma)` and `Q=d(1+2/sigma)`, its scaled exponent is

    p(1+1/sigma)-Q=d+2sigma+2=A.

This gives NUT7 and hence the logarithmic growth NUT8. For noisy scores,
the own noisy probability is at least `(1-delta)p_i`, and the cross
probability is at least delta. Thus the bound is uniform in delta and
also controls the true score `-log p_i` at every positive observer age.

## 2. Matching-score population variation and secants

At frozen delta, differentiating the original-population score gives

    d beta_i=dP/P-sum_j Q(i,j)dP_delta,j/P_delta,j.

Multiplication by the matching error populations and summation proves
NUT10: the total error ratio is at most one, each noisy error ratio is
at most one, and the binary channel contracts the sum of absolute
population variations. On a compact output set, the separate lower
bounds give the common additional small factor in NUT9.

For a positive source or removal atom, interpolate both the population
and its corresponding error population. The domination `0<=R_i<=P_i`
holds throughout this interpolation, so the integrated score variation
costs at most twice the true added or removed mass. This prices the
complete finite secant, not merely a derivative evaluated on one side
of an atom. The inherited source/removal chronology remains intact.

Inserting RWT's exact population generator and receiving-cross bounds
therefore gives NUT12 without an inverse-noise source factor. At fixed
u, an adaptive floor satisfying `|r delta'|<=kappa delta` adds only
`C kappa/r`, which is paid by the decoder error. No analogous uniform
argument bounds `R_i/P_(1-i)`; the matching-score restriction is real.

## 3. Unbounded output tests and actual receiving cross

The global logarithmic score bound, stable logarithmic moments, and
the relative first/second derivatives of FSO give NUT14--15. Small
marks use relative kernel derivatives; middle marks use bounded
compact-source logarithmic values; large marks retain the literal
receiving value `log(1+|w|)`, whose first and second powers are stable
integrable. Thus the full physical mark set is covered.

For the product cross, the scalar inequality

    (h'-h)^2/(h+h') <= C h Phi(h'/h)

and Cauchy give the first factor `sqrt(p_*)`. The second factor is
bounded by

    C L_M ell(r) sqrt(bar e_*/r),

using `h+h'<=2`, the absence of a physical jump in `e=g-I`, and the
UNWEIGHTED error budget. This reconstructs NUT16 and NUT17 with no
substitution of a sender value for a far receiving value.

## 4. True source and exit payments

The source term has value bound `C L_M ell(r)` on live sources. Its
genuine horizon integral is finite, including at positive corner-source
atoms. This proves the source payment without taking the age logarithm
at its worst endpoint.

At a velocity stop the overshoot is retained. The actual stable maximal
tail implies

    E[1_exit(1+log(1+|V_exit|))] <= C L_M M^(-sigma)

by integration against `ds/(1+s)`. Position is continuous and remains
in the live position compact at that receiver. Combining these facts
with the global logarithmic test bound pays the literal receiving face.
The same computation makes any remaining expanding-box overshoot
vanish, with simultaneous removal counted once.

The good-base error and the horizon-averaged fine error are paid by
the unweighted ordinary-time budget. Smooth caps can be removed:
their derivatives are bounded by those of the underlying matching
scores, and NUT8, NUT10, and NUT15--17 dominate the value, population,
and receiving terms. This does not exchange an unbounded test with
an uncontrolled native material derivative.

## 5. Conclusion and parameter order

The displayed bound NUT20 enlarges all reconstructed payments.
The choice `sigma K B_0<1` makes its polynomial-floor terms vanish
at fixed M, R, theta, and kappa. One may then select the genuine exit
cutoff and output tail and make `L_M theta` small in the stated order,
or use an equivalent compatible diagonal with alpha last.

The uniformity concerns each matching original-tag logarithmic score
and bounded fixed multiples of it. A fixed linear combination attached
to either tag is instead covered at positive adaptive noise by AGE31's
weighted ordinary-test argument; NUT20 itself makes no such zero-noise
cross-tag assertion.
