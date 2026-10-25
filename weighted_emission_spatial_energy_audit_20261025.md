# Whole audit of weighted annular emission and spatial pair energy

Date: 2026-10-25. Reviewer: `/root/uniform_switching`.

## Frozen candidate and verdict

Candidate: `weighted_emission_spatial_energy_20261025.md`, complete WES1–WES4
and its limitations, frozen blob
`da320c6b8e3e939335793bc03fbe0229f00dc22a`.

**Verdict: NO_GAP_FOUND in the complete stated auxiliary scope.**

The first version read was `63bec0473dbe2bc4899443d1e2393f82637e3f0f`.
During review its SCE citation and the reference-law/interior-path distinction
were updated as described below. The reviewer read and verified the revised
bytes. No change to the weighted inequality or its proof was required.

This is a manual mathematical review by a separate worker. The reviewer shared
the research context, previously developed the FVA/PVB/SR auxiliary probes,
and exchanged messages with the author and root. The reviewer did not author
WES or its load-bearing JWP/JOC/SCE/FDC inputs. This is neither a fresh-context
review nor a formal proof certificate. No correctness conclusion was inferred
solely from an earlier audit label.

## Scope and source provenance

The following sources were read and their needed steps reconstructed:

| Source | Frozen blob | Used scope |
|---|---|---|
| `annular_emission_budget_20261025.md` | `94dc58c677f4bcdb9c5a8521723debe0fb82a8c2` | AEB1–4 actual windows and compensation |
| `joint_weight_core_persistence_20261025.md` | `d86cd4a07d12ca1c0ccff61dee5d3648b0e4fadc` | JWP relative tests and core clock |
| `joint_weighted_odd_center_20261025.md` | `7b25f6ba0fcc2b792e0ab3db79710a84a4f61558` | whole-product score, local root, relative bounds |
| `stopped_core_emission_20261025.md` | `f6d4762c467ba7ad8d475da0f179fc1f2c70845e` | repaired SCE1–3 |
| `fractional_dispersion_core_transfer_20261025.md` | `4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de` | FDC1–3 for sigma<=1 |
| `annular_emission_killing_20261025.md` | `8aed2cc2769337ac9293a911638f94e78b54a17b` | allowed killing and moments |
| `multiscale_center_coherence_20261025.md` | `612e708e741ea91a2bdadbd6b6ecd1dd4bec3e60` | MSC4 quadratic pair input |

The complete dependency audit `joint_core_emission_audit_20261025.md`
(`0a046eec64ffdd4734485c7946fba545640644bd`) and the complete OPI/FDC audit
`fractional_dispersion_core_audit_20261025.md`
(`765dd22211f9372b5f67e0e0dc3bd420a5d3249f`) were also read. Their provenance
and scope restrictions remain separate from this review.

WES assumes an existing actual law, the stated common-time chain rule, and
the explicit pair-dispersion input. Its unconditional applications within
those actual-law settings are d=1, sigma<=1 via FDC, and sigma>1 under the
specified first-large-jump killing via MSC4/AEK. No construction of an
arbitrary limiting rough process, joint-root choice across scales, boundary-
killed reference field, projected UI, or target Holder estimate is covered.

## 1. The raw p-dispersion really supplies the labelled strong root

At a base (t,x,v), divide by the positive spatial mass m_delta. The raw
posterior has p-th displacement moment at most theta r^p. Therefore its mass
outside `|w-v|<=gamma_s r` is at most theta gamma_s^(-p). Also, writing
`A=1+(x-y)^2/delta^2`,

    W/phi_delta=[1+(w-v)^2/(A r^2)]^(-a),

so

    0<=phi_delta-W<=C phi_delta min(|w-v|^2/r^2,1)
                    <=C phi_delta |w-v|^p/r^p.

The last inequality is valid for every 0<p<=2, including p=2. Thus M at center
v is at least `(1-Ctheta)m_delta`, and its W-posterior has a nearly total
narrow core. The choices in WES2 can be made in their stated order: first
gamma_s and epsilon_s small enough for the desired root displacement and
recentered fraction, then theta small enough to imply them.

The JOC score is the derivative of the entire compact product, so
`F=r^2 grad_b Z` exactly, including the b-dependence of W. Its Jacobian in b
is negative definite in the small core ball. This gives one locally unique
root b close to v. The uniform bound `|grad_b log W|<=C/r` compares M before
and after that displacement, hence `M(b)>=c_M m_delta`. The recentered bump
deficit is bounded by the squared core radius plus its small outside mass,
so `Z/M>=1-theta_1` follows as claimed.

The local implicit-root charts give a Borel selection on eligible states.
The rule is fixed from the pre-jump velocity, the deterministic fields and
the branch near that velocity; it does not inspect the future mark. A distant
weighted cluster is not selected after the jump. D_p may be infinite at some
bases in the full heavy-tail law; then that state is in the complementary
source class, and the assumed integrable pair budget handles it. No extra
pointwise velocity moment is needed.

## 2. The predictable weight and the post-jump conditioning are legitimate

The anchor weight is `A_s=m_delta(s,X_s)`. It is nonnegative and bounded by
delta^(-1), because the reference law has mass at most one. X is continuous.
For the allowed actual laws the bounded spatial convolution has a continuous
common-time version: at deterministic times the permitted killing has no
atoms, and bounded continuous tests of the continuous position pass by
dominated convergence. Hence A_s is determined before the annular mark.
No time derivative of the unweighted spatial convolution is used here.

For each fixed scale, enumerate the finitely many annular jumps. Condition
on each complete post-jump sigma-field. SCE's first-exit argument makes the
continued core persist on the good noise/survival event; this is not an extra
unpaid future event. That event has conditional probability at least3/4, and
its final occurrence implies every prefix event. Thus its expected retained
duration is at least3h/4. Multiply by the already determined weight and
source predicate, then compensate only the predictable annular count.

The annular lower intensity is a fixed multiple of lambda r^(-sigma), and
`h=epsilon_time r^sigma`. Their product gives exactly the constant scale-free
factor in WES3.1. No independence of the future from the anchor state, change
of measure, or free-flight substitution occurs in this step.

## 3. The receiver charge uses the old root and the actual law

At every retained receiver, the continued anchor root obeys
`|V_t-b_t|>=(1-3eta)r`; its W-posterior has at least1-epsilon_0 mass in
`|w-b_t|<=gamma r`. For gamma<(1-3eta)/2, every velocity in this core is at
distance at least c r from the actual receiving V_t. Since phi_delta>=W,

    D_(p,delta)(t,X_t,V_t)
      >=c r^p M(t,X_t,b_t)
      >=c r^p m_delta(s,X_s).

The last inequality uses both SCE's relative lower bound along the same
branch and WES2's initial comparison. There is no comparison with a fresh
root selected from the receiving V_t. That distinction avoids the earlier
branch-selection problem.

At one scale and one observation time, two retained anchors are impossible:
the later annular jump has size>r, whereas the earlier good window forbids
every subsequent jump of size at least eta r/4. This uniqueness is pathwise,
even when the two possible anchors would have selected different roots.
Consequently the sum of their source weights is bounded by the displayed
receiver D_p charge. Taking actual surviving-path occupation gives exactly
the product-law integral B_p(T), not a shifted posterior sampling law.

## 4. Complementary source states and the final collar are fully paid

On ineligible source states, `D_p>theta r^p m_delta`, hence
`m_delta<theta^(-1)r^(-p)D_p`. This bounds their weighted source occupation
directly by the same B_p(T). Combining it with the emitted eligible-source
bound covers the entire interval [0,T-h].

The remaining interval has length at most h and
`int m_delta dmu_t<=delta^(-1)`. Its cost is therefore precisely
`h/delta=epsilon_time r^sigma/delta`, including T<h. At
`delta=Lr^(1+sigma)` this is `(epsilon_time/L)r^(-1)`, which is bounded by
C r^(-p) because p>1 and r<=1. Thus the stated bound

    int_0^T int int phi_delta(x-y)dmu_t dmu_t dt
       <=C(B+1)delta^(-p/(1+sigma))

has the correct exponent and includes its terminal collar. The missing
normalizing constant of phi_delta only multiplies the dispersion budget and
other structural constants; it does not change any scale exponent.

For the existing inputs, FDC's exponent p=1+beta is strictly below1+sigma
and gives a uniform bound on the signed collision term through the actual
difference-velocity slab estimate. Above sigma1, MSC4 uses a linear-velocity
pair test with transport derivative phi_delta(v-w)^2; its bounded-killing
term is signed but bounded by first moments. AEK supplies those moments for
the stated killed law. No full stable second moment is introduced by WES.

## 5. Projected conclusions and the exact limit

The lower bound `phi_delta>=c/delta` on |x-y|<=delta gives pair closeness
at most C(B+1)delta^alpha, with `alpha=1-p/(1+sigma)>0`. Monotone convergence
first excludes diagonal product occupation. Layer cake then gives finite
spatial q-Riesz energy for every q<alpha, and therefore no spatial atoms at
almost every time. For scales beyond the small structural range the trivial
mass bound supplies the remaining part of the layer-cake integral.

The high-density estimate is just Markov applied to the weighted spatial
mass, and its threshold is H delta^(p/(1+sigma)), exactly as displayed. A
singular measure may have finite positive-order Riesz energy. None of these
deductions implies spatial absolute continuity, projected spacetime UI, or
the one-threshold escape needed in the full research target. The source
preserves this limitation explicitly.

For provenance, `moment_bridge.md`, MB1 at blob
`964c1de981eb600c2f4a7460fc57f02555db60d5`, already proved a positive spatial
correlation exponent and non-atomicity. The reviewer read that calculation
after the author pointed it out. WES is therefore not the first atom-exclusion
result in the repository. Its distinct assertion is the weighted coercive
inequality WES3.5 and the exponent obtained from its available p-dispersion
input. For example, in the FDC range a compatible slab exponent kappa permits
sigma-beta to approach kappa from below, yielding correlation exponent near
kappa/(1+sigma), instead of MB1's kappa/(kappa+1+sigma). No universal sharpness
claim or comparison outside matching hypotheses is included in this audit.

## Clarification made during review

The original WES dependency line cited the pre-repair SCE version. Repaired
SCE permits only a global reference law with bounded-hazard or first-large-
jump killing; a domain boundary may additionally stop the receiving path,
but may not silently kill every particle defining the positive weighted
fields. Otherwise an uncontrolled boundary loss enters their derivatives.

The WES author updated its SCE hash and made that distinction explicit in
WES1 for M,Z,F,m_delta,D_p. The main global theorem and weighted calculation
were unchanged. The final verdict applies to the revised frozen candidate
listed at the start of this audit.
