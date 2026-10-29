# Exact stable adjoint densities with a non-L2 spatial marginal near order two

Date: 2026-10-29. Author: /root/coupling.
Status: written perturbative construction, awaiting independent review.

Dependency: the explicit family g_L and its local profiles in
`coupling_local_adjoint_non_l2_stationary_density.md`, frozen Git blob
e0634a8be2224f59bc04179863bde509efe1697f (ASN). The proof below uses that
explicit family, not a transfer inferred from failure of an occupation
potential. All operators and stationary equations below are nonlocal and exact.

## NSA. Statement and scope

Fix gamma=11/4. There exists sigma_*<2 such that for every
sigma in (sigma_*,2), with p=1+sigma, there are a positive locally integrable
density mu_sigma and a Borel scalar coefficient a_sigma satisfying fixed
finite bounds

    0<a_*<=a_sigma(x,v)<=a^*<infinity

such that, distributionally on R^2,

    L_sigma(a_sigma mu_sigma)-v partial_x mu_sigma=0,
    L_sigma g=(2-sigma) integral_R
          [g(v+w)+g(v-w)-2g(v)]/2 |w|^(-1-sigma)dw.    (NSA1)

The bounds a_*,a^* may be chosen independent of sigma sufficiently close
to two. For each FIXED sigma<2 the corresponding backward velocity kernel

    K(x,v,v+w)=(2-sigma)a_sigma(x,v)|w|^(-1-sigma)

is measurable, increment even, and has positive finite ellipticity constants
(2-sigma)a_* and (2-sigma)a^*. Its coefficient is autonomous but may depend
on both x and v.

The stationary measure is homogeneous of degree -gamma under
(x,v)->(r^p x,rv), and its spatial marginal is

    rho_sigma(x)=M_sigma |x|^((1-gamma)/p),
    M_sigma=integral_R phi_sigma(z)dz in (0,infinity). (NSA2)

It is locally integrable but not locally L2 at x=0. The measure is
sigma-finite, with infinite total mass at infinity. A finite actual-law,
smooth-start or dense-mixture realization is NOT part of this statement.
It is not a counterexample to the exact Holder target; the repository
already has Holder results for autonomous d=1 coefficients.

## 1. Uniform properties of the local family

Let L_* be ASN's unique matching parameter. Restrict L to a fixed compact
interval J=[L_-,L_+] containing L_* in its interior, sufficiently small that
all local positive tail coefficients C_+(L) remain positive. Choose the
endpoints with C_+(L_-)<C_-<C_+(L_+).

The explicit g_L are positive C1 functions, piecewise C2 with uniformly
bounded weak second derivatives. On J there are uniform constants such that

    c(1+|z|)^(-gamma)<=g_L(z)<=C(1+|z|)^(-gamma),
    |g_L'(z)|<=C(1+|z|)^(-gamma-1),
    |g_L''(z)|<=C(1+|z|)^(-gamma-2)    almost everywhere. (NSA3)

Only the second derivative jumps at z=L. At zero g_L'' is continuous and
vanishes. On one fixed neighborhood of zero, its derivative g_L''' exists
almost everywhere and satisfies

    -M<=g_L'''<=-m<0                                  (NSA4)

uniformly in L. This follows from ASN's negative-branch expansion and the
constant positive-core value g_L'''=-6k_L. Thus g_L' is uniformly strongly
concave on this neighborhood.

## 2. A small translation enforces the zero-velocity equation

For sigma close to two, L_sigma g_L converges to g_L'' uniformly on compact
sets where the latter is jointly continuous, in particular on a neighborhood
of zero. To verify this, split at a fixed small mark radius: Taylor's
centered second difference gives the second derivative on the small part,
whose normalization is

    (2-sigma) integral_(|w|<r) (w^2/2)|w|^(-1-sigma)dw
                                                     =r^(2-sigma).

The bounded tail, multiplied by 2-sigma, tends to zero. Uniform continuity
of g_L'' on the chosen neighborhood pays the Taylor error uniformly in L.

Moreover L_sigma g_L is C1 there with derivative L_sigma g_L'. The derivative
may be passed under the centered integral: g_L' is locally C1,1 there, its
centered increment is O(w^2), and its global values are bounded. From (NSA4),
for source z in a smaller neighborhood and sufficiently small marks,

    [g_L'(z+w)+g_L'(z-w)-2g_L'(z)]/2 <=-m w^2/2.

The remaining mark integral is O(2-sigma), uniformly. Hence, for sigma close
enough to two,

    -C<=partial_z L_sigma g_L(z)<=-m/2<0              (NSA5)

on one fixed neighborhood of zero. At its two endpoints L_sigma g_L has
opposite signs, since g_L'' is positive on the negative side and negative
on the positive side. There is therefore a UNIQUE root theta_sigma(L) there.
It is continuous in L, and theta_sigma(L)->0 uniformly on J.

Set

    G_(sigma,L)(z)=g_L(z+theta_sigma(L)),
    H_(sigma,L)=L_sigma G_(sigma,L).

Then H_(sigma,L)(0)=0 exactly, and H' is bounded strictly negatively near
zero, uniformly. This is essential: merely noting a small residual at zero
would leave an inadmissible 1/z singularity in the reconstructed profile.

## 3. Weighted convergence of the two tail coefficients

Fix sigma0 in (gamma-1,2), and take sigma>=sigma0 sufficiently close to two.
The translated family satisfies (NSA3) with uniform constants. A direct
small-/large-mark split gives, for |z|>=R0,

    |L_sigma G_(sigma,L)(z)|
       <=C[(2-sigma)|z|^(-1-sigma)
                             +|z|^(-gamma-sigma)].    (NSA6)

For |w|<=|z|/2, use the tail Hessian in (NSA3); its normalized integral
is C|z|^(-gamma-sigma). On larger marks, the receiving region near zero
is bounded by C(2-sigma)|z|^(-1-sigma) integral G, and the remaining
receiving/source terms are no larger than the displayed right side.
The total mass integral G is uniformly bounded because gamma>1.

On compact z intervals L_sigma G is uniformly bounded by the global C1,1
estimate. Consequently

    r^(gamma-2) |H_(sigma,L)(±r)|

has a common integrable majorant on (0,infinity), independent of sigma near
two and L in J. At infinity the first exponent is gamma-sigma-3<-1, and
the second is -2-sigma. Near zero boundedness already suffices, and (NSA5)
gives the stronger O(r) bound after the root translation.

Define the exact nonlocal tail coefficients

    C_(+,sigma)(L)=-(1+sigma) integral_0^infinity
                          r^(gamma-2)H_(sigma,L)(r)dr,
    C_(-,sigma)(L)= (1+sigma) integral_0^infinity
                          r^(gamma-2)H_(sigma,L)(-r)dr. (NSA7)

They are continuous in L. They converge uniformly on J to ASN's C_+(L)
and C_-, respectively. One way to check uniformity is sequential: if
sigma_n->2 and L_n->L in J, the translated second differences converge
to g_L'' at every source except its single moving second-derivative
interface, and the uniform majorant above gives convergence of the weighted
integrals. Compactness of J upgrades this to uniform convergence.

The sign of C_(+,sigma)-C_(-,sigma) at the two endpoints of J therefore
remains opposite. Choose L_sigma in J with equality. Such a parameter exists
by the intermediate value theorem, and all choices satisfy L_sigma->L_*.
Their common coefficient, denoted C_sigma, is bounded above and below by
fixed positive constants.

## 4. Exact positive angular profile

Suppress sigma,L_sigma from G,H. Define

    phi_sigma(z)=-p z^(-gamma) integral_0^z
                             r^(gamma-2)H(r)dr,       z>0,
    phi_sigma(-z)=p z^(-gamma) integral_0^z
                             r^(gamma-2)H(-r)dr,      z>0. (NSA8)

Since H(0)=0 and H' is uniformly negative near zero, both formulas have
the same positive finite limit -p H'(0)/gamma there. They are uniformly
bounded above and below on one fixed neighborhood of zero. The formulas
satisfy, exactly and distributionally,

    H+(z^2/p)phi_sigma'+(gamma z/p)phi_sigma=0.        (NSA9)

On every compact set bounded away from zero, the weighted convergence
already proved makes phi_sigma converge uniformly to ASN's positive
matched local profile. Positivity therefore holds on such compact sets
for sigma close to two.

For the unbounded tails rewrite (NSA8) as

    phi_sigma(z)=z^(-gamma)
          [C_sigma+p integral_z^infinity r^(gamma-2)H(r)dr],
    phi_sigma(-z)=z^(-gamma)
          [C_sigma-p integral_z^infinity r^(gamma-2)H(-r)dr].

The uniform integrable majorant makes both tail integrals uniformly smaller
than half the positive lower bound for C_sigma when z>=R, for one fixed R.
Thus the profile is positive on both tails as well. We have proved uniform
two-sided comparison

    c(1+|z|)^(-gamma)<=phi_sigma(z)
                                    <=C(1+|z|)^(-gamma). (NSA10)

In particular the profile's full velocity integral is finite and positive.
From (NSA6) and the tail formulas,

    phi_sigma(±z)=C_sigma z^(-gamma)+O(z^(-Q)),
    Q=2+sigma,                                         (NSA11)

with a corresponding once-differentiated remainder O(z^(-Q-1)); this follows
also directly from (NSA9). The faster local-curvature remainder can be
absorbed in this bound. Constants may be kept uniform near two.

## 5. Bounded coefficient and useful derivative bounds

Set a_ang,sigma=G/phi_sigma. Equations (NSA3) and (NSA10) give fixed positive
upper and lower bounds. The exact stationary phase functions on x!=0 are

    mu_sigma(x,v)=|x|^(-gamma/p)
                     phi_sigma(sign(x)v/|x|^(1/p)),
    (a_sigma mu_sigma)(x,v)=|x|^(-gamma/p)
                     G(sign(x)v/|x|^(1/p)).           (NSA12)

Assign admissible coefficient values on x=0. This produces the Borel
increment-even scalar kernel in the statement.

For subsequent localization arguments, if R=|x|^(1/p)+|v|, the construction
also gives

    |partial_v(a_sigma mu_sigma)|/mu_sigma <=C/R,
    |partial_vv(a_sigma mu_sigma)|/mu_sigma <=C/R^2

almost everywhere off the phase origin. These are bounds on the explicit
product G, whose weak second derivative is bounded piecewise. They do not
assert smoothness of the coefficient itself or bounded derivatives at R=0.

## 6. Distributional stationarity, including both axes

Equation (NSA9), the stable scaling and reflection give (NSA1) on x!=0.
The profile is continuous at zero, so no angular jump term is present.
Local phase integrability follows from gamma<Q and the finite velocity
integral of phi_sigma. The stable adjoint distribution is well-defined:
for compact x, its pairing with a compact smooth test uses a velocity tail
of order |v|^(-1-sigma), which is integrable against the constructed product.

At x=0 and v away from zero, (NSA11) gives the same trace
C_sigma |v|^(-gamma) on both sides. Its remainder is
O(|x|^((Q-gamma)/p)), with a locally integrable x derivative. Hence transport
has no spatial delta there. The stable velocity operator introduces no
spatial delta; its size near this axis is at most C|x|^((1-gamma)/p), by
(NSA6), which is locally integrable. Thus the stationary residual is supported
only at the phase origin.

That residual is homogeneous of degree -(gamma+sigma) under (x,v)->(r^p x,rv).
A point-supported derivative partial_x^m partial_v^n delta_0 has degree

    -(p+1)-pm-n=-(sigma+2)-(1+sigma)m-n.

Equality of these degrees would require gamma-2=(1+sigma)m+n. But
gamma-2=3/4 lies strictly between zero and one, whereas the right side is
zero or at least one for nonnegative integers m,n. The point-supported
distribution must vanish. This proves stationarity on all of R^2.

Finally, changing v to the angular variable yields (NSA2). Its spatial
exponent is -(gamma-1)/p. Since gamma=11/4 and sigma<2,
2(gamma-1)/p>1, so the square is not integrable at zero.

## Remaining obligations

This is an exact nonlocal stationary ADJOINT construction at some fixed
orders below two. No limiting local operator is inserted in its final
equation. It shows that stationary sigma-finite densities of admissible
scalar kernels need not have a local spatial L2 bound at a designated point.

A finite probability-law realization retaining the singularity, a dense
positive mixture eliminating every open spatial L2 patch, and a smooth
initial-phase density remain separate tasks. In particular none of those
stronger assertions, nor an immutable spatial tag, follows merely from
the stationary profile construction.
