# Reconstruction of the full-phase fresh Gaussian receiver budget

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.

CANDIDATE_VERSION: `full_phase_gaussian_receiver_passive_budget_20261027a.md`,
frozen Git blob `3c5cdf883fb58b0d545242055cb11f956bab3045` (FPG).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction with shared
context. The reviewer previously independently audited GFP and SFC and read
the primary kinetic-kernel derivative theorem used in ISS. The reviewer read
the full FPG candidate and identified the signed-pair orientation typo now
corrected in FPG4; the absolute estimates were unchanged. This is not a blind
review.

VERDICT: **NO_GAP_FOUND in the frozen product-receiver, full-copy scope.**
No preservation of that product prior by later actual evolution is inferred.

## 1. Exact side information does not invalidate the Gaussian score estimate

Condition on the hidden triple (X,F,G_h), retaining the observed position
X+G_h^x. Only observed velocity contains the fresh independent Gaussian V.
The quotient-score identities in that coordinate therefore remain valid,
even though the two components of G_h are correlated. Conditional Jensen
and Gaussian moments give the weighted L4 gradient and L2 Hessian bounds.
For the frozen label test 2F m-m^2, a vertical observation shift is exactly
a shift of this Gaussian V while the hidden triple stays fixed. The L2
Gaussian likelihood gives the stated Hessian shift estimate.

The physical mark is paired by evenness BEFORE its coefficient is replaced
by an upper envelope. Thus its arbitrary dependence on the actual Gaussian
velocity is retained until the bound is taken. Integrating the resulting
minimum of 1 and |w|^2/tau against the stable envelope gives tau^(-sigma/2).
The same envelope argument works channelwise in the previously verified
Gaussian-current representation.

## 2. The coarse posterior estimates use the correct effective kernel

Folding the Gaussian into k_h is legitimate for computing the posterior:
the remaining hidden spatial variable shifts only x. Positive convolution
preserves the relative x, v, and mixed x-v derivatives. When the compact
spatial radius B is small relative to L=h^((1+sigma)/sigma), comparison of
translated likelihoods is uniform. Subtracting the hidden mean and the
unshifted likelihood gives posterior amplitude C B sqrt(Var F)/L. The
mixed derivative and denominator derivative give vertical gradient
C B sqrt(Var F)/(L r), r=h^(1/sigma).

The effective convolved kernel is not used as the conditional likelihood
inside a current with V-dependent marks. That distinction is preserved.

## 3. The corrected signed pairing gives the stated absolute coarse bound

With a=k_h(o-z), b=k_h(o+(0,w)-z), and delta=m(o)-m(o+(0,w)), the
original current E[psi(O+(0,w))-psi(O)] pairs as

    (1/2)(b-a) delta [2F-m(o)-m(o+(0,w))].

This is the corrected sign in the frozen candidate. The absolute estimate
uses the original k_h score to bound |a-b| by
C min(1,|w|/r)(a+b). The two posterior estimates bound |delta| by
C(B/L)sqrt(Var F)min(1,|w|/r). Integrating the final color bracket under
the original prior costs C sqrt(Var F), because B/L is bounded in the
coarse range. The stable mark integral costs r^(-sigma), leaving
C B Var(F) h^(-2-1/sigma). No compactness of V is used.

## 4. Integration and scope

Balancing the constant fine bound with the integrable coarse power gives
the two regimes in the dimensionless ratio B/tau^((1+sigma)/2), exactly
as in the audited GFP calculation. A spatially constant hidden color has
zero current and covers the limiting radius B=0 case.

Replacing a latent initial label by its conditional spatial mean is valid
only with the stated conditional independence of V and the label, and a
shared physical state kernel. FGR's genuine receiver births meet this
frozen product structure after the appropriate state averaging; later
evolution does not automatically do so. FPG now uses the same full-phase
copy as SFC/NBM, but leaves every physical birth, evolution, and boundary
term to a separate argument. The candidate makes no target-closing claim.
