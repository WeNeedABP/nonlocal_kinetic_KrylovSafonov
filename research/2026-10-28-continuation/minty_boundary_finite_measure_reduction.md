# A finite Minty boundary automatically identifies its ordinary lift

Date: 2026-10-28. Author: /root/minty_boundary.
Status: conditional measure-theoretic reduction; independent audit requested.
The finite-Radon premise below remains UNPROVED in the actual setting.

## MFR1. Statement

Use the convex W^{2,1} potential, globally Lipschitz convex extension,
resolvent G, and bounded canonical current Ctilde of MAR1--3. Suppose
that div C=q locally in the base domain, where q is an absolutely
continuous locally finite signed measure. Add the substantive premise

    mu := div Ctilde is a locally finite signed Radon measure

on the relevant parameter domain. Then on the inverse image of the
set D where U is differentiable, mu is absolutely continuous in the
parameter plane, and its density is

    1_{G^{-1}(D)} q_density(G(s)) det DG(s).             (MFR1.1)

In particular the regular-part source lift in MAR4 follows from its
finite-boundary premise; it need not be assumed separately. Above the
nondifferentiability set, additional signed boundary may remain, with
zero signed pushforward. MCB gives an explicit example of that part.

The assertion is local. When working over a compact interior base set,
take a slightly larger compact subdomain on which all identities and
the finite-boundary premise hold. Tests below have their base supports
strictly inside this larger subdomain.

## MFR2. The pushforward identity for the boundary

The bounded subgradients of the global convex extension imply
|G(s)-s|<=Lip(U). Thus inverse images of compact base sets are compact.
For a smooth compactly supported base test psi, psi composed with G is
a compactly supported Lipschitz parameter test. The identity defining
mu extends from smooth tests to this Lipschitz test: convolve it, use
uniform convergence against mu, and use almost-everywhere convergence
of bounded gradients against the locally integrable Ctilde. Consequently
MAR3.3 gives

    integral psi(G(s)) dmu(s) = integral psi(z) dq(z),
    G_#mu=q.                                             (MFR2.1)

This step uses the finite measure premise. Without it, the left side
is not a measure integral and no disintegration argument is available.

## MFR3. Unique fibers identify the lifted measure

A convex function is differentiable on a Borel full-Lebesgue-measure
set D. For every z in D, the resolvent fiber is the singleton

    G^{-1}({z})={z+grad U(z)}.

Let A be a Borel subset of G^{-1}(D), with compact localization understood.
The restriction of G to G^{-1}(D) is a continuous injective Borel map;
its image of a Borel set is Borel by the standard injective-Borel-image
theorem. Since G^{-1}(G(A))=A, equation (MFR2.1) implies

    mu(A)=q(G(A)).                                      (MFR3.1)

This also identifies the signed restriction of mu, not merely its
pushforward. If A has parameter-plane Lebesgue measure zero, its image
G(A) has base-plane measure zero because G is Lipschitz. Absolute
continuity of q in (MFR3.1) therefore proves

    mu restricted to G^{-1}(D) << Lebesgue measure.

The Lipschitz area formula on the injective map G now gives (MFR1.1).
In particular this measure vanishes on {det DG=0} intersected with
G^{-1}(D), and also on the parameter null set where DG is undefined.

Write N for the base nondifferentiability set. Since q(N)=0 and fibers
over D and N are disjoint, the remaining signed measure satisfies

    G_#(mu restricted to G^{-1}(N))=0.                  (MFR3.2)

Equation (MFR3.2) is not a total-variation estimate. Positive and
negative boundary can cancel in one fiber, as MCB shows.

## MFR4. What this pays and what it does not

This proves the ordinary-source identification once the canonical
parameter current has a locally finite Radon boundary. It removes a
separate measure-transport obligation from MAR4. It does not prove that
boundary finite, control its signed part above N, or infer positivity
of the full lifted boundary.

In the HHE application the actual q additionally avoids the physical
critical set and the convex nondifferentiability set. The Lipschitz
parameter Hamiltonian would then permit the ordinary product test
psi(Htilde) phi and the corresponding level-boundary disintegration,
which is the intended use of a finite lift. A complete graph-exclusion
application still requires checking that level argument in its stated
local scope, in addition to proving the finite-boundary premise. No
whole-graph exclusion or unrestricted Holder theorem is asserted here.
