# Arbitrary-carrier monotone constraints in fixed kinetic projections

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
auxiliary corollary; fresh audit requested. Inputs: actual-law MGE and
`counterexample_probe_monotone_relations.md` (MRE).

## PMR1. Projecting an actual predictable stable kinetic law

Fix a nonzero orthogonal projection P of rank r on R^d. Identify its
range with R^r by an orthonormal basis. The projected actual process

    Y=P X,       U=P V

satisfies Y'=U and has predictable jump density

    Kbar_t(u)=integral_(z in Ker P) K_t(u+z) dz.          (PMR1.1)

This is relative to the original filtration; no Markov property or
coefficient reduction to the projected state is needed. The compensator
identity follows by testing the original jump measure against functions
of P w. Hyperplanes P w=0 have zero jump intensity away from zero.

By scaling the transverse integral,

    c_(d,r,sigma) lambda |u|^(-r-sigma)
      <= Kbar_t(u)
      <= c_(d,r,sigma) Lambda |u|^(-r-sigma),

where the finite positive constant is

    c_(d,r,sigma)
      = integral_(R^(d-r)) (1+|z|^2)^(-(d+sigma)/2) dz.

For r=d the constant is one. Increment evenness follows from changing
z to -z. Linear projection creates no continuous martingale component.
The possible drift correction between the original symmetric cutoff
and the projected symmetric cutoff is

    integral P w [1_(|P w|<=1)-1_(|w|<=1)] K_t(w) dw.

It is absolutely integrable, since its support lies in |w|>1 and its
vector factor has size at most one. It vanishes by evenness. Therefore
the projected process has zero symmetric-truncation drift and meets
every actual-law hypothesis of MGE/MRE in dimension r.

## PMR2. A projected phase relation is avoided

Let E be a Borel subset of the original phase space. Suppose for every
(x,v),(y,w) in E one of the inequalities

    P(v-w).P(x-y)>=-L|P(x-y)|^2,
    P(v-w).P(x-y)<= L|P(x-y)|^2                          (PMR2.1)

holds with a finite L>=0. Then, at every deterministic t>0,

    P((X_t,V_t) in E)=0.                                (PMR2.2)

To avoid a measurability mistake, do not assert that the projected image
of a Borel E is Borel. Instead truncate E by |x|,|v|<=B. Its projected
image is a bounded one-sided-monotone relation in R^r x R^r, regardless
of its descriptive measurability. The construction MRE2, which uses no
measurability of its INPUT relation, contains that image in a CLOSED
full-domain one-sided-monotone relation H_B. Apply MRE to the actual
projected process and H_B. The original measurable event on E_B is a
subset of this null event. Countable union over B proves (PMR2.2).

The same argument allows countably many pieces and frozen-time fields
P(t), E_t, and L(t), provided the original spacetime event is jointly
Borel and each frozen projection is nonzero. Only frozen-time results
are integrated; no measurable family of closed extensions is claimed.

## PMR3. Graph consequence and precise limitation

In particular let D be an arbitrary Borel spatial carrier and let
b:D->Ran(P) be finite Borel. If

    (b(x)-b(y)).P(x-y)>=-L|P(x-y)|^2

for all x,y in D, or the corresponding upper bound holds, then

    P(X_t in D, P V_t=b(X_t))=0.

The projected data may have multiple values at a fixed P x. This is why
the relation version MRE, rather than a single-valued graph extension,
is the appropriate input. Since b(x)-b(y) lies in Ran(P), its pairing
with P(x-y) equals its pairing with x-y. Thus exact monotonicity, L=0,
on any arbitrary spatial carrier is covered in every dimension.

For L>0, a bound with -L|x-y|^2 in the FULL spatial distance is weaker
than the displayed projected-distance premise and need not descend to
the projection. This note does not extend that weaker arbitrary-carrier
case. The existing full-domain/open-patch result in
`label_rigidity_projected_monotone_graph.md` covers its own weaker
full-distance premise by a direct original-space escape argument.

Taking P to be any rank-one projection and E={P x=y0}, with arbitrary
velocity, gives another simple consequence: every one-dimensional
position projection has no atoms at positive deterministic time. Indeed
all pairings in (PMR2.1) vanish on this E. In particular the position
law charges no fixed affine hyperplane. This fact alone gives no
absolute continuity or control of a general singular carrier.
