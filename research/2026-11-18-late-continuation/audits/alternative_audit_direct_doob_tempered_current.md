# Independent audit of the direct Doob-law tempered current

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Target: **DQC31 v1**,
`../notes/root_direct_doob_tempered_brier_current.md`,
frozen blob `8b2f0dc47f39b83652e51bdf1b3de2193603f9b8`.
Verdict: **NO_GAP_FOUND in the direct-law current, its entropy
payment, the transferred faces, and the conditional reduction.**
The two signed coefficient gates remain unproved.

The complete target was read. DBC31, CST31, NCC31, TKH29 v2, PBS29
and NTF31 were read completely in this continuation; their exact
identities were reconstructed in the preceding CST and NCC audits.
The observation of working directly on Q was also derived separately
by this auditor before reading the present candidate. That provenance
does not substitute for checking the complete written current below.

## 1. The changed drift is present in the actual generator

The positive bounded likelihood has jump ratio `s=h'/h` because its
finite-variation factor `exp(-C)` is continuous. Predictable jump
covariation with the original test martingale gives

    A_Q phi-A_P phi =int q(s-1)[phi(z+w)-phi(z)] nu(dw).

In a compensated notation the actual row is `qs` and its small-mark
drift correction is `int_(|w|<=1) wq(s-1)nu`. These combine into
the displayed full first difference. Thus DQC3 is exact; using only
the compensated row difference would have omitted a term, but the
candidate does not make that omission. At fixed classical live
localization, both field and smooth test increments are `O(|w|)`,
which justifies their product near zero.

The density remains fixed at its literal positive true-box receiver,
so bounded optional sampling gives
`Q(tau_j<=H)<=eta_(alpha,j)/m0`. There is no additional clock stop.

## 2. The reference even row can be paired without pairing the new row

On the actual Q color measures, split the generator exactly as DQC3.
The part with the original even bounded row q has conditional output
coefficients `A_i>=ell` after subtracting the deterministic TKH row.
PBS's paired Brier identity therefore gives its exact `J_q`, followed
by `J_q>=ell D_r/2-V_r`. This is an algebraic identity for the actual
Q prior at the instant in question. It does not assert that Q has
the original physical characteristics.

The remaining asymmetric generator contributes precisely DQC8.
Entropy duality with the bounded backprojection increment gives

    R_r>=-eta kappa_Q-(e/(2eta))
                       sum_i int mu_i^Q q|Delta B_i|^2 nu.

Translation, normalized-kernel Jensen, and the two Brier derivative
bounds put the sender square below `4 Lambda' D_r`. Hence
`eta0>=8e Lambda'/ell` consumes at most `ell D_r/4`. This proves both
DQC10 and DQC11 with their stated coefficients. The forward entropy
is already integrated on Q and has the required orientation; no
factor `exp(C)` or old-law weighted source is silently substituted.

The actual native h compensator has been removed by the likelihood's
finite-variation factor. There is no `S_h` in this direct-law generator
calculation. Keeping the original-law reserve in DQC would be invalid;
its explicit absence in the candidate is essential.

## 3. Coarse and fine information are on that same probability law

The initial tagged likelihood is `h0/m0`. Its L1 difference from the
original entrance is at most `2(1-m0)/m0`, so the fixed positive
coarse kernel overlap survives for sufficiently small fixed theta.
No renormalization of a selected color or posterior bit is used.

At each deterministic live time, density consistency and `C>=0`
give the stronger positive phase-measure domination

    mu_i^Q <=m0^(-1) h mu_i^P.

Convolution preserves it, and Brier is increasing in each coordinate
and homogeneous of degree one. Thus `E_Q<=m0^(-1)E_(hP)` exactly.
The already checked common-fold central/tail fine estimate transfers
with that single bounded factor. In particular its exponent remains
`theta K/4+o(1)` at `r_f=alpha^(sigma K)`, and the static bad-source
mass and exponentially small observation tail also transfer. The
classical/true-box limit is still taken first at fixed alpha.

Any positive original path budget likewise transfers through
`D_H<=1/m0`. That transfer alone does not identify a changed Q drift;
the candidate explicitly leaves the extra generator term in DQC3.

## 4. Conditional conclusion and boundary

Integrating DQC10 gives the exact sufficient sign DQC16. The paired
square implies that DQC17 is a stronger sufficient condition. Under
either condition, the Q entropy and box receipts cost `O(theta)` and
`o_j(1)`, while the fine face tends to zero. Choosing theta small
first and alpha small second would contradict the positive coarse
face. Neither signed condition is established in the note.

The crude coefficient bound `V<=CE/r` would reintroduce the unpaid
singular age multiplier. The direct-law current removes the separate
compensator-clock receipt but does not remove that coefficient problem.
NCC's original-law reserve gate and DQC's direct-law gate are different
signed quantities on different actual priors, as correctly stated.
