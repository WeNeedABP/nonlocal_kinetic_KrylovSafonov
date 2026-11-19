# Independent audit of critical little-modulus hyperplane exclusion

CANDIDATE_VERSION:
research/2026-11-19-duality-regularisation/notes/duality_critical_modulus_adjoint_hyperplane_exclusion.md,
Git blob d8513ab8f32fae76ba2bdabaf7463e8457c49d0d (CLH33 v1).

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-worker written reconstruction by /root/regularisation_challenge,
19 November 2026. The reviewer did not author CLH33. The exact target,
candidate, PTC source and audit, and FCR's full escape construction were
read. This is a mathematical written review, not formal verification
or a claim of a blinded expert audit.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked CLH1-CLH14 for the stated existing actual semimartingale law,
including stopped-law scope, original predictable coefficients,
conditional freezing, critical limiting order, logarithmic constants,
and the advertised normal/graph consequence with its retained modulus.
No regularity of the actual Borel normal is proved or assumed secretly.
No full phase density, general spatial occupation, or target Hölder
conclusion is certified.

VERDICT: NO_GAP_FOUND in the stated auxiliary result.

ISSUES:
No material gap found. The candidate correctly keeps the modulus
hypothesis on a neighborhood containing the actual stopped positions
AND their short ballistic centers. Merely knowing the modulus on an
arbitrary measurable carrier would not justify the freezing step.
The passage to a Borel normal remains conditional on that neighborhood
regularity and a nonzero velocity covector.

## 1. Inherited input and provenance checks

PTC source was inspected at exact blob
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca,
research/2026-10-28-continuation/source_power_terminal_projection_concentration.md;
its matching written audit is e186a2682c2534d91c2c9efce5d7206a1a6d5408.
The earliest load-bearing original-law escape argument was additionally
read in counter_bv_focal_rigidity.md, blob
775a04e4550b65c10e010bb23cd901c08bf592b7, FCR2.

FCR selects a finite symmetric channel below the actual row, suppresses
only the residual jumps above epsilon delta^(1/sigma), and bounds the
likelihood by a structural constant. Under that law the selected channel
retains its deterministic compensator. The small residual bracket is
at most C epsilon^(2-sigma) delta^(2/sigma). The positive selected-event
probability is independent of epsilon, so Doob plus a union bound gives
an endpoint escape uniformly in the past-measurable center and state.
This is an original-law estimate; no independence from the whole future
residual history is required.

PTC combines that escape with the conditional maximal tail

    P(sup_[s,s+delta]|V_u-V_s|>z | F_s)
            <= min(1,C delta z^(-sigma)).

The recursion is an induction in radius/time bands, not in unspecified
continuous physical times. Choosing R first, then beta in (0,sigma),
makes its geometric series convergent and its contraction coefficient
strictly below one. The d-dimensional scalar projection changes only
structural ellipticity constants. This supplies the exact uniform
conditional one-dimensional small-ball statement used in CLH2.

For an F_s-measurable direction and center one may repeat the same
conditional proof after freezing them, or apply it under a regular
conditional original law. Uniformity in the normalized direction is
structural; no norm of the unnormalized a is inserted.

## 2. Reconstruction of the ballistic error

Put s=t-delta and x_c=X_s+delta V_s. Since X'=V exactly,

    |X_t-x_c| <= delta sup_[s,t]|V_u-V_s|.

Split jumps at a fixed multiple of ell/delta. Their large-jump rate
gives C delta (ell/delta)^(-sigma). The compensated small-jump
martingale has bracket at most C delta (ell/delta)^(2-sigma);
conditional Doob at threshold ell/delta gives the same upper bound.
Every annular drift is zero because the row is increment even in the
same filtration. Thus

    P(|X_t-x_c|>ell | F_s)
       <= C min(1,delta^(1+sigma)ell^(-sigma)).

This estimate uses no first moment of the unsuppressed stable tail.
If the original law is specified only until its genuine exit, appending
an admissible independent continuation at the ACTUAL exit state permits
this upper estimate. The desired event still requires t<tau; the proof
never conditions the future law on survival.

## 3. The freezing estimate

On t<tau, |V_t|<=R. On the additional event |X_t-x_c|<=ell<=1,

    |a(t,x_c).V_t+c(t,x_c)|
       <= r+R|a(t,x_c)-a(t,X_t)|
                 +|c(t,x_c)-c(t,X_t)|
       <= r+omega(ell).

At fixed deterministic t, a(t,x_c) and c(t,x_c) are F_s measurable.
Dividing by |a(t,x_c)|>=a_* and using PTC gives the first term
of CLH3. This explains why no temporal modulus and no upper bound
on a or c are needed. Add the ballistic bad-event bound to recover
CLH3 with the stated constants.

## 4. Most fragile limiting step reconstructed

Set p_c=1/(1+sigma), choose L>=1 FIRST, and set

    ell=L delta^((1+sigma)/sigma),    r=0.

Then

    delta^(1+sigma)ell^(-sigma)=L^(-sigma),

and

    omega(ell)/delta^(1/sigma)
       =L^p_c [omega(ell)/ell^p_c].

For this fixed L, the critical little-modulus assumption makes the
first term vanish as delta decreases to zero. The probability on the
left is independent of delta. Its upper bound is therefore C L^(-sigma).
Only THEN send L to infinity. This proves deterministic-time exclusion.
Tonelli applies to the jointly Borel event and gives the stopped
occupation statement. No diagonal limit or uniform temporal continuity
has been silently used.

For a vector graph, one fixed coordinate equality is enough to contain
the graph event. For a general nonzero normal (c,a), the claim is valid
on neighborhoods with |a| bounded below and the declared modulus.
The candidate expressly does not infer this regularity from the saved
merely Borel normal relation.

## 5. Logarithmic estimate

With delta=r^(sigma/2), L=log(e/delta),
ell=delta^((1+sigma)/sigma)L^A, the radius term is r^(beta/2).
For small r,

    log(e/ell) >= c_sigma L,

so the modulus contribution is at most

    C M^beta L^(-beta(q-A p_c)),

and the ballistic contribution is C L^(-A sigma).
The choice A=beta q/(sigma+beta p_c) equates those exponents to
kappa=sigma beta q/(sigma+beta p_c)>0. This gives CLH11 uniformly
for t>=t0 once delta<=t0; the remaining radius range is bounded by
enlarging the constant.

For CLH12, the genuine interval 0<t<delta costs at most delta,
while all other ages admit the same calculation. This avoids assuming
an initial density or moment. Layer cake at r=exp(-u) then gives CLH14
for k<kappa, and only logarithmic, not negative-power, inverse moments.

## 6. Target interface

The result strengthens the prior strictly-supercritical graph exclusion
to a critical little modulus. The semiconcavity warning is correct:
-|x| is concave but its gradient jumps. Lebesgue almost-everywhere
differentiability of an envelope cannot be transferred without proof
to the possibly singular actual occupation. Smooth approximation at
each fixed scale also supplies no uniform control of the approximate
hyperplane thickness versus its spatial modulus.

Accordingly the earliest unpaid target obligation remains exactly the
one stated by the author: construct a particular normal approximation
on the original actual law for which CLH3's tube width and modulus can
be sent to zero in a valid order. This audit does not supply that step.

