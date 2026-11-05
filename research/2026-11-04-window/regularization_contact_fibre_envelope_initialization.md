# A common native contact fiber initializes every bounded center family

Date: 2026-11-04. Author: `/root/kinetic_regularization`, with a matching
quantitative observation by `/root/core_challenge`.
Abbreviation: CFE. Status: proved auxiliary interface; independent
audit requested. It does not supply endpoint coverage or solve the target.

Inputs: FLR, `challenge_native_finite_locus_reduction.md`, frozen
`9b1d427185a693d19b7930ff652bf8a839cddb37`; NET; and the original
increment-even source bounds. The distinction between a common actual
prelimit fiber and unrelated epigraph recovery points is central here.

## CFE1. A lower contact pays the full local receiving fiber

Suppose positive classical native functions h_j satisfy, at sources
in a fixed compact,

    T h_j+L_(k_j)h_j<=C h_j+o_j(1),   h_j>=1,
    lambda nu<=k_j nu<=Lambda nu,

with increment-even rows. Let `(t_j,x_j,v_j)` be strict lower contacts
recovered from a genuine finite lower test of the FLR epigraph limit.
Write their smooth tests as phi_j. On a fixed velocity ball of radius
r>0, these tests have uniformly bounded values, first derivatives
in time/space, and second velocity derivatives; their source values
converge to a finite value. They satisfy

    h_j(t_j,x_j,v_j+w)>=phi_j(t_j,x_j,v_j+w), |w|<r,
    h_j(t_j,x_j,v_j)=phi_j(t_j,x_j,v_j).

At these ACTUAL prelimit sources, for every fixed R>r,

    integral_(|v-v_j|<R) h_j(t_j,x_j,v)dv <=K_R<infinity,
                                                               (CFE1)

uniformly for large j. K_R depends on the fixed contact jet, source
bound, r, R and structural constants, not on j.

To prove it, set `g_j(w)=h_j(v_j+w)-phi_j(v_j+w)>=0` on `|w|<r`.
Evenness gives the exact decomposition

    L h_j = (1/2) integral_(|w|<r) delta_w^2 phi_j k_j nu
             + integral_(|w|<r) g_j(w)k_j nu
             + integral_(|w|>=r) h_j(v_j+w)k_j nu
             -h_j(v_j) integral_(|w|>=r) k_j nu.

The source inequality and equality of the transport derivatives at
the lower contact therefore imply

    lambda integral_(|w|<r)g_j nu
      +lambda integral_(|w|>=r)h_j(v_j+w)nu <=C_jet,R.
                                                               (CFE2)

Here one can take a constant controlled by

    C h_j(v_j)+|T phi_j(v_j)|
       +C Lambda ||D_v^2 phi_j|| r^(2-sigma)
       +C Lambda h_j(v_j) r^(-sigma)+o_j(1).

The right side is bounded. On `|w|<R`, the stable weight is at least
`R^(-d-sigma)`. Add the bounded integral of phi_j on the inner ball
to obtain CFE1. This argument retains the nonnegative actual local
receiver excess; it does not replace that excess by the test.

The same argument, or Fatou after strict contact recovery, gives
local L1 integrability of the extended limit on the contact fiber.
For the forthcoming envelope initialization the stronger uniform
prelimit statement CFE1 is what is needed.

An essential source bound requires no evaluation of a measurable row
on a null contact set. First replace the row by M^- at ordinary
equation points. On a fixed finite receiving ball, the classical
prelimit field makes the truncated Pucci expression continuous in
the source. The omitted adverse tail is bounded by
`C Lambda h_j(source) R_outer^(-sigma)` because h_j is nonnegative;
discard only its positive part. Thus the truncated inequality passes
to the SAME contact source. In the inner contact ball, monotonicity
of the Pucci integrand gives
`M^-(delta^2 phi+g_++g_-)>=M^-(delta^2 phi)+lambda(g_++g_-)`.
On the remaining finite annulus it gives
`M^-(h_++h_--2h_source)>=lambda(h_++h_-)-2Lambda h_source`.
These inequalities recover CFE2 with unchanged uniform bounds.
The native classical index is taken after each fixed receiving ball;
an outer-radius limit is taken only afterwards when a full fiber
statement is desired. In particular the actual nonnegative receiver
excess on the contact fiber has not been dropped in this passage.

## CFE2. Uniform sublinear height for all centers on the same fiber

Let the centers c range over a fixed inner velocity ball, whose unit
neighborhood is included in the ball used in CFE1. Define

    m_(j,b)(c)=inf_v[h_j(t_j,x_j,v)+b|v-c|^2],  b>=1.

There is a uniform constant C such that

    sup_c m_(j,b)(c)<=C(K_R+K_R^(2/(d+2)) b^(d/(d+2))).   (CFE3)

Indeed, for `0<eta<1`, the average of h_j on `B_eta(c)` is at most
`K_R/(omega_d eta^d)`. A receiver in that ball therefore gives

    m_(j,b)(c)<=K_R/(omega_d eta^d)+b eta^2.

Choose eta proportional to `(K_R/b)^(1/(d+2))` when this is below
one, and otherwise use a fixed eta, whose cost is `O(K_R)` when
`b<=C K_R`. This proves CFE3. In particular,
the initial envelope deficit divided by b tends to zero uniformly
in j and in the center c.

For an arbitrary single function h finite almost everywhere on a
velocity fiber, with no uniform integral bound, one still has

    sup_(c in C) inf_v[h(v)+b|v-c|^2]=o(b)               (CFE4)

on every compact center set C. For each eta choose a finite eta-net,
and one finite-value receiver within eta of each net point. Their
finitely many heights have a finite maximum M_eta. The supremum is
at most `M_eta+C b eta^2`; let b tend to infinity and then eta to
zero. CFE3 is the quantitative, common-prelimit version.

## CFE3. The initialized NET tube and its finite height

Use NET on `f_j=1-alpha_j h_j`, with quadratic strength
`B_j=alpha_j b` and one fixed center c. In normalized deficit units,
its selected continuation obeys, on a fixed short source compact,

    D(t)<=D(0)+C integral_0^t[D(s)+b^(sigma/2)
                                      D(s)^(1-sigma/2)]ds+o_j(1).

Taking `b>=max(1,K_R)` fixed before the native index, CFE3 and the Bihari estimate
give, on a fixed bounded time interval,

    D(t)/b<=C_T[b^(-sigma/(d+2))+t]^(2/sigma)+o_j(1).     (CFE5)

One obtains this by applying the scalar inequality to `D^(sigma/2)`;
the initial value satisfies `(D(0)/b)^(sigma/2)<=C b^(-sigma/(d+2))`.
Constants absorb the fixed K_R and the source compact. At every
actual active input, the original height and its penalty are bounded
by D. Thus each selected path has

    |v_active(t)-c|
          <=C_T[b^(-sigma/(d+2))+t]^(1/sigma)+o_j(1),

    |x(t)-x_j-t c|
          <=C_T t[b^(-sigma/(d+2))+t]^(1/sigma)+o_j(1).   (CFE6)

The endpoint original h_j is at most D(t), at an actual active
velocity. Fixed b and fixed t give a FINITE height uniform in j.
All centers start from the SAME actual source position x_j and
time t_j. No synchronized recovery of separate spatial fibers has
been assumed. The future buffer and the selected source compact
must contain these paths, as in NET.

## CFE4. What remains missing

CFE6 is an endpoint tube, not a coverage theorem. The mapping from
center c to a selected viable endpoint can be discontinuous. A
convexified or continuously regularized active-velocity flow can
include extra paths that lose an unbounded amount of normalized
height; CFL gives the explicit matching-gradient calibration.
Thus a degree theorem for an unconstrained differential inclusion
cannot be applied and then assigned the NET budget.

Nor may b be sent to infinity at fixed positive t while keeping a
finite endpoint height: CFE5 permits height of order `b t^(2/sigma)`.
Repeated finer steering resets require their own common-fiber source
and height payments. Local L1 finiteness alone does not give a fixed
height bound in every arbitrarily small prescribed velocity ball.

The newly paid interface is uniform initialization on a common actual
native fiber, together with its explicit sublinear center cost and
selected tube. FLR's remaining finite-height spatial overlap still
requires a source-controlled viable coverage or propagation theorem.
