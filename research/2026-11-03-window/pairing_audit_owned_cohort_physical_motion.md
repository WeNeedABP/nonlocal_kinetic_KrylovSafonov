# Independent audit: owned-cohort physical motion and actual distant faces

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSION:
communication_owned_cohort_physical_motion_budget.md,
8ed9f0bf2ccd79ffd62e209a9a79692d24e679c2.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Independent reconstruction by a separate research agent. Read the entire
candidate, reread OIW's projection and normal-product arguments, MBC's
marked no-cancellation arc construction, and the complete FSC vertical
construction and hinge estimate. This is a mathematical audit, not formal
machine verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
The scalar bounded-jump FPE/FAT whole-graph population, fixed compact
cutoffs, its ACTIVE original-threshold current and its OWN completed
chart. Positive normal subcurrents must already exist in that chart.
No stochastic-future identification, Borel velocity continuity,
nonlinear entropy cancellation, or target resolution is checked or
claimed.

VERDICT: NO_GAP_FOUND.

## 1. Physical projection survives the actual completion

At a positive common observation, the horizontal current is
\(H_n=DS_n(\rho_n^{<r},j_n^{<r})/J_n\), so inverse differentiation gives
\[
 d\tau_n(T_n)=\rho_n^{<r}/J_n,\qquad
 d\xi_n(T_n)=j_n^{<r}/J_n.
\]
The limit cannot be passed by assigning pointwise inverse derivatives
to a weak current. OIW instead uses
\[
 df_n(T_n)=\operatorname{div}(f_nT_n)-f_n\operatorname{div}T_n
\]
with the entire normal current and its actual boundary. Uniform local
convergence of the inverse coordinate, normal compactness and OCC's
horizontal base absolute continuity identify the limiting product.
The retained original phase mark then gives exactly
\[
 d\tau(T)=m1_{\{u<r\}}\,dy\,dr=:\Theta,\qquad
 d\xi(T)=u\Theta.
\]
The argument for \(\xi\) is identical to the documented argument for
\(\tau\); bounded active velocities make its marked right side finite.
It follows that \(\Theta\ge0\) and \(|d\xi(T)|\le R\Theta\).

The active chart phase measure pushes back to the unchanged original
active population. Integrating the threshold indicator over
\([-L,L]\) therefore gives
\(\Theta(E)\le2L\int\nu_t(\mathbb R^2)dt\).
LAC bounds the last quantity by \(C L_c\). This is the ACTIVE
projection; cemetery populations and the source clock remain in the
chart but are not inserted in this time marginal.

## 2. The vertical mass contains no entropy-clock derivative

FSC7 defines the actual vertical component
\[
 Z=-\zeta\int L_K[\chi_R(v)(r-v)_+]\,B_h\,d\mu.
\]
I reconstructed FSC14: the integrated second difference of the compact
hinge is bounded by \(C\min(|w|^2,1)\). At small marks, the triangular
second-difference kernel acts on the delta at \(r=v\) and on bounded
cutoff derivatives; its integral in the compact threshold range has
the required bound. At large marks, the compact velocity-cutoff hinge
is uniformly bounded. The stable upper row is therefore integrable at
both ends for every \(0<\sigma<2\).

Consequently
\[
 |Z|(E)\le C\int E B_h(t)\,dt\le C L_c.
\]
The source clock enters the divergence and horizontal chart matrix;
it is not an additional term in this vertical formula.

At positive scale the chart changes only the base coordinates.
The vertical vector is unchanged, and its density's Jacobian cancels
against the base change of variables. Thus the bound passes by
lower semicontinuity of variation. No source-time fiber can create
new vertical mass in this passage. A nonnegative localization can
only decrease component variation.

## 3. Component variations along the represented arcs

The candidate uses a mass-additive positive acyclic current and its
no-cancellation arc representation. In this situation the unit tangent
of almost every represented arc agrees with the current's polar vector
at almost every sampled point. This follows from equality in the
triangle inequality for total mass in the representation; it is stronger
than an arbitrary decomposition of a vector measure into signed arcs.

For any fixed scalar component or legitimate Lipschitz differential,
integrating its absolute directional value over these arcs therefore
equals the corresponding component variation of the represented
current. In particular there is no cancellation hidden in
\[
 \int\operatorname{Var}(\tau\circ\gamma)\,d\Pi,\quad
 \int\operatorname{Var}(\xi\circ\gamma)\,d\Pi,\quad
 \int\operatorname{Var}(r\circ\gamma)\,d\Pi.
\]
The ordinary Lipschitz chain rule applies to the inverse coordinates;
OCC's horizontal base bound removes the exceptional base gradients,
exactly as in OIW and MBC.

A positive subcurrent \(T_f=\vartheta T\), \(0\le\vartheta\le1\),
inherits the two physical projection identities. Hence its represented
arcs have nondecreasing physical time and
\(|x'|\le R t'\). Their summed time, space and threshold variations
are bounded by \(C L_c\). Cycle removal does not change the boundary
and only decreases these bounds. Multiplication by \(h\) gives the
candidate's \(C hL_c\) estimate.

For the linear age \(1+a_h\), the ordinary active mass is uniformly
bounded; the same proof in its separate owned chart gives \(C h\).
No chart-transfer assertion is needed.

## 4. Endpoints, true faces and the remaining graph transition

The marked geometric arc measure supplies a genuine source-to-sink
coupling with equal endpoint mass. The actual negative boundary can
be disintegrated at its terminal point to attach its retained source
type and phase marks; this does not identify an original future path.

For a Lipschitz physical test, its endpoint difference is bounded by
its Lipschitz norm times the arc's total physical/threshold variation.
Markov's inequality gives the mass bound for arcs with variation
greater than a fixed \(\delta\). This proves both OMB9 and OMB10.

A terminal physical or threshold face separated from the birth set
must be reached by at least that separation in projected variation.
Its scaled mass is therefore bounded as claimed. The candidate
correctly requires this separation AFTER applying the actual inverse
map for artificial chart faces. A positive distance in chart coordinates
would not suffice. A cutoff equal to one on every lift of a buffered
physical neighborhood has the required property at fixed \(h\);
the containing chart box may depend on \(h\).

Finally, retained birth marks have
\(u(t_b,x_b)\ge r_b+\delta\). An ordinary decay sink has
\(u(t_d,x_d)<r_d\). If threshold variation is below \(\delta/2\),
then \(u(t_b,x_b)-u(t_d,x_d)>\delta/2\). The physical endpoint
separation tends to zero outside the explicitly bounded scaled
exceptional mass. This is an exact high-to-low graph transition,
not a contradiction for a Borel graph. The reverse/Bregman sinks
remain separately charged; in particular their additive scaled
budgets have not been called vanishing.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The passage from normal-current projection to component variations
of individual arcs needs the mass-additive, no-cancellation
representation. With that premise, the polar alignment proves it.
The candidate explicitly supplies that premise through MBC and
does not use an arbitrary stochastic path decomposition.

SOURCE_AND_HYPOTHESIS_CHECKS:
- FSC, entropy_finite_source_cemetery_chart.md,
  e05bec448a782fb86581c9003fc9c993991c57ca, read completely.
- OCC, entropy_owned_chart_compact_entropy_calculus.md,
  5697a2620905ca513212dd908f0ba104edf18ed5, exact product/current
  sections reread.
- OIW, trace_owned_chart_inactive_entropy_work.md,
  bdd85471c4300dd2c8ba67adf9dfc1a0182111c6, projections reread.
- MBC, trace_marked_boundary_source_cohorts.md,
  0325d2704a3f9c2f89f6586777a972517c3617e2, full construction reread.
- LAC, entropy_logarithmic_age_source_and_chart_budget.md,
  e66b02c47e844a23d47258155a76a595dac243a4, original timewise
  logarithmic and linear-age mass bounds retained.

ISSUES:
No material gap found in the asserted scope. The absence of a
quantified birth-to-active graph trace is correctly preserved as the
remaining obligation.
