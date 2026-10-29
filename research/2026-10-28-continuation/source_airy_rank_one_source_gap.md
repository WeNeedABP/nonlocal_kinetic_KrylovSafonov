# The convex Airy-potential route: exact reduction and missing entropy transfer

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: precise reduction and primary-source countertest of one proposed
rigidity step. No stable-law counterexample or whole-graph exclusion.

## ARG1. What a hypothetical AC monokinetic law would give

Work on a simply connected spacetime rectangle in d=1. Suppose a WHOLE
bounded-jump kinetic martingale law is monokinetic, V=b(t,X) dt times P-a.e.,
and its spatial occupation has density rho. Assume the local moments
rho, rho b, rho b^2 are integrable. The actual mass and first-moment
identities give

    partial_t rho + partial_x(rho b)=0,
    partial_t(rho b)+partial_x(rho b^2)=0.             (ARG1.1)

Thus the symmetric positive matrix

    A=rho [[1,b],[b,b^2]]

has divergence-free columns. Locally there is a convex distributional
potential U with

    D^2 U = [[rho b^2,-rho b],[-rho b,rho]],          (ARG1.2)

in coordinates (t,x). The compatibility conditions for this Hessian are
exactly ARG1.1. One obtains U by two local distributional integrations;
positive semidefiniteness supplies its convex representative. The local
integrability of the entries gives U in W^{2,1}_loc. In addition,

    det D^2U=0 almost everywhere.                    (ARG1.3)

For bounded b, an Lp bound on rho gives U in W^{2,p}_loc. At the level
of ordinary differentiability, the null Hessian direction is (1,b).
This motivates trying to infer straight characteristic segments from
rank-one Hessian structure. That inference is NOT valid at arbitrary
subcritical Sobolev regularity, even with convexity and continuity of
all first derivatives.

The whole-graph premise in this section is stronger than LSP's spatial
binary tag. It must not be inferred merely from the existence of that tag,
and ARG1.1 cannot be restricted to an arbitrary singular or AC measure
component without a separate justification.

## ARG2. A checked sharp countertest for developability

Primary authored source opened and inspected on 28 October 2026:
Zhuomin Liu and Jan Maly, *A strictly convex Sobolev function with null
Hessian minors*, Theorem 1, printed p.4; introduction pp.1--5.
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf

The theorem, specialized to dimension two, supplies for each 1<=p<2 a
strictly convex C1 and W^{2,p} function with rank of its Hessian at most
one almost everywhere. Its gradient is a homeomorphism and can be chosen
Holder continuous of every exponent less than one. The discussion on
pp.4--5 identifies its second Hessian measure as singular with support
throughout the domain. In particular no open region has the classical
ruled-surface structure inferred solely from the a.e. rank condition.

This is a countertest of the proposed W^{2,1} developability argument.
It is not an example with the original stable source, prescribed
entropy production, cadlag velocity paths, or bounded velocity ratio.
No such additional property was verified in that source.

## ARG3. What the actual source adds and what remains unproved

The actual bounded-jump source supplies much more than ARG1.1: for every
smooth convex eta with appropriate growth,

    partial_t[rho eta(b)]+partial_x[rho b eta(b)]
      =rho integral [eta(b+w)-eta(b)-eta'(b)w]K(t,x,b,dw).
                                                               (ARG3.1)

For a genuinely convex eta the right side is nonnegative and nonzero
on occupied regions; when rho is an ordinary L1 density it is an
absolutely continuous spacetime source, after the stated moment and
localization hypotheses. VRA already resolves this source into a
velocity-diffuse anomaly and proves that a relative entropy bound for
the anomaly would be impossible under the whole-graph premise.

A possible new closure would prove that, for an integrable rank-one
positive matrix A as in ARG1, every finite convex-entropy production
measure is supported on a common spacetime-null set (for example a
singular Hessian-measure carrier). Then the actual AC source in ARG3.1
would be forced to vanish. NO such domination or support theorem is
proved here. Convexity of U and det D^2U=0 a.e. alone do not supply it:
the singular Hessian measure can have full topological support, and
nonlinear chain rules for its gradient are precisely the issue.

At a Lebesgue-typical point where U has a second-order expansion, a
velocity jump changes the outgoing tangent from (1,b) to (1,b+w).
The outgoing quadratic curvature is formally rho w^2. This matches,
rather than contradicts, the positive jump source. Turning that local
expansion into a paid entropy-production trace would require control of
the gradient of U along the actual outgoing path. A.e. differentiability
in the plane does not establish absolute continuity of that composed
path. No Palm-to-occupation transfer is asserted.

## ARG4. Concrete remaining test

Test the proposed entropy-production support statement first in the
precise class

    rho>=0 in L1_loc, rho b and rho b^2 in L1_loc,
    div A=0, A=rho(1,b) tensor (1,b),
    all selected convex entropy divergences are Radon measures.

Either prove their absolutely continuous parts vanish, or construct an
AC entropy-production example in this class. If a positive statement
requires bounded b, it would still be relevant after a LEGAL source
localization, but simply cutting the currents to {|b|<=B} is not legal.
The stronger stable identities and cadlag martingale realization must
then be checked separately. This isolates an actual-source-sensitive
step beyond the first two moment equations without claiming it paid.
