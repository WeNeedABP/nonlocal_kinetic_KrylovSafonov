# Independent audit of marked boundary source cohorts

Date: 2026-11-03. Auditor: /root/entropy_gate.
Source: `trace_marked_boundary_source_cohorts.md`, frozen
`0325d2704a3f9c2f89f6586777a972517c3617e2`.
Result: **NO_GAP_FOUND** in MBC1--8, in the explicitly stated auxiliary
bounded-jump selected whole-graph scope. The original-source-future
identification and the additive-constant estimate remain open.

## 1. Boundary orientation, marks, and the external theorem

I independently opened the primary Paolini--Stepanov paper
[*Decomposition of acyclic normal currents in a metric space*](https://cvgmt.sns.it/media/doc/paper/1162/paoste12-acycl.pdf).
I checked Proposition 3.8, Definition 4.4 and its equations (4.3)--(4.4),
Lemma 4.16, Theorem 5.1, and Remark 5.2. They supply removal of a cycle,
an acyclic arc representation with equality of mass, the two exact
Jordan endpoint marginals, and the subcurrent property for submeasures
of the representing arc measure. Euclidean chart space satisfies the
Polish-space hypothesis without an additional set-theoretic assumption.

MBC correctly reverses current boundary to distributional divergence:
an oriented arc contributes delta_start-delta_end to divergence. The
common part C=S wedge D is removed before decomposing. The density
r=d(S-C)/dS lies in [0,1]. Retaining the original conditional mark law
and multiplying it by r records cancellation without modifying the
birth marginal. Disintegrating this retained mark law at the start of
each arc gives exactly the desired joint start/mark law. A selector
0<=f<=1 then defines a finite normal positive subcurrent with the
specified start and end masses. No arbitrary history restriction of a
previously normal current has been used.

## 2. Compact entropy work and synchronized physical marks

OCC supplies the base absolute-continuity bound for horizontal
variation. Every mass-additive positive subcurrent inherits this bound.
Mollifying a compact entropy potential only in chart-base variables
therefore proves MBC9; the threshold component does no work on that
potential. The arc formula MBC10 has the same sign as the current
boundary. A cycle has zero integrated exact-potential work, but its
local work measure need not vanish. MBC expressly keeps that distinction.

At each observation scale, the recorded original source point is
related to the observed point by the actual common noise and to its
chart image by the exact smooth inverse. Uniform convergence of inverse
resolvents and vanishing observation displacement force every joint
limit onto G(y)=z_original. Thus the physical source and all retained
marks push back exactly. No injectivity of G is needed for this claim.
Compact chart faces are outside the buffered birth fibers; all physical
faces remain separately marked.

## 3. The graph-side separation and the linear-age application

The original annular compensator samples the incoming whole graph,
so a downward source satisfying v_post<a<v_pre is supported on
u(t,x)>a. The ordinary age-decay threshold measure is supported on
u(t,x)<a. Their inverse images under the SAME physical inverse map
are disjoint, even if a physical point has several chart lifts.
This removes ordinary decay from the cancellation bill, while retaining
source Bregman, non-source remainder and genuine face terms.

For B_lin=1+a_h the exact forward equation has only positive source
c beta_source,post and negative decay c a_h mu dt. There is no convex
remainder. Therefore all buffered downward births are uncancelled and
give the positive normal own-chart cohort in MBC17--18.

The compact velocity cutoff is inside L_K(chi_R eta_a), so no extra
phase-boundary sink has been omitted. That vertical component can,
however, have either sign. MBC explicitly does not deduce threshold
monotonicity of the physical arcs. It also does not identify these arcs
with the original stochastic future or transfer them to another chart.

## 4. Fixed-h source projection and the receiving-positive split

In the incoming cutoff plateau, the fixed-h marked birth projection
has an integrable density q relative to nu_base da. Truncating q at K
commutes with retaining the actual marks and gives an observed density
at most K rho_nu,n. The same chart determinant obeys J_n>=rho_nu,n,
so its chart density is at most K. The removed mass is exactly bounded
by the fixed-h integrable tail integral of q. This proves the stated
uniform-integrability modulus and joint base/threshold absolute
continuity of the limiting birth projection. It claims no uniformity
as h tends to zero.

LAC18 is the exact FPE source split

    c log(1+g) beta_source,post
       -c a_h log(1+a_h) mu dt
       -D_psi(a_h||g) beta_source,post-R_non.

The unshifted source Bregman in this formula is the one paid by
LAC15 and, more strongly, inherited JRS. The shift a_h+c is absent
here. Integrating cumulative negative phase measures over a threshold
strip costs at most its length ell_J. Combining that bound with the
graph-side exclusion of decay gives exactly MBC26, including its
coefficient ell_J, actual face term and straddling-length weight in
L_down,h. The equality h m_down,h=L_down,h-h|C_down| is just the
previous exact marked cancellation identity with the factor c=1/h.

MBC26 supplies no upper bound on surviving cohort mass, no unit
coefficient for the all-source unweighted receiving logarithm, and no
identification of the cohort's pressure law with an original stopped
source future. Those limitations are explicitly retained and are
material to any subsequent entropy conclusion.

## Supporting sources personally checked

- The complete frozen MBC1--8 note listed above.
- OCC `5697a2620905ca513212dd908f0ba104edf18ed5` and TCM
  `5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d`, whose constructions and
  exact work formulas were independently reconstructed in this run.
- FPE `2e4c173f72fdad9b71a21afb867c032fc7fa156b`, complete reread.
- LAC `e66b02c47e844a23d47258155a76a595dac243a4`, and the complete
  inherited JRS `669d0ae0eef7a3a29a5dceaee6cb05fdf376073b`.
- The directly opened primary current-decomposition paper above.
