# Independent audit of self-similar amplitude budgets and likelihood spread

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact sources read in full:

- SAC v1, `../notes/self_similar_spatial_priors_have_a_fixed_velocity_label_amplitude_budget.md`, blob `db3b43fa486703db4441ba5622aa88b66d6ad825`.
- ACP v1, `../notes/all_scale_likelihood_spread_for_product_cantor_priors.md`, blob `d84134762ced1ab9b6e4ea7f1757e5dbb52faf50`.

Result: **PASS for both stated frozen-prior theorems, including their
uniform smooth-approximation interfaces.** SAC resolves ACP's concrete
fixed-velocity-label product-Cantor amplitude question positively.
Neither source proves an arbitrary measurable phase-label or native-law
amplitude theorem.

## SAC: revealing the cylinder has a paid posterior cost

For minimal stopping words with ell_C<=C_0h<ell_parent(C), every
proper prefix is larger than C_0h. The last common ancestor of two
distinct stopping cylinders is therefore at that larger scale.
Strong separation gives the displayed g C_0h distance. The expanded
decoding sets are disjoint, and the bounded hV displacement plus a
stable increment of length at most g C_0h/8 stays inside the correct
one. The full stable tail bound is O(h), uniformly at both amplitudes.
It includes crossings over any number of cylinders.

The potential gain from revealing the cylinder is exactly
E Var(E[c|Y,C]|Y). Predicting its inner conditional mean with the
decoded cylinder gives zero error on successful decoding and at most
4B^2 on failure. This verifies the posterior-normalized bound SAC8;
the conditioning is not a free observation refinement. Its dh/h
integral is finite because the error is O(h).

## SAC: the common family and the branchwise telescope

Within a revealed cylinder, the residual spatial prior is exactly
m_x and the label remains exactly c(V). The absence of rotations and
the product assumption are used here. Scaling gives u=h/ell_C and
a=kappa ell_C u^(sigma+1), with the same function F(u,a) for every
cylinder. The stopping-word membership interval gives the fixed
u range [1/C_0,1/(C_0 r_min)]. Extending to that interval only
increases a nonnegative amplitude gap.

The weighted sum over all words is the expectation of the sum along
a random branch, since word probabilities are precisely prefix
probabilities. Consecutive branch scales shrink by at most r_max.
Thus the logarithmic amplitude intervals have the claimed uniformly
bounded overlap. Integration against the nonnegative Stieltjes
measure -d_a F proves the bounded sum without asserting any age
ordering of the original projected experiments. The u integral
contributes exactly log(1/r_min). The coarse-age part has finite
logarithmic length and the root endpoint is harmless.

## SAC: mollification has no intermediate logarithmic loss

The quadratic-perspective derivatives on |q|<=Bp give the stated
global L1 Lipschitz estimate, without a positive density lower bound.
Above h_epsilon=epsilon^(sigma/(sigma+1)), the stable translation
cost is C B^2 epsilon h^(-1-1/sigma); its dh/h integral is bounded
because h_epsilon^(1+1/sigma)=epsilon. Below this threshold, the
full stable generator of the compact smooth mollifier is L1 and
scales as epsilon^(-sigma). The amplitude difference costs
C B^2 h^(sigma+1)epsilon^(-sigma), whose integral is again bounded
because h_epsilon^(sigma+1)=epsilon^sigma. Both regions cover the
entire age interval, uniformly in every lower cutoff.

## ACP: all centers, all likelihoods, and all normalized directions

The Ahlfors estimate extends to centers outside the support by
choosing a support point in the smaller interval. For s<=r/4,
the small interval lies in its 2s ball and the large interval
contains its r/2 ball. The bounded R_max handles radii beyond
the support diameter. The s>r/4 case is monotonicity. Positive
mixtures and arbitrary probability convolution then preserve
the identical ball-ratio constants by direct integration.

For a positive finite likelihood tilt, a near-maximizing point
in the small interval bounds its numerator, while the log-gradient
bound gives a comparable likelihood on a radius-r denominator
interval. This proves ACP4 with both numerator and normalization
retained. In a product phase law, conditioning on the other
coordinate leaves exactly such a one-coordinate tilt. One of the
two normalized projection coefficients has size at least 1/sqrt(2),
so every direction is covered. Applying the concentration estimate
around its actual mean gives the covariance bound with scales
delta^2 and rho^2. The stable projected likelihood has the required
relative derivative scales uniformly at the two fixed amplitudes.

The compact Cantor cylinder masses and separations give its stated
Ahlfors exponent. Translated velocity components preserve the
ball-ratio property by positive mixture. Coordinatewise smooth
convolution preserves the same constants and the fixed bit plateaus.
For each fixed smoothing width the nonnegative smooth compact
velocity density has a square root in H^(sigma/2); for instance the
elementary nonnegative-C2 square-root gradient bound gives H1.
A uniform H^(sigma/2) bound would give strong L2 compactness of
the square roots on a fixed compact set, hence an absolutely
continuous weak limit of the velocity densities. This contradicts
their singular Cantor limit and verifies the claimed separation
from the conditional velocity energy premise.

Finally the real output and its periodic reduction agree whenever
the stable displacement stays inside the fixed interior margin.
Their full-tail disagreement probability is O(h^(sigma+1)).
The bounded binary Bayes-loss comparison pays the corresponding
potential difference, and its dh/h integral is uniformly finite.
No finite Fourier calculation is promoted to a theorem.

The scopes are consistent: SAC uses the same spatial residual law
and fixed velocity label after every cylinder reveal. ACP provides
strong posterior spread but does not supply a general spatial
label telescope or conditional velocity density. The reviewer did
not participate in SAC's original cylinder construction and
reconstructed both proofs from these exact sources.
