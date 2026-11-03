# Physical motion and distant-face budgets for owned-chart birth cohorts

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary geometric-cohort estimate; independent audit requested.
It uses the ACTUAL completed chart and an already mass-additive positive
normal cohort. It does not identify the cohort with a stochastic future.

The point of this note is a concrete refinement of the remaining PCW
activation problem: the h-scaled surviving cohort cannot spend appreciable
mass moving a fixed physical distance, moving its threshold a fixed amount,
or escaping through a genuinely separated physical/cutoff face. Its
unpaid large sink is ordinary age decay reached through a potentially
arbitrarily fine change of the merely Borel velocity graph.

## OMB1. Same population, same current, and the physical projection

Use PCW/OCC/OIW's exact fixed-h scalar bounded-jump whole-graph setting,
fixed nonnegative cutoffs, and fixed threshold strip [-L,L].
The active population is

    nu_h=zeta(t,x)chi_R(v)B_h mu,
    B_h=1+psi(a_h),       L_c=1+log(1+lambda+1/h).

Let T_h=(H_h,Z_h) be its limiting ACTIVE threshold current in its own
completed chart, G_h=(tau_h,xi_h) its inverse base map, and m_h its
active chart density. Retain every genuine source and cutoff face.
A nonnegative final chart/threshold localization can be included;
the formulas below then have that same factor on both sides.

OIW proves the exact time projection, and the same normal-current
product argument with xi_h proves the spatial projection:

    d tau_h(T_h)=m_h 1_(u(G_h)<r) dy dr =:Theta_h,
    d xi_h(T_h)=u(G_h) Theta_h.                       (OMB1)

The right sides use the jointly retained ORIGINAL physical phase mark.
They are not assignments of a graph value on a source fiber. Since the
active velocity lies in [-R,R],

    Theta_h>=0,        |d xi_h(T_h)|<=R Theta_h.       (OMB2)

Moreover the chart active measure pushes back to the original active
ordinary phase measure, so

    Theta_h(total)
      <=2L integral mass(nu_h,t)dt
      <=C L_c.                                      (OMB3)

LAC's timewise logarithmic bound gives the last estimate. The two
cemetery populations and the entropy-source clock still determine
the chart. They do not enter the ACTIVE time marginal in OMB1.

## OMB2. The vertical component costs only the ordinary logarithmic mass

FSC7 constructs the physical active vertical component as

    Z_h(t,x,r)
      =-zeta integral L_K[chi_R(v)(r-v)_+] B_h mu(dt,dx,dv).

Its uniform compact-threshold hinge estimate is

    integral_(|r|<=L)|delta_w^2[chi_R eta_r](v)|dr
                         <=C_(R,L) min(|w|^2,1).    (OMB4)

Integrating against the stable upper row, using sigma<2 at zero and
sigma>0 at infinity, gives

    ||Z_h||_var<=C_(R,L,K) integral E B_h(t)dt
                                               <=C L_c. (OMB5)

The same bound holds after the synchronized positive observation.
A base chart map independent of r leaves the vertical vector unchanged;
its change of variables cancels the base Jacobian. Normal-current
compactness and lower semicontinuity preserve OMB5 in the completed
chart, including source-time fibers. A nonnegative localization only
decreases its variation.

This bound does NOT contain the O(c L_c) total entropy-source clock.
Those sources appear in the current's boundary and completed chart.
They are not added to its original collision vertical component.

## OMB3. Actual geometric arc motion, with no cancellation assumption hidden

Let T_h,f be an already MASS-ADDITIVE positive normal subcurrent of T_h,
for example an MBC boundary-driven cohort. If it contains cycles, first
remove them without changing its boundary and denote the retained positive
acyclic part again by T_h,f. Use its no-cancellation arc representation,
retaining its start marks:

    T_h,f=integral [gamma] dPi_h,f.

Every arc is parameterized by chart arclength. Write

    (t_gamma(s),x_gamma(s),r_gamma(s))
             =(tau_h(y_gamma(s)),xi_h(y_gamma(s)),r_gamma(s)).

The two inverse coordinates and the threshold are Lipschitz, so these
compositions are absolutely continuous. The horizontal base absolute
continuity and the same product rule as OIW identify their derivatives
along almost every represented arc. Mass-additivity means that the arc
orientations agree with the current's polar orientation almost everywhere;
component variations therefore do not hide cancellation.

From OMB1--2, for Pi_h,f-almost every arc,

    t_gamma is nondecreasing,
    |x_gamma'(s)|<=R t_gamma'(s) almost everywhere.  (OMB6)

Where physical time advances, the more precise identity is
x_gamma'=u(G_h(y_gamma)) t_gamma', with the ordinary active graph
and threshold inequality u<r. On the complementary portions both
physical base derivatives vanish. This is only a statement about
the geometric current projection, not its original Markov law.

Summing component variations and using positive-subcurrent domination,

    integral Var(t_gamma) dPi_h,f <=C L_c,
    integral Var(x_gamma) dPi_h,f <=C R L_c,
    integral Var(r_gamma) dPi_h,f <=C L_c.            (OMB7)

The last inequality uses OMB5. Thus

    h integral [Var(t_gamma)+Var(x_gamma)+Var(r_gamma)]
                                      dPi_h,f <=C h L_c ->0. (OMB8)

All constants use the fixed physical, velocity, and threshold cutoffs.
A large or collapsed chart fiber may carry substantial chart arclength;
OMB8 does not bound that arclength. It controls precisely the physical
base and threshold motion after applying the ACTUAL inverse map.

For the LINEAR population B_lin=1+a_h the same argument is valid in
its own chart, and its ordinary mass is uniformly bounded. The right
sides of OMB3, OMB5 and OMB7 are then O(1), so the right side of OMB8
is O(h). No transfer between the nonlinear and linear charts is made.

## OMB4. A source-to-sink coupling and the cost of distant faces

Let P_h,f and D_h,f be the actual start and terminal measures of this
marked geometric cohort. The joint endpoint law of Pi_h,f is a coupling
of them; both masses equal the cohort's surviving birth mass.
Negative source-type and original physical phase marks may be attached
at the terminal endpoint by disintegrating the retained uncancelled
negative boundary, exactly as MBC attaches positive marks at the start.
This preserves the genuine sink types without assigning an original
stochastic history to the geometric arc.

For every Lipschitz physical test F(t,x,r), with bounded Lipschitz norm,

    h |integral F d[(G_h,id)_#P_h,f
                         -(G_h,id)_#D_h,f]|
       <=C h L_c Lip(F).                             (OMB9)

More strongly, for every delta>0, the h-scaled mass of arcs whose
total physical base/threshold variation exceeds delta is at most

    C h L_c/delta.                                  (OMB10)

In particular suppose all selected birth pushbacks lie in a fixed
buffered physical-threshold set K_0, and a retained negative face has
pushback support at distance at least delta from K_0. The cohort mass
ending on that face then satisfies

    h D_h,f(face)<=C h L_c/delta ->0.                (OMB11)

This applies directly to separated physical initial/terminal faces,
spacetime cutoff faces and threshold cutoff faces. For an artificial
CHART face, the same conclusion requires the actual geometric
condition that its inverse image be separated from K_0. One can
arrange that by choosing the chart cutoff equal to one on all lifts
of a fixed physical delta-neighborhood of K_0, as in MBC's retained-fiber
localization. Merely having a positive chart distance is insufficient,
because a fiber can collapse under G_h.

OMB11 bounds face sinks reached AFTER the cohort has propagated.
It is separate from MBC's earlier observation that sufficiently
buffered birth sources cannot cancel immediately with those faces.
No true face is discarded; its contribution is bounded by the
displayed physical-motion cost.

## OMB5. The precise high-to-low activation alternative

Choose a subset of actual downward birth marks whose true incoming
velocity and threshold satisfy

    v_pre=u(t_birth,x_birth)>=r_birth+delta,          (OMB12)

for a fixed delta>0. Retain their actual receiving velocity and source
trace marks. The ordinary decay sink in the threshold equation is
supported on u(t_sink,x_sink)<r_sink. If an arc from OMB12 ends at
this decay sink and Var(r_gamma)<delta/2, then

    u(t_birth,x_birth)-u(t_sink,x_sink)>delta/2.       (OMB13)

At the same time OMB10 says that, outside h-scaled mass
C h L_c/epsilon, its entire physical motion can be at most epsilon.
For example epsilon=(h L_c)^(1/2) tends to zero and makes the
exceptional h-scaled mass tend to zero.

Consequently an appreciable h-scaled surviving birth cohort, after
the separately recorded reverse/source-Bregman sinks and separated
faces are paid, must reach ordinary decay through a fixed velocity
drop across a vanishing physical base displacement and vanishing
threshold motion. This is a rigorously identified alternative,
not a contradiction: u is merely Borel and is allowed to vary this
way on nearby points.

MBC's source-Bregman bound remains an additive O(1) after multiplication
by h; its actual non-source reverse sink remains the original unknown
dissipation. The ordinary decay can still have logarithmic scaled mass.
OMB does not estimate that decay by the Bregman budget or infer that
its receiving/ordinary trace agrees with the birth trace.

## OMB6. Relation to the paid entropy work and the remaining proof task

PCW controls h times positive inactive compact-entropy work on these
same normal cohorts. OMB controls their total physical motion and
distant-face sinks. Both estimates can hold while a cohort enters
the ordinary active set immediately through an arbitrarily fine
change of the velocity graph, with no fixed positive entropy increment.
The birth point's absolute continuity with respect to m_h dy dr
does not create a positive interval of inactivity along each arc.

The next useful inequality would rule out, or quantitatively charge,
the high-to-low transition OMB13 for this ACTUAL marked birth law and
ordinary decay sink. It must use more than a Borel graph, current
normality, or closeness of endpoint positions. An actual original
source-to-active trace, or a summably controlled renormalization of
this velocity graph along the owned current, would supply the
missing information. No such inequality is asserted here.

## Exact supporting versions

OCC: entropy_owned_chart_compact_entropy_calculus.md,
5697a2620905ca513212dd908f0ba104edf18ed5.
OIW: trace_owned_chart_inactive_entropy_work.md,
bdd85471c4300dd2c8ba67adf9dfc1a0182111c6.
FSC: entropy_finite_source_cemetery_chart.md,
e05bec448a782fb86581c9003fc9c993991c57ca; read completely for the
exact original vertical component and hinge estimate.
MBC: trace_marked_boundary_source_cohorts.md,
0325d2704a3f9c2f89f6586777a972517c3617e2.
LAC: entropy_logarithmic_age_source_and_chart_budget.md,
e66b02c47e844a23d47258155a76a595dac243a4.
PCW: pairing_owned_chart_positive_critical_work.md,
befe7e2c44e982a169d5d9183017780b9e49b295, independently audited in
communication_audit_owned_chart_positive_critical_work.md,
653c59836190af446159c64d97fcdc2210ea46a6.
All paths except current-window PCW and its receipt refer to
../2026-11-02-evening/.

