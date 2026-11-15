# Independent audit: all-age lattice spatial density

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/alternate_all_age_product_spatial_density_from_lattice_sum.md,
LSD version 1, exact Git blob df1a276b5601a1356ec1c7b4558a6271e4da0647.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the entire frozen candidate and checked
the lattice inequality, exact branch pushforward, mixture, superlevel
layer estimate, and strong subendpoint integral. The exact RVP/OPF branch
source had already been read and checked in this window. This is a
written independent audit, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
The conditional spatial density for the stated RVP law at each t<T,
and weak L^2 / strong L^p, p<2, for its time-space occupation. No claim
about the focal terminal marginal or arbitrary native laws is checked.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

ISSUES: No correction requested.

For centers separated by ell, the intervals of radius min(1,ell/3)
are disjoint. On each interval the logarithmic Lipschitz estimate gives
r(center)<=exp(L_r)r(v). Integration proves the complete, convergent
lattice sum bound with the proposed constant. The same assumption
also implies that r is bounded, so no hidden pointwise boundedness
premise is needed.

Each initial-velocity branch has derivative -h(t) at every t<T. Its
exact pushforward density is therefore the stated nonnegative sum.
Dropping admissibility only enlarges it, and the lattice spacing is
P/h(t). This gives C_r(h(t)^(-1)+P^(-1)) with no dependence on the
birth age or on the conditional inherited path. Empty admissible
sets do not affect the upper bound. The exact birth source is
separately the uniform spatial density, as correctly stated.

Integrating the conditional densities over any finite birth measure
preserves absolute continuity and the bound f<=MC_T/(T-t). The time
slice mass is at most M. Thus {f>z} lies in a layer of width at most
min(T,MC_T/z). Applying Chebyshev only in that layer gives

    |{f>z}| <= M min(T,MC_T/z)/z <= M^2 C_T/z^2.

This is the complete weak L^2 bound, including small levels. For
1<p<2, multiplying f by its upper bound to power p-1 and using the
slice mass gives exactly

    integral f^p <= M^p C_T^(p-1)T^(2-p)/(2-p).

No strong L^2 conclusion follows from this integration and none is
claimed. A weight bounded above by G preserves measure domination
and replaces M by GM, as stated. The open endpoint t<T is essential;
this proof does not identify the terminal spatial marginal.

The source's limitations are retained: independence of initial velocity
from the entire inherited path is a property of the specific RVP
representation. It cannot be inferred merely from a generic product
birth after conditioning on a state-dependent future path.
