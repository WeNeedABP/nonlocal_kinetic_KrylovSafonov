# Scoped audit of FNC35: feature-selected contact measures

20 November 2026. Reviewer: `/root/duality_alternative`.
Reviewed `notes/envelope_feature_normal_contact_measure_regularization.md`,
blob 640b3bba2df20341e969bb3a0020dda7ae754bcf.

**No gap found in the stated auxiliary construction and integrated
moment regularity.** The conclusion is a selected original-contact
probability kernel, not an original kinetic law or density.

## 1. Common perturbation and compact active range

The summability in FNC1 gives uniform convergence of the feature series
and of the derivatives used by Y and the even full stable operator.
Bounded height pays large marks; the bounded velocity Hessian pays small
marks. Thus FNC3–4 retain the original row and an explicit O(delta) source.

The single common minorant is essential. With it, the bounded perturbation
changes every convex-envelope value by at most delta. Coercivity, local
upper bounds, the partial-dual velocity slope bounds, and individual
bounded-normal contact localization therefore persist uniformly over all
feature parameters. The contact compact can be fixed before the
minorant cutoff and classical stage. The infinite parameter series is
continuous in its product topology on this compact, because its tail
is uniformly summable.

Restricting the optimization to P(K) is legitimate on that declared
patch: every optimizing original active representation is in K, and
every feasible measure in K gives a competitor for the unrestricted
partial dual. The objective is continuous in the measure and the
mean-velocity constraint is closed, so its optimum is attained.

## 2. Exact parameter derivatives and moment regularity

For any fixed optimal measure, the objective is affine in all p and eta
coordinates. The two signed coordinate difference quotients show that
every optimizer has the derivative in FNC8 wherever that derivative
exists. No derivative of the optimizer is needed.

The common constraint on mean velocity is independent of time.
PND's fixed-measure argument therefore gives FNC9 on ordinary
dt dp dv, separately at each parameter value and hence on the product
carrier by Fubini. Sources remain at the actual perturbed contacts;
FNC4 states their difference from the original raw equation.

For every coordinate eta_m, G is convex in that coordinate and concave
in physical v. The uniform local slope bounds meet the saddle lemma's
hypotheses. Its mixed derivative estimate gives FNC11, and division by
the fixed nonzero delta a_m yields FNC12. The constants may depend on m,
delta and the parameter margins. Integrating over the other infinitely
many coordinates is an ordinary product-measure Fubini argument.
This is not a uniform-in-stage assertion at a preselected eta; the
source explicitly retains that index-order limitation.

## 3. Product-a.e. uniqueness of the whole probability measure

For each fixed collection of the other parameters, a one-dimensional
convex Lipschitz function of eta_m is differentiable almost everywhere.
Its difference quotients are jointly measurable. Fubini and the countable
intersection over m therefore give simultaneous coordinate derivatives
for product-almost every eta and ordinary-almost every (t,p,v).

At any such point all maximizing measures have the same integrals of
every psi_m, by FNC8. The chosen family separates probability measures
on the common compact K, so the maximizing measure is unique.

The moment embedding from P(K) into the countable product is continuous
and injective. Since P(K) is compact and the target is Hausdorff, the
inverse on its image is continuous, in particular measurable.
Measurable coordinate derivatives thus define the unique measure
measurably on the full-measure differentiability set. Arbitrary
assignment on the exceptional measurable null set does not alter any
asserted integrated identity or Sobolev class.

## 4. The sharper atom count

If a unique optimizer charged d+2 disjoint measurable sets, their vectors
of mass and velocity first moment would be linearly dependent. The
resulting bounded signed density with respect to that optimizer has zero
mass and zero velocity moment. Both sufficiently small signed
perturbations remain feasible. Since the objective is linear and the
original measure is maximal, its value on the perturbation must be
zero. Both signs are then different optimizers, a contradiction.

Thus the unique optimizer has at most d+1 support points. The same
argument applied to its atomic weights excludes affine dependence of
their velocities after zero weights are omitted. This uses the actual
mean-velocity constraints, not a full-phase Caratheodory count.

## 5. Receivers and the remaining distinction

FNC10 is an exact equality: subtracting delta F_eta from the envelope
restores a lower comparison with the original unperturbed R. The full
stable absolute second increment of that bounded smooth correction is
O(delta), so neither its source nor its receiving cost is hidden.

The final two-atom example has exactly the prescribed mean velocity
and smooth moments while retaining an atomic spatial image. It correctly
limits what follows from moment regularity. No kinetic continuity
equation, original-law identification, or spatial-overlap conclusion
is provided by the uniqueness and saddle estimates alone.
