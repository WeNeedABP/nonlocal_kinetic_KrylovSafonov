# Independent audit: stability of the actual tagged source margin

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `geometry_signed_margin_stable_variations.md`, final frozen
Git blob `bc5713196e97145546f387f541887e7640dc1dc9`.
Status: **NO GAP FOUND in the signed-margin stability result.**
The corrected TRC mathematical body was reread, especially its actual
Doob--Meyer domination, overshoot envelope, and second-moment argument.

## SMSA1. The input is an actual source measure, not a classical equation

The retained TRC law has

    Y=I+e_I U_alpha=Y_0+M+s_alpha-A,
    dA>=c dK, c=lambda/4,
    K=integral |D_w U_alpha|nu(dw)dt.

This is a pathwise predictable-measure domination. In TRC, each fixed
annulus gives a supermartingale inequality for Y-s_alpha+cK_E.
Uniqueness of predictable finite variation in its decomposition makes
A-cK_E increasing. Increasing the annuli gives the full domination.
An additional singular increasing component of A is allowed.

U_alpha is only continuous. Its realized field martingale may have a
continuous component. The retained source and all arguments below are
actual semimartingale statements; no classical generator of U_alpha
on arbitrary row laws is being assumed.

## SMSA2. The changed source has the stated sign

Under the positive equivalent jump likelihood changing q_ref to
q_ref+h, the field jump is e_I Delta_w U_alpha. The continuous field
martingale has zero covariation with the purely discontinuous likelihood.
The predictable jump covariation is

    e_I integral h Delta_w U_alpha nu dt
       =(e_I/2)integral h D_w U_alpha nu dt.

For FME-type changes, Cauchy--Schwarz between the locally L2 field
martingale and likelihood integrand justifies the full-mark covariation.
Symmetric annular passage gives the displayed evenness identity. Its
centered integral is also absolutely finite by bounded h and the finite
baseline pathwise K; equivalence preserves that pathwise finiteness.

Thus the exact new source is A_new=A-(e_I/2)integral h DU. If
||h||<=2theta c, then

    |d(A_new-A)|<=theta c dK<=theta dA.

Consequently A_new is continuous predictable increasing and

    (1-theta)dA<=dA_new<=(1+theta)dA,
    dA_new>=(1-theta)c dK.

The singular component of A is unchanged by the absolutely continuous
correction. The general row interval is correctly stated in the final
source as [(1-theta)lambda/2, Lambda+(1+theta)lambda/2]. The interval
[lambda/4,Lambda+3lambda/4] is its theta=1/2 example.

## SMSA3. New-law overshoot and first moment

The deterministic ancient range envelope and the actual structural
maximal moment estimate imply E_Q O_T^2<=C_T alpha^2 under the NEW
row interval. This estimate depends on that law's own jump bounds and
preserved initial distribution, not on transferring a small baseline
expectation through a likelihood. It is the same universal envelope
input used in TRC1. Also E_Q Y_0<=C alpha because the initial law is
preserved, and -O_T<=Y_t<=1+O_T.

At bounded localizing stops the new local-martingale decomposition gives

    E_Q A_new(tau)=E_Q Y_0+s_alpha(tau)-E_Q Y_tau
                    <=C alpha+s_alpha(T)+E_Q O_T.

Monotonicity and Fatou give E_Q A_new(T)<=C alpha. The range envelope
makes Y a class-D process. Since A_new(T) is integrable and s_alpha
is deterministic bounded variation, the local martingale is class D
and hence a true uniformly integrable martingale. This justifies all
subsequent bounded stopping identities without a likelihood-norm bound.

## SMSA4. Direct second moment and enriched cost

Put Z=Y-s_alpha, so dZ=dM_new-dA_new. Integration by parts in A_new Z,
at bounded localizations of both martingale and compensator, gives

    E A_new(T)^2/2
       =E integral Z dA_new-E[A_new(T)Z_T]
       <=E A_new(T)+E[A_new(T)(2O_T+s_alpha(T))].

The upper and lower range bounds for Z give exactly these two overshoot
terms. Young's inequality absorbs a fixed fraction of E A_new^2;
the first moment is O(alpha), while E O_T^2=O(alpha^2). Fatou removes
the localization and gives E A_new^2<=C(alpha+alpha^2).

For fixed theta<1, domination of K by A_new now gives E(K+K^2)=O(alpha).
The actual original-field source is e_I(s_alpha-A_new), whose total
variation and squared variation are bounded by s_alpha(T)+A_new(T)
and its square. This proves the full SMS8 cost directly under Q.
No assertion TV(source)<=C K is needed or inserted.

The range plus the new second moment promotes the field martingale to
L2. Optional clipped deficits are O(alpha) at every bounded stop.
Their range envelope also yields E Y_t^2=O(alpha), and the decomposition
and Doob inequality give maximal L2 tag proximity. Jump energy is
bounded by the total martingale bracket, allowing its continuous part.
A fixed receiving channel can be chosen below the new positive lower
row bound; the first-L receiver argument then applies with structural
constants for that enlarged interval. Literal membership in GCV's
narrower originally displayed interval is not asserted.

## SMSA5. Source families, annular limits, and endpoint theta=1

BSP supplies uniform amplitude and square energy for h=epsilon D phi_g.
One fixed sufficiently small epsilon therefore gives actual FME changes
and the direct SMS sharp cost uniformly over source complexity and
alpha. The same deterministic OLU classifier applies; its law-dependent
cutoffs only affect the bound, so ULC's common-label extraction still
works on the fixed enlarged interval.

Arbitrary finite-annulus h_n satisfying the same amplitude condition
also have the uniform sharp cost, even if their entropy bounds diverge
with the annulus. Their actual limits retain the classifier through
receiver and moment control. Identifying a prescribed rough limiting
row is a separate martingale-problem issue and is correctly not asserted
for every history-dependent target.

At theta=1, provided an actual equivalent change and an independently
fixed positive lower row bound are available, A_new remains increasing.
The direct first/second source moments and optional/receiver estimates
still follow. The domination of K has coefficient zero, so no raw
curvature cost is inferred. The final source records precisely this
endpoint distinction.

## SMSA6. What the stability does not imply

The total adverse correction to A is cumulative. Repeating changes
does not reset the margin. The scalar displacement from the TRC tagged
row has amplitude Lambda/2, whereas the strict general allowance is
less than lambda/2; the original scalarization debit is therefore not
paid by this local argument. The continuous BV defect of A does not
supply an unproved additional quantitative margin.

FME's extra signed law-response covariance remains around the baseline,
and ENS still separates the resulting fixed readable class from a
suitable scalar-source identity. Thus SMS is a substantive special
sharp-cost stability theorem, consistent with the general likelihood
obstruction BCL, but it does not close the unrestricted target.
