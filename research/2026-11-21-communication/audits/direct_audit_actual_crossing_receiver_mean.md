# Independent audit — PXT36 v2 receiver-mean trace diagnostic

21 November 2026. Reviewer: `/root/direct_proof`.

**CANDIDATE_VERSION:**
`notes/particle_actual_crossing_receiver_mean_trace_test.md`,
Git blob `de2918c3a1148faffcd37038b8fac6ee9530950c`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent reconstruction of the
actual crossing, marked stochastic exponential, receiver mean and trace.
The reviewer authored the constant-multiplier OSD36 predecessor but did
not devise this crossing-dependent coefficient. The reviewer requested
the two version-2 corrections documented below and read the corrected
entire candidate, together with the relevant PGS36 mean-kernel definition.
This is a written audit, not formal verification.

**VERDICT: NO_GAP_FOUND in the corrected auxiliary-law scope.**
No complementary native fields, independent augmented-pair theorem,
positive-age HSP realization, or target counterexample is covered.

## 1. Genuine geometry and integrability

Until the true cone exit, the relative coordinate R is absolutely
continuous and its derivative W lies between one and three almost
everywhere. Thus it is strictly increasing. A stable short-time event
that keeps the physical velocities near their initial values has
positive probability and forces the chosen negative initial R through
zero before the cap. The first zero of the continuous adapted R is
an honest, predictable hitting time on this event.

The process `1_(t<=zeta)` is left-continuous and adapted, hence
predictable. R is continuous, so any Borel function of (t,R_t), with
the declared finite value at zero, is predictable. The coarea change
of variable with `R'>=1` gives

    integral b dt <= integral_R log_+(1/|a|)da=2.

The same calculation gives finite deterministic bounds for the
integrals of b squared and of b log(1+b). The value at the single
zero level does not affect any of these dt integrals.

## 2. The actual height and source

The selected base counting process has bounded absolutely continuous
intensity `lambda_t=j(V_0(t-))<=c0`, and therefore finitely many events
on the bounded strip. It has no event at the predictable crossing.
Equivalently, compensation of the indicator of the unique live zero
level gives zero expected count there.

The compensated integral `b dot(N-int lambda dt)` is well defined
locally; the preceding b-squared bound even gives a bounded expected
quadratic integral before multiplication by Y. The displayed product
is its positive stochastic exponential and satisfies X4. Each factor
is finite and positive, while its compensator exponent is at least
`-2c0`. Hence Y and H are finite, strictly positive and cadlag through
the crossing, including its true endpoint. Localizing Y gives a
nonnegative local martingale, hence a supermartingale. In particular
the optional height inequality holds with A=0 and initial H=2.

For any bounded increasing concave height transform, the continuous
drift and jump remainder have exactly the favorable concavity signs.
No jump is removed from either physical stable process. The negative
continuous term is a drift in the ADDED height coordinate only.

## 3. Receiver mean versus its punctured trace

At a base-channel event, X is continuous and b is its predictable
pre-jump value. The new height is exactly

    1+Y_pre(1+b).

It is independent of the fresh receiving velocity conditional on the
pre-jump history. Thus it is precisely PGS's base receiver mean M,
not a guessed generator surrogate or an averaged mean from another law.

On `S<zeta` there is a two-sided live neighborhood of S. The finite
event count has no event at S, and the compensation integral is
continuous, so `Y_(t-)->Y_S>0`. Monotonicity with slopes in [1,3]
makes b grow as `log(1/|t-S|)+O(1)` there. This proves the infinite
punctured limit of M and its finite local ordinary-time integral.
The bounded pathwise Y factor causes no integrability difficulty.

The first version's sentence about there being no finite lsc extension
was too strong: lsc functions permit downward point values. Version 2
correctly states that the specified PUNCTURED LOWER-LIMIT trace is
infinite. A finite compensator version at S remains possible and is
not identified with that trace.

## 4. Filtration and remaining scope

In the pair construction the physical paths are independent, but the
height uses their relative position and belongs to the joint filtration.
The augmented parents are not independent. Version 2 now states this
explicitly and does not use it to contradict a theorem with independent
augmented-parent premises.

The single-parent affine-line variant removes this extra latent path:
R is the own position minus a fixed affine line, W is the own velocity
minus its fixed speed, and the same stopped coarea and exponential
formulas apply in the own marked filtration. This is already a valid
counterexample to an unrestricted scalar principle asserting a finite
receiver-mean trace at every honest position hit.

Neither variant supplies common deterministic complementary native
heights or the native sharp pair comparison. Such additional structure
could exclude the construction. PGS's actual predictable mean cutoff
and its ordinary-time bounds remain valid: they simply provide no
good finite-threshold source arbitrarily near this singular hit.
