# Method lessons and failed implications

This record preserves conclusions about proof strategy as well as positive theorems. Every obstruction below has a stated scope. None is an admissible counterexample to the full kinetic classical Hölder estimate. For current repository results that were unavailable to the earlier manuscripts, consult [FRONTIER.md](FRONTIER.md).

## 1. Near-local compactness has a precise reach

The weighted blowup keeps the prescribed global receiving-velocity bound while passing to a local uniformly elliptic kinetic limit. The extension manuscript identifies the needed small-jump covariance, higher-moment vanishing, and far-tail vanishing assumptions. These allow more general receiving measures and compensated non-even formulations within the stated solution conventions. They do not by themselves continue the proof to every fixed fractional order.

The factor converting a kinetic spatial exponent to an ordinary Euclidean exponent has a quantified near-two cost. The companion's sharp-loss and near-zero-tail examples show why endpoint-uniform constants and arbitrary bounded exterior data require separate treatment. These statements, with their repairs and hypotheses, are in [RESULTS.md](RESULTS.md) and the [extension manuscript](manuscripts/beyond_near_local_kinetic_regularity.pdf).

## 2. A bounded coefficient-label budget is additional structure

Finite radial fields, summable fields, and direction-indexed Hilbert labels give nonperturbative all-order subclasses. Infinite numbers of active bands somewhere in the domain are compatible with a bounded pointwise Hilbert budget. Independent full-amplitude signs across $N$ bands, however, require a budget at least proportional to $\sqrt N$ in the represented class.

This proves a limitation of the entropy budget. It does not prove failure of Hölder regularity. Likewise, a regularity theorem uniform in the number of finite radial fields would already imply the unrestricted target, so the complexity dependence cannot simply be discarded. See the two [radial-field manuscripts](README.md#complete-manuscripts) and their [scoped audits](audits/README.md).

## 3. Openness is available; iteration still can degenerate

Two separately one-sided regularizations do not give a common two-sided approximation. The repository's later TVA/TRC construction supplies that interface for the original continuous-viscosity density class, and GPO gives genuine openness. The historical approximation gap in earlier manuscripts is therefore no longer an open premise in that class.

The [quantified continuation theorem](../../quantitative_order_continuation_radius_20261027a.md) still spends exponent and constant budgets. Iterating its sufficient radius need not cross a positive lower endpoint. Neither openness nor an auxiliary estimate with a vanishing local diffusion proves closedness without uniform endpoint information.

## 4. Projected occupation is different from terminal concentration

An actual process can concentrate strongly at a fixed terminal time while its time-position occupation remains controlled, or while two populations still overlap. Phase-space uniform integrability, terminal spatial minorization, projected spacetime integrability, and relative overlap are different properties. Failure of a stronger property does not refute a weaker route to backward regularity.

The [projected-occupation investigation](notes/breakthrough_obstruction.md) records the exact limits of single-focus, repeated-focus, independent phase, static velocity latch, and stationary profile mechanisms. The [Cantor transport diagnostic](audits/continuation_audit.md) omits stable collisions and shows only that transport plus velocity slab information cannot replace the positive jump relation.

## 5. Moment interaction does not supply a rough transport chain rule

In one dimension, smooth mass coordinates can replace an inverse physical-space smoothing scale by an inverse rank-smoothing scale. The estimate in [the mass-coordinate note](notes/breakthrough_projection.md) is uniform in the number of velocity scales, but still costs the inverse rank radius. Keeping that radius fixed mixes spatial fibers; sending it to zero loses the bound. Full-tail stopping also retains a live-history weight that cannot be dropped.

The positive collision source can be balanced by a transport current. Small conditional variance does not control spatial derivatives of the conditional mean. Restricting a weak equation to a singular projected carrier can lose a normal trace of an absolutely continuous flux; the repository's [reset-source obstruction](../../reset_source_singular_flux_obstruction_20261027a.md) makes that issue explicit. No singular-current chain rule is established by these calculations.

## 6. Finite Dini information does not force dynamical rigidity

The compactness construction gives exact segregation and a universal logarithmic same-time coupling budget. This yields Dini bounds for the uncertainty of one binary label and quantitative approximating classifiers. It does not turn a finite auxiliary-scale integral into control on a prescribed physical-time characteristic.

For example, a scalar function $j(t,h)=c_0h^\gamma$ can vanish at $h=0$, have finite Dini integral, and satisfy the remaining one-sided singular differential inequality. Binary purity also does not force the quadratic charge to be little-oh of the linear uncertainty: the adjacent-interval calculation has a constant ratio $1/5$ at every small scale. These exact diagnostics are in Sections 9–10 of the [compactness manuscript](manuscripts/all_order_kinetic_compactness.pdf).

## 7. Changing the entropy does not automatically remove its cost

Integrating over reweighted binary priors gives a small coefficient proportional to $\vartheta(1-\vartheta)$ for a Rényi affinity. Conversion back to the desired binary overlap loses the same small power. A Dini bound for $j$ need not be a Dini bound for $j^\vartheta$.

For positive $F\in C^2(0,1)$ with $F(b)=O(b(1-b))$ at both endpoints, the manuscript proves

$$
\sup_{0<b<1}\frac{-[b(1-b)]^2F''(b)}{F(b)}\ge\frac14.
$$

This excludes arbitrarily small curvature charge in that entropy class. It does not exclude a different entropy or a stronger use of the dissipation. The [full calculation](notes/segregation_renyi.md) and a separately labeled [unaudited optional product-measure diagnostic](notes/segregation_renyi_optional.md) preserve the additional details and their scopes.

## 8. Keep actual laws, exits, clocks, and equation domains

Free continuation of a receiving jump is generally a different law from actual continuation under rough coefficients. Actual stopped energy must retain jump overshoots. A marked exit-causing jump counts in the compensator but has a zero-length child. Elapsed occupation time requires the profile pullback $G(t_0-t,x,a)$.

A receiving value outside the original killed velocity ball does not give an equation there. Enlarge the equation region before approximation if a branch will restart from that receiver. A coupling of complete path laws preserves marginal maximal bounds, but original-filtration optional stopping at a joint time additionally requires the marginal martingale properties in the joint filtration. See [AUDIT.md](AUDIT.md).

## 9. Uniform relative integrability is useful only with the right common limit

The sharp original-renewal estimate is localized in the birth mass. It preserves fixed Borel carriers and supports weak-limit domination. But high-rate children of one parent converge back to that parent; applying the result separately to two colors does not give cross-color overlap.

If two actual occupation sequences have uniformly bounded relative $L^p$ densities with respect to segregating parents and converge to the same nonzero measure, Hölder duality gives the contradiction. Constructing that common measure remains a dynamical problem. The [relative-domination note](notes/segregation_obstruction.md) and Section 11 of the manuscript give the precise sufficient criterion.

## 10. Directional visibility and strong averaging use different scales

For original jumps of size $\epsilon$, the rate is of order $\epsilon^{-\sigma}$. A natural-age window $\ell\asymp\epsilon^\sigma$ retains a positive fraction of directional segments. Strong relative convergence uses $\epsilon^\sigma\ll\ell\to0$. The specified full-age directional event then has exponentially vanishing probability.

Lusin approximation of a Borel velocity field gives an unscaled $o(1)$ conclusion, not $o(\epsilon)$. A Borel graph need not remain a graph after kinetic blowup. These statements identify the limitations of this construction; they do not establish a general impossibility of endpoint mixing or of another directional argument.

The analogous fixed-$q$ recent-reset count gives only a bound growing like $q/h$ for normalized age-$h$ densities. It therefore does not supply RPT/RIC's young-age trace or FRTC's changing-law predictor. [FRONTIER.md](FRONTIER.md) gives the exact distinctions and current critical reset scale.

## 11. The nonkinetic example is a selection warning

The circle construction has one Borel stable-comparable generator, a common Haar initial law, and two actual martingale occupations on disjoint null carriers. It refutes generic martingale occupation mixing without a common selection requirement. It does not refute kinetic spatial regularity, fixed-label equivalence under genuine resets, or Gaussian-observed overlap.

The theorem retained here is the circle theorem. The exploratory real-line lift is excluded from the final theorem and audit verdict. A stationary tensor product does not turn velocity segregation into projected spatial segregation. In one spatial dimension a static null spatial carrier would force zero velocity almost everywhere by the area formula, which is incompatible with a positive live stable jump intensity. A time-dependent spatial carrier is a different question.

## 12. The unpaid operation remains explicit

The full classical jump energy tends to zero on the relevant occupations. Multiplication by a fixed smooth velocity test has a controlled commutator. Velocity translation or differentiation introduces shifted coefficients or shifted occupations that are not paid by that estimate. Infinite-rate coefficient replacement can have infinite relative quadratic cost.

The current exact routes remain: a common positive projected occupation, a valid transport chain rule for the solution-selected Borel label, the changing-reset-law predictor at the paid observed-overlap scale, the macroscopic mixed future-copy current, or an unrestricted conditional-covariance determinant tail. These are sufficient obligations with different interfaces, not proved interchangeable assumptions. The full all-order target remains unresolved.
