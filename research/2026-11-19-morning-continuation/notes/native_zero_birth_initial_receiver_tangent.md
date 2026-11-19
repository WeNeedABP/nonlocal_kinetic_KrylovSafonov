# A genuine initial receiving tangent at a zero-birth native anchor

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **ZBT32**, version 1. Status: auxiliary native-scope
extension of the sharp-birth curvature bound; independent audit requested.
This is a birth-only statement, not a later-time occupation estimate.

## 1. Precise source and scope

Read sources: ZDH32,
`native_zero_birth_drift_preserving_exponential_history.md`,
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, with audit
`f0bdedf6d0fd5249df991880470d19b92fd414cc`; ZBU32/MAP29 and
their source/audit hashes as recorded there; and SBB32,
`alternative_sharp_birth_curvature_and_shear_budget.md`,
`f5401f8c96399cd869676458e39f58be575f96b9`.

SBB already proves O(alpha) original absolute curvature at a classical
ordinary unit-sharp birth with the stated genuine time maximum.
MAP/ZBU already provide global nonnegative opposite-anchor slacks
and their exact zero births. The contribution here is to pass an
INITIAL RECEIVING bound to a continuous native anchor using actual
Poisson events. No derivative or classical maximum is transferred
through the approximation.

Fix alpha first. Let F_j>=0 be one of ZDH's original fields, let
F be its continuous native limit on each compact spacetime set, and
let z0 be its own anchor. Thus F(0,z0)=0. Suppose its actual ODP laws,
started at z0 and stopped only at the true growing source box, obey

    E F_j(t wedge tau_j,Z_(t wedge tau_j))
                         <=o_j(1)+(A alpha+o_j(1))t,       (ZBT1)

for 0<=t<=T0. Here the first j limit is at every fixed alpha,t.
Each law has X'=V and the actual construction consists of a full
constant-ell stable core plus finite thinned additional proposals,
with its total even row bounded by U. The core is an independent
Poisson component before the proposals are accepted. This is exactly
ODP's realized law, not a generic unproved martingale realization.

Then

    ell int F(0,z0+D0w)nu(dw) <= A alpha.             (ZBT2)

The integral is over ALL physical velocity marks. It is a first-height
integral of a nonnegative field; finiteness is a conclusion.

## 2. One reserved annulus, with all other events honestly kept

Fix a bounded symmetric annulus C={r<|w|<R}. Reserve its constant-ell
core marks. Choose 0<delta<min(r,1). During [0,t], require exactly one
reserved mark w in C and no other proposals of mark size >delta from
any component, including rejected-proposal envelopes. The finite
upper rate of those other proposals is at most C U delta^(-sigma),
uniformly in j. The reserved marked receipt has density

    ell dt_receipt nu(dw) exp[-O_U(t delta^(-sigma))],
                    0<t_receipt<t, w in C.           (ZBT3)

The no-proposal condition is sufficient and is deliberately stronger
than merely having no accepted large jump. The full small activity
|w|<=delta remains in the experiment.

Condition on this finite large-mark schedule, including its exact
receipt time and mark. The remaining small Poisson measures are
independent of that schedule. The accepted coefficients remain
predictable in the filtration enlarged by this independent schedule;
their evenness removes the compensating drift. The small velocity
martingale therefore satisfies, uniformly in the conditioned schedule
and in j,

    E sup_(s<=t)|V_s-v0-w 1_(s>=t_receipt)|^2
                                    <=C U t delta^(2-sigma).  (ZBT4)

This is the usual compensated-Poisson L2 maximal estimate. No finite
activity replacement of the small stable core has been made. For
sigma<=1 the outer marks are kept as finite-rate uncompensated jumps;
the event above removes their other occurrences and introduces no
unjustified finite first moment of the full outer tail.

For any fixed eta>0, the conditional probability that the supremum
in ZBT4 exceeds eta is O(t delta^(2-sigma)/eta^2). On the complement,

    |V_t-(v0+w)|<=eta,
    |X_t-x0|<=t(|v0|+R+eta).

The entire path then stays in a fixed compact set, hence is before
tau_j for all sufficiently large j. Native continuity and local
uniform convergence F_j->F imply a lower bound on its final field
by the infimum of F over the displayed small spacetime neighborhood
of (0,z0+D0w), minus o_j(1). That infimum is nonnegative.

Because F_j is nonnegative everywhere, ALL other histories can be
dropped only in this LOWER bound on its expectation. In particular
there is no negative or unpriced exit correction. Integrating ZBT3
over its full time interval and w in C, taking j first, and then
t down to zero gives

    liminf_(t down to0) liminf_j
      E F_j(t wedge tau_j,Z_(t wedge tau_j))/t
        >=ell int_C inf_(|z-(z0+D0w)|<=2eta)F(0,z)nu(dw).
                                                               (ZBT5)

The harmless factor 2eta covers the position displacement once t is
small. The loss from ZBT4 is o(t) in the original expectation: its
conditional probability is O(t), while the reserved event itself
has probability O(t), and the field is bounded on the fixed compact
under consideration. Let eta down to zero. Continuity and bounded
convergence on C turn the right side into ell int_C F(0,z0+D0w)nu.
Combining with ZBT1 proves that this is at most A alpha. Finally
expand symmetric annuli monotonically to all nonzero marks. The
nonnegative integrand permits monotone convergence and proves ZBT2.

## 3. The full paired curvature at the native anchor

For the two exact ordinary unit-sharp anchors use the native fields

    F_i(t,z)=i+(1-2i)W(t,z)+G_i(t,z),
    F_i(0,z_i)=0,  F_i>=0.

Their common ZDH/ODP construction may be started at either anchor,
or one may condition the initial two-atom mixture on I=i. Its row
remains the already fixed common physical row; the analysis label
does not enter its definition. The source is pointwise, so ZBT1
holds for either conditional start.

At its own anchor,

    delta_w^2 F_i=F_i(0,z_i+D0w)+F_i(0,z_i-D0w)>=0.

By ZBT2 and evenness of nu,

    int |delta_w^2 F_i|nu <=2A alpha/ell.

The MAP barrier already has int|delta_w^2 G_i|nu<=C alpha.
The triangle inequality therefore proves at the CONTINUOUS native
anchors

    A_W(0,z_i):=int|delta_w^2 W(0,z_i)|nu(dw)
                                           <=C alpha, i=0,1.  (ZBT6)

In particular every full even row bounded by U has a well-defined
paired original action there, of absolute value at most C alpha.
This is not a claim that the unpaired absolute first-difference
integral of W is finite at sigma>=1. The paired action is the one
in the original equation.

## 4. What the tangent does not supply

The proof needs an exact nonnegative zero birth and a genuine
one-sided future source strip. At a later positive-height state,
dividing its nonzero entrance by t destroys ZBT2. It does not remove
SBB11's nonsharp 2D term on infinitely many small marks, produce a
time-integrated A_W bound for ODP, or create common spatial occupation.

For an anisotropic zero-age FAN barrier, the material source can
contain the large positive shear recorded in ASP/MSE. That source
would remain on the right side of ZBT1 and hence ZBT2. This argument
does not convert it to a structural O(alpha) constant. The result is
the honest ordinary-gauge native birth extension stated above.
