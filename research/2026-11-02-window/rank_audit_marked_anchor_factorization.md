# Independent audit: marked partner and regular anchored-path factorization

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `current_markov_marked_anchor_factorization.md`, frozen
`b8e3385b0ca602483780fbd86bb7b566e862fe02`.
Verdict: NO_GAP_FOUND in the explicitly conditional MAC scope. This
does not establish the extra Borel-right phase-Markov realization.

## 1. The whole-partner-path mark does preserve first-clock locality

For a bounded nonnegative Phi on the entire independent partner path,
the measure Phi P' is one fixed finite deterministic measure on paths.
Its restrictions to different physical intervals are consistent. Once
the partner is integrated out, the marked meeting clock on (a,b]
depends only on the FIRST phase path on (a,b], together with physical
time. In particular its definition does not inspect the first path
before a or after b.

This is enough for the intrinsic first-clock shift, birth-restriction,
and killing-restriction identities used by MAC. It is not necessary
that the weighted partner measure be Markov, and it generally is not.
The source explicitly retains this distinction. The first phase law
is the original law satisfying MAC's premise (M).

The pointwise domination

               0<=dA_(Phi,*)<=||Phi|| dA_*

pays local finiteness and continuity. MAC's regular clock is p(t,R)dt.
The characteristic measure of the marked clock is consequently
dominated by ||Phi||p m. Its state Radon--Nikodym density exists, and
the same optional/co-predictable Revuz uniqueness identifies the
marked clock pathwise with that state density times dt. Domination
alone would only have produced a random time density; the source
correctly still invokes the additive-functional uniqueness step.

## 2. Arbitrary first-path marks enter only after measure equality

After the pathwise equality dA_(Phi,*)=p_Phi(t,Z_t)dt is obtained, it
can be multiplied by any bounded measurable Psi(t,omega), including a
function of the first path's future. This is multiplication of equal
finite measures, not a stochastic integral or a conditional jump
compensator. Ordinary disintegration against dt Law(Z_t) then gives
MAF4.

If source-category marks are included in the first full path, the
phase-clock equality lifts to that marked probability space because
it already holds for almost every phase path. No phase-Markov property
of the augmented count/history state is being inferred.

## 3. The oriented-pressure normalization and product are correct

Start with the symmetric weighted meeting measure, whose definition
has factor one half. On regular pressure exactly one transverse
endpoint has the ordinary graph velocity. Mapping each pair to the
orientation with that endpoint first combines the two original
orientations. By exchange symmetry its test integral equals the
expected first-anchored clock integral, with no remaining factor two.
Its base marginal is therefore Pi_ac.

Apply the marked-clock identity to product tests in the two full paths
and a bounded base test. Standard-Borel disintegration and a monotone
class argument yield exactly

      Lambda^or=Pi_ac P^bridge_(t,r) tensor Q^off_(t,r).

The anchored bridge is the original full-path conditional law given
the ordinary phase state. It is not a process restarted at a source.
The second factor is the pressure-conditioned OTHER path, and no
ordinary-law identification is made for it. This proves conditional
independence of the two full path marks under regular oriented pressure.

## 4. Mixed pressure and tag constants

MDF supplies the actual pair weight
(1+epsilon M^g_t)(1+epsilon M^{g'}_t) for the perturbed call potential.
The product disintegration makes its regular component
(1+epsilon a_g)(1+epsilon b_g) times the old regular pressure. Thus
the linear coefficient a_g+b_g and quadratic coefficient a_g b_g in
MAF7--8 have the stated normalization. The count-tilted law need not
itself be phase Markov; MDF's adapted-law crossing formula and the
original-law factorization have different roles, as stated.

For a nonnegative actual tag T, the symmetric tag-average pressure has
sigma_T=sigma(a+b)/2. Therefore

       sigma_T-a sigma=sigma(b-a)/2,
       |sigma_T-a sigma|<=sigma_T,
       a sigma<=2 sigma_T.

SCP's actual positive source-pressure estimate then gives the stated
subcritical age bounds, with its original moment and endpoint scope.
This does not assert the false equality sigma_T=a sigma.

For a fixed gap cutoff delta, factorization gives the regular secant
formula MAF11 and the bound 2 sigma_T/delta. The combined
velocity-relative expression in MAF12 cancels exactly to
T_o [eta(v_o)-eta(u)]/(v_o-u), hence is bounded by Lip(eta)T_o.
The source correctly treats this as one combined integrable quantity
and retains the derivative of the rough coefficient eta(u) as unpaid.

## 5. Remaining qualifications

MAC's phase-right premise is essential throughout. ABR proves an
actual Borel-feedback mimic with the same marginals, but explicitly
does not supply that premise. MSO records the remaining selection
gate. This audit therefore does not promote MAF to arbitrary adapted
rows or to the saved whole-graph limit.

The off-endpoint conditional law, the zero-gap signed secant, the
normality of the relevant nonlinear tagged current, and every
ordinary history-tag trace on singular pressure remain unresolved.
Nothing in the factorization removes those obligations.

Supporting materials inspected: full frozen MAF, full MAC and the
previous independent MAC primary-source audit, MDF, and the complete
SCP note at its stated source/moment scope.
