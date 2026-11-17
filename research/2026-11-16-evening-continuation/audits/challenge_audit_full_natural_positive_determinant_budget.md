# Independent audit of the full-natural positive determinant budget

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.
CANDIDATE_VERSION: NPB26 v1,
notes/fourier_full_natural_positive_determinant_budget.md,
Git blob 1aff6da9550216b94bb85c7d022890844f31ba98.
VERDICT: **NO_GAP_FOUND in the stated positive-budget and conditional
interpolation scope.** No negative determinant budget, density, or
unrestricted communication is certified.

## Review provenance

I read the complete frozen candidate, the complete inherited PWI
(blob 1d762b3b0f152ea96e8d4ef8a0125599f144223c), and the relevant
MPE/NML full sources. I independently reopened Denis Serre's primary
paper, arXiv:1803.02641v3, through
https://arxiv.org/pdf/1803.02641, whose first page identifies version 3.
I read the determinant-measure definition on printed page 5 and
Theorem 2.2 with its measure-valued extension on printed page 6.
The ar5iv transcription was available as a secondary rendering of
the same primary paper; the PDF itself supplied the exact statements.
The explicitly versioned PDF URL initially failed, but the unversioned
URL returned v3 successfully. No theorem was accepted solely from
a repository summary.

This is an independent written LLM mathematical audit. I authored BCV
and contributed to the scalar NVR discussion, so that dependence is
disclosed. I did not author NPB's spacetime-tensor application or its
ridge divergence calculation and reconstructed those separately.
No computation or external expert certification is claimed.

## 1. The sourced measure theorem

Serre defines the determinant-root measure using the matrix density
relative to its positive trace measure. Homogeneity makes this
definition independent of any common dominating positive measure.
Theorem 2.2 and its immediately stated measure extension apply to a
positive symmetric matrix measure with finite row divergence and
finite normal trace on a smooth bounded domain. They give the
determinant-root density in the conjugate Lebesgue space.

For a finite whole-space tensor, multiplying by a positive compact
cutoff adds at most C||A||/R to the divergence and creates no exterior
normal trace in a larger ball. On the inner ball the determinant
measure is unchanged. Passing R to infinity gives NPB2. This is
precisely PWI's inherited whole-space reduction, not a new theorem.

## 2. Actual full row and true time boundaries

The genuine eta start and d+2sigma>2 provide a finite full second
moment on the fixed horizon. The earlier NML v2, blob
4e3c82f3e99140dcb5623cce6f500514d923e758, already supplies this
path-moment input. BCV/NVR reconstruct the needed natural generator
bounds. In particular |L_QV|<=C<V> includes the canonical drift and
all receiving tails; the natural row is not incorrectly treated as
even or bounded by a constant multiple of the original row globally.

For A_0=int(1,v) tensor (1,v)mu_t dt, symmetry and positivity are
immediate and its total mass is controlled by the second moment.
The top-row divergence is zero in the open strip. The lower-row
divergence is int L_QV mu_t dt. Extension by zero gives PLUS the
actual initial column (rho_S,j_S) delta_S and MINUS the actual
terminal column (rho_T,j_T) delta_T. These signs agree with the
distributional derivative of 1_(S,T). The endpoint total variations
are at most 2+E|V_S|+E|V_T|. Hence NPB1 and NPB4 are sufficient.

No stopped endpoint, receiving cutoff, or substituted initial law
appears. Localization of the first/second velocity moments is paid
by the stipulated full moment range. The theorem does not need the
third moment required in a separate pressure-entropy flux.

## 3. Disintegration and the singular determinant conclusion

Relative to the actual spatial occupation rho, the block density is

    [[1,vbar^T],[vbar,E(V tensor V)]].

Its determinant is det Sigma_0 by the Schur-complement identity.
Thus its determinant-root measure is
(det Sigma_0)^(1/(d+1))rho, exactly NPB5. Applying the primary theorem
shows that this measure has no singular component. On rho_s this
forces det Sigma_0=0; it does not force rho_s=0.

On the absolutely continuous part rho=r dt dx, raising the root
density to (d+1)/d gives
r^(1+1/d)(det Sigma_0)^(1/d). Both exponents and the singular-part
qualification in NPB6 are correct.

## 4. Spatial convolution and the ridge

Spatial convolution commutes with the distributional row divergence
and contracts its total variation. It also convolves the SAME two
true time-face columns. The added ridge tensor has block form

    [[0,0],[0,zeta m Id]].

Its time column vanishes identically. Therefore extension by zero
does not produce an additional time-face term. Its entire row
divergence is (0,zeta grad_y m) inside the strip.

The kernel is k_(epsilon_0)*gamma_(2a). Convolution by the Gaussian
contracts ||grad k_(epsilon_0)||_1, so
int |grad m|<=C/epsilon_0 uniformly in a. This proves NPB9,
including the factor (T-S). At a>0 the independent Gaussian estimate
C/sqrt(a) is also valid. The covariance convention 2a differs from
HPG's parameter h, but NPB makes that convention explicit and no
factor is lost in this gradient estimate.

The ridged tensor has finite mass for each fixed positive zeta.
Its determinant is m^(d+1)det(Sigma+zeta Id). Applying the verified
theorem in spacetime dimension d+1 gives exactly NPB10, with
exponent q_*=1+1/d and ridge cost zeta/epsilon_0. In particular the
claimed uniformity for zeta<=L epsilon_0 is justified without a
covariance floor.

## 5. Conditional interpolation and limits

The powers in NPB11 cancel:
(3/5)/d+(2/5)(-3/(2d))=0. Ordinary Holder therefore gives the displayed
bound with positive-budget exponent 3/5 and negative-budget exponent
2/5. The negative budget is a separate premise and is not supplied
by a favorable ridge or by the positive determinant theorem.

To obtain the actual unsmoothed spatial occupation, BOTH spatial
smoothing scales must tend to zero. A uniform L^(1+1/d) bound then
allows weak compactness and distributional identification with that
occupation. Keeping a positive Gaussian variance would identify only
an already smoothed measure. The candidate states this distinction.

For an injected or recent population, its literal moment source
would appear in Div A. The candidate does not apply its conservative
bound while silently omitting that source. It also does not infer
two-color overlap merely from a one-law spatial density.

## Scope and minor provenance recommendation

All load-bearing estimates and limits checked above are sound within
their stated hypotheses. No mathematical repair is requested.
The full natural moment input should be credited primarily to the
earlier NML v2, with BCV/NVR as current reconstructions/applications;
that is a provenance-only update, not a changed proof.

The exact remaining mathematical obligation is still the negative
determinant production with its third-pressure flux, ridge/noise
terms and true endpoints. NPB pays the positive determinant side
and no more.

## Version 2 provenance rebind

The auditor fetched and read NPB v2, blob
c5772d2f513c6cbff58ea8ce57999e0ec08ff8a7. Removing only the revised
version header and the added NML provenance section reproduces the
entire v1 text exactly. I checked the added credit against the complete
NML v2 already read. It correctly attributes the inherited full path
moment range and retains the no-projection qualification for a fixed
dimension lift. The NO_GAP_FOUND verdict above therefore also binds
NPB v2, without any change of mathematical scope. The original v1
audit blob cef2134f99bec87b7aaf4c03471bee5bc480407e is preserved.
