# Independent audit of the contact decoder's sharp-modulus exclusion

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

**CANDIDATE_VERSION:** `notes/communication_contact_decoder_sharp_modulus_failure.md`, exact `2168eeabdf06b4aa9a8532bdcee8c54b9d3559cc`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent reconstruction of the new exclusion. The reviewer authored the SCE/SNC constructions, but did not author this peak-pair calculation. The exact frozen source and the previously retrieved complete ZBU32 statement were inspected. This is a mathematical review, not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the exact two-peak values for SCE/SNC, the coefficient-one native same-time gauge from ZBU32, the logarithmic spacing bound, the compact O(alpha) correction robustness, and the published parameter exponent. This is an exclusion of the displayed periodic candidate fields, not a theorem excluding every encoding or a counterexample to the original target.

**VERDICT: NO_GAP_FOUND** in the stated scope.

## Reconstruction

At initial time and v=0, x=0 belongs to the first exact decoder plateau and x=L a1 to the second. Each own cap is evaluated at two lattice nodes. Its value is b=1-2q0 psi(0). The strictly positive interior bump in SNC vanishes on these contact bands, so the same b applies. The complementary product exp(-1/2) gives

    G0(0,0)=b,
    G0(L a1,0)=exp(-1/2)/b.

For the explicitly tested field U=-2 log G0, the exact signed difference is 1+4 log b. The own normalized height H0=-2 log b/alpha therefore rewrites that difference as 1-2alpha H0. The signs and factors of two all agree.

The ZBU32 source, exact `13364903477669cc33c67f721b252a011b191c57`, explicitly states the coefficient-one same-time modulus with gauge

    (|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8).

At equal velocities its alpha power is (L|a1|)^(alpha/(1+sigma)). If H0<=C_H, positivity holds for alpha C_H<=1/4. Taking logarithms of

    1-2alpha C_H <= exp[-alpha log(1/(L|a1|))/(1+sigma)]

and using -log(1-u)<=2u for u<=1/2 gives exactly

    log(1/(L|a1|))<=4(1+sigma)C_H.

This requires no asymptotic expansion in alpha log(1/L); the logarithmic inequality is valid throughout the displayed range. It rules out shrinking L with uniformly bounded H0.

An O(alpha) correction at each of the two phases changes their difference by at most 2C_B alpha. Replacing C_H by C_H+C_B is therefore valid. The note correctly does not claim that an arbitrary normalized native field equals alpha F0 without that comparison.

For the actual mollified parabolic cap, psi(0)<=C r eta: near a lattice cusp the unmollified cap is bounded by r|s|/2, and the mollifier is supported in |s|<=eta. Thus H0<=C q0 r eta/alpha. The exponent is

    1/8+1+1000-1/4=8007/8.

This tends to zero for the published parameters. Translating only the observed second cohort by an integer spatial period leaves the globally present nearby peak at L a1 unchanged, so the same exclusion applies to that variant.

## Scope check

The complete argument uses the sharp native modulus as an additional global premise. SCE/SNC never asserted it and explicitly retained that gap. The result therefore strengthens the diagnosis of those auxiliary countertests without invalidating their actual-law resource calculations or independent audits. Its failure mechanism is independent of SCF's full-source estimate, as the source states.

**ISSUES / REQUIRED REPAIRS:** None found.
