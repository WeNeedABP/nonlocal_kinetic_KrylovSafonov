# Marked boundary cohorts in the completed chart

Date: 2026-11-03. Author: `/root/trace_geometry`.
Status: auxiliary construction; independent audit requested.
The current is selected AFTER its own normal chart lift is constructed.
It is not the lift of a restricted original stochastic history.

## MBC1. Exact boundary orientation and explicit cancellation

Let T be a compactly supported finite normal one-current in chart space
E=R^3, with coordinates (y_1,y_2,a). Use distributional divergence:

    div T = S-D,                         S,D >= 0 finite.       (MBC1)

Thus an oriented arc from p to q has divergence delta_p-delta_q;
its current-theoretic boundary is delta_q-delta_p. The two notions
must not be silently interchanged.

S and D are the retained positive source and negative sink measures,
BEFORE cancellation. They can contain separately recorded physical
births, entropy remainders, cutoff terms, and true endpoint faces.
They need not be mutually singular. Put

    C=S wedge D=(S+D-|S-D|)/2,
    S_0=S-C=(div T)^+,
    D_0=D-C=(div T)^-.

Let L be a Polish mark space, and retain a finite positive joint source
measure S^mark on E x L with E-marginal S. In the application its mark
contains the source type, actual physical birth time/position, incoming
and receiving velocities, incoming/receiving age traces, and the
threshold. Extra boundary source types are distinguished by a separate
mark. For example, source gain itself can already be included as the
weight of this measure.

Define, with arbitrary values on S-null points,

    r=dS_0/dS,        S_0^mark=r S^mark,
    C^mark=(1-r) S^mark.                                (MBC2)

These are positive measures. Their marginals are exactly S_0 and C,
and their sum is the ORIGINAL marked source measure. This allocates
each unit of cancellation to its actual source mark without assuming
that the source's original future history is a current curve.

For any Borel mark selector 0<=f(p,l)<=1, put

    P_f=projection_E(f S^mark),
    C_f=projection_E(f C^mark),
    P_f^live=P_f-C_f=projection_E(f S_0^mark).             (MBC3)

Then `0<=C_f<=C<=D`, and the exact surviving mass is

    |P_f^live|=integral f dS^mark-integral f dC^mark.       (MBC4)

This identity records cancellation explicitly. It gives no positive
lower bound when the relevant source is wholly cancelled.

## MBC2. Normal positive subcurrents with the retained birth marks

Remove a cycle subcurrent from T to obtain an acyclic current T_ac
with the SAME boundary and `T_ac <= T` in the mass-additive sense.
Decompose T_ac into oriented injective arcs with a finite measure Pi:

    T_ac=integral [gamma] dPi(gamma),
    mass(T_ac)=integral length(gamma) dPi(gamma),
    (gamma(0))_#Pi=S_0,       (gamma(1))_#Pi=D_0.          (MBC5)

This is the standard normal one-current decomposition, with its exact
endpoint and no-cancellation clauses. A verified primary reference is
Paolini--Stepanov, *Decomposition of acyclic normal currents in a metric
space*, Proposition 3.8, Definition 4.4 equations (4.3)--(4.4), Theorem
5.1, and Lemma 4.16:

https://cvgmt.sns.it/media/doc/paper/1162/paoste12-acycl.pdf

The paper was checked directly, including the endpoint orientation.
The Euclidean space used here is Polish, so no additional ambient
set-theoretic hypothesis is needed.

Disintegrate the already retained mark measure as

    S_0^mark(dp,dl)=S_0(dp) k_p(dl).

Attach the conditional mark at the START of each arc:

    Pi^mark(dgamma,dl)=Pi(dgamma) k_(gamma(0))(dl).         (MBC6)

This is a finite positive measure; its start/mark marginal is exactly
S_0^mark. For the selector f from MBC3 define

    Pi_f=f(gamma(0),l) Pi^mark,
    T_f=integral [gamma] dPi_f.                           (MBC7)

The arc marginal of Pi_f is a submeasure of Pi. Hence T_f is a
positive subcurrent of T_ac and therefore of T. Its normality is paid
directly by the finite integrated arc length and endpoint mass:

    mass(T_f)<=mass(T),
    div T_f=P_f^live-D_f,
    D_f=(gamma(1))_#Pi_f <= D_0,
    |D_f|=|P_f^live|,
    |div T_f|(E)<=2|P_f^live|.                            (MBC8)

No restriction of a current by a Borel physical history has occurred.
The source selection is on complete arcs with controlled endpoints.
The construction is generally nonunique. It proves the stated birth
law and positivity, not equality with a previously defined Palm future.

## MBC3. Legal entropy work, and what cycle removal preserves

Apply MBC to OCC's ACTIVE current in its OWN completed chart. Its
horizontal variation has bounded projection onto the chart base, and
the compact entropy potential c_eta is Lipschitz. Every positive
subcurrent T_f inherits that base bound. Thus OCC's product rule applies
to T_f, with no ambient exceptional-gradient ambiguity:

    div(c_eta T_f)
       =c_eta div T_f+grad_y c_eta dot (T_f)_horizontal.    (MBC9)

Equivalently, along the marked arcs the compact entropy difference is
its absolutely continuous trace increment. Integrated over the cohort,

    integral [c_eta(gamma(1))-c_eta(gamma(0))] dPi_f
       =integral grad_y c_eta dot (T_f)_horizontal.        (MBC10)

If T=T_ac+T_cyc is the mass-additive decomposition, the cycle has zero
boundary. Consequently its TOTAL exact-potential work integrates to
zero, `integral dc_eta dot T_cyc=0`, after a compact cutoff equal to one
on the current support. This does NOT say that its local signed work
measure vanishes. It also does not preserve a non-exact Hamiltonian
work functional, a source-specific pressure allocation, or a pointwise
pair formula after cycles are removed. Such an identification remains
a separate obligation.

## MBC4. Keep original physical marks through synchronized observation

The marked measure required in MBC1 is available in OCC's approximation
without evaluating an arbitrary physical representative on a chart
fiber. For a fixed actual positive physical source P with retained
marks, sample the SAME positive space/time observation kernel used in
the current construction, then apply its smooth chart S_n to the
observed base. Keep the original physical source point z and its marks
as additional coordinates. The unmarked marginal is precisely the
pushed observed source. Negative source components are treated
separately, with their own type marks, before subtraction.

On a compact physical source strip, chart displacements are uniformly
bounded. The fixed-h source marks are finite random variables under a
finite measure, hence their distributions are tight. Uniformly bounded
source variation therefore gives subsequential joint limits. If G_n is
the inverse chart map, then

    G_n(y_n)=z_observed,        z_observed-z_original -> 0

in the observation measure, while G_n converges locally uniformly to
the convex resolvent G. The joint limiting source is consequently
supported on

    G(y)=z_original.                                     (MBC11)

The threshold coordinate was never changed. In particular, pushing its
joint limit back by (G,a) gives the EXACT original source measure with
its original marks. This holds even if G is not injective and a physical
source point has several chart lifts.

For fixed compact localization, chart-cutoff boundary terms are retained
as additional signed source types. Choose the cutoff equal to one on
a common box containing the images of the buffered birth region and
its fibers. Then those artificial chart faces cannot cancel a birth
in that region. Gaussian observation tails leaving the box have mass
tending to zero. Physical endpoint/cutoff terms remain explicitly
marked and are not discarded by this construction.

## MBC5. Downward births cannot cancel against ordinary age decay

Now stay in FPE/FAT's actual selected bounded-jump whole-graph law.
Write its ordinary velocity as u(t,x). Its genuine annular source has
actual prevelocity u(t,x), by original forward compensation. Choose a
buffered physical time/space region where the phase cutoff zeta equals
one and a compact threshold interval where the threshold cutoff equals
one. Retain source marks for which incoming velocity, receiving velocity,
and threshold lie in the plateau of the velocity cutoff, and

    v_post < a < v_pre=u(t,x).                            (MBC12)

Call their positive marked source contribution P_down. Its unmarked
physical base-threshold marginal is supported on the Borel set

    B_down={(t,x,a): u(t,x)>a}

within that buffered region. For the entropy current B=1+psi(a_h), the
ordinary negative decay contribution to its threshold boundary is

    D_decay(dt,dx,da)
      =c a_h log(1+a_h) zeta chi_R(u) 1_(u<a)
                                             dt M_t(dx) da. (MBC13)

It is supported on `{u<a}`. Thus P_down and D_decay are mutually
singular at the ORIGINAL physical base-threshold level. The choice of
u is legal here: the genuine source's incoming phase is distributed
by the original compensator `dt mu_t`, not by an arbitrary receiving
version of the ordinary law.

MBC11 preserves this disjointness upstairs. Any lift of P_down is
concentrated on `(G,a)^(-1)(B_down)`, whereas the lifted ordinary decay
is concentrated on the disjoint inverse image of `{u<a}`. Consequently
the cancelled allocation C_down in MBC3 satisfies the exact bound

    C_down <= (D_source-Bregman+D_non-source+D_faces)
                 restricted to (G,a)^(-1)(B_down).       (MBC14)

Here `D_source-Bregman` means the positive measure formed from the
actual source Bregman remainder, not a signed difference of measures.
All three terms are the genuine negative terms in FPE's boundary,
with their phase cutoffs and threshold cumulatives. The ordinary decay
term is absent from MBC14. On a threshold strip of length 2L, for
example,

    |C_down| <= 2L[ E sum_source D_psi(a_h+c || g_h^src)
                         + E R_non ] + |D_faces on B_down|. (MBC15)

The bound uses cutoff values at most one and retains the indicated
window. Births in a region disjoint from all physical and chart cutoff
faces have the last term zero. It does NOT charge all cancellation to
R_non alone: the source Bregman sink remains and must be paid or
assembled with the accepted/rejected source coins separately.

In particular, MBC4 plus MBC14 is an exact source gain versus actual
sink allocation for a bona fide normal positive cohort. It supplies
neither a lower bound for that cohort's mass nor its original future
pair law when the remaining sinks can consume the gain.

## MBC6. A fully uncancelled linear-age source cohort

There is a useful case where the cancellation issue is paid completely.
Use the SAME posterior age and actual law, but the positive LINEAR
weight `B_lin=1+a_h`. The exact linear age equation is

    (partial_t+v partial_x)[(1+a_h)dt mu_t]
       =L_K^*[(1+a_h)dt mu_t]
             +c beta_source(post)-c a_h dt mu_t.         (MBC16)

There is no convex remainder or source Bregman term in this equation.
FPE with Phi(r)=r, or the inherited ASP equation, proves MBC16; adding
the constant one changes no finite source. Compact velocity tests,
TCM completion, and the OCC entropy-source time stretch give a normal
ACTIVE current in this linear-age law's OWN chart. At fixed h all
required sources are finite. The direct age first moment gives the
coarse chart-data estimate O(1+h^-1) after the fixed cutoffs.

For a marked downward birth satisfying MBC12 in the buffered plateau,
the only interior negative physical boundary term is
`c a_h chi_R(u) 1_(u<a)dt M_t da`. It is disjoint from the birth exactly
as above. There are no source-Bregman or non-source remainders to cancel
it. Therefore

    C_down=0,
    start-mark law(Pi_down)=P_down,
    div T_down=P_down-D_down,
    T_down <= T_lin,       |D_down|=|P_down|.             (MBC17)

With unit cutoffs on the marked source region, the exact birth measure
in MBC17 is

    P_down^mark
       =c E sum_source 1_(v_post<a<v_pre)
            delta_(tau,X_tau,v_pre,v_post,age marks) da,  (MBC18)

restricted to that region and threshold interval. Thus this is an
actual marked source-driven positive normal cohort, constructed without
asserting that an arbitrary physical source-history restriction is
normal in a pre-existing lift.

The compact velocity cutoff stays INSIDE the original generator in
the vertical component `-zeta integral L_K(chi_R eta_a)dE`. It adds no
omitted phase-boundary sink, but this vertical component need not have
a sign. MBC17 therefore does not assert threshold-monotone physical
arcs. Every genuine cutoff and endpoint boundary is retained above.

MBC17 does not identify its arcs with the original stochastic futures.
It also does not put T_down in the NONLINEAR entropy chart: changing
the weight changes the completed chart, and WCO rules out automatic
Lipschitz transfer. The compact entropy trace along these arcs is paid,
but a source-specific pair trace/age normalization along this new
cohort, or a signed estimate avoiding that identification, remains the
precise research obligation. No closure of the logarithmic dissipation
or unrestricted Holder target is claimed.

## MBC7. The fixed-h actual birth projection is absolutely continuous

There is an additional interface at the SAME chart, suggested by
`/root` and verified here. Keep the actual source births in the buffered
incoming/receiving cutoff plateau specified in MBC5. Their physical
base-threshold marginal P is absolutely continuous with respect to

    nu_base(dt,dx) da,
    nu_base(dt,dx)=integral nu(dt,dx,dv),

on the chosen compact threshold strip. Indeed original source
compensation integrates the marks over the incoming `dt mu_t` law;
the whole graph fixes incoming velocity u(t,x), and the active weight
is at least one with both cutoffs equal to one there. This assertion
holds for the linear source weight and for any of the finite actual
entropy source gains used above. It does not identify a receiving
phase with an arbitrary ordinary-time velocity version.

Write `q=dP/d(nu_base da)`. At FIXED h it is finite almost everywhere
and integrable against that reference measure. For each K>0 retain the
part with q<=K, keeping all its actual marks. At every synchronized
observation scale n, its observed marginal is bounded by
`K rho_(nu,n) dt dx da`. After the smooth chart change its density is
bounded by

    K rho_(nu,n)/J_n <= K.                              (MBC19)

The remaining marked mass is at most

    epsilon_K=integral_(q>K) q d(nu_base da) -> 0.         (MBC20)

Observation and the injective chart push preserve this mass; common
compact chart cutoffs can only decrease it. Therefore, for a Borel
chart-threshold set A of finite Lebesgue measure,

    P_n(A)<=K Leb_3(A)+epsilon_K.                        (MBC21)

The usual vanishing Gaussian tail outside the common chart box, if
one has localized there, can be included and sent to zero. This proves
uniform integrability of the birth densities and absolute continuity
of every limiting birth projection in `(y_1,y_2,a)`. An explicit modulus
is `inf_K [K delta+epsilon_K]` for sets of volume at most delta.

The original source variables remain conditional marks; no density in
all those variables is claimed. The same absolute continuity holds for
the uncancelled source, every bounded mark selection, and its positive
cohort's start marginal, by domination. Thus OCC's compact entropy
potentials are differentiable at almost every such birth BASE point.
This is only a fixed-h conclusion: the tail modulus epsilon_K and the
chart constants may depend on h. It supplies no pressure-pair anchor
or comparison of weakly limiting posterior ratios by itself.

## MBC8. The receiving-positive split pays the source cancellation cost

Use LAC18's exact form of the SAME nonlinear FPE source:

    P_h=c log(1+g) beta_source,post,
    N_h=c a_h log(1+a_h)dt mu_t
             +D_psi(a_h||g) beta_source,post+R_non.       (MBC22)

Here `D_psi(a_h||g)` is the ORIGINAL actual source reverse remainder,
not the shifted `D_psi(a_h+c||g)` in MBC15. All source terms use the
same actual pre/post traces. LAC's explicit reverse-Doob calculation
(and the stronger inherited JRS result cited there) gives

    h E sum_source D_psi(a_h||g) <= C_T.                 (MBC23)

For example LAC15 permits
`C_T=2[lambda_0 T+(lambda_0 T)^2]
      +lambda_0^2 |I| log(2+lambda_0)`
on a retained interval I, using the whole horizon T for the reverse
moment bound. No source-Palm Jensen step is needed for this estimate.

Apply MBC1--5 using the positive summand P_h in MBC22 and the separately
marked negative summands N_h. Let J be the compact threshold interval,
ell_J its length, and let the downward birth measure retain its fixed
buffered physical/velocity conditions. Define its exact logarithmic
weight

    L_down,h
       =E sum_source log(1+g)
          integral_J 1_(v_post<a<v_pre)
                    1_(retained birth conditions) da.    (MBC24)

Cutoff factors can be kept in this formula when they are not one.
Let m_down,h be the mass of its UNCANCELLED marked birth measure and
the corresponding positive normal cohort from MBC2. Exactly,

    h m_down,h=L_down,h-h |C_down|.                      (MBC25)

The ordinary decay is excluded by the graph-side separation in MBC5.
Consequently MBC23 yields the quantitative lower bound

    h m_down,h
       >=L_down,h-ell_J h E R_non(I)-ell_J C_T
                           -h |D_faces on B_down|.      (MBC26)

Thus the only uncancelled source-jump payment in this bound is already
an ADDITIVE constant after multiplication by h. All source/history
marks of the surviving portion are retained, and its current is a
normal positive subcurrent in the NONLINEAR own chart.

Equation MBC26 does not bound m_down,h from above. It reduces the
remaining task to controlling the entropy work/trace of this actual
marked BOUNDARY-driven cohort, or proving a sufficient upper bound for
its scaled surviving birth mass. The logarithmic source integral in
MBC24 is weighted by its straddling threshold length and the retained
birth region. No equality with the unweighted all-source target, or
unit leading coefficient for that target, is asserted. Fixed annular
downward marks and a threshold strip covering their interval give the
corresponding explicit lower length bound, but that geometric constant
must still be kept.

The substantive remaining pair issue is also explicit: the cohort's
compact entropy work is legal by MBC9, but multiplying OCC16's total
pair work by its current fraction does not automatically identify the
result with the original source's stopped-future pair law. Such a
pair/source trace or a direct signed estimate remains necessary.

## Dependencies and provenance

- OCC `entropy_owned_chart_compact_entropy_calculus.md`,
  `5697a2620905ca513212dd908f0ba104edf18ed5`, independently audited by
  `trace_audit_owned_chart_entropy_calculus.md`,
  `c17780caf2c2fd3f63e25d9ebff31d6ca588db0d`.
- TCM `entropy_two_cemetery_moment_completion.md`,
  `5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d`.
- FPE `../2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`, and the full FAT note.
- LAC `entropy_logarithmic_age_source_and_chart_budget.md`,
  `e66b02c47e844a23d47258155a76a595dac243a4`, for MBC22--23; LAC explicitly
  identifies the inherited JRS/ASP source-cost and entropy provenance.
- The primary current-decomposition theorem cited in MBC2; source
  marking/cancellation, the whole-graph separation in MBC5, and the
  linear-age application in MBC6 are derived above.
- NSL and OMG explain why selecting arcs of an already normal current
  is different from pushing an unmollified current or restricting an
  inherited lift by a Borel physical history. WCO retains the separate
  chart-transition obstruction.
