# Exact limit obligations for densely refined focal constructions

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: diagnostic of a remaining actual-law construction, not a theorem
of nonexistence. The finite and chronologically countable buffered
construction is `counterexample_probe_focal_restart_obstruction.md`,
frozen `504442f6b83ac9594dddb5b5fa74ddca3934197a`.

## DFL1. What the finite construction already permits

For every prescribed FINITE increasing focus list, one common Borel
stable-class kinetic coefficient admits two actual laws from the same
initial probability, whose spatial endpoint laws lie in the SAME pair
of disjoint periodic null carriers at all listed times. Positive free
buffers restore the full-phase density required to restart each focal
entrance. A countable increasing list with one final accumulation can
also be concatenated conservatively.

That construction nevertheless has spatial laws equivalent to Lebesgue
measure at every non-focus time. Its spacetime occupations are therefore
equivalent to dt dx. It does not supply a spatial immutable label.

## DFL2. Dense refinement has a non-closed carrier condition

One might choose finer finite time grids and pass their actual laws to
a weak limit. Stable upper bounds provide path tightness, but they do
not preserve membership in a fixed null Borel carrier. Such carriers
can be dense and have no useful closed-set continuity property.

For a bare illustration of this exact logical defect, take disjoint
dense null sets A_0=Q and A_1=Q+alpha for an irrational alpha. Choose
x_n in A_0 and y_n in A_1 with x_n,y_n tending to zero. At every n the
two point masses are carried by their fixed disjoint null sets, but
both weak limits are delta_0. The example is only about weak convergence;
it is not proposed as a kinetic law.

A sufficient missing property would be UNIFORM INNER TIGHTNESS within
the carriers: for every epsilon>0 there are compact K_i contained in
A_i carrying at least 1-epsilon mass for every refinement. Portmanteau
would then retain the carrier condition. Ordinary stable moment bounds
only give compact subsets of the ambient real space; they do not give
compact subsets inside A_i.

Equivalently for a more flexible proof, one could seek a common family
of continuous separating tests: for each epsilon>0 one fixed
0<=phi_epsilon<=1 whose expectations are at least 1-epsilon under
EVERY refined tag-0 law and at most epsilon under EVERY refined tag-1
law. Such tests pass weakly and force mutual singularity of the limits.
The finite construction only supplies tests depending on the refinement.
Their spatial transition scales can collapse, so the quantifiers cannot
be interchanged without a new estimate.

As a fixed grid time acquires arbitrarily close earlier neighbors, its
available positive buffer and focal pulse shrink. The explicit entrance
construction gives no uniform carrier-inner-tightness or uniformly
continuous separator in that limit. This is a precise missing estimate,
not a proof that no alternative refinement could possess it.

## DFL3. Common coefficients do not automatically survive weak limits

Even if both tags at every finite stage use the same k_n, a weak limit
of their actual path laws does not automatically solve one common
specified Borel kinetic martingale problem. A discontinuous coefficient
cannot simply be evaluated along a weakly converging occupation.
Joint limits of state and control can retain different conditional
control distributions for the two tags. Those conditional effective
coefficients need not agree on overlapping phase occupations.

A valid construction must therefore retain a specific common coefficient
and justify its generator integrals, or supply a common conditional
control/gluing argument with its exact support hypotheses. The audited
nonkinetic antecedent paid this through uniform smooth-test generator
convergence before Borel carrier gluing. Focal time-grid refinement
has not supplied an analogue: changing a focus changes the argument
x+(T-t)v and the increment scale (T-t)w, potentially at all increments.

If one instead restricts modifications to successively smaller increment
shells so that the smooth-test generator tails are summable, the earlier
TSR/LAR results must be respected. They rule out spatial occupation
segregation for sufficiently fast adaptive shell recursion under its
old-head response modulus. That does not rule out every dense-shell
or state-correlated construction, but it removes a ready-made automatic
identification shortcut.

## DFL4. Endpoint information still needs a physical-time limit

Even genuine singularity at every time of a countable dense set has
zero time measure. Continuity of X does not extend membership in a
dense Borel carrier to intermediate times. To address the actual open
label problem one needs a positive-time occupation statement, for example
uniform separation of the finite spacetime occupation measures on
compact sets, with the same closedness payment as DFL2.

The next concrete task for this architecture is therefore to construct
a refined family with BOTH:

1. a uniform spacetime separating family, or uniform inner tightness
   in disjoint spacetime carriers, on a set of positive physical time;
2. an identified common limiting kinetic coefficient and actual
   martingale laws, with the same fixed stable bounds and zero symmetric
   truncation drift.

If these were achieved, they would disprove a suitably stated universal
actual-law spatial-overlap principle. They would still need the saved
classical-failure/solution-selection interface before constituting a
counterexample to the exact classical Holder target. The finite focal
construction alone supplies none of these final interfaces.

## DFL5. Vanishing total pulse time forces the free limit

There is one rigorous exclusion of a simple dense-refinement strategy.
Fix a constant multiplier a_0 in [lambda,Lambda]. Suppose actual kinetic
laws P_n with common initial phase distribution have coefficients k_n
equal to a_0 outside deterministic time sets E_n on [0,T], and
|E_n| tends to zero. Inside E_n the coefficients may be arbitrary Borel,
history dependent, even and within the original stable bounds. Assume
the common initial probabilities are tight, as they are in the focal
construction.

For every smooth compact phase test phi, the physical half-centered
formula gives uniformly over all bases

    |(L_(k_n)-L_(a_0))phi|
       <=C_(sigma,d,Lambda)(||D_v^2 phi||_infinity
                                      +||phi||_infinity) 1_(E_n)(t).

Thus the expected absolute generator-integral error on [0,T] tends
to zero, independently of every state oscillation and every nonunique
choice of actual law. Stable upper bounds give the usual path tightness.
The constant-coefficient controlled generator is continuous on smooth
tests, so every subsequential limit solves the FREE kinetic martingale
problem with coefficient a_0. That problem is uniquely realized by
an additive symmetric stable velocity and its literal time integral;
the smooth-test characteristic functions, or the standard exponential
martingale calculation, determine all its finite-dimensional laws.
Consequently the entire sequence converges weakly to that same free law.

If a fixed initial tag I is independent of the common initial phase,
retain it in the martingale filtration. The same argument conditional
on either value of I yields the identical free limit. Hence the limiting
tag is independent of the whole phase path and cannot be a nontrivial
spatial classifier. This conclusion also holds for random predictable
pulse sets if their expected total durations tend to zero under each
tag: the same generator-error estimate is then used in expectation.

In particular, refining more and more singular focal endpoints while
collapsing the TOTAL physical duration of all active focal pieces to
zero does not produce a singular kinetic limit. The endpoint carrier
conditions must be lost, exactly as permitted by DFL2. A surviving
dense-time construction needs non-vanishing physical-time activity or
a different identified non-free limiting dynamics. This argument does
not control a refinement whose active time remains positive.
