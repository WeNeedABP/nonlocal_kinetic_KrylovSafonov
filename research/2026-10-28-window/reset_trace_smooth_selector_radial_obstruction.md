# Smooth comparison tests can generate fully rough radial Pucci selectors

Date: 2026-10-28. Author: `/root/reset_trace`. Status: exact auxiliary
example. It is NOT a kinetic PDE solution or a counterexample to the
target. It rules out a proposed automatic application of the new
angular-reference row theorem to arbitrary smooth Pucci selectors.

Fix 0<lambda<Lambda, dimension d>=1, and a smooth radial cutoff chi
with 0<=chi<=1, equal to one on B_(1/4) and zero outside B_(1/2). For v!=0 put

    f(v)=chi(v) exp(-1/|v|^2) sin(log(1/|v|)),
    f(0)=0,
    g(v)=1+f(v).

Then f and g are C-infinity on R^d, bounded, and g is strictly positive.
Every derivative of f at zero vanishes. To check smoothness, derivatives
away from zero are finite sums bounded by exp(-1/r^2) times a negative
power of r; these tend to zero with all prescribed orders as r->0.
In particular g has finite global Hessian and is semiconcave.

At the base v=0 and 0<|w|<1/4,

    delta_w g(0)=2 exp(-1/|w|^2) sin(log(1/|w|)).       (SRO1)

The exact lower Pucci selector k_min(0,w), with lambda on positive
centered differences and Lambda on negative ones, therefore alternates
between lambda and Lambda on logarithmic radial half-periods. Values
on the countable zero spheres are immaterial. This behavior persists
at arbitrarily small increments despite the test being C-infinity and
having a zero Hessian at the base.

Let A(theta) be ANY measurable even angular reference on S^(d-1), with
values in [lambda,Lambda]. On an integer number N of logarithmic radial
periods lying inside |w|<1/4, polar coordinates give

    int |k_min(0,w)-A(w/|w|)|^2 |w|^(-d)dw
      = pi N int_S [(lambda-A(theta))^2
                            +(Lambda-A(theta))^2] dtheta
      >= (Lambda-lambda)^2/4 * (2 pi N) * |S^(d-1)|.  (SRO2)

The inequality uses
 (lambda-A)^2+(Lambda-A)^2 >= (Lambda-lambda)^2/2.
For a general logarithmic window of length L contained in |w|<1/4,
discard its at most two incomplete periods; the same lower bound holds with L replaced by
(L-4pi)^+. It is uniform over the angular reference, even if that
reference is optimized separately for the chosen window.

Consequently neither global finite logarithmic-square deviation nor a
uniform long-window budget B follows from smoothness of the comparison
test, semiconcavity, or existence of its Hessian. The failure already
occurs for a radial test, so it is not caused by angular complexity.
At nondegenerate Hessian directions the selector does eventually agree
with the Hessian-sign reference, but this does not control the flat
directions illustrated here, nor supply a uniform rate in a family.

The defect is not confined to a removable exceptional base point.
Fix any finite increment annulus/window above. As v->0, continuity
of centered differences shows k_min(v,w)->k_min(0,w) for every w
except the zero spheres of SRO1, which have logarithmic measure zero.
Boundedness and dominated convergence give L2 convergence on that
window. The optimized angular variance is the squared distance in
this L2 space to the closed subspace of radial-independent angular
functions. Its projection is the radial average, which remains in
[lambda,Lambda], so this distance is also the infimum over admissible
angular references. Distance to a closed set is Lipschitz in norm.
Therefore, if a fixed window has optimized cost greater than B with
a strict margin at zero, it still has cost greater than B at every
sufficiently small base velocity. This is a positive-measure base set,
and arbitrary time/space independence extends it to positive phase
measure. This observation was supplied in the independent audit by
`/root/counterexample_probe`.

There is no claim that the selector's effect on THIS test remains large
at tiny increments: its centered difference there is superpolynomially
small. Thus an approximation which ignores those increments may have
small operator error. What is not provided is a uniform relation between
that error, a fixed angular row budget, and the growth constant needed
to absorb the error. That is the same quantitative interface isolated
in `reset_trace_full_class_envelope_cutoff_diagnostic.md`.
