# Independent interface audit of the angular-plus-Hilbert window theorem

Date: 2026-10-28. Reviewer: /root/counterprobe, separate live agent from
the author /root/row_budget.

CANDIDATE_VERSION: row_angular_hilbert_window_holder.md,
Git blob 0b64fc679584db026487d014aca8e9a77b1a8181.

ANALYTIC_INPUT_VERSION: row_angular_hilbert_remainder_entropy.md (AHE),
Git blob bb5dd8a68045c68edd1230d1c2add19aca887eea.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Read AWH and AHE completely.
Independently reconstructed the added angular control, its interaction
with deterministic Gram relaxation, class extension, actual classical
realization, and the exact common-smoother AHE application. Earlier in
this run independently audited HSH and HSI, including their fixed-alpha
diagonal, selected windows, scalar cutoff, tails, null sets and outer
channel removal. AHE's new vector entropy proof was separately
audited by /root/audit_row in
row_angular_hilbert_remainder_entropy_independent_audit.md, blob
3cb462fbc1216085e84b1124bf59507840214851, with no gap found in its full
AHE1--4 scope at the frozen version above. This audit concerns AWH's
closure and interface to that analytic theorem.

VERDICT: NO_GAP_FOUND in the AWH interface/closure proof, retaining AHE
and the named inherited sharp-profile/entropy theorems as explicit inputs.
It proves only the stated additional coefficient class, not unrestricted
ellipticity.

## AWA1. The angular coordinate is a legitimate compact control

Use surface measure on S^(d-1); for d=1 this is the finite two-point
sphere and the same argument applies. The closed ball of bounded even
angular functions in L-infinity, with bound CA0=max(C_A,lambda), is
weak-star compact and metrizable because its L1 predual is separable.

For an annular L1 test g and logarithmic increment measure, polar Fubini
writes

    integral_(A_Q) g(w) A(w/|w|) dmu_log(w)
      = integral_(S^(d-1)) A(theta)
          [integral_(1/Q)^Q g(r theta) dr/r] dtheta.

The bracket is an L1 sphere function. Thus angular lifting is weak-star
continuous on each fixed annulus. The same observation works for the
finite reference measure m, if a global weak-star pairing is needed.

It follows that k-A(theta)-h converges weakly in annular L2 when the
three controls converge weak-star. The squared annular norm is therefore
jointly lower semicontinuous and convex. Combining this with HGC's closed
Gram/domination condition gives one compact metrizable control space
(A,G,h,k), independent of the original Hilbert spaces.

There is no assumption of angular smoothness, positive summands,
finite-dimensional angular span, or a Hilbert factorization of the
arbitrary angular field itself.

## AWA2. A joint barycenter preserves both reference structures

The Gram coordinate G_n(t) still depends only on deterministic physical
time. Its time/Gram marginal is deterministic before compactness, so
the limiting random control measure has that same deterministic first
marginal almost surely, by HGC's continuous projection argument.
The additional angular coordinate cannot change this fact.

HGC reconstructs h_bar=<b_t,c(t,w)> with the original factor bounds R,
c deterministic in time/increment and b predictable. The angular
barycenter is a predictable bounded even field A_t(theta); its angular
character is preserved because every original coordinate belongs to
the same angular function space.

For the remainder, average the WHOLE expression k-A-h under the common
joint relaxed kernel. Jensen gives

    ||k_bar-A_bar-h_bar||_(L2(A_Q,dmu_log))^2
       <= integral ||k-A-h||_(L2(A_Q,dmu_log))^2 dq_t.

No independence of the coordinates has been used. Eventual closed
constraints on each A_Q pass through Portmanteau. Exhausting Q gives
the one global budget B, with no annulus-counting loss.

## AWA3. Window selection and original classical realization

The exact negation supplies unbounded same-time alpha seminorms
separately for every chosen L_j, with alpha fixed in the entire inner
sequence. HSI's explicit threshold forces the STF radius
r_j<=exp(-L_j) while retaining near-maximization accuracy tending to one.
Therefore the normalized central window pulls back to one original
window lying wholly below |w|=1.

For that deterministic window choose ONE angular field and ONE factor
pair shared across all phase bases. The exact STF dilation preserves
the increment direction w/|w|, the angular bound, and the Hilbert norm.
Galilean translation changes only the phase base arguments; the c
factor remains deterministic in normalized time and increment.
There is no uncountable measurable selection over window origins.

The extension outside the good equation base set is particularly simple:

    k_ext=lambda, A_ext=lambda, b_ext=0,

with c unchanged. Its residual is zero, the angular bound increases
only to CA0=max(C_A,lambda), and the Hilbert bound stays R. The Gram
coordinate remains deterministic because c has not acquired base
dependence. This remains valid for R=0 or C_A=0.

The actual approximation still uses an independent scalar lambda
small-jump baseline, not either possibly signed reference summand.
Its fixed-cutoff finite-interlacing phase density pays joint essential
PDE/source/representative null sets. Choosing delta_j after each classical
test's Hessian makes the generator error vanish. For every fixed annulus,
the cutoff eventually equals the original coefficient and that annulus
lies inside the selected window. No finite-stage global class constraint
is falsely claimed for the scalar cutoff.

ROR's reflected-clock pullback, original large-receiver tail estimate,
stopping and actual overshoot, and 4alpha<beta square-uniform-integrability
argument are unchanged. Adjoining predictable angular/Gram/h coordinates
does not change the generator, which uses only k. The limiting sharp
profile is an exact square-integrable martingale in the retained tagged
filtration. STE/DSC/MRP supply the same O(alpha) near-binary budgets and
uniform compact initial laws.

## AWA4. The outer label limit meets AHE on one actual law

Complete the inner realization before sending alpha to zero. All laws
then have the same CA0,R,B mixed global constraint. In the outer
compactness passage retain all four coordinates; the deterministic Gram
marginal and angular structure survive exactly as above.

Under LSP's channel removal the ACTUAL multiplier is k-j, while the
retained original k remains the algebraic coordinate in the compact
factor constraint. The actual test generator depends continuously and
affinely on k through k-j. The limiting law therefore has

    k_res=A_t(theta)+<b_t,c(t,w)>+d(w)+r_t(w),
    d(w)=-j(w),

with lower ellipticity lambda/2, upper Lambda, |d|<=lambda/2, angular
bound CA0, factor bound R, and global remainder budget B. The limiting
spatial label supplied by LSP lives on this SAME actual law. There is
no swap to a separately constructed factorized or angular process.

This is precisely AHE2.1/AHE4. For its current-state conditional
averaging, A remains radius independent, c and d remain deterministic,
the b norm contracts, and the remainder norm contracts by Jensen.
The FULL coefficient supplies positivity; none of A,<b,c>,d is required
to be positive separately.

## AWA5. Why the common-smoother interface is sufficient

At fixed physical time AHE uses one triangular convolution S_h and the
posterior of the FULL k_res-c0, with c0=lambda/4 for the residual
ellipticity lambda/2. Its posterior displacement splits into three
terms on this same density:

- Angular posterior displacement, paid by directional AE4.
- Hilbert posterior displacement, bounded pointwise by
  R times the squared Hilbert posterior difference, then paid by AHE1.
- Remainder displacement, paid by the vertical score estimate for this
  same S_h and the critical weighted square budget.

The deterministic d=-j has exactly zero observation-variable displacement.
The scalar three-term square inequality is applied only after the exact
full-kernel forward identity. Thus no comparison or transfer of entropy
between incompatible smoothers is hidden in AWH's application.

AHE's stated bound depends on CA0 and R through controlled finite
quantities, and the global residual gives E_R<=C T B. The required
initial beta moment follows from the same compact initial laws and
stable moment estimate. A fixed deterministic restart retains the
actual martingale identities and pathwise coefficient constraint;
kinetic dilation preserves directions, dmu_log, and all three bounds.
The deterministic c,d are merely composed with the time/increment
map. Consequently AHE4 gives a uniform normalized occupation modulus
at every density cylinder, as required for RGL communication.

AHE's vector proof is the new analytic input; its separate audit covers
dimension-free signed/vector variance identities, the long-scale
telescoping, and the common entropy rectangle. This interface audit
does not infer that input from two separately proved scalar theorems.

## AWA6. Contradiction, parameter dependence, and limits

RGL's positive-volume communication, with AHE4's uniform modulus,
excludes the nontrivial LSP spatial label. The exact negation is therefore
false, proving existence of some finite L_*, positive exponent and
finite estimate constant depending only on
d,s,lambda,Lambda,C_A,R,B.

The internal replacement C_A ->max(C_A,lambda) is structural and does
not add an unlisted parameter. No positivity assumption on the separate
summands is introduced. Only small original increment windows were used;
large receivers remain governed by the original stable upper bound.

ISSUES: None requiring correction to frozen AWH.

MOST_FRAGILE_STEP_RECONSTRUCTED: Joint angular/Gram/h/k compactness,
rather than separate averages; the phase-independent c factor after
window choice and extension; and the exact same-law, same-smoother
AHE application after removing J.

The theorem still requires fixed C_A,R,B on its sufficiently long
windows. Ellipticity alone supplies no such approximation. The audit
does not assert any unrestricted or passive-law resolution of the
saved classical target.

