# Independent audit of ballistic contact curvature and maximal tag retention

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

**Reviewed source:** `notes/contact_ballistic_full_curvature_and_maximal_tag.md`,
exact Git blob `2b5640f82696ff83b0d2f52d53e42b67548c7278`
(**BCR35-contact**). The auditor did not contribute to the reviewed
ballistic construction or its stronger negative-curvature reserve.
Its VCR input, exact `dad8a999edbd182351d28f9c40f3757328e8672c`, was
independently reconstructed in the full and receiving-tail delta audits
already saved in this directory.

**Verdict: NO_GAP_FOUND in the stated finite-law auxiliary theorem.**
The pointwise and almost-everywhere branches have different retained
source resources, and the source keeps that distinction. All true exit
values, full tails, and the finite-stage order of choices remain explicit.
No communication theorem or unrestricted target conclusion follows from
this audit.

## 1. Full negative curvature and the almost-everywhere repair

For the paired positive and negative parts `P,N`,

\[
 L_kG\leq\Lambda P-\lambda N.
\]

The original pointwise inequality therefore implies
`YG>=B_G+lambda N-A alpha-Lambda P`, exactly as claimed. The full
negative curvature has a favourable sign and is not cancelled against
the positive part.

In the almost-everywhere branch, the premise
`Gamma_k(G)<=4B_G` and the lower row bound imply
`B_G>=Gamma_lambda(G)/4`. After truncating the three constant-row
integrals at `|w|<=R`, discard the nonnegative exterior parts of `N` and
`Gamma_lambda` and pay the exterior positive part by `C Lambda R^-sigma`.
The resulting inequality has continuous terms on the source interior:
`YG`, the truncated `P,N,Gamma_lambda`, and the constant source bound.
It thus extends from almost everywhere to every source point there.
Restoring the full `N` and `Gamma_lambda` costs another
`C lambda R^-sigma`. This reconstructs `(B3)` with

\[
 H=\Gamma_\lambda(G)/4+\lambda N,\qquad
 \epsilon_R=C(\Lambda+\lambda)R^{-\sigma}.
\]

This step does not evaluate a chosen representative of the rough row,
source, or birth along a singular ballistic law. It also does not retain
an arbitrary original `B_G` representative in the a.e. branch. Original
jump energy is recovered there only by
`Gamma_k<=(Lambda/lambda)Gamma_lambda`, as stated.

Contact attainment under a merely Borel far exterior is covered by the
VCR receiving-box hypothesis: the radius exceeds
`2 sqrt(2/q0)+1`, so approximate supporting contacts are confined to the
finite classical receiving region. The independent delta audit proves
this localisation before using compact attainment or selection.

## 2. Deterministic near-contact occupation and the normalised ledger

The law consists of finitely many complete barycentric velocity resets
and deterministic flights between them. A live post-reset point is a
genuine velocity contact. During a live flight of length at most `Delta`,
velocity is unchanged and position moves by at most `R_src Delta`.
The fixed-stage moduli of `G` and `P^R` therefore give the displayed
integrated positive-curvature excess `e_Delta^R->0`. No stable-noise
exceptional event is needed. Restricting the nonnegative error integral
at an additional stopping time can only decrease its expectation.

For `a=(1-G)/q` and `q'/q=v_q`, division of the contact estimate by `q`
gives exactly `C a^gamma`, because `beta+gamma=1`. The scalar maximum is

\[
 \sup_{a\geq0}(C_0a^\gamma-v_qa)
   =\beta C_0^{1/\beta}\gamma^{\gamma/\beta}
     v_q^{-\gamma/\beta}.
\]

Here `C0=C Lambda`, since the complete collision was removed. The source
and receiving-tail errors integrate to
`(A alpha+epsilon_R)(1-exp(-l))/(q0 v_q)`. At each reset, before
inspecting whether its receiver exits, the conditional normalised deficit
drop is `-W/q-(1/2)E|Delta V|^2`. The complete contact law has mean
velocity displacement zero and conditional variance at most `2/q0`, so
finite-law integrability is available before applying the resulting bound.

These identities give `(B7)` at every bounded stopped horizon. A reset
which causes the stop is included with its actual receiving value. The
indicator that a scheduled reset is reached is known before its random
receiver is sampled, so stopping at a reset does not destroy the
conditional mean calculation. The terminal quotient uses the actual
`q(rho)`, frozen at exit; it is not retrospectively divided by `qf`.

## 3. Full absolute curvature and material action

At deterministic times the live subprobability obeys `E[1_live a]<=E_B`.
Concavity gives `E[1_live a^gamma]<=E_B^gamma`. Integrating in time and
restoring the explicit positive-curvature tail yields `(B8)`:

\[
 E\int P/q\leq CT E_B^\gamma
       +e_\Delta^R/q_0+CT R^{-\sigma}/q_0=\Pi_B.
\]

Since `H>=lambda N`, the normalised ledger also gives
`E int N/q<=E_B/lambda`. Combining these estimates controls
the **absolute paired curvature** `P+N`. The bounds on
`|L_kG|` and `|(L_k-L_lambda)G|` then follow directly from the row
ellipticity. This is not an assertion that the uncompensated absolute
first-difference integral is finite when the order is at least one.

The exact first-order chain between resets is

\[
 E\int_0^\tau\frac{YG}{q}
 =\frac{D_0}{q_0}
   -E\frac{1-G(\tau,Z_\tau)}{q(\tau)}
   -v_q E\int_0^\tau\frac{1-G}{q}
   -E\sum_j\frac{g_j}{q(r_j)}.
\]

Both normalisation and mean reset gain have the displayed negative sign.
At a fixed stage `YG` is bounded on the source buffer, so this signed
calculation is justified before the uniform absolute estimate is proved.
The lower source inequality bounds
`(YG)_-<=A alpha+epsilon_R+Lambda P`. The identity
`|YG|=YG+2(YG)_-` proves `(B12)`. Repeating without the `q` normalisation
gives the simpler unweighted formula in the source. No differentiation of
a contact selection or density integration by parts is used.

## 4. Reset feature squares and the maximal tag

Pure ballistic evolution has the exact chain `Y(G^2)=2G YG`; it contributes
no fictitious diffusion-chain energy. At a reset,

\[
 E(G_+^2-G_-^2\mid\mathcal F_-)
   =2G_-g_j+E(|G_+-G_-|^2\mid\mathcal F_-).
\]

Normalising `1-G^2` by `q`, using `1-G^2>=1-G`, and applying the scalar
maximum with `2C0` proves `(B13)`. The initial, source/tail, and mesh terms
are doubled; the new scalar constant has the stated power of `2C0`.
The nonnegative birth and mean-gain terms can be dropped. Original jump
energy was already paid through `H` in the preceding ledger.

Stopping that same ledger at the first strict loss of the own tag,
`1-G>zeta`, gives a terminal quotient at least `zeta/qf` on the crossing
event. All additional ledger terms are nonnegative and the stopped mesh
error remains bounded by its original budget. Monotone thresholds give

\[
 P\{\sup_{r\leq\tau}(1-G(r,Z_r))\geq\zeta\}
    \leq q_fE_B/\zeta.
\]

The argument applies to jumps that cause source exit because their real
receiving feature is retained. Between the finite resets the live feature
is continuous; after true exit it is frozen. Integrating the bound
`min(1,e/zeta)` for `e=qf E_B<1` gives
`E sup(1-G)<=e[1+log(1/e)]`, exactly `(B15)`.
The common-feature conclusion remains conditional on the complementary
product estimate on the actual compact, with no unbounded-receiver floor
being assumed.

## 5. Reference flight, vertical gradients, and native limit order

The velocity reset sum is a square-integrable martingale. Its total
expected square is at most `2E_B`, hence Doob gives a maximal square
bound `8E_B`. Position is its continuous time integral added to the
deterministic reference flight. This is an exact identity, not an original
rough-row coupling.

At a smooth contact the global upper parabola for `G` has minimum
`G(v)-|grad_v G(v)|^2/(2q)`. Since it majorises a globally nonnegative
field, this minimum is nonnegative. Therefore
`|grad_vG|^2<=2qG<=2q`, with the stated sign. Uniform continuity of the
vertical gradient on the fixed source compact transfers this estimate to
the near-contact ballistic segments after choosing the mesh sufficiently
small. This provides no corresponding spatial derivative bound.

For `qf=alpha^(r_*)`, `l=c log(1/alpha)`, and `r_*+c<1`, the initial/source
terms and scalar inverse-log term tend to zero. The finite receiving
radius is chosen before the classical stage, both to contain all possible
contacts and to pay `T R^-sigma/q0`. The mesh is chosen last for the actual
fixed-stage moduli. Then `E_B`, its square-feature version, and `Pi_B`
tend to zero. The vertical-gradient conclusion additionally needs
`r_*>0`, as the source states.

## 6. What this audit does not establish

The law has full original curvature/material resources and a maximal own
tag. None of these calculations identifies its changing native field
along a separate free-flight path or proves overlap of two differently
labelled laws. The cited forecast-lattice constructions concern a weaker
package without the full original source and genuine-contact conditions;
they do not contradict the reviewed theorem. A communication or
source-paid field-comparison theorem remains the next obligation.
