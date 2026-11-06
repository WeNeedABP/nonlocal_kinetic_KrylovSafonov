# Independent audit of the sharper Galilean phase weak bounds

Date: 2026-10-26 UTC. Reviewer: /root/phase_selection/audit_pas/audit_cantor.

## Frozen provenance and verdict

The complete source galilean_phase_sharp_weak_bounds_20261025c.md by
/root/solution_overlap was read and independently reconstructed at:

- Git blob: 004632a6710cfa06371e750a05b1698ae645a621.
- SHA256: fe7c466d30787e6d5a8a944e68efbaa53c1b2bb70ba0d35119375705d6231a63.

**Verdict: NO_GAP_FOUND, unchanged source.**

The uniform receiving-parameter ray bound already present in GPR/FGR
does give a uniform joint phase L-infinity pressure density. The
claimed ordinary-record, pressure-one, and sign-flux weak exponents
then follow by direct near/far optimization. GCT's bounded primitive
flux transfers the ordinary-record bound to every clock-tensor entry.
The bounds concern the phase marginal after integration over physical
clock; none supplies a joint clock density or a clock-affinity estimate.

No source, shared index, or checkpoint was edited. No numerical probe
or unproved author confidence statement was used.

The following source dependencies were used at these exact Git blobs:

- GPR: ed41a1c8b265c86e03874266e47f0781dd485d62.
- FGR: e2d6723dab11f87cf9b7fcc5e4bf9878e3ce2981.
- GUI: ecaf290eb1356434b5fbf78a4c3849cb2252f289.
- SGC: 7540ebce62b34e188d41aa0c0a4dadaff125c4c8.
- GCT: 066ae2b68d2c8aed1006de64561860ecbcc066ad.
- FGC: 1a4be256c21936fec302662ee0e2a213d1962fe8.

GPR, FGR, and GUI had previously been independently audited by this
reviewer; their relevant exact formulas were reread for this review.
The complete GCT and FGC sources were read here, together with the
relevant independent audit records by /root/phase_selection/audit_pas:
GCT audit blob 5e79083d72be840252db310948ec9712b96bbd42 and FGC audit
blob 165dbeb8eb6d0e1ae35bb51605f5fe596f42f2fa.

The previously checked fractional-pressure dependency remains the
original full even stable law. In particular the pinned SVB source
151c350cd656a8dbadee88bc50f1bc9d625b7c50, read at upstream commit
d6bad21a0c0023af9102b8f5b9270936961c94df, chooses
max(1/2,sigma-1)<p_0<1 when sigma>1. Thus the GCT choice
p=1+beta>sigma is justified by that precise source choice.

## GSB1: a uniform ray estimate is a joint phase estimate

Fix the actual law, its bounded source region, bounded time interval,
receiving density H, gate, and survival or legitimate pre-reset stop.
The receiving parameter u is external to this fixed path law.
For p=2, GPR's clipped-affine Dynkin calculation gives, uniformly in u,

    M_(u,p)(B) <= C |B|,       B Borel.

For the admissible 1<p=1+beta<2, FGR gives the same conclusion by
its regularized odd-power calculation and shifted inverse occupation
budget. Its constants are uniform over the fixed receiving support.
The uniform L-infinity statement is already part of the ray result;
joint BV or a two-dimensional Sobolev inequality is unnecessary here.

For Borel E in the phase plane, the defining path-time expression
is jointly measurable in (path,time,u). Tonelli therefore gives exactly

    zeta_p(E) = (q/D^p) integral H(u) M_(u,p)(E_u) du
              <= (q/D^p) C ||H||_infinity |E|.

The ray inequality holds for every Borel section, so no choice of
jointly measurable representatives of individual ray densities is
needed. This proves measure domination by planar Lebesgue measure,
and hence an L-infinity Radon--Nikodym density. Fixed factors q,D
are included in the structural constant as in the source.

A submeasure of zeta_p inherits the same domination immediately.
For FGC's full law K+J, with nonnegative added jump rate at most J_max,
the quadratic test has the extra bound

    |J ell_D(V-u)| <= 2 J_max ||ell_D||_infinity.

Thus the same uniform-in-u ray BV and L-infinity proof holds with a
constant change, including stopping overshoots because ell_D is bounded.
The external receiving parameter does not alter this already fixed
underlying law. This verifies the stated quadratic FGC extension.
It does not extend the fractional inverse budget to arbitrary added
finite jumps; the source does not make that extension.

## GSB2: ordinary and pressure-one estimates

All comparisons use the same underlying path law, source stop, and
receiving support. One can either repeat the ray proof with the
ordinary bounded hazard, or compare the two bounded Cox survivals.
For hazards between zero and q, either survival is at most e^(qT)
times the other. This fixed comparison pays any change of observation
hazard without removing original jumps or changing the path law.

Write z=V-u. Before the source stop |z|<=D. On |z|<delta,
integration in u at each path-time point gives

    integral H(u) 1_(|V-u|<delta) du
       <= 2 ||H||_infinity delta.

The indicator of the target phase set E can be discarded for this
upper bound. No conditional velocity density is used. On |z|>=delta,
the ordinary weight is at most delta^(-p) times the p-pressure weight.
GSB1 and survival comparison therefore give

    P(E) <= C [delta + delta^(-p)|E|].

For 0<|E|<=1, take delta=|E|^(1/(p+1)); for |E|>1 use the bounded
total record mass. The same formula tends to zero on null sets by
letting delta decrease to zero. Consequently P is absolutely continuous
and

    P(E) <= C |E|^(1/(p+1)).

If a positive finite measure has density g and satisfies
integral_E g <= C |E|^theta, 0<theta<1, then on E={g>a},

    a |E| <= C |E|^theta,
    |{g>a}| <= (C/a)^(1/(1-theta)).

This gives exactly weak L^((p+1)/p). On the fixed finite-measure phase
support, the distribution bound and total mass give every lower
strong L^r bound, 1<=r<(p+1)/p, by integrating its level sets.
No strong bound at the displayed weak endpoint is asserted.

For SGC's pressure-one measure M, the near contribution instead obeys

    integral_(|u-V|<delta) |V-u| H(u)du
       <= ||H||_infinity delta^2.

On the far set, |z|<=delta^(-(p-1))|z|^p. Hence

    M(E) <= C [delta^2 + delta^(-(p-1)) |E|].

The same choice delta=|E|^(1/(p+1)) gives theta=2/(p+1),
and therefore weak L^((p+1)/(p-1)). For p=2 this is weak L^3.
The ordinary p=2 endpoint is weak L^(3/2); choosing fractional p<2
strictly increases that ordinary exponent.

## GSB3: the sign flux and the different primitive flux

For the original even kernel, SGC's nonnegative flux satisfies

    B_v(z) = 2 1_(|z|<L) integral_(|z|)^L (w-|z|)K_v(w)dw
           <= 2 Lambda integral_(|z|)^L w^(-sigma)dw.

On the bounded range of nonzero z, this is at most C_gamma |z|^(-gamma)
for every max(0,sigma-1)<gamma<1: use a bounded function for sigma<1,
a logarithm for sigma=1, and |z|^(1-sigma) for sigma>1.
The possible infinite value at z=0 has zero receiving-u measure.

Integrating the near diagonal in u gives C delta^(1-gamma).
On the far set,

    B_v(z) <= C delta^(-(p+gamma)) |z|^p.

The same path law and pressure bound therefore yield

    Q(E) <= C [delta^(1-gamma)
                           + delta^(-(p+gamma)) |E|].

Again delta=|E|^(1/(p+1)) balances the powers. Thus
theta=(1-gamma)/(p+1), with weak exponent

    1/(1-theta) = (p+1)/(p+gamma) > 1.

The constants may depend on gamma; no limiting gamma endpoint is
claimed. Bounded physical-clock multiples are dominated by a fixed
multiple of Q. The compensated positive current M+Q_S inherits this
weaker exponent: M has the stronger exponent verified above and the
phase support has fixed finite measure. The total variation of the
signed component C is dominated by the ordinary receiving record.

GCT's A_beta is a different flux, with a bounded rather than singular
receiving kernel. Independently checking the relevant bound, p>sigma
and the second-difference estimate for |z|^p give

    A_beta,v(z) <= C integral_0^L w^(p-1-sigma)dw < infinity.

Strict convexity on the compact set |z|<=D, L/2<=w<=L, together with
the lower stable bound, gives A_beta,v(z)>=c_A>0. Both constants are
uniform over the original source state and its measurable kernel.
Consequently its full clock-phase measures satisfy

    c_A P <= Q <= C_A P

when the gate and survival are the same. Taking phase marginals
preserves this domination. The clock tensor entries Q, -Q_S, Q_S2
are, in total variation, bounded respectively by
C_A P, S_max C_A P, S_max^2 C_A P. Each therefore has uniformly
bounded weak L^((p+1)/p) phase density. Since GCT uses p<2, this
exponent is strictly larger than 3/2.

This comparison uses the joint positive measures directly; it does
not compare arbitrarily normalized conditional clock laws. The
finite-divergence and determinant statements cited from GCT are
separate previously audited facts, not consequences of the new weak
norm alone.

## Scope and outstanding interfaces

The constants depend on the fixed source/time geometry, receiving
weight, gate variation, hazard bound, admissible pressure power,
ellipticity, and the applicable barrier constants. They are uniform
in the microscopic coefficient scales covered by those hypotheses.
Caps pass either as dominated record submeasures or through the
legitimate fixed pre-reset stopping version of the moment estimates.

All statements are one-dimensional Galilean receiving-phase estimates
on the actual laws specified by the dependencies. The FGC finite-reset
extension is quadratic; GCT here uses the original-law fractional
version. No path is replaced by a freely transported endpoint or a
survival-conditioned artificial generator.

The physical clock has been integrated out. Weak phase L^r with r>1,
even r>3/2 for the clock-tensor entries, does not supply a clock-density
bound, conditional entropy, common-clock mass, a temporal modulus of
the tested solution, or a future-state density estimate. Products and
limits in a proposed compensated-compactness or observability theorem
would require their own hypotheses. No correction to the frozen source
is required for these precise claims.
