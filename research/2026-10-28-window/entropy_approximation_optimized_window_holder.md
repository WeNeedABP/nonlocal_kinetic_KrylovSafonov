# Holder regularity from optimized logarithmic window variance

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: strengthening of the RWL candidate; fresh delta audit requested.
It uses the already written OCM actual-law realization and RCE communication.
No new constrained viscosity approximation is assumed.

## OWV1. The stronger hypothesis and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and B>0. There are finite
L_*>0, gamma_*>0, and C_* depending only on these parameters such that
the exact classical target estimate holds under the additional condition

    sup_(rho>0) inf_(a in [lambda,Lambda])
       int_(rho<|w|<exp(L_*)rho)
                 |k(z,w)-a|^2 |w|^(-d)dw <=B            (OWV1.1)

at every admissible base z=(t,x,v). The original stable bounds, increment
evenness, source norm, exterior strip and classical convention are retained.
The scalar reference may now depend on BOTH the base and the logarithmic
window. A single scalar fitting every window of one row is not required.

The conclusion is precisely

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))]. (OWV1.2)

The window length and exponent are qualitative existence parameters.
This is still an extra restriction on increment oscillation, not a proof
for arbitrary stable-comparable kernels.

For a finite logarithmic window E, the minimizing scalar is its mean

    a_E(z)= [mu_c(E)]^(-1) int_E k(z,w)dmu_c(w),
    dmu_c(w)=|w|^(-d)dw.                                (OWV1.3)

It belongs to [lambda,Lambda], is measurable in z, and is unique because
mu_c(E)>0. Thus (OWV1.1) is literally an unnormalized window-variance bound,
with no measurable-selection issue. Longer-window bounds imply shorter
ones with the same B: on a subwindow its best scalar costs no more than
using the larger window's scalar. The coefficient classes are nested in
the required direction as L increases.

## OWV2. The exact weaker input already used by OCM

The proof in `original_classical_row_budget_martingale_realization.md`,
source `068d2fd8522ac6671baa878b2fabea2983697aa6`, only uses the following
consequence of its stated full-window premise. In a fixed-alpha ORIGINAL
STF failure sequence there must be measurable scalar controls a_j(z) in
[lambda,Lambda] such that, for EVERY fixed R>=2 and all sufficiently
large j,

    int_(R^(-1)<|w|<R)|k_j(z,w)-a_j(z)|^2 dmu_c(w)<=B    (OWV2.1)

uniformly in the admitted base. OCM7 applies the closed quadratic
constraint on this fixed annulus, then passes to relaxed controls and
barycenters, and only afterwards exhausts the annuli. No other part of
OCM uses the row-window premise. Its phase cutoff, original classical
Hessian error, phase absolute continuity, stopped overshoot and exact
profile martingale proof use only the stable bounds and STF data.

To be explicit, choose ONE growing normalized annulus

    E_j={exp(-L_j/2)<|w|<exp(L_j/2)},   L_j->infinity.

If a_j(z) is the mean of the ORIGINAL normalized k_j on E_j, and its
variance there is at most B, every fixed A_R lies inside E_j for large j,
and (OWV2.1) follows immediately.

OCM replaces k_j by lambda below a cutoff delta_j->0. This may change
the mean on E_j and may even change a substantial part of E_j. Neither
matters: retain the original a_j(z), and note that any fixed A_R is
eventually ABOVE delta_j, so the cutoff kernel agrees with k_j throughout
A_R. There is NO requirement delta_j<exp(-L_j/2), and no prelimit global
row budget is asserted. Outside the growing equation region extend both
kernel and scalar by lambda; this only makes (OWV2.1) automatic there.

Thus the COMPLETE conclusion of OCM remains valid under the weaker
centered-window premise: the realized sharp profile has an actual
predictable scalar A_t and kernel bar k_t satisfying

    int |bar k_t(w)-A_t|^2 dmu_c(w)<=B                   (OWV2.2)

pathwise for almost every time, with the unchanged MRP color budgets.
This paragraph is a source-level weakening of OCM's hypothesis, proved
by inspecting its only use in OCM7; it is not an unsupported appeal to
a stronger theorem than the one written there.

## OWV3. The fixed-alpha contradiction supplies that centered window

Assume every finite L lacks any positive uniform Holder estimate for
the class (OWV1.1). For each fixed alpha in the small range required by
OCM, STF2 then supplies normalized classical failures with window lengths
L_j->infinity and diverging same-time alpha seminorms. Keep alpha fixed
through this entire inner blowup and actual-law construction.

The kernel rescaling sends k_j(z,w) to k_j(Phi_j z,r_j w). Since dmu_c
is dilation invariant and (OWV1.1) holds on EVERY original window, the
rescaled kernel satisfies it on the centered normalized annulus E_j.
Its corresponding original window begins at r_j exp(-L_j/2) and has
length L_j. Define a_j(z) to be the mean (OWV1.3) of this normalized row
on E_j. Its variance is at most B, so OWV2 gives the exact OCM realization
and GLOBAL budget (OWV2.2) for that fixed-alpha sharp profile.

Only after these fixed-alpha constructions are complete choose alpha_n
decreasing to zero. The remainder of RWL4--RWL5 applies without change:
DSC supplies the common compact tagged initial laws; the OCM martingale
and STE range pay the uniform near-binary source/energy budgets; LSP
retains an exact nontrivial spatial label in an actual-law limit. The
augmented scalar/kernel controls retain the closed global budget.
After removing the fixed finite channel J, the reference is the
bounded rank-two factor A_t-J/nu_sigma, with the SAME remainder budget.
RCE6 forbids the resulting spatial label.

This contradiction proves (OWV1.2). It does not send alpha to zero
inside STF's Arzela argument, and it does not use the original coefficients
after replacing them by arbitrary extremal selectors.

## OWV4. Scope

RWL's single scalar per base implies (OWV1.1), so this is a genuine
weakening of the added hypothesis. The reference may drift between
logarithmic windows. What the proof needs is a uniformly bounded TOTAL
variance on one expanding normalized window during each fixed-alpha
blowup; the optimized-window condition supplies exactly that quantity.

Full-amplitude oscillation persisting throughout every logarithmic scale
can have window variance proportional to the window length and is not
controlled by one fixed B. This remaining case includes unrestricted
coefficient families. The exact original problem remains unresolved.
