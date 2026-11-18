# Independent group horizons and the full marked rectangle

18 November 2026. IGR29 v1. The following comparison uses genuine independent original paths conditional on their single shared bit. Each group has its own observed physical time and horizon. A single boundary group suffices for the fine decision under a global order-statistic rule.

## A section of the original conditional experiment

Split k=mL conditionally independent original paths into m groups of L. Within each group use a common physical time s_a; the times can differ across groups. Keep the OTR29 fixed-cap, independent individual thresholds and the unaltered original physical paths. Each original path has a permanent individual failure time tau_j (including any initial failure). Define C_i at the vector of times and positive observation widths by retaining a tuple iff the count of indices j with tau_j<=s_group(j) is <q. Its conditional mass is >=1-binom(k,q)a^q if every one-block failure probability by the prescribed strip endpoint is <=a. At equal physical ages this is the usual OTR29 population. At different physical ages this is the stated projection of the same independent sampled paths and cutoffs. No claim that these mixed projections are a single chronological joint killing process is needed.

For each deterministic vector the observed surviving density is exactly the sum of status products over |S|<q with each factor evaluated at its own group time and observer. Holding the other group coordinates (or their full external data) fixed, differentiation in s_a is the original kinetic physical generator on the L moving paths, minus its actual boundary measure. Indeed all good-to-failed transitions in that group which remain below q cancel between adjacent admissible status patterns. A boundary at block b in group a has precisely q-1 already flagged other indices; the b measure is the true one-block first-failure receipt xi_i(ds_a,dy_b). Every other factor has its literal good or failed sublaw at its declared time. The no-simultaneous-positive-failure argument from OTR29 applies within the moving group. A separate group is held fixed in this derivative. Initial removals enter the slice's initial mass. Dominant and rare full conservative laws are also valid marginals. Each derivative thus tests the actual marked receiver.

## Faces and source measure

Independently for the m groups sample absolute horizons T_a uniformly on a fixed interval I inside the original physical strip. Take 0<h_f<H<=inf I and s_a=T_a-h_a, h_a in [h_f,H]. Use an observer whose characteristic derivative at fixed T_a is the native matched group derivative, for instance TKH29 or LTH29. Write E=E(T,h) for any nonnegative functional for which along each increasing physical s_a at its fixed T_a
$$
 d_{s_a}E\ge-\Gamma E\,ds_a/h_a-dD_a,\quad \Gamma\ge0,              \tag{1}
$$
with D_a a nonnegative actual signed-current debit bound (including any extra explicit observer derivative). On a positive floor periodicity or invariance in physical time is unnecessary. Define
$$
 Z_\Gamma=\int_{h_f}^{H}v^{-\Gamma}dv,\qquad
 \nu_\Gamma(dv)=v^{-\Gamma}dv/Z_\Gamma.
$$
Let \(\langle E\rangle_{a,b}\) be the average over the whole horizon vector and over the other m-1 widths with product law nu_Gamma, setting h_a=b. Multiply (1) by h_a^(-Gamma) and integrate along that actual characteristic for every fixed choice of the remaining variables. Then for each a,
$$
 h_f^{-\Gamma}\langle E\rangle_{a,h_f}
 \ge H^{-\Gamma}\langle E\rangle_{a,H}
   -\mathbb E_{T,h_{-a}}\!\int_{[T_a-H,T_a-h_f]}
            (T_a-s)^{-\Gamma}\,dD_a(s).                              \tag{2}
$$
Summing is the rectangular divergence version. The singular integrating factor on the displayed boundary belongs to one moving group only. The other widths have their finite normalized volume law instead of terminal face point masses. PBS29 gives Gamma=C L theta(1-theta) for an untruncated affine comparison in a moving group; OSR29 provides its explicit signed conditions. In particular Gamma<=Gamma_*<1 suffices for volume integrability independently of m. Formula (2) still requires an actual estimate of its displayed D_a, which in general is an Euler-weighted receipt, not just its mass.

On fixed native cap groups the boundary mass of one active group itself has the bound
$$
 \mathbb E_{T,h_{-a}}\!\int (T_a-s)^{-\Gamma}\,d|\xi_i^{(a)}|(s)
 \le {Z_\Gamma\over |I|}\,L\binom{k-1}{q-1}a^q.                     \tag{3}
$$
For each b in the group and |S|=q-1, all other failed sublaws have masses <=a, the other good masses <=1. The true b marginal measure xi_i(ds) has total mass <=a and is independent of the chosen T_a. The normalized observations integrate to one at their own widths, including the actual terminal observation here. Fix s and integrate (T_a-s)^(-Gamma) over T_a in I with h_f<=T_a-s<=H; the result is at most Z_Gamma/|I|. Sum the L active bits and their status patterns. This remains valid for singular-continuous true failure measures. Formula (3) holds equally for a phase-independent bounded factor multiplying a native receipt, with the appropriate supremum. If the factor depends on h_a, the exact one-dimensional integral for the factor times v^(-Gamma) can be kept. Costs in other coordinates are averaged under their own volume laws.

## One fine group and the mixed coarse face

Assume L>=2q-1. In any global survivor, at least L-q+1 slots of the selected group are honest good. Let e(h_f) be an upper bound for one honest-good conditional decoder error at its true physical time and width, uniform over that group's horizons. The strict-majority group classifier on that face makes an error of mass at most \(2^L e(h_f)^l\), \(l=L-q+1-\lfloor L/2\rfloor\ge1\), for either surviving color. This counts independent noises on actual good coordinates and holds irrespective of the other widths or observations. If the dominant x is fully unfiltered, its conditional group mistake mass is instead <=2^L(a+e(h_f))^ceil(L/2). For the honest asymmetric affinity use the dominant error to power 1-theta plus the rare error to power theta by splitting the two decisions. No knowledge of the other groups from the classifier is required.

For the compatible LTH29 observation, a mixed coarse face has native unweighted affinity >=mu exp(-Ck theta/mu) under its given original mass and compactness assumptions. For conservative x the fixed-epsilon OSR29 signed coarse lower is (5) of LTH29. All groups share one original bit even though their observed horizons, widths and physical times differ. Every loss in (2), including the cost of time-dependent signed mixing, must be controlled for that precise experiment. In particular (3) alone does not bound an unbounded terminal Euler factor. Nor does this volume comparison allow an observer background to be made small at a face without paying its actual directional derivative.

Sources: OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, matching review d5190ba9f2d942112d2587b01f9521da192aff58; PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c; TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49; OSR29 v1 825c5b088b9cbf7f1a816b08df24c8c3407499ee; LTH29 v1 6679b3c62d035ba8a828de4850313dcc88c04ddd. The independent conditional physical times were considered in parallel with the native-entropy investigation. Here the single fine-face group size and independently averaged boundary-source identity are explicit.
