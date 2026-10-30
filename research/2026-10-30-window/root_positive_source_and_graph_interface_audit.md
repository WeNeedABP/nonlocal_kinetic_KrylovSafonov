# Root reconstruction of the positive-source refinements and graph interfaces

Date: 2026-10-30. Reviewer: /root.
Status: scoped mathematical reconstruction. No gap found in the precise
auxiliary statements identified below. This is not formal verification,
and no unrestricted Holder theorem is certified.

## PSG1. Frozen source set

The following complete written arguments were read, including their
scope limitations:

- EBS, cutoff_gaussian_equivalent_born_source_system.md,
  d48a276fb26ea453e4fd06cc84f6fb9f0cc9977e.
- SNC, cutoff_source_equivalence_normal_current_countermodel.md,
  863d8fbc9ef67d17ea20fec401d84488979db066.
- STG, cutoff_self_source_truncation_and_future_gate.md,
  ed615881ae163dcf61f456ba95c06e783b65ddd9.
- OBS, cutoff_old_birth_bounded_self_source.md,
  614086de7f93d2a2f40e26cf58cf18394aa45214.
- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1.
- NHC, current_normal_currents_no_lusin_holder_countermodel.md,
  7427327a8e386a33328ecb2d633ce537feba06f2.

Root proposed the geometric birth weighting, SFO, LCG, and OGE's general
concave scale construction. This document is therefore NOT an independent
review of those root contributions. Their separate reviews are retained
in the source index. The EBS initial version was already reconstructed
in root_material_and_binary_current_audit.md; PSG2 checks its revision
and the later exact source constructions.

## PSG2. Equivalence, entrance mass, and bounded positive-age source

For EBS's fresh marking, every actual nonzero jump has strictly positive
conditional acceptance probability p_u. Infinite stable activity ensures
at least one such jump before every fixed s>0, while compensation gives
E sum_(u<=s)p_u<infinity. Conditional independence of the new marks yields

    E[1-W_s | entire unmarked path/control]
                      =1-product_(u<=s)(1-p_u/2)>0.

The controls are unaltered by these newly attached marks. Thus the same
strictly positive past-prefix density gives equivalence for EVERY future
unmarked path functional, not merely an endpoint. This proves OBS's old
cohort equivalence and is stronger than a weak-limit support assertion.
No deterministic lower density bound follows.

The exact source of beta has total mass derivative
B'(t)=(q/2)E[W_t h(V_t)]. Bounded continuity of h and right continuity of
V,W give B(t)~ct with c=(q/2)E h(V_0)>0. Hence the average self-source
coefficient behaves like 1/t. An integrable uniform envelope from zero
would contradict the elementary mass Gronwall inequality. This verifies
EBS6 without assuming any phase density.

For STG, selecting each birth once with f_n=min(1,n/a) removes total
birth weight e_n=int(a-n)_+dm. Its descendants retain that exact weight,
so the terminal and occupation losses are <=e_n and <=T e_n. The
collision measures decompose positively; therefore

    (k_n-k_beta)beta^n=(k_beta-k_bad)(beta-beta^n).

The resulting error is small only after multiplication by a second-
difference test. The raw stable mark measure is infinite. Also the
retained source is bounded relative to m, not automatically to m_n.
The scalar B=t computation pays this distinction exactly: its truncated
external-source solution has effective rate 2/t near zero, while a
residual of mass 1/(2n) propagated by the bounded potential contributes
exactly one. It is an entrance diagnostic, not a kinetic counterexample.

OBS repairs the base issue for fixed s>0. Add the unchanged old cohort
H^s to every retained post-s source population. Since H^s<=mu^n, a
source truncated relative to H^s_x is bounded by n times mu^n_x. Thus
0<a_n<=n is genuine. The initial measure is beta_s, not zero. Exact
spatial readability makes both colors restrictions of the SAME weighted
population and collision measure, so they share k_n and a_n within
that construction. Different n or weights can still have different
conditional rows. Neither Borel uniqueness nor a common Markov semigroup
is inserted by this positive disintegration.

## PSG3. Spatial error norm and its limits

The omitted descendant weight is adapted, nondecreasing, bounded by one,
and has expected total variation e_n. In BWT's off-resonance test every
endpoint, drift and weight-jump contribution therefore carries e_n.
The resonant error has both the trivial bound e_n and the original
PTC bound r^theta. Balancing

    e_n |z| r^(-1-sigma) + r^theta

at r=(e_n|z|)^(1/(theta+1+sigma)) gives the claimed translation power
with factor e_n^(theta/(theta+1+sigma)). The same bounded-variation
current argument gives the small-set estimate. This is a time-erased
spatial norm, with deterministic BV time envelopes, not a joint-time
trace or a uniform recent-age density.

The source itself has a Borel birth-base cutoff, not that FV path
weight. STG correctly refrains from assigning it the same Besov bound.
Its L1 mass and domination by the full weak-Lp source density instead
give the stated Lr interpolation exponent
(p-r)/(r(p-1)), for 1<r<p. These are different valid estimates.

## PSG4. The source countermodel is outside the target class

SNC's bounded bang-bang acceleration is explicit. From (0,v), v>0,
acceleration -1 for v(1+1/sqrt(2)) reaches
(x,V)=(v^2/4,-v/sqrt(2)); acceleration +1 for v/sqrt(2) then reaches
the origin. The total return time is (1+sqrt(2))v. Reflection covers
v<0. The switching feedback gives at most two constant-acceleration
pieces between finite Gaussian resets.

The unreset population stays at the origin, and a positive set of
small early-reset velocities also returns and stays there before any
fixed t. Thus beta_t charges the origin whenever rho_t does; off the
origin every path has already reset, giving beta_t>=rho_t/2 there.
This proves full measure equivalence, not merely domination. The
positive Gaussian source and all finite normal-current divergences
coexist with singular spatial mass. The bounded velocity drift and
finite activity explicitly violate the target hypotheses. Therefore
this checks only the insufficiency of source equivalence and normal
currents by themselves.

## PSG5. Osgood graph exclusion and the precise remaining regularity gate

LCG's original-law rare events have the correct probability order:
one desired jump contributes c q, multiple large jumps cost C q^2,
and the small martingale costs C eta^(2-sigma)q. The order of choices
is cutoff eta first and q small afterward. The adapted annuli are
not asserted independent. OGE strengthens the future step by using
M_n=P(terminal graph | stage-end past): on a successful stage M_n<=1/2,
whereas M_n tends to the graph indicator because there is no jump at
a deterministic terminal time. Infinitely many successes are therefore
incompatible with terminal graph membership.

For the general concave modulus, the scale map
h=ell/[C omega(ell)] has a strictly increasing inverse unless omega
was Lipschitz near zero, a case handled separately. Increasing its
velocity scale to clip q improves omega(hR)/R by concavity. If the
clipped logarithmic trial integral were finite, monotonicity of R
would force q_nat->0. Only then may the boundary term
F(ell)=ell/omega(ell)^p be discarded in

    (1-ell omega'/omega)omega^(-p)
       =[(p-1)/p]omega^(-p)+F'/p.

The retained term otherwise matters. This yields the exact divergent
Osgood criterion and the geometric trial series. The written proof
contains each of these interfaces. The independently authored OGE
review is current_audit_osgood_velocity_graph.md,
9418b1e6cfd55106b20b0cc8e5d2b7a7cb353981.

NHC's countermodel has a different and narrower role. Its H^1-null
initial product set makes the radial direction set from each fixed
point H^1-null, proving a.e.-time inverse uniqueness by Fubini. The
dense child grids create almost-kernel pairs on every positive-measure
restriction, with velocity separation of parent scale and projected
separation much smaller than every positive power of that scale.
The Frostman bound survives the large grid gaps. Its velocity-weighted
currents have divergence zero because each velocity is constant.
These calculations establish the absence of ANY positive-Hölder piece,
while its zero jump kernel plainly fails actual stable production.

NHC excludes an automatic cover by the explicit finite-log graph
families, since those are Holder at every smaller positive exponent.
It is NOT, without further work, a counterexample to a cover by every
possible concave Osgood modulus: such a modulus can have irregular
scale behavior and need not be bounded by one positive power. That
more general cover question was distinct at NHC. The later NGO and NDO
refinements now exclude every such cover for sigma<1; their elementary
Diophantine and chord calculations are independently reconstructed in
root_support_and_subunit_graph_audit.md. No all-order countertest is
claimed. Neither normal-current rank nor ordinary Lusin continuity
supplies the required actual-law graph regularity.

## PSG6. Verdict and next mathematical obligation

NO_GAP_FOUND at the stated auxiliary scopes. EBS/OBS give a concrete
bounded-source system on positive subintervals; OGE excludes a larger
class of velocity graphs. To use them for the exact target one still
needs a regularity/cover theorem for the arbitrary PSH singular graph,
a genuine actual-law source trace, or the original tagged scalar
smooth-test forward identification. The preserved countermodels locate
which inputs must be used; they do not establish a target counterexample.
