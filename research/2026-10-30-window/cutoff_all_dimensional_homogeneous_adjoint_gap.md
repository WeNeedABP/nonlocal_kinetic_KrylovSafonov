# A direct all-dimensional homogeneous adjoint degree gap

Date: 2026-10-30.
Direct homogeneous-testing consequence: /root.
Formalization and full-mark tail checks: /root/fixed_cutoff.
Status: complete auxiliary candidate; independent audit requested.

This is a consequence of the explicit joint barriers DKB, with joint
controlled-measure homogeneity and absolute generator pairing kept as
explicit hypotheses. It is not a statement about arbitrary inhomogeneous
adjoint measures and does not resolve the original Holder target.

## HDE1. Degree convention and exact claim

Fix d>=1, 0<sigma<2, p=1+sigma and

    Q=d(p+1)=d(sigma+2),
    delta_r(x,v)=(r^p x,rv),
    rho(x,v)=(|x|^2+|v|^(2p))^(1/(2p)).

Let Omega=R^(2d) minus the origin, W=R^d minus zero and
nu(dw)=|w|^(-d-sigma)dw. Consider a nonzero positive Radon measure mu
on Omega and a positive controlled collision measure N on Omega x W
with

    lambda mu tensor nu <=N<=Lambda mu tensor nu,
    N invariant under w->-w,
    mu(delta_r E)=r^(Q-beta)mu(E),
    N(D_r A)=r^(Q-beta-sigma)N(A),
    D_r(z,w)=(delta_r z,rw).                         (HDE1.1)

Assume for every compact smooth test psi on Omega, extended by zero
near the origin, that the full paired collision integral is absolutely
finite and

    integral v dot grad_x psi dmu
       +1/2 integral D_w psi(z) N(dz,dw)=0.          (HDE1.2)

Thus beta is the density-decay degree, while Q-beta is the mass degree.
There exists a structural a_0 with

    0<a_0<min(1,sigma)

such that every pair satisfying these hypotheses has

    beta<Q-sigma+a_0.                               (HDE1.3)

In particular its admissible degrees have a uniform strict gap below
Q-sigma+min(1,sigma). For d=1 and sigma>1 this is a strict gap below
degree three. For sigma<=1 it is a strict gap below degree Q.

## HDE2. A positive joint barrier for every exponent above one threshold

DKB's construction yields more than one exponent. For sigma>1, the
normalized profiles

    g_(b,a)(u)=(b+|u|^(2p))^(a/(2p)),
    b+|u|^(2p)=1,

have a uniform strictly positive full stable integral for all a in a
fixed interval [a_0,1]. For every 1<=a<sigma they are convex in u,
as a convex nondecreasing power of the norm at exponent one. Their
paired increments are nonnegative, and the same fixed far annulus
gives a strictly positive lower bound. Thus every a in [a_0,sigma)
has an admissible positive collision margin.

For sigma<=1, DKB's negative contribution on a fixed core is uniformly
bounded for a in [sigma/2,sigma], whereas its positive tail lower bound
is a constant times R_1^(a-sigma)/(sigma-a). This expression increases
to infinity. Hence, after choosing a_0<sigma close enough to sigma,
the same positive margin holds for every a in [a_0,sigma).

For each such a choose M>0 small enough to pay transport as in DKB5.
The homogeneous function

    Phi_a(x,v)=[|v|^(2p)+M^2|x|^2]^(a/(2p))

is C^2 on Omega, continuous at the origin, and obeys

    v dot grad_x Phi_a+L_k Phi_a
       >=c [|v|^(2p)+M^2|x|^2]^((a-sigma)/(2p))>0   (HDE2.1)

for every even row between lambda and Lambda. Growth at infinity is
of degree a<sigma, so the full mark integral is defined. The cases
a>=1 are used only in this stationary homogeneous argument; DKB's
uniform endpoint increment estimate was stated for a<1.

## HDE3. Degrees at or above Q violate absolute nonlocal pairing

If beta>=Q, homogeneity and nontriviality force

    mu{0<rho<r}=infinity

for every r>0. Indeed any annulus of positive mass has infinitely many
disjoint inward dilates whose masses fail to decrease geometrically.

Choose a nonnegative compact smooth psi which equals one for x near
zero and v in a small ball around a fixed nonzero vector, and vanishes
on a neighborhood of the phase origin. At every sufficiently small
departure z, a fixed positive-volume set of velocity marks reaches
the region where psi=1. Those marks are bounded away from zero and
infinity. The stable lower bound therefore gives

    integral |D_w psi(z)| k(z,w)nu(dw)>=c>0

throughout that departure neighborhood. Integrating against mu makes
the absolute collision pairing infinite, contradicting (HDE1.2).
Thus every admissible degree satisfies beta<Q.

## HDE4. Radial representation for the remaining high degrees

Suppose now

    Q-sigma+a_0<=beta<Q,
    a=beta-(Q-sigma) in [a_0,sigma).

Let Sigma={rho=1}. Joint homogeneity disintegrates the two measures as

    dmu=r^(sigma-a-1)dr F(dz),
    dN=r^(-a-1)dr G(dz,dw),

where (z,w) represents physical phase/mark (delta_r z,rw), F is a
nonzero finite measure on Sigma, and

    lambda F tensor nu<=G<=Lambda F tensor nu.

Disintegration of G gives an even bounded angular row k_z(w). No
pointwise homogeneous representative of a state row is presumed;
the controlled-measure homogeneity supplies this representation.

For a compact smooth phase test psi on Omega put

    Phi_psi(z)=integral_0^infinity
                            r^(-a-1)psi(delta_r z)dr.

It is a-homogeneous and smooth off the origin. Scaling transport and
marks, then using the stationary identity, gives

    integral_Sigma [v dot grad_x Phi_psi(z)
                              +L_(k_z)Phi_psi(z)]F(dz)=0.       (HDE4.1)

The full nonlocal interchange is absolute. At r near zero, the
physical departure is outside supp psi and the marks reaching that
support are bounded away from zero, leaving radial order
r^(sigma-a-1), integrable since a<sigma. At r large, a nonzero
collision requires the unchanged position r^p x to remain in the
fixed compact position projection of supp psi. On Sigma this forces
|v| bounded away from zero. A mark reaching the compact velocity
support has size comparable to r, so its integral is bounded by
C r^(-d-sigma). The radial order is then r^(-d-a-1), integrable
because d+a>0. On the middle radial annulus, the standard quadratic
small-mark and integrable large-mark estimates apply uniformly.

## HDE5. Recover the strictly positive homogeneous barrier by one compact test

Choose smooth chi compactly supported in (0,infinity), normalized by

    integral_0^infinity chi(r)dr/r=1.

Set psi(z)=chi(rho(z))Phi_a(z). This is a compact C^2 test on Omega;
the identity extends from smooth tests by ordinary C^2 approximation
on its compact support and the same full-mark tail bounds. Then

    Phi_psi(z)
      =Phi_a(z) integral_0^infinity chi(r rho(z))dr/r
      =Phi_a(z).                                   (HDE5.1)

Insert it into (HDE4.1). By (HDE2.1) the integrand is strictly positive
and has a positive minimum on Sigma; F is a nonzero finite positive
measure. The integral cannot be zero. This contradiction excludes
every beta in [Q-sigma+a_0,Q). Together with HDE3 it proves (HDE1.3).

## Scope and inheritance

The direct profile estimates are DKB,
cutoff_direct_smooth_kinetic_barrier.md,
8ebfb29d8ad5a8b1cdbb0e65760c3f3e45e223be. Its convex-exponent and
tail principles explicitly build on inherited VS/SVB; no new generic
box exponent is claimed.

NAE, cutoff_nonlocal_angular_adjoint_exclusion.md,
de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44, independently proves the
d=1, sigma>1 high-degree angular exclusion by positive Riesz flux.
Its independent audit is current_audit_nonlocal_angular_adjoint_exclusion.md,
147443c166a884d6e429410c26e027d021f6215c. The compactness/separation
construction in cutoff_nonlocal_bellman_barrier_box_occupation.md is
another route in that restricted order/dimension range. HDE is the
short direct all-dimensional consequence once the joint profiles are
available.

Joint homogeneity and absolute full generator pairing are indispensable
displayed premises. An arbitrary tangent measure of a rough kinetic
occupation has not been shown to satisfy them, and no such blow-up
identification is assumed here. The original spatial source/label
communication problem remains open.
