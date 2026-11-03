# Audit: heavy-source endpoint orders and the signed current anomaly

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the stated fixed-positive-copy, conservative
pure-jump scope. The result concerns signed source-age currents, not
the original sharp-family sign or the target Holder estimate.

## AHS1. Frozen audited statement

Read in full:

- alternative_heavy_source_current_anomaly.md,
  blob 5499314ecec49b676bad986455ff3de0764fca42;
- its SFE dependency, alternative_signed_fractional_source_age_current.md,
  blob 6bfbe0aa1e39929c97734233957dd037f3a72a4e.

The SFE proof was independently reconstructed in
communication_audit_signed_fractional_source_age.md,
65bf836130269a96f70f7d718a81abafeb498ca3.
This audit checks the changed endpoints and the actual calibration,
rather than substituting a formal stable source for the finite channel.

## AHS2. The extended range

For sigma<=gamma<min(2,1+sigma), the genuine finite density
Gamma_gamma(z)=c_gamma(1+|z|^2)^(-(d+gamma)/2) is bounded by a fixed
multiple of |z|^(-d-sigma). At gamma=sigma the ratio tends to a finite
constant at infinity; there is no strict-tail inequality required.

The relative stable-copy estimate used in SFE9 remains valid at
gamma=sigma. In its far spatial convolution the extra term is
C|x|^(-d-gamma); at equality it is still bounded by the same
C|x|^(-d-sigma) copy tail. The second-difference remainder still has
order u^2. Its proof needs gamma<2, not gamma>1.

The normalized errors in SFE22 have positive exponents
2-gamma, 1+sigma-gamma, and gamma. Thus the same normalized limit
holds throughout HSA1 on a FIXED positive copy rectangle. No uniform
claim as the lower copy horizon tends to zero has been added.

## AHS3. Source moments and finite currents

For weighted LVM choose

    max(0,sigma-1)<beta<sigma/2.

The original row pays its 2beta moment requirement. The distinguished
finite source only needs its beta moment in the true POST-source
term, and beta<sigma<=gamma guarantees that moment. An integrable
first source moment is not used by the local weighted moment proof.

For gamma<=1 the finite source can still be realized by its finite
Poisson count and almost surely finite marks. Symmetric truncation is
the convention relevant to the generator; no nonexistent ordinary
first moment is inserted into a compensator calculation. The bounded
focal Dynkin estimate and convolution comparison are uniform in the
source mark, so their constants are unaffected by its infinite mean
absolute value.

Consequently each fixed-eta spatial current has the same legitimate
weighted-LVM cutoff passage as SFE. This does not say that these
currents are uniformly bounded as eta tends to zero.

## AHS4. Cauchy and subcritical coefficients

For gamma=1 the stated c_1 is the standard d-dimensional Cauchy
normalization. With L_1 as SFE's UNNORMALIZED second-difference
generator, c_1 L_1 has Fourier symbol -|xi|. Therefore the leading
ballistic source convolution is exactly the Cauchy semigroup C_u.

Averaging C_u with eta^-1 exp(-u/eta) on the infinite positive lag
line gives the resolvent (Id-eta c_1 L_1)^(-1). HSA retains both the
finite upper lag t and the seed, so this resolvent description does
not erase the true initial face. On a fixed positive-time buffer its
replacement error is exponentially small.

The perspective derivative of the leading correction is
-c_1 D_1. The actual-future error is O(eta^(1+sigma)) at fixed blur,
which is o(eta), while the formal refit square is O(eta^2).
The bulk age reaction divides the first-order information difference
by eta; the four face differences themselves are O(eta). This gives
the finite NEGATIVE defect relative to lambda_0 W in HSA3.

For gamma=sigma<1 the same normalized expansion has prefactor
eta^(sigma-1). A positive debit therefore gives W_eta tending to
negative infinity, with exactly the sign written in HSA5.
Convergence of the observed colored mass in L1 is compatible with
this because the reaction multiplies its information difference
by eta^-1.

## AHS5. Actual constant-row calibration

The two spatial anchors with the same additive stable velocity law
have positive-time spatial marginals which are distinct translates
of one isotropic stable density. Independent EWR copy convolution
preserves this form and strict positivity. If D_gamma were zero,
the strictly positive Levy kernel and positive density would make
the posterior invariant under almost every translation. It would be
constant, making the equal-mass translated densities equal. Their
Fourier transforms exclude that equality for distinct anchors.
Thus the weighted debit is strictly positive and finite.

For this additive original law, splitting off the finite designated
Poisson channel is exact. Its Palm event inserts one actual source
mark while retaining the independent remainder and all other source
events. The terminal spatial cohort is therefore exactly the
ordinary law convolved with the law of (t-s)Z. This verifies the
claimed zero remainder for the calibration; it does not invoke a
different row or a posterior refit.

The calibration has no vanishing sharp-profile energy or fidelity
premise. The finite anomaly and negative divergence are consequently
valid diagnostics of general source-age CURRENT transfer, without
constituting counterexamples to the target or an upper bound for
the original EWR current.
