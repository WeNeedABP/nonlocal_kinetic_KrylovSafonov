# Hinge entropy as an oriented Hamiltonian current

Date: 2026-10-28. Author: /root/audit_new.
Status: exact scalar reduction; level-source disintegration remains unproved.
The premise throughout is a WHOLE monokinetic law, not a spatial binary
tag or an arbitrarily restricted measure component.

## HHE1. Hypotheses and the two hinge currents

Assume the d=1 pressureless identities of ARG, with locally integrable
rho, rho b, and rho b^2 and a convex W^{2,1} Airy potential

    U_xx=rho, U_tx=-rho b, U_tt=rho b^2.

Suppose also that the weighted hinge-entropy identities below are
legitimate finite Radon identities. For a whole bounded-jump actual law
with finite initial velocity moments, they follow by smooth convex
approximation and the jump formula. Initial conditioning on a bounded
initial velocity event preserves the original compensator; stopping or
cutting the law at a future velocity event does not do so automatically.

For each real threshold c define

    J_c^+ = rho(c-b)_+ (1,b),
    J_c^- = rho(b-c)_+ (1,b).

Their difference is the conserved linear combination

    J_c^+-J_c^- = c rho(1,b)-rho b(1,b).

Both have the SAME nonnegative divergence q_c. For the actual jump law,

    q_c(dt dx)=rho(t,x) ell_c(t,x,b(t,x)) dt dx,
    ell_c(t,x,v)= (1/2) integral
        [ (c-v-w)_+ +(c-v+w)_+ -2(c-v)_+ ] K(t,x,v,w)dw.

The bracket equals (|w|-|v-c|)_+. In particular, retaining an original
annulus r0<|w|<r1 lying inside the retained jump radius gives

    ell_c >= (lambda r0/4) integral_(r0<|w|<r1)|w|^(-1-sigma)dw

whenever |v-c|<=r0/2. Thus q_c contains a positive multiple of the
original occupation restricted to that velocity window. This is a
paid original-channel lower bound, not a replacement evolution.

For an untruncated stable law the hinge can have an infinite large-jump
first moment when sigma<=1, and its pointwise generator is singular at
v=c when sigma>=1. The finite identity in the present statement must
be justified in its stated bounded-jump/moment setting; it is not
asserted for every full stable law by formal substitution.

## HHE2. One scalar Hamiltonian in a moving frame

Set y=x-ct and define

    H(t,y)=(U_t+c U_x)(t,y+ct).

In distributions, and hence almost everywhere for these W^{1,1}
derivatives,

    H_y=rho(c-b),             H_t=rho(b-c)^2>=0,

where rho and b on the right are evaluated at (t,y+ct). In particular
H_t=0 almost everywhere on {H_y=0}. The transformed conserved current
is (H_y,-H_t), while the two positive-time hinge currents become

    C^+ = ((H_y)_+, -H_t 1_{H_y>0}),
    C^- = ((-H_y)_+, H_t 1_{H_y<0}).

Both have divergence equal to the transformed q_c. Their time
components are mutually singular as densities, and their spatial
components point in opposite directions. Formally each is tangent
to a level set of H. The displayed derivative and divergence identities
are exact; constancy of H along a superposed path is NOT established
by these identities alone.

The construction can also be read directly from the kinetic measure.
Integrating rho delta_b once against the hinge gives rho(c-b)_+.
Its transport flux must use the actual velocity b, yielding J_c^+;
replacing b by the threshold c introduces the extra spatial flux
rho(c-b)_+^2. Thus simply integrating twice in velocity does not turn
the monokinetic kinetic equation into an unweighted scalar Burgers
hypograph equation.

## HHE3. The precise coarea step that remains unpaid

Monotonicity H_t>=0 suggests describing a level by t=T_h(y). On a
regular velocity-separated piece, implicit differentiation gives

    partial_y T_h = 1/(b-c).

If source and current could be disintegrated into these levels with
finite boundary variation, positivity of both hinge sources would
forbid interior maxima of a level curve: the two directed branches
can emerge from a valley, while a maximum would require a sink.
Nested single valleys, together with a bounded physical speed, would
place their minima on a Lipschitz spacetime curve. This is only a
conditional geometric mechanism; no complete level-curve or
source-disintegration theorem is proved here.

The tempting test is phi(H) times a smooth test in the weak equation
for C^+ or C^-. If H were locally Lipschitz, the ordinary product rule
would justify it, because C^+ dot grad H=0 almost everywhere and C^+
is locally L1. At the available W^{1,1} regularity, smoothing H creates
a product with size comparable to rho^2. Exact pointwise cancellation
of the unsmoothed formal product does not bound this commutator.
Restricting to {|b-c|>=delta} changes the current and can create
additional boundary terms; it does not remove the obligation.

Ordinary Sobolev coarea controls almost every level's geometric
perimeter. It does not, without the missing product/trace argument,
identify the disintegration of the finite divergence q_c. This is
where a weak-Sard or actual-law estimate would have to enter.

## HHE4. A checked warning against generic divergence locality

Primary source checked in detail: G. Alberti, S. Bianchini, G. Crippa,
*Structure of level sets and Sard-type properties of Lipschitz maps*,
Ann. Sc. Norm. Super. Pisa (5), XII (2013), 863--902, author version
7 January 2014, Section 5, Proposition 5.6 and Figure 6:
https://cvgmt.sns.it/media/doc/paper/1475/abc-LipSard-final.pdf

They construct a bounded planar field F whose bounded nonzero positive
divergence is carried by a positive-area set on which F vanishes.
Consequently the inference that an absolutely continuous divergence
must vanish wherever its field vanishes is false even for bounded
fields. Their construction also links the failure to weak Sard
properties through a Lipschitz Hamiltonian.

This is a warning about a proposed inference, not a counterexample to
HHE. The displayed construction includes opposing vertical directions;
we have not verified a strict bounded causal cone, the common
pressureless velocity, the entire affine family H_c, or an actual
stable source in it. Those additional structures remain possible
sources of rigidity. Neither this warning nor the scalar reduction
resolves the original spatial-label problem.

## HHE5. The actual source is noncritical: a sharper remaining lemma

There is more structure than the generic warning in HHE4. Under the
finite actual hinge identity, q_c is absolutely continuous with respect
to the whole spatial occupation mu=rho dt dx. MFC with the constant
velocity target c gives mu{b=c}=0. Since mu{rho=0}=0, one has

    q_c{grad H=0}=0.

The Sobolev coarea formula therefore gives an exact disintegration
of this SOURCE measure on the ordinary noncritical level sets:

    q_c = integral q_h dh,
    q_h = [q_c_density/|grad H|] H^1 restricted to {H=h}.

In particular H pushes q_c forward to an absolutely continuous measure,
and q_h is absolutely continuous with respect to curve length. The
current coarea formula likewise writes C^+ with tangential multiplicity
one on {H_y>0} and zero elsewhere on each generic essential level.

The required additional assertion is that these decompositions commute
with the boundary operator:

    div C_h^+ = q_h for almost every h.                (HHE5.1)

If HHE5.1 were proved with the usual local simple-curve decomposition
of generic essential levels, q_c would vanish. Indeed the current on
each arc has binary multiplicity theta in {0,1}; the asserted source
has an L1 density along arc length. Thus the distributional derivative
of theta along the arc is L1, making theta absolutely continuous and
therefore constant. Any endpoints or turning-point jump contributions
are singular with respect to arc length and cannot equal q_h. Local
arc exhaustion would give q_h=0 and hence q_c=0. This is a conditional
one-dimensional argument, not a proof of HHE5.1.

The Airy origin also bounds H locally and controls its discontinuities.
A convex potential is locally Lipschitz and its subgradients are locally
bounded; every selection of its directional subgradient is continuous
at points where the potential is differentiable. Its nondifferentiability
set is covered by countably many Lipschitz graphs in the plane. One
elementary proof groups pairs of distinct subgradients into countably
many small rational balls around separated centers p0,q0. Monotonicity
of subgradients at two points in the same group yields

    |(p0-q0) dot (z-z')| <= 2 epsilon |z-z'|.

Choosing epsilon smaller than a fixed fraction of |p0-q0| confines
the group to a Lipschitz graph perpendicular to p0-q0. Countably many
such groups cover every point with two distinct subgradients. CDO
therefore makes the actual q_c vanish on this entire exceptional set.

This removes two familiar candidate source locations: the critical set
and the discontinuity set of the chosen Airy Hamiltonian. It does not
yet justify HHE5.1. The source-foliation theorem of Gusev--Korobkov,
*The Nelson conjecture and chain rule property*, v2, Section 7.1,
https://arxiv.org/pdf/2411.09338, was inspected; it uses W^{1,2} and
weak-Sard hypotheses that have not been supplied here. The genuinely
new obligation is noncritical source foliation at this W^{1,1} Airy
regularity, or a countertest preserving these additional structures.
