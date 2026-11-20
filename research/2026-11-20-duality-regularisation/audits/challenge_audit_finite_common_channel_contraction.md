# Independent audit of the finite common-channel height contraction

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/root_finite_common_channel_height_contraction.md`,
current exact Git blob **1ca0462642aaafe0772c3341afc44a5672f9162f**
(FCH34 v2). The complete v1, exact blob
**09286ea592ddafa6741d80ada124495dfb4cdc78**, was read and hash-checked;
the entire v1-to-v2 textual diff was then inspected and v2 hash-checked.
The initial v1 audit is preserved as
`versions/challenge_audit_finite_common_channel_contraction_7c356a4.md`,
blob **7c356a4a31756452d1c561c64931b72646a49dbb**.

Result: **NO_GAP_FOUND in the stated finite-cap, positive-lag,
localized-classical scope**, including the proposed new conditional
rectangle. This is a written mathematical review, not formal
verification or a resolution of the remaining history payment.

## 1. Exact finite-channel algebra

The two fields use one incoming measure, one translation-covariant
Gaussian observation, and the same state-independent translation
probability channel. The common cap makes the true post-optimal
Hellinger tests finite, bounded above and below, and of product 1/4.
Pulling the same mark out of the observation gives FCH4 exactly.

For eta=1/(p+1), the pointwise identity

    T^eta=(u'^(-p) T)^eta (u')^(p eta)

and Holder with conjugate exponents 1/eta and 1/(p eta) give FCH5.
The receiver average m is taken on the SAME mark as the shifted test.
Cauchy--Schwarz gives

    (P T_0^eta)(P T_1^eta)
       >=[P (T_0 T_1)^(eta/2)]^2=4^(-eta).

Thus the transformed test product is at least 1/4, which suffices
for its pointwise dual domination of the incoming arithmetic-height
overlap. This proves E^+>=J_C(m) for every p>0. Neither Gaussianity
nor symmetry of the translation channel is used in this finite
inequality. State-independence and translation covariance ARE used.

Log-convexity of u^(-p), followed by Holder under the fixed measure,
proves joint log-convexity of the output densities. Product, square
root and integration then prove convexity of J_C in the pair of
height fields. Consequently FCH6--7 are exact, including the full
base-observer first variation and the full nonnegative Bregman term.
There is no replacement by the post-observer first variation.

For the exact Holder deficit, T'=S theta^(p+1) and
u'=m theta r give

    F(u')T'=F(m)S theta r^(-p),
    int theta r dG=1.

Hence int theta Psi_p(r)dG=int theta r^(-p)dG-1 and FCH9 is exact.
The remaining FCH10 test-product gap is nonnegative separately.
No part of the infinitesimal ULR/LHG action is counted a second time.

## 2. Conditioning on both branch clocks

I reread the complete current AGR34 source, exact blob
**2f6c7cf158c8ef487c5916c404a10a77cb33c452**. Its mathematical first
version **ab02305b2aeab71aa59700ce6caee519ec0631a6** has the independent
duality review **48705739970751e1fd759d76fac0d7b5ba522ac7**. The second
version adds inherited-construction provenance, without changing its
probability law or formulas.

The endpoint RN randomization gives the deterministic JOINT
compensator when one retains (Q,w) at common-Gaussian atoms and Q
at residual atoms. The finite-band conditional Laplace-functional
argument identifies this marked measure as Poisson relative to the
enlarged actual past. Thus its two components are independent as
marked point measures; future increments are independent of that
past. This assertion does not make the residual endpoint path
independent of earlier common-Gaussian endpoints.

Disintegration over BOTH Q skeletons therefore leaves the Gaussian
endpoint at its distinguished atom distributed by the common G_Q,
independently of the earlier actual path. It also preserves the
actual predictable residual endpoint row. Equivalently, one can
first use bounded finite-band clock cylinders and the disjoint-jump
product argument, then a monotone class. No future physical endpoint
is conditioned on. Conditioning on the two clocks is a genuinely
new entropy experiment; no averaged AGR posterior is identified with
its new posterior.

The pre-population at time t depends on past skeletons, while its
observer uses only the future residual clock. Inserting a Gaussian
Q at the current time therefore changes neither that pre-population
nor its observation covariance. This is exactly the pre-test needed
for its original Palm mean. A residual insertion instead uses the
same pre-frame convention as HC/AGR, before its own mirror is added.
After averaging the clocks, the two native means recombine with
rates c nu and (1-c)nu into the FULL original generator. There is
no discarded physical mark, no extra rate factor, and no duplicated
source/bridge attached to a common-Gaussian atom.

## 3. Small-Q passage and a useful squeeze

There is a direct additional justification for the stated O(Q)
passage. Let X_G be the pairing of the pre-optimal tests with the
finite post-minus-pre population, at the SAME base channel as FCH.
Hellinger concavity and FCH imply

    D_G <= E^+-E^0 <= X_G,
    0 <= B_G+C_G <= X_G-D_G.                         (AF1)

At this one fixed channel, the right side is algebraically the LHG
quantity N_G+R_G. This local algebraic comparison does not identify
the conditional entropy experiments used in AGR and FCH.

On the compact classical source localization, with finite cap and
fixed positive Gaussian covariance, both D_G and X_G are O(Q) for
small Q after pairing the even Gaussian increments. The native
height and feature derivatives are bounded on a source neighborhood;
bounded cap/test bounds and Gaussian tails control receivers outside
that neighborhood. The output test derivatives needed for X_G are
controlled by Gaussian posterior formulas on the compact incoming
support. Thus AF1 gives the same O(Q) bound for the nonnegative
finite action. Since a=sigma/2<1, Q nu_a(dQ) is integrable at zero.
At infinity the capped fields and tests are bounded and the mark
rate is finite. No first moment of Q at infinity is taken.

The signed means must still be combined in their original
even-compensated convention before taking the limit. The positive
B_G and C_G can then pass individually by monotone convergence over
the common exhausting bands. Honest source/clock localizations,
full crossing receivers, and an unstopped future residual observer
are the same explicit hypotheses as the inherited HC/AGR rectangle.
The candidate does not claim that arbitrary unlocalized constants
are uniform in the native approximation or the vanishing fine lag.

## 4. Rectangle, scope and minor wording

With those hypotheses, residual atoms have the already reviewed
bridge/source/incoming-heat action and Gaussian atoms have the
finite FCH7 action. The same signed physical drift cancellation and
age boundary identity give FCH13. Gaussian positive terms have rate
c nu exactly once. The old averaged N_G and R_G are correctly NOT
also placed in this new ledger. Source c0=p tau A_j and the retained
physical remainder are unchanged.

The remaining comparison of the actual operational residual history
with these physical finite-jump reserves is not proved here. The
native fine-window passage is explicitly conditional on that
payment; in particular no extra Gaussian heat has been removed for
free and no physical/posterior carrier has been silently substituted.

The v2 changes are confined to metadata, incorporating the AF1
small-mark squeeze, and clarifying the constant-height check. Under
the stated COMMON incoming measure, globally constant heights make
both populations proportional and both positive gaps zero. V2 says
this explicitly. Its optional distinct-incoming-measures extension
has the same proof, provided the displayed tests are integrable;
it is not used in the native rectangle. All these changes have been
reviewed and the NO_GAP_FOUND result applies to the exact v2 above.
