# Independent reconstruction of the spatial-cadlag whole-graph theorem

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `label_rigidity_cadlag_whole_graph.md` (CDG1--CDG5),
Git blob `882d7e54a4294b05511a7ea41ef65c7fe7fbf393`.

DEPENDENCIES INSPECTED: complete WGC note,
`label_rigidity_continuous_whole_graph.md`, blob
`febaa3d04bdb66e18db9b0155a6547ee25c28868`, and complete CDG note.
The compact-graph proof below suffices independently of the optional
Skorokhod J1 formulation in CDG2.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct reconstruction of graph-valued
measurability, time Lusin/density traces, post-jump receiving fibres and
the predictable compensation argument. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: scalar velocity and scalar continuous base,
spatially cadlag Borel-time monokinetic field, and the WHOLE occupation in
an open patch. No graph conclusion only on a projected singular component,
or for arbitrary Borel spatial sections, is established.

VERDICT: NO_GAP_FOUND in the stated scope.

## 1. The compact graph is a measurable compact-valued map

Fix a compact spatial interval K=[A,B] lying inside one spatial box of the
open patch. Each cadlag spatial section is bounded on K. Its graph after
the continuous compression `theta(v)=v/(1+|v|)` has nonempty compact closure
F_t in `K times [-1,1]`.

Values at rational interior points and the two endpoints form a countable
set whose graph closure is exactly F_t. For x<B, right-continuity recovers
the value at x by rational points decreasing to x. The value at B is
included explicitly. Limits from the left are already obtained by closure.
Thus for each relatively open W in the compact ambient rectangle,

    {t:F_t intersects W}

is the countable union of the Borel events that one sampled graph point
belongs to W. This proves the required compact-valued Borel measurability.
For completeness, hit-open events generate the Hausdorff hyperspace Borel
sigma-algebra here: hit-closed events are countable intersections of hits
of shrinking open neighborhoods, by compactness of F_t, and the usual
upper Vietoris events are their complements. There is no projection of an
uncountable Borel set at this step.

At every interior x, the vertical fibre of F_s consists precisely of the
two possibly equal values `theta(b(s,x-))` and `theta(b(s,x))`. Indeed a
sequence of spatial arguments converging to x has a subsequence entirely
on one side, or equal to x; the respective one-sided limits identify its
value limit. Both limits are finite. Hence the compression endpoints
plus/minus one cannot enter this fibre.

## 2. Lusin continuity is needed only along density-one time sets

On a compact time interval J, metric-valued Lusin gives compact sets E_m
such that `Leb(J minus E_m)<1/m` and `t->F_t` is Hausdorff-continuous on
E_m. Their union covers J modulo a null set. Remove also the null set of
nondensity points of each E_m and the endpoints of J. At every remaining
s, at least one E_m contains s as a two-sided density point and

    dist_H(F_t,F_s)->0 as t->s within E_m.

A countable family of compact product boxes with interiors covering O
gives a single deterministic null time set N containing all exceptional
times relevant to the local argument. Because the jump compensator has
dt marginal and a finite integrable upper bound on each fixed annulus,
the expected number of annular jumps at times in N is zero. A countable
annular exhaustion excludes EVERY nonzero jump at times in N almost
surely. Neither independence nor a Markov property is used.

## 3. The whole-occupation hypothesis supplies post-jump graph times

By Fubini there is one probability-one set of paths on which the asserted
graph equality holds at almost every time whenever the base is in O.
Take such a path, also with continuous X, cadlag V, and no jumps at N.
Fix a jump time s in a box interior. The continuity of X and openness of
the box keep its base inside the box for some right neighborhood of s.

Intersect the path's full-measure set of graph times there with the E_m
chosen at s. Density one ensures graph times t_j decreasing to s. Then

    (X_(t_j),theta(V_(t_j))) belongs to F_(t_j),
    (X_(t_j),theta(V_(t_j)))->(X_s,theta(V_s)).

The second assertion uses the actual post-jump right limit of V. Hausdorff
convergence therefore places the limiting point in F_s, so

    V_s belongs to {b(s,X_s-),b(s,X_s)}.

Here b(s,X_s-) denotes the spatial left limit at X_s, not a time trace.
There is no need to identify the pre-jump velocity or to require the
field's value at s itself to equal the post-jump velocity. In contrast to
WGC's continuous-hyperplane argument, a finite post-jump receiving set
already suffices.

## 4. The receiving set is predictable and has zero mark measure

The spatial left-limit field is jointly Borel, obtained locally as the
limit of `b(t,x-1/n)` once those points lie in the box. On the boundary or
outside the local domain one can use fixed defaults; only the box interior
is tested. Since X is continuous adapted, `(t,X_t)` is predictable, and
composition with deterministic jointly Borel fields preserves that property.
Also V_(t-) is predictable.

For a fixed annulus A the jump test

    1_O(t,X_t) 1_A(w)
      1_{V_(t-)+w in {b(t,X_t-),b(t,X_t)}}

is therefore predictable. For each time/history its permitted w set has
at most two points, so its integral against the absolutely continuous
mark compensator is zero. Its jump count is zero almost surely. Section 3
says that all annular jumps in O satisfy this receiving restriction.
Consequently their entire count is zero, and a second compensation gives

    0=E integral 1_O(t,X_t) integral_A K_t(w)dw dt
      >=lambda (integral_A |w|^(-1-sigma)dw)
                   E integral 1_O(t,X_t)dt.

The annular factor is finite and strictly positive. This proves that O
has zero occupation. All counts used above are integrable by the assumed
annular upper bound.

## 5. Exact scope and the remaining research obligation

The argument tolerates arbitrary Borel time dependence and dense spatial
jump sets. It needs neither the kinetic transport equation nor evenness,
and uses the positive lower bound only to turn absence of annular jumps
into absence of occupation.

Its decisive additional input is the whole-occupation graph constraint
on an OPEN base patch. On a nonopen singular carrier the path can leave
the carrier immediately after a jump; graph times approaching from the
right need not exist. Spatial cadlag sections also supply finite cluster
fibres, an assertion unavailable for arbitrary Borel fields. Neither
condition follows from LSP or the general singular conditional-hyperplane
statement. CDG is therefore a valid proper-class exclusion, not a resolution
of the unrestricted stable-kernel target or of singular-carrier localization.
