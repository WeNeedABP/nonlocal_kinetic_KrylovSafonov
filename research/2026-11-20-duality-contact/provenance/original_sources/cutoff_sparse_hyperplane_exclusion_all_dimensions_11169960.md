# Sparse-critical and Osgood exclusion of moving velocity hyperplanes

Date: 2026-10-30.
Core varying-normal argument: /root. Formalization and bounded-reset
extension: /root/fixed_cutoff.
Status: complete auxiliary theorem; independent audit requested.

This extends SPG's partial scalar-graph criterion to spatially varying
affine velocity hyperplanes in every dimension. It includes the exact
critical exponent and the concave Osgood moduli of OGE. The hyperplane
normal is never extended off its compact carrier. No regularity of the
arbitrary measurable normal supplied by PSH is inferred.

## SHP1. Actual-law hypotheses and the partial-hyperplane theorem

Let d>=1 and 0<sigma<2. Use an already constructed conservative actual
kinetic law with continuous position, cadlag velocity, X'=V, no
continuous velocity martingale, zero symmetric-truncation drift, and
predictable compensator

    k_t(w)|w|^(-d-sigma)dw dt,
    0<lambda<=k_t(w)<=Lambda,
    k_t(w)=k_t(-w).

The row may depend on all retained history. The initial law is arbitrary,
without a moment hypothesis. The filtration has the usual conditions.
Write p=1+sigma and gamma=1/p.

Fix deterministic terminal time t>0, terminal velocity bound B>=1, and
a compact spatial set E. Let

    n:E->R^d,      c:E->R,

be continuous, with |n(x)|=1. Define the combined restricted modulus

    Omega_B(r)=sup_(x,y in E, |x-y|<=r)
                    [B|n(x)-n(y)|+|c(x)-c(y)|].       (SHP1.1)

Suppose deterministic sequences h_j,R_j decrease to zero and satisfy

    0<h_j<t,       h_(j+1)<=h_j/4,
    Omega_B(2h_jR_j)<=R_j/8,
    q_j=h_j R_j^(-sigma)<=q_0,
    sum_j q_j=infinity,                              (SHP1.2)

where q_0>0 is a sufficiently small structural constant. Then

    P(X_t in E, |V_t|<=B,
                  n(X_t).V_t=c(X_t))=0.              (SHP1.3)

The following sparse condition suffices:

    liminf_(r downarrow0) Omega_B(r)/r^gamma <infinity. (SHP1.4)

The same conclusions hold with additional finite receiving resets,
provided their predictable total rate is bounded by one fixed finite
Q and their jumps enter uncompensated, with no other added continuous
velocity drift. Their mark distribution may be arbitrary and may
depend on the retained history. Constants and the discarded finite
initial part of the scale sequence may depend on Q. No uniformity in
Q tending to infinity is asserted.

## SHP2. Choosing a measurable reference normal entirely inside E

Condition on the history at s_j=t-h_j and put

    x_c=X_(s_j)+h_j V_(s_j),      r_j=h_jR_j.

Choose once and for all a countable dense sequence (y_l) in E. If some
y_l satisfies |y_l-x_c|<r_j, choose the first such index and call the
point y_*. Otherwise declare the reference absent. This selection is
Borel in x_c, because it is defined by countably many open-ball tests.
It is therefore F_(s_j)-measurable. Compact-valued selection theorems
are unnecessary.

When the reference exists, set n_0=n(y_*), c_0=c(y_*). Choose a sign
epsilon_j in {-1,1}, with a deterministic tie rule, maximizing

    |n_0.V_(s_j)+epsilon_j R_j-c_0|.

Since the two scalar values differ by 2R_j, the selected residual is
at least R_j. If the reference is absent, use an arbitrary fixed unit
normal and sign. All choices precede the annulus's future noise.

The use of an OPEN reference ball is deliberate. A successful path
below satisfies |X_t-x_c|<r_j strictly. If X_t belongs to E, density of
(y_l) then guarantees that a reference existed. In that case

    |X_t-y_*|<2r_j.                                (SHP2.1)

Only the normal and center values on E are used.

## SHP3. Original-law rare-annulus trials

Set delta=1/100. On [t-h_j,t-h_(j+1)] use the LCG/OGE trial with
past-measurable target direction epsilon_j n_0: exactly one original
jump larger than eta R_j, its time within delta h_j of t-h_j/2, its
mark within delta R_j of epsilon_j R_j n_0, and the smaller compensated
martingale oscillation at most delta R_j up to the annulus endpoint.

The lower desired-count expectation is c_0 q_j uniformly in every
unit direction. The multiple-large-jump factorial error is at most
C q_j^2 eta^(-2sigma), and the small-martingale error is at most
C q_j eta^(2-sigma)/delta^2. Choose eta first and q_0 last. Thus the
original trial probability, conditionally on F_(s_j), is at least
c_0 q_j/2. These are estimates under the actual law, not a tilted law.

If extra receiving resets are present, require in addition that none
occur during this annulus. Their conditional probability of any reset
is at most Q h_j. Since

    Q h_j/q_j = Q R_j^sigma ->0,

discarding finitely many j makes this loss at most c_0 q_j/4. Write A_j
for the resulting successful trial in both cases. Then, for all
remaining j,

    A_j belongs to F_(t-h_(j+1)),
    P(A_j | F_(s_j)) >= c_1 q_j,                    (SHP3.1)

with c_1>0 structural. The original stable component retains its
compensator bounds even when future coefficients depend on the reset
history. No independence or noise-free conditional law is assumed.

## SHP4. Terminal range and exclusion of the varying hyperplane

Let B_j be the event that velocity changes by more than delta R_j
between the annulus endpoint t-h_(j+1) and t. On A_j intersect B_j^c,
the exact small-martingale / large-sum decomposition yields

    |V_t-V_(s_j)-epsilon_j R_j n_0|<=3delta R_j,
    |X_t-x_c-epsilon_j(h_jR_j/2)n_0|<=4delta h_jR_j. (SHP4.1)

The annular compensation is zero by evenness of the original row.
The trial has no added reset on the annulus. The future-good event
controls all subsequent actual velocity changes, including resets.
Thus (SHP4.1) also holds in the bounded-reset case.

In particular |X_t-x_c|<(1/2+4delta)h_jR_j<h_jR_j. If X_t is in E,
SHP2.1 applies. On the additional event |V_t|<=B,

    |n(X_t).V_t-c(X_t) - [n_0.V_t-c_0]|
        <=B|n(X_t)-n_0|+|c(X_t)-c_0|
        <=Omega_B(2h_jR_j)<=R_j/8.                  (SHP4.2)

Meanwhile the selected reference residual and the velocity error give

    |n_0.V_t-c_0|>=R_j-3delta R_j.

The right side exceeds R_j/8. Therefore the target hyperplane event
G in SHP1.3 satisfies

    G intersect A_j subset B_j.                    (SHP4.3)

If no reference existed, the position estimate already excludes X_t
in E. There is no omitted boundary or extension case.

## SHP5. Conditional future control and infinitely many successful trials

The actual stable maximal estimate, plus the probability of any added
reset in the remaining interval, gives

    P(B_j | F_(t-h_(j+1)))
       <= C delta^(-sigma)h_(j+1)R_j^(-sigma)
                                             + Q h_(j+1). (SHP5.1)

The second term is absent when Q=0. Decrease q_0 so the first term is
at most 1/4, using h_(j+1)<=h_j/4. Since h_(j+1)->0, the second term
is eventually at most 1/4. Thus the bound is at most 1/2 after another
finite discard.

Let M_j=P(G|F_(t-h_(j+1))). Since A_j is measurable there, SHP4.3 and
SHP5.1 imply M_j<=1/2 on A_j. The actual and added compensators are
absolutely continuous in time; hence V has no jump at the deterministic
terminal time t. The Borel terminal event G is F_(t-)-measurable, and

    M_j -> 1_G almost surely.                       (SHP5.2)

On the other hand, adapted iteration of SHP3.1 gives

    P(intersection_(j=N)^M A_j^c)
        <= product_(j=N)^M(1-c_1 q_j).

The product tends to zero because sum q_j diverges. Thus A_j occurs
infinitely often almost surely. On G this contradicts SHP5.2, proving
SHP1.3. The future errors are paid conditionally after each successful
trial; they need not be summable.

## SHP6. Sparse-critical and concave Osgood corollaries

If SHP1.4 holds, select radii r_j down to zero and finite H with
Omega_B(r_j)<=H r_j^gamma. Choose a fixed large A with

    A>=8H,       1/(4A^(1+sigma))<=q_0,

and put

    R_j=A r_j^gamma,
    h_j=r_j/(4R_j).

Then Omega_B(2h_jR_j)<=R_j/8 and

    q_j=1/(4A^(1+sigma))>0.

A subsequence makes h_(j+1)<=h_j/4. This proves the sparse corollary,
including any finite exact critical Holder constant.

More generally suppose Omega_B(r)<=omega(r) for small r, where omega
is nondecreasing, continuous, concave, vanishes at zero, is positive
away from zero, and

    integral_0^(r_0) dr/[omega(r)]^(1+sigma)=infinity. (SHP6.1)

Apply OGE3--6 to the concave modulus r->omega(2r), whose Osgood
integral still diverges. Its resulting sequences satisfy SHP1.2.
Thus SHP1.3 holds under SHP6.1 as well. This invokes OGE's actual
verified scale construction, including clipping q and its boundary-
term identity; it does not silently replace an arbitrary modulus by a
concave majorant.

For example this includes, on every fixed piece and with any finite
constant, each modulus

    [r log(1/r) loglog(1/r) ... log_m(1/r)]^(1/(1+sigma))

for a fixed finite number of iterated logarithms and sufficiently small
r. The same iterated-log integral test as OGE7 applies. No quantitative
hyperplane-tube rate is claimed at the exact critical or Osgood endpoint.

## SHP7. Borel partial carriers, time dependence, and PSH

The sparse condition itself implies uniform continuity of n and c on
a bounded Borel E. They therefore extend uniquely to its compact
closure; |n|=1 is preserved by limits. At radius r_j/2 the closure
inherits the original sparse estimate at r_j, up to a fixed factor.
Thus bounded nonclosed pieces are covered without defining a normal
off their closure or extending it as a unit-vector field to all space.

Apply the fixed-time theorem separately at every admitted deterministic
time. For Borel n(t,x), c(t,x), and a Borel carrier, assume its spatial
section has a countable cover by pieces satisfying either SHP1.2,
SHP1.4, or SHP6.1 at almost every t. The scales, constants and pieces
may depend on t. The original hyperplane event is jointly measurable,
so Fubini gives zero occupation. No jointly measurable choice of the
auxiliary covers is needed. Exhaust B through positive integers and
use bounded spatial pieces to remove the terminal velocity and spatial
localizations.

PSH says that a singular projected spacetime occupation in dimension d
has conditional velocities supported in an affine hyperplane. If a
positive portion of that singular component admits a countable cover
of unit-normal/center representatives of the kind just stated, its
conditional phase mass is in the zero-occupation event; that portion
must vanish. This conclusion now covers every d and every sigma under
the exact critical, sparse-critical, and concave Osgood premises.

PSH itself supplies only measurable normal and center choices. Nothing
here produces the required cover. Changing the orientation (n,c) to
(-n,-c) leaves the plane unchanged, but any claimed regular oriented
representatives on a piece still have to be supplied or constructed.

Stopped observation measures inherit the conclusion by restriction
from the stated conservative actual law. One does not apply the stable
lower bound to an absorbed path after its stop.

## SHP8. Bounded-source populations and inheritance

CVR's unweighted positive-age spine has precisely an actual stable
component plus Gaussian receiving resets of rate a_n<=n. Thus the
bounded-reset version applies with Q=n. Its bounded positive
Feynman--Kac factor transfers zero occupation to mu^n. OBS's old-cohort
equivalence then transfers zero sets to the original born population.
The nonzero initial measure beta_s and fixed s>0 remain explicit; no
zero-initial bounded-rate argument is inserted. This application uses
only predictable characteristics and the displayed finite reset rate,
not a phase semigroup or position strong Markov property.

Read in full for the inheritance check:

- RHE: regular_conditional_hyperplane_exclusion_20261027a.md,
  61166efc0d4d9666c7e2b7170fdff03200d849e3. It already treats varying
  hyperplanes in all dimensions above the critical exponent, with a
  quantitative tube power and a conditional covariance-tail consequence.
- CHE: critical_modulus_conditional_hyperplane_exclusion_20261027a.md,
  c2b937db0c4377900be9f8954382ca8ccc81aa7e. It reaches little-critical
  moduli and logarithmic improvements, while explicitly leaving the
  exact critical power untreated.
- SPG: root_sparse_critical_graph_piece_exclusion.md,
  ddea55e741093ff1d6380a98b889c14df1f03415; independent audit
  cutoff_audit_sparse_critical_graph_pieces.md,
  ffe8f224d763f699db041973fd0d3d775ace7c08.
- OGE: scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1.
- LCG: root_logarithmic_critical_velocity_graph.md,
  ef0ab7fe44e1480d99df5cca0a0c91fdf15813b6.
- PSH: projected_singular_velocity_hyperplane_20261027a.md,
  cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07.
- CVR: cutoff_cohort_volterra_and_reset_germ.md,
  1f97f4d468bbab5e517fc7915cbe6a75963b1b65; independent audit
  scalar_audit_cohort_volterra_reset_germ.md,
  46c4df2245add0aa8a3db9c4c79c2f5da5db4db8.

The new scope is the exact-critical/sparse/Osgood varying-hyperplane
extension with a partial-carrier proof and a checked fixed finite-reset
interface. It does not claim RHE's quantitative tube or covariance-tail
rates at these weaker moduli. The unrestricted Holder target remains
unresolved.
