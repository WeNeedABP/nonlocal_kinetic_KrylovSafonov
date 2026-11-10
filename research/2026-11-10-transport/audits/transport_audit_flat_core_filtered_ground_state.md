# Independent audit of the flat-core filtered ground-state transform

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.
Verdict: **NO_GAP_FOUND in the stated fixed-receiver, same-law scope.**

## Exact source and clarification during review

This audit binds

- notes/flat_core_ground_state_for_adaptive_filtered_resets.md,
  version 2, blob c2c49d6b02fec27d1d2b795482503c77d2a5cb29 (**FCG**).

Version 1, 2c36a31bc3db7ce3f7bbf4bf4fbbd5cec0d9b0a5, is preserved at
versions/flat_core_ground_state_for_adaptive_filtered_resets_v1.md.

The full v1 source was read and reconstructed. I requested an explicit
statement that the original product velocity eta belongs to NPC/PFA's
admissible birth class, including its original moment and native-range
hypotheses. Version 2 includes that qualification. I verified that the
rest of the source, from its constant-dependence paragraph onward, is
byte-identical. This is a scope clarification, not a changed estimate.

The full NPC source 6f887c1742cb9e966841b643d2a6ce4421b01519 and CAV v2
6afb434009ce944069301ece1ae8c2814f8b583d were read and independently
reconstructed. CAV's matching audit
2c674764eddf509df6aa80abc248d6e363274304 and PFA v2/audit
36da1038718b26d65ff5dad1977973196bf6fbf5 /
86d374c3cfbb9d0d9a2f898f46af47c1a2add81b were inspected.
HST 4f6bd2a92baa18b9baa033985f7d40865440438a was re-read for its
predictable-intensity, complete-record and source-invariance requirements.

## 1. The lower potential bound is genuinely independent of M

A smooth g equal to one on the whole fixed reset receiving ball,
bounded above by one and comparable to <v>^(-m), m=d+sigma, can be
joined to a natural Student tail with bounded logarithmic derivatives.

For large |v|, the inner mark region |w|<=|v|/2 contributes at most
C g(v)|v|^(-sigma) to the absolute paired integral. On the complement,
the receiving gain is at most
C |v|^(-m) int g, while the outgoing loss is smaller.
Since m>d, int g is finite. The fixed compact velocity region is
handled by smoothness and the positive minimum of g. This proves
FCG3 and hence |L_b g|/g<=C_R for every actual even structural base.

For the FULL proposal probability P, every nonnull receiver has g=1
and a null receiver has the incoming g. Thus P g>=g, including
inactive and unnormalized/rejected proposals. Therefore Jg>=0 and

    U=(L_b g+Jg)/g >= -C_R.

There is no upper-potential bound independent of M, and the proof
does not require one. The fixed receiving radius matters: its
constants are allowed to depend on R.

## 2. True martingality, normalization and nonexplosion

At a fixed incoming velocity v, the positive local martingale

    g(V_t)/g(v) exp(-int U)

is bounded on [0,T] by exp(C_R T)/g(v). It is therefore a true
martingale. Along each original cadlag path, V is bounded on
the finite prefix; g has a positive minimum there, the base
potential is bounded, and the finite proposal rate makes the
remaining potential path-integrable. The localization is valid.

Tilting the PRODUCT initial velocity from eta to eta g/a_eta
then cancels the initial g(v) denominator. The complete path
density is exactly FCG7, with

    D_t <= C_(T,R) g(V_t) <= C_(T,R).

Its mean is one, including conditional normalization on each
initial spatial/tag fiber. The original product-birth condition
is what permits this common cancellation without changing the
spatial/color mass. It is not replaced by a tag-dependent initial
velocity tilt.

The new measure is absolutely continuous with respect to the
actual original law on each finite full path prefix. That law
has finitely many proposal events for finite M and cadlag phase
paths. The change of measure therefore does not create an
explosion. This is an actual conservative continuation, not a
sub-Markov construction or an infinite-rate limiting claim.

The bounded terminal density legitimately transfers nonnegative
complete-path functionals and OPTIONAL jump sums. It is not a
reason to retain old compensators under the changed law.

## 3. The transformed proposal count is not Poisson

The augmented proposal mark ratio is g(v')/g(v). Thus its
actual predictable intensity and full receiving probability are

    lambda^g=M P g/g,
    P^g(dz')=g(v')P(dz')/(P g).

A null physical proposal remains a counted proposal, with the
proper updated augmented record. Since P g>=g, lambda^g>=M.
An active normalized proposal has P g=1; an inactive one has
P g=g. These are different intensities except where g=1.

The density bound gives E^g N_T<=C M T. Localized compensation
under the NEW measure, followed by monotone convergence, then
gives E^g int lambda^g<infinity. The pathwise lower bound M
also gives E^g int 1/lambda^g<=T/M. These are the precise
HST integrability inputs.

All formulas involving lambda^g at a proposal use its predictable
incoming value, as required by HST. No postreset intensity is
used in an inverse-intensity shot.

## 4. Endpoint moments and linear spatial fidelity

For A_t=1+N_t/M, keep the endpoint factor g(V_t) in D_t.
It cancels <V_t>^m uniformly in v, so

    E^g[A_t^k <V_t>^m]
       <=C E_old A_t^k.

The old full count is rate-M Poisson, with normalized moments
uniform in M. This proves the stated endpoint velocity moment,
including every fixed count power. It is not a moment estimate
for the original stable law.

Since m>1, Jensen and X'=V yield the unweighted spatial m moment
from the endpoint velocity m moment and the inherited spatial
birth moment. Counted spatial p moments for p<m follow by
Holder and a larger count moment. The source correctly does
not promote this to a counted endpoint spatial m estimate.

For spatial fidelity, g<=C_R g_0, where g_0 is the old even
base product-channel factor. Therefore at each live time

    E^g[A |theta_r(X)-I|]
       <=C E_old[g(V) A |theta_r(X)-I|]
       <=C_R E_old[g_0(V) A |theta_r(X)-I|].

The last integral is NPC21, with its actual same-law weighted
receiving estimate. This proves the LINEAR O(alpha) spatial
error. It does not identify the fast filtered kernel as product.

After the original exit, the bounded continued estimator is
paid by the old exit probability, normalized count moments,
and the bounded full-path density. The classical limit is
taken with fixed alpha,M,R; the true exit receiver is retained.

## 5. Optional squares transfer; the new drift is separately paid

NPC bounds the old optional field square and the actual filtered
absolute-jump sum. At the classical prelimit the field drift is
continuous predictable finite variation, so its jump square is
the literal sum of |Delta F|^2. The change of measure does not
alter these jumps or add a continuous martingale part.

Transfer those nonnegative optional sums with D_T first, then
compensate under the NEW law. This yields the full actual
transformed bracket and J^g absolute-jump payment. It would be
incorrect merely to relabel the old intensity; the source does
not do that.

The actual field generator difference is exactly

    (A^g-A)f=Gamma_b(g,f)/g+Gamma_J(g,f)/g,

also for the stopped field on its augmented exit record.
After the exit its field increment is zero; an exiting jump
uses the true receiving value.

For the filtered correction, every nonnull g(y)=1. Consequently

    Gamma_J(g,f)/g=(1-g(v))J^g(Delta f).

Since 0<=1-g(v)<=1, its absolute integral is bounded by the
ACTUAL transformed filtered absolute-jump clock, which has
already been paid by O(alpha). This avoids an invalid
uniform bound on M/g(v).

For the base correction, use the endpoint density before
Cauchy--Schwarz. The factor g(v) cancels, leaving the original
weighted product of |Delta g| and |Delta f|. NPC's full old
optional square pays the first factor by O(alpha), while the
bounded Lipschitz g and the base stable upper bound pay the
second by a fixed constant. The result is O(sqrt alpha).

Adding the transferred OLD drift variation therefore gives
the complete changed clipped drift O(sqrt alpha), exactly as
stated. No sharper entropy/NMS rate for this enlarged law
has been assumed.

## 6. Inverse-intensity cohorts and their exact source

For the ACTUAL lambda^g, the seeded shot has

    d(L_h^g-1)=-(L_h^g-1)dt/h+d(N-int lambda^g dt)/(h lambda^g).

The count integrability and lambda^g>=M make this a legitimate
square-integrable compensated integral. Its conditional mean
is one on every initial fiber and its variance is exactly

    h^-2 int_0^t e^(-2(t-s)/h) E^g[1/lambda_s^g]ds
       <=1/(2Mh).

Pathwise the mixture weight W_h^g is at most 1+N/M. Therefore
the preceding moment, work and linear fidelity estimates
apply to this mixture uniformly in h and finite M at fixed R.

At a proposal the mixture weight jumps by 1/lambda^g<=1/M.
Its additional postshot field-square contribution is bounded
by (1/M) times the actual filtered absolute field-jump sum.
This verifies the stated pre/post optional convention.

The product rule with a complete postproposal test gives
the source ((P^g)^*mu^g-nu_h^g)/h for the pure cohort, and
(P^g)^*mu^g-nu_h^g for the ordinary/recent mixture. P^g includes
the updated count and exit record, even at a null physical
proposal. Replacing it by old P or by a product receiver
would change this source.

HST's descendant chi-square and Brier refit bound holds after
ANY common observation. Its source simplification requires
the COMPLETE observation to be unchanged by the proposal.
Spatial-only outputs, possibly with unchanged initial birth
information, satisfy that condition. A ballistic output, or
an observed count/record changed by the proposal, does not.
FCG correctly keeps the ballistic receiving image separate.

## 7. Fine face and exact scope

At this fixed R the restored linear spatial fidelity, normalized
spatial modulus and uniform endpoint moment give the CBF
fine-face premises on Xi_h^g. A sufficiently small fixed positive
velocity moment would already suffice; the endpoint m moment
is stronger. The constants are uniform in finite M and h.

This is only a fine-face conclusion. The transformed even-base
sender, the additional filtered physical sender and the literal
P^g source remain in any copied-current identity. The count
variance does not delete those terms or supply communication.

No estimate uniform in R->infinity is asserted: g, the
potential bound, a_eta, the spatial cancellation constant and
moment constants all may depend on the fixed ball. This
qualification is material for comparisons with broad-reset
diffusive proposals.

## Verdict

The flat-core lower-potential construction, true normalized
product-start law, actual transformed count, endpoint moments,
linear spatial fidelity, actual bracket/drift payment and
inverse-intensity source/refit statements are supported by the
displayed arguments. After the explicit original-birth
qualification incorporated in v2, no material gap was found.

The remaining obligation is a same-law estimate for the full
filtered sender/source and original heterogeneous current.
This audit supplies neither that estimate nor a target
resolution.

The audit was reconstructed through the functioning GitHub
connector during the local executor outage. No local numerical
execution is claimed.
