# Intermediate envelope centers have a controlled one-step overlap

Date: 2026-11-02. Author: `/root/direct_contact`.
The pushforward-density and law-overlap observations were suggested
by `/root/signed_current` during the independent DEG audit.
Status: exact finite-dimensional measure consequence of maximizing
comparisons; self-checked, independent review requested.

This concerns actual one-step RECEIVING CENTER maps for fixed
potentials. It does not supply overlap of physical winner velocities,
of physical positions, or of future history-dependent path laws.

## IMC1. Unequal envelopes and the inverse Lipschitz bound

Let F be bounded with oscillation at most L and fix a,b>0. Put

    q=ab/(a+b),       g=S_aF,       h=S_qF=S_b g.

For each coarse center c in a Borel set C, choose an actual original
maximizer v(c) for h(c), measurably. The intermediate winner is

    z(c)=(a v(c)+b c)/(a+b).

The maximizing comparisons for h give
(v(c1)-v(c0)).(c1-c0)>=0. Therefore

    (z(c1)-z(c0)).(c1-c0)
                       >=[b/(a+b)]|c1-c0|^2,
    |c1-c0|<=M_1|z(c1)-z(c0)|,
    M_1=(a+b)/b=1+a/b.                                  (IMC1.1)

In particular z is injective on the selected family, and its inverse
c(z) is M_1-Lipschitz on the image. No upper Lipschitz bound for z
or v is required. For merely Borel selections, the image and inverse
are interpreted as the corresponding Borel maps between standard
Borel spaces; alternatively all intermediate volume estimates can
first be stated with outer measure.

The elementary penalty bound also gives

    |v(c)-c|<=sqrt(L/q),
    |z(c)-c|<=delta:=[a/(a+b)]sqrt(L/q).                 (IMC1.2)

## IMC2. An upper bound for the pushed receiving density

Let the coarse-center input be a(c) dc with 0<=a(c)<=A, supported in
C. Its intermediate pushforward nu=z_#(a(c)dc) obeys

    nu(E)<=A M_1^d |E|    for every Borel receiving set E. (IMC2.1)

Indeed z^(-1)(E)=c(E intersect z(C)), whose Lebesgue measure is at
most M_1^d |E| by the Lipschitz volume bound for the inverse. Thus
nu has a density rho bounded above by A M_1^d.

This is an actual upper density estimate for this one-step pushforward,
even when the original maximizer map is singular or has unbounded
slope. It is compatible with positive-measure holes in the density.
It does not imply a lower density on an arbitrary prescribed ball.

## IMC3. Two intermediate laws share a positive common part

Take two bounded potentials F_i, each at its own FIXED physical base,
and use the same a,b and coarse input 1_(B_R) dc. Suppose both
oscillations are at most L. Let nu_i have intermediate densities rho_i.
Both measures have mass m=|B_R|, density at most M_1^d, and support
inside B_(R+delta). Consequently

    integral min(rho_0,rho_1)
      =2m-integral max(rho_0,rho_1)
      >=2|B_R|-M_1^d |B_(R+delta)|.                     (IMC3.1)

This controls overlap of the actual pushed laws, not merely overlap
of their image sets. Let eta=a/b. If

    eta<=1/(8d),       delta/R<=1/(8d),

then M_1^d |B_(R+delta)|/|B_R|<=exp(1/4)<3/2, and

    integral min(rho_0,rho_1)>=|B_R|/2.                 (IMC3.2)

For a prescribed coarse coefficient q, choose
a=q(1+eta), b=q(1+eta)/eta. Then
delta=[eta/(1+eta)]sqrt(L/q), so a structural sufficiently small
eta makes both conditions hold. A uniform input component m0 dc
simply multiplies the overlap lower bound by m0.

Equivalently, normalized coarse uniform marks admit a coupling for
which the intermediate centers agree with probability at least 1/2.
One can realize the common part explicitly using density
min(rho_0,rho_1) and the two inverse center maps c_i(z).

## IMC4. What the coupling preserves, and the exact missing comparison

The result may be applied to a constant-density component of an
actual one-step receiving measure. Its construction keeps that
component's mass and its deterministic maximizing map. It does not
condition away state dependence of subsequent jumps, create an
independent residual process, or replace the original departure row.

On the coupled common-center part, the original winners are

    v_i=((a+b)z-b c_i(z))/a,
    v_0-v_1=-(b/a)[c_0(z)-c_1(z)].                       (IMC4.1)

The centers c_i can be close while these physical velocities remain
separated. Thus equality of z does not by itself give a common point
where complementary original values can be compared. Nor does it
identify physical positions if the potentials started at different x.

Most importantly, the maximizing comparison in IMC1 requires one
fixed physical potential as c varies. It cannot be applied unchanged
to F(t,y+t c,v), where changing c changes the physical position.
That Galilean-dependent family does not have the monotonicity used
in (IMC1.1). This prevents an unearned repair of NCC's physical-
location discrepancy.

The paired DEG residual telescope can still pay the error of a
properly formulated receiving comparison at these intermediate
centers. Carrying it through the common physical point and actual
source chronology is the remaining mathematical task; (IMC3.2)
alone does not complete it.
