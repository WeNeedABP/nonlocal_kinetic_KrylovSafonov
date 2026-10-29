# Independent audit of the failure of every positive L2 path reweighting

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- NPW, `coupling_no_positive_weight_l2_origin_countertest.md`,
  `059d21f924eb6f69f33bb2f227b85ab58be1cc36`.
- LPT, `coupling_positive_weight_lp_threshold.md`,
  `5f9bb4e4d8facb3da687e9936daf8bea8a947452`.

**VERDICT: NO_GAP_FOUND**, under the exact previously audited NSA,
NSH, OCE, EAR and PCK inputs. Both new notes were read completely.
The new exponent choice and duality contradiction were reconstructed.
This audit does not assert an immutable spatial tag or a classical
counterexample.

## 1. The enlarged superharmonic degree is legal

HSP's concave-power construction permits every fixed theta in (0,1).
For gamma=11/4, kappa=3/4, theta=8/9, the degree is eta=2/3.
Its strict leading tail margin is

    eta(eta-1)+theta kappa(1-kappa)
       =-theta(1-theta)kappa^2=-1/18.

The new degree is still below one and below the fixed sigma sufficiently
near two. The integrable angular remainder has order |z|^(eta-3);
the full receiving-tail payment of NSH remains valid. The compact
perturbation remains away from angular zero, where K''(0)<0 pays
the nonuniform coefficient layer. Its phase-axis correction has
order |x|^(3/(1+sigma)), with spatial derivative tending to zero
because sigma<2. Thus all off-origin C1_x/C2_v, homogeneous derivative,
compact cutoff and stopped-supermartingale steps retain their hypotheses.

The close-to-two threshold is chosen again for this fixed theta and
intersected with the previously needed ranges. No uniformity in
theta approaching one is claimed. The actual coefficient is the same
NSA a_sigma once that one order is selected. The original NSH proof's
overshoot and accumulation-time jump arguments need only the retained
homogeneous inequality and apply unchanged.

## 2. One ordinary L2 test detects the infinite post-hit clock

For b=9/20,

    2b<1,   (1+sigma)b-(sigma-2/3)
                          =67/60-11sigma/20 >=1/60.

Consequently the cutoff function |x|^-b is in local spatial L2 and,
near the phase origin, dominates the radial OCE clock
R^(-(sigma-eta)). After any actual interior origin hit, right continuity
gives a path-dependent positive interval in a small phase ball.
OCE holds for every positive post-hit duration, using a countable
rational intersection, and therefore applies on that random interval.
The cutoff test has infinite path integral on the positive hit event.

Assigning an infinite value to the test on x=0 does not create an
L2 issue. Its bounded truncations are Borel; if the weighted occupation
were absolutely continuous, their axis values would not affect the
Lebesgue pairing. The contradiction concerns the whole post-hit path
integral, not an assumed atom on the axis.

## 3. The positive-weight contradiction uses no changed dynamics

For any fixed full-path weight W>0 on the hit event, Tonelli identifies
the pairing of the weighted occupation with each bounded test truncation
as E[W times the corresponding path integral]. An L2 density would bound
all these pairings by one finite Cauchy--Schwarz constant. Monotone
convergence makes their limit infinite on a positive-probability event,
contradicting that bound.

The compensator, hitting estimate and OCE are used only under the
original law. No martingale statement is made under W P. Strict
positivity on the hit event is essential; a weight allowed to vanish
on all hitting paths is outside the assertion.

## 4. The two initial-law versions have different quantifiers

For the PCK product law, its paid positive lower marginal at any
deterministic interior restart time places positive mass in a sufficiently
small starting neighborhood. The conditional NSH estimate then yields
an origin hit before a later time still inside any prescribed J.
This proves the every-prescribed-interior-patch version without
assuming a strong Markov transition family.

For the separate smooth product start, EAR4 was reread: it gives
existence for this exact coefficient from any finite-positive-moment
initial probability, using off-axis continuity and PTC's zero-axis
occupation. A compact smooth spatial factor and the stated exponential
velocity factor have all initial polynomial moments. The latter is a
legitimate bounded-departure receiver profile with bounded relative
first and second derivatives. The small starting neighborhood has
positive probability; a hit before T/3 has positive probability.
Because the initial law has no origin atom and paths are right
continuous, that hit is strictly after zero. A countable exhaustion
then gives some deterministic interior J. No lower-q propagation
or every-J assertion is inferred for this second version.

FRA can be invoked only after actual existence is paid; its occupation
absolute continuity is consistent with the stronger failure of positive
L2 reweighting.

## 5. The Lr threshold follows by exact duality

For finite r>1, the existence of b satisfying

    (sigma-eta)/(1+sigma)<b<1-1/r

is equivalent to r>(1+sigma)/(1+eta). The test belongs to L^(r')
and the same post-hit comparison applies. Holder duality replaces
Cauchy--Schwarz. For r=infinity, take b<1 and use L1. This verifies LPT,
including its stated nonclaims at the endpoint and its dependence of
the close-to-two range on a general theta.

The research consequence is stronger than divergence of two particular
collision clocks: generic smooth product birth, moments and occupation
absolute continuity do not supply ANY strictly positive terminal weight
with local L2 occupation. PCC's conditional rank criterion itself remains
valid. ECR/PER separately explain why these particular recurrent laws
still cannot furnish the required classical small-energy family.
