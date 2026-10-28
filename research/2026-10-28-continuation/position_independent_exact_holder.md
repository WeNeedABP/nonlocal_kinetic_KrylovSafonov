# Exact Holder estimate for position-independent increment-even kernels

Date: 2026-10-28. Author: `/root`.
Status: complete proper-class candidate, conditional on the separately
proved NDF theorem and the repository's audited STF/STE/DSC/MRP/LSP
reduction; independent interface audit requested.
This does NOT resolve the unrestricted position-dependent target.

## XIH1. Statement and precise extra hypothesis

Retain the COMPLETE authoritative target in `../../launch_message.txt`,
including its domain, bounded classical solution convention, bounded
source and whole-velocity exterior values. Add only the hypothesis that
there is a Borel increment kernel k_0(t,v,w) such that

    K(t,x,v,v+w)=k_0(t,v,w)

at almost every equation base and increment. The kernel remains even in
w and satisfies the target's same stable bounds. No continuity in (t,v),
small contrast, radial regularity, angular restriction or row-factor
budget is required. Then the exact target's interior Euclidean Holder
estimate holds, with some positive exponent and constant depending only
on d,s,lambda,Lambda.

The proof is qualitative and does not produce a numerical exponent.
It works for all d>=1 and all sigma=2s in (0,2). Position independence
is preserved by the target's Galilean translations and kinetic dilations.

## XIH2. The particular failure reduction being used

If the estimate in XIH1 failed at a fixed structural tuple, STF and STE
give the usual ancient sharp profiles u_alpha as alpha decreases to zero.
Retain their ORIGINAL classical sequences, not merely their Pucci
sandwich limits. Every rescaled original coefficient is still independent
of x. DSC3 supplies two initial receiving fibres, each of probability
one half, with common compact velocity distribution, positions in a fixed
compact, positive spatial separation, and initial discrepancy O(alpha)
from the fixed tag I in {0,1}.

For each fixed alpha with 4alpha<beta<min(1,sigma), we construct the
original-coefficient martingale realization as in ROR. The construction
below makes an extra choice that ROR did not need: its finite-interlacing
velocity laws remain Markov and independent of position before the limit.
We do not claim that these properties survive in the relaxed-control limit.
Instead we retain a uniform spatial Fourier estimate that does survive.

The subsequent MRP clipping and LSP classification use exactly their
original quantitative hypotheses: sharp same-time modulus 1+O(alpha),
O(alpha) initial discrepancy and continuous BV source, bounded compact
initial data, and uniform beta moments. None is strengthened here.

## XIH3. Preserve the coefficient class in the actual classical realization

Use ROR2's growing radii R_j, time shifts, original classical functions
U_j, globally phase-classical cutoffs W_j, and residual estimates. In
particular, on the stopping region |x|,|v|<=R_j,

    |(partial_t-v.grad_x+L_original)W_j|
         <=H_j ->0,
    ||W_j||_infinity <= C_T(1+R_j)^alpha.

The original identity and source bound hold almost everywhere. The
elapsed-time coefficient is a Borel function k_j(t,v,w), independent of
x. Extend it outside the needed TIME AND VELOCITY region by the fixed
even baseline lambda |w|^(-d-sigma). Do not introduce a spatial cutoff
into the coefficient. Values at x outside the stopped equation region
are harmless because the proof stops there.

Likewise do not repair the coefficient on an exceptional set depending
on x. The finite-interlacing density argument below pays equation/source
null sets. Stable-bound or evenness exceptions for k_0 itself can be
repaired on (t,v,w) sections, preserving position independence.

For delta_j>0 replace only increments |w|<delta_j by
lambda |w|^(-d-sigma). Call the resulting full density K_j^delta(t,v,w).
Choose delta_j after the individual compact Hessian norm so that

    C Lambda ||D_v^2 W_j||_infinity delta_j^(2-sigma)<=1/j.

This replacement costs a vanishing generator residual and retains the
entire stable class. Construct its law P_j by additive small-jump Levy
noise and finitely many measurable proposals above delta_j, accepting
according to K_j^delta. Since all acceptances depend only on (t,V,w),
this is a consistent time-inhomogeneous Markov velocity family. Its
position is the literal integral X'=-V. It is the same family for both
initial tags and for all initial positions.

TBI/ROR4 gives an absolutely continuous phase law at every deterministic
positive time for each fixed j. Its proof uses the additive truncated
stable kinetic density and finite translations at proposal times, and
is valid for Borel acceptance functions. Consequently every joint
Lebesgue-null equation/source set has zero expected occupation. No
uniform phase-density bound as delta_j tends to zero is used.

ROR5's stopping, beta-moment bound, 4alpha<beta uniform integrability,
and relaxed-control passage now give an actual law P_alpha under which
u_alpha(-t,X_t,V_t) is an exact true martingale. The bounded clipping
argument in MRP supplies the LSP inputs with constants uniform in alpha.

## XIH4. Keep the spatial estimate AFTER the LSP channel removal

This is essential: mere domination of a residual law by P_alpha would
give bounded densities, not their continuity. Remove the channel already
at the finite-interlacing level.

Use LSP's ONE fixed even density

    J(w)=a(1+|w|)^(-d-sigma),  0<a<=lambda/2,
    q=integral J(w)dw.

At stage j construct the original P_j with a separately marked
compound-Poisson J channel and residual jump density K_j^delta-J.
The residual law Q_j has an additive even baseline

    [lambda |w|^(-d-sigma)-J(w)] 1_(|w|<delta_j)

and finite proposals on the remaining increments. It is again a
consistent Markov velocity family independent of x, now with bounds
lambda/2,Lambda. The independent J driver, added to this recursion,
gives precisely P_j. No uniqueness assertion about other realizations
is involved. If N_j counts the separate J jumps, then

    dQ_j/dP_j=exp(qT) 1_{N_j(T)=0}.                      (XIH4.1)

Retain N_j jointly with the original tagged paths and relaxed controls
in the ROR passage. This costs only a fixed finite-rate counting process.
The augmented generator has two parts: the residual controlled jumps,
and the FIXED finite channel sending (v,n) to (v+w,n+1) with intensity
J(w)dw. For smooth phase tests and bounded count tests, the latter
generator term is continuous and bounded after localization. The former
passes by exactly MRP's relaxed-control argument. Thus the limit retains
this marked actual J channel, count intensity q, and zero symmetric
compensating drift. In particular its count has no deterministic-time
atoms and P(N(T)=0)=exp(-qT).

At deterministic T the count evaluation is almost surely continuous
in the Skorokhod topology; because counts are integer-valued, the
indicator of N(T)=0 also converges there. Equation (XIH4.1) therefore
passes against every bounded continuous tagged path test. The limiting
Q_alpha is exactly exp(qT)1_{N(T)=0}P_alpha, the residual law required
by LSP/TCR. Its initial tagged law is unchanged. The fixed finite-channel
change of law removes J and leaves the residual stable bounds
lambda/2,Lambda. All LSP receiver and classification estimates therefore
apply to this particular Q_alpha.

This construction also proves Q_j -> Q_alpha along the same augmented
subsequence. A Markov property of Q_alpha is neither proved nor needed.

## XIH5. Uniform spatial smoothness survives BOTH limits

Apply NDF to every residual Q_j. The transport sign -V merely changes
the Fourier sign. Let i be either tag. Its unnormalized spatial
characteristic function satisfies, at every t>0,

    |E_Qj[1_(I=i) exp(i xi.dot.X_t)]|
        <= C exp[-c t |xi|^(sigma/(1+sigma))].          (XIH5.1)

Here c,C depend only on the structural parameters, including the
fixed residual lower bound lambda/2. The initial phase/tag law can be
arbitrary: condition on it, apply NDF to the common future velocity
family, and use that the initial-position Fourier factor has modulus one.

Tagged position convergence at every deterministic time follows because
X has continuous paths. Passing j to infinity gives (XIH5.1) for Q_alpha.
For every positive t, its right side is integrable against EVERY
polynomial in xi. Fourier inversion therefore gives a C-infinity
spatial density rho_(alpha,i)(t,x), with derivative bounds uniform in
alpha on every time strip t>=epsilon>0. This is only a spatial assertion;
AVS shows that phase occupation can still be purely singular.

Now apply LSP4--5 as alpha tends to zero, retaining the same Q_alpha
laws. Tagged path compactness gives Q and an immutable nontrivial
spatial tag I=chi(t,X_t) for dt times Q almost every point. Again,
tagged position convergence passes (XIH5.1) to Q at EVERY positive
deterministic t. Fourier inversion gives continuous (indeed smooth)
tagged spatial densities rho_i(t,x). One can also see convergence of
the densities directly: the common integrable Fourier majorant and
pointwise convergence imply uniform convergence in x, together with
every fixed spatial derivative.

## XIH6. Continuous densities plus actual tagged full support contradict the label

The limiting Q has the actual conservative stable characteristics
with positive lower bound. Conditioning on either positive INITIAL tag
preserves these characteristics. TFS consequently gives full spatial
support to each tagged marginal at every positive deterministic time.

Choose one positive time at which the LSP identity holds for both tags.
At this time the two spatial marginals are mutually singular, so

    rho_0(t,x) rho_1(t,x)=0 for Lebesgue-almost every x.

Both densities are continuous, nonnegative, and have positive mass.
There is an open ball on which rho_0 is strictly positive. Full support
of the other tagged marginal gives positive rho_1 mass in that ball,
hence a point there where rho_1 is positive. Continuity gives a smaller
open ball where both are positive, contradicting their almost-everywhere
segregation. This elementary step works in EVERY dimension.

Therefore the assumed failure family in XIH2 cannot exist. STF's
same-time-to-temporal bridge returns the target's positive Euclidean
Holder exponent and structural estimate. This proves XIH1, conditional
on the separately audited reduction inputs and NDF.

## XIH7. Exact scope and sources

The proof uses position independence twice, before any limit: to keep
the original finite-interlacing velocity family independent of X, and
in NDF's common continuation/Fourier composition. No assertion that an
arbitrary relaxed-control limit retains position independence is made.
It uses neither general phase absolute continuity nor the d=1 density
patch criterion. No source-receiver symmetry is imposed.

Sources inspected:

- STF: `../../same_time_sharp_failure_profiles_20261027a.md`, blob
  `57d7ff97ea1dae8403c456dd7110cf5ccba3e067`.
- STE: `../../sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
  blob `800102ec97210971352de9ebe2aa188db6b94653`.
- DSC: `../../direct_same_time_contact_overlap_reduction_20261027a.md`,
  blob `52f3a6d31e45c9a9a6929c5ef13cd18dcc0c441c`.
- ROR: `row_original_classical_martingale_realization.md`, blob
  `e1d7c45d9de47a7899638bd64c6e40d005e209c3`, with its existing audit.
- LSP: `../../limiting_spatial_label_partition_20261027a.md`, blob
  `53b1d4f0834eea384c37f89073fa6bfefc0299f6`, with its existing audit.
- NDF: `coupling_nonlocal_doblin_fourier.md`, initially inspected at
  `0f184cb691962419934f90accfa723bed27e1a36`; separate audit requested.
- TFS: `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
  inherited source `4485189182ba4780faeb435e6d169f94bf32ab90`.

The unrestricted exact target remains unresolved. The extra hypothesis
k=k(t,v,w) is part of this theorem and must remain in every summary.
