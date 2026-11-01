# Independent audit of fresh-category Palm reclassification and strip energy

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Primary source: `lower_activity_palm_reclassification_verification.md`,
git blob `d38cdbc547d9c09561380439f70a9363a8190992`.
Scope: PRV1--5 only. PRV6's Hilbert-valued moving-terminal strengthening
is being audited separately by `/root/stable_diagnostic`.
Verdict: NO_GAP_FOUND under the explicit fresh-seed construction, B-invariant
physical control/source, pointwise j<=C_0(K-a-j), and RSG's full-clock
remaining-compensator statement. No physical-phase Markov assumption is used.

## 1. Nonpredictable reclassification is a seed identity

Conditional on the complete ORIGINAL physical path and its original control,
all fresh categorical choices are independent over its countable nonzero
jumps. For one displayed jump, B and REST both have A indicator zero. Changing
between them therefore leaves the original path/control, every A datum, and
the B clock with the displayed point deleted identical. This remains true
for a payoff depending on the entire future of those objects.

The B probability times its q law is J(dq,dw)/(K_s(w)dw), while the REST
probability times j(w)/r_s(w) and J(dq|w) is exactly the same expression.
Thus PRV2 is valid term by term. No anticipative test has been inserted into
ordinary stochastic compensation. A two-stage realization (first the A coin,
then B/REST on its complement) can be used if literal preservation of A seeds
is desired; the categorical proof itself needs only preservation of A labels.

For infinite activity, enumerate nonzero original jumps through finite
physical annuli and finite time bands. Prove the identity for each term or
finite cylinder, then use Tonelli and monotone exhaustion. The rest of the
full clock is retained throughout. There is no finite-clock approximation
that discards future labels and then assumes their harmlessness.

## 2. Postfuture values agree without a Markovization

On the joint B and REST Campbell spaces related by PRV2, the Radon--Nikodym
factor is j(w)/r_s(w), with its q kernel. This factor is measurable using the
ORIGINAL incoming history and the current physical mark (and q). Predictability
of K is essential here; no future control value is needed in that factor.

After revealing the same original postjump physical/control history, A past,
current mark/q, and the same remaining full B clock, the factor is measurable
in the conditioning sigma field. Conditional expectations of a B-invariant
future payoff are therefore identical under the two Palm measures. The
current category is merely a fresh label: it does not enter the original
control or the accepted A-source rule. Its past q label is also irrelevant
after the physical mark, because q is sampled with the fixed J(dq|w) law.
Future B-clock conditioning does not spoil the seed identity or this
conditional-expectation change-of-measure argument.

This proves the postvalue identification in PRV5 on supported Campbell
histories. It does not evaluate an arbitrary version on a counterfactual
physical continuation. The revised source correctly states the result using
conditional expectations on joint Palm sigma fields, so it does not require
a regular conditional kernel on an undeclared standard-Borel control-history
space. The physical process need not be Markov in (X,V), or in any finite
augmentation.

## 3. The incoming law is a separate, paid identity

Postvalue agreement alone would not identify the bare incoming prior.
The revised source supplies the missing distinct step. Apply PRV2 to a
nonnegative incoming-history/q test that is predictable after the ENTIRE
remaining B clock is declared initial information. Under that conditional
law RSG preserves the REST compensator r_s(w)dw ds. Compensation cancels
r_s(w) against J/r and leaves

    ds J(dq,dw) times the ordinary incoming-history law.

After w integration the clock intensity is ds nu_B(dq). Thus the incoming
Palm normalization and the ordinary incoming prior use exactly the same
conditional history law, including the full retained q clock. This proof
avoids using deterministic intensity alone as an unsupported assertion about
an anticipative clock-conditioned test.

The terminal old count multiplier is unchanged by a B/REST swap and is at
least one. The past recent contribution is also unchanged. Their difference
is therefore precisely the projected conditional mean of the future-value
increment, as required for the bare incoming response.

## 4. The future running reward has the required square energy

The conditional accepted rate is bounded by a_max under RSG. On the fixed
terminal window [t-2ell,t], the total discounted compensator reward is
pathwise bounded by K_ell=a_max(1-exp(-2ell/h)). Its Doob martingale is bounded
by K_ell. Subtracting the accumulated CONTINUOUS running integral gives the
potential R, whose jumps are the martingale's jumps. Consequently

    E sum (Delta R)^2 <=K_ell^2.

This also follows from the bounded-supermartingale square identity; any
continuous martingale energy is nonnegative. The raw random birth count is
not used as the bounded terminal reward. Actual REST jumps are a subset of
the martingale jumps, so their square sum is paid even though scheduled B
jumps have a different conditional variance interpretation.

## 5. Entropy contraction, domination, and strip scope

With fixed old component, the psi-perspective Bregman divergence is generalized
KL of the augmented numerators. It contracts under any common observation.
Alternatively its Hessian in the recent density is at most 1/m0. Since the
old multiplier is at least one, conditional Jensen bounds the bare incoming
Bregman by one half the B-Palm mean of (Delta R)^2. This keeps the same old
prior and both nonnegative recent priors, even when their difference is signed.

PRV2 transfers that nonnegative square to actual REST jumps with density at
most C_0. The martingale square bound then proves PRV7, including integrability
for an infinite B channel. Restricting to ages in [ell,2ell], integrating the
terminal over its fixed band, and dividing by ell gives exactly
C|I|K_ell^2/ell, hence C|I|min(ell/h^2,1/ell). This does not, by itself, prove
a bound at one moving lag; that is properly separated into PRV6.

The conditions are material. If the original physical control or source
reads the new B/REST label, if j is not dominated by a remaining same-update
channel, or if a full complementary non-A clock identifies all A events,
this proof cannot be cited unchanged. Under the written retained-subclock
convention it supplies the non-Markov replacement for CPE's common-state
postkernel premise. It pays the bare Palm prior defect; it does not itself
supply a strict physical-current entropy coefficient or resolve the target.
