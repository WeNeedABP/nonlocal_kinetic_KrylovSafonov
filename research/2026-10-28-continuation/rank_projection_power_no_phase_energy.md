# Uniform power bounds for every projection do not force phase energy above one

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete measure-theoretic countertest, not an actual kinetic law.
It checks the exact fixed-time energy inference left open after PTC.

Let Theta be uniform on [0,2pi], and let Z be independent, with a
nonatomic probability kappa supported on a compact set C of upper box
dimension zero. Such a set and measure are supplied by the rapidly
shrinking binary Cantor construction in PCD5. Define the phase law

    mu=Law(cos Theta, sin Theta+Z).

Equivalently mu is an explicit measurable mixture of uniform arclength
densities on the unit circles Gamma_z centered at (0,z).

## PPC1. All linear projections have a uniform square-root bound

For every unit vector e=(e_1,e_2),

    e dot (cos Theta,sin Theta+Z)
        = cos(Theta-phi)+e_2 Z

for an appropriate angle phi. The cosine law has the ordinary arcsine
density 1/(pi sqrt(1-x^2)) on (-1,1), and its mass in any interval of
radius r is at most C sqrt(r), uniformly in the center. Convolution
with the law of e_2 Z cannot increase this concentration bound.
Thus

    sup_(|e|=1,a) mu{|e dot z-a|<=r} <= C r^(1/2),
    0<r<=1.

The spatial projection onto x is itself exactly the arcsine law and
belongs to Lp for every 1<=p<2. More generally the free projection x+t v
is the convolution of an arcsine law of amplitude sqrt(1+t^2) and the
law of t Z. It is AC and belongs to every Lp with 1<=p<2, with uniform
bounds on compact time intervals (indeed the amplitude never falls
below one). In particular every deterministic free spatial marginal
is nonatomic.

## PPC2. No sigma-finite length carrier

Distinct circles Gamma_z and Gamma_(z') intersect in at most two
points, hence have H1-null pairwise intersections. If E has finite
H1 measure, only countably many z can satisfy H1(E intersect Gamma_z)>0.
Indeed these intersections are pairwise disjoint modulo H1-null sets;
for each n only finitely many can have measure at least 1/n in the
finite measure space E. Since kappa has no atoms, integration of the
circle arclength restrictions gives mu(E)=0. Countable unions show
that mu annihilates every sigma-finite-H1 set.

This is compatible with its uncountable curve-density representation.
It does not assert that a countable family of circles carries mu.

## PPC3. The support nevertheless has dimension exactly one

The support is contained in the Minkowski sum of the unit circle and
the vertical set {0} times C. A circle has covering number O(r^-1),
while upper box dimension zero gives N(C,r)<=r^-epsilon for every
epsilon>0 and all sufficiently small r. Adding covers therefore gives
an O(r^(-1-epsilon)) cover of the phase support, so its Hausdorff
dimension is at most one. Its x-projection contains [-1,1], giving
the reverse inequality.

Every nonzero restriction of mu is carried by this dimension-one set.
It therefore has infinite s-energy for every s>1, since a nonzero
finite-s-energy measure cannot be carried by a set of dimension less
than s. No countable decomposition into positive finite-energy pieces
above dimension one is possible.

The countertest simultaneously has ordinary spatial/free projections,
uniform positive power concentration in ALL linear directions, and
sigma-finite-length diffuseness. Consequently those properties alone
cannot prove the supercritical fixed-time phase-energy premise missing
from BPD's actual-to-free transfer. The measure does satisfy FCM's
explicit curve-mixture premise, so this is not a counterexample to FCM
or to the original kinetic problem. No predictable stable production,
martingale law, or conserved binary spatial tag is supplied.
