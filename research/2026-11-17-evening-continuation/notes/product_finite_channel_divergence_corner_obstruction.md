# Two auxiliary channels retain a genuine partially fine boundary

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **FND28**, version 1.
Status: exact abstract current countermodel; independent audit requested.
This is NOT an actual kinetic-law or target counterexample.

## 1. The proposed implication being tested

A finite partition of physical marks gives finitely many aligned positive
coefficient potentials. Before trying a simplex integration, test whether
the following data alone could force positive fine overlap:

- a nonnegative overlap E(t,eta), increasing in every auxiliary coordinate;
- positive potentials L_j with `l E<=L_j<=u E`, fixed `0<l<u`;
- the favorable divergence inequality with an optional retained reserve

      2 partial_t E >= sum_j partial_(eta_j)L_j
                           +c sum_j partial_(eta_j)E, c>=0; (FND1)

- a positive coarse face, vanishing all-fine corner, and a finite
  logarithmic-width integral.

They cannot. An explicit two-coordinate family satisfies every item,
including FND1 with equality, for every nonzero contrast and every
finite c>=0. Therefore a closing argument needs information beyond
these bounds, even when the number of channels is only TWO.

## 2. Exact construction with the positive reserve retained

Let `eta_1,eta_2>0`, `r=eta_1+eta_2`, and restrict to `r<=1` when a
uniform bound E<=1 is wanted. Define

    a0=(l+u+2c)/2,
    beta=(u-l)/(l+u+2c),             0<beta<1,
    E(t,eta)=r^beta,
    T_1=a0 r^(beta-1)[(1-beta)eta_1+(1+beta)eta_2],
    T_2=a0 r^(beta-1)[(1+beta)eta_1+(1-beta)eta_2],
    L_j=T_j-cE.                                           (FND2)

All objects are independent of physical time. The ratios satisfy exactly

    l<=L_j/E<=u.                                         (FND3)

Indeed `T_j/E` lies between a0(1-beta) and a0(1+beta), which equal
l+c and u+c. Both auxiliary derivatives of E are
`beta r^(beta-1)>0`.

Put `psi(eta)=a0(eta_2-eta_1)r^beta`. Then
`T_1=partial_(eta_2)psi` and `T_2=-partial_(eta_1)psi`, so

    partial_(eta_1)T_1+partial_(eta_2)T_2=0.               (FND4)

Consequently

    sum_j partial_(eta_j)L_j+c sum_j partial_(eta_j)E=0
                                                        (FND5)

and FND1 holds with equality. A bounded negative weight clock
`-C E` would only weaken that inequality and does not exclude the example.
The positive reserve therefore cannot be used alone to dismiss it.

At r=1 the overlap is one. Along every fixed interior shape and
r=e^(-z),

    E=e^(-beta z),
    int_(z0)^infinity E dz=beta^(-1)e^(-beta z0)<infinity,
    E tends to zero at the all-fine corner.                (FND6)

If a symmetric sublinear degree p and its upper risk comparison are
part of the abstract data, set `B_z=E_z^(2/p)`. Then
`E_z=B_z^(p/2)`, `int B_z dz<infinity`, and `B_z<=C/z` at large z.
This is only a compatible NUMERICAL risk proxy; it is not asserted
to be the Brier risk of a constructed prior.

The same phenomenon survives independently parameterized product copies:
`F=product_m E(eta^(m))` and block potentials
`T_j^(m) product_(ell!=m)E(eta^(ell))` have zero summed divergence.
Their common corner vanishes with the amplified power, while each block
retains its genuine partially fine faces. This explains why an endpoint
power or polynomial channel count does not itself pay those faces.

## 3. Exact simplex flux bookkeeping

On the truncated triangle

    Omega_epsilon={eta_1,eta_2>0, epsilon<eta_1+eta_2<1},

the coarse radial face r=1 has outward flux

    int_(r=1) T.n dS=2a0.

The inner radial face r=epsilon has flux

    int_(r=epsilon) T.n dS=-2a0 epsilon^(beta+1).

On eta_1=0 the outward flux is
`-a0(1+beta) int_epsilon^1 r^beta dr
=-a0(1-epsilon^(beta+1))`, and the other axis has the same flux.
They cancel the coarse face exactly, consistently with FND4. The genuine
all-fine radial contribution tends to zero, but the two PARTIALLY fine
axis contributions have a nonzero limit. Omitting them gives a false
conclusion even though T is positive and uniformly comparable with E.

A smooth scalar weight does not erase this cost. For a>0 take
`w_a=(eta_1 eta_2)^a`. It vanishes at the axes, so there is no axis flux.
But

    div(w_a T)=a w_a(T_1/eta_1+T_2/eta_2)>0.

Integrating over Omega_epsilon gives exactly

    int_Omega T.grad w_a
      =2a0 Beta(a+1,a+1)
                         [1-epsilon^(beta+1+2a)].         (FND7)

The apparent prefactor a is offset by the integrable 1/eta_j boundary
singularity. As a decreases to zero, FND7 tends to the same nonzero
side flux. This rules out deleting these particular sides by assigning
an arbitrarily small coefficient to a vanishing boundary weight.

## 4. What this does and does not invalidate

This disproves the proposed implication from the displayed generic
finite-dimensional bounds, monotonicity, positive reserve and fine budget
to a corner-overlap lower bound. It is not an actual observation-prior
construction. In particular it does NOT establish that the vector field
in FND2 can be realized simultaneously as the original same-prior label
potentials of commuting convolution channels, or that it obeys every
physical/time/source identity required by the kinetic problem.

That missing realization is exactly a possible way to go beyond the
obstruction. A successful finite-channel proof might use a further
cross-derivative identity, an actual-law coupling of the coefficient
labels, a paid boundary trace, or another property not present in FND1.
It must exhibit that property and exclude the model, rather than using
positivity or a polynomial-in-N count as if those alone supplied it.

This extends the inherited CAS27 aperture warning to a two-channel
simplex with a fully retained positive derivative reserve. No existing
actual-law theorem is withdrawn by this diagnostic.

## Verification and next concrete task

The identities are elementary differentiated formulas and exact boundary
integrals; no numerical evidence is needed. An independent reviewer should
check FND3--5 and all four triangle-face fluxes. The next mathematical
action is to calculate the additional cross-channel identities satisfied
by `L_j=int sum_i [S_eta(q_j mu_i)] R_i(S_eta mu)` on ONE actual prior,
and determine whether they exclude FND2 with a quantitative bound.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
