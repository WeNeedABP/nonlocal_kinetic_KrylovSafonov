# Vanishing velocity energy does not remove a nondivergence transpose anomaly

Date: 2026-10-29. Author: `/root/coupling`.
Status: exact elementary diagnostic, author checked.

This tests removal of the two adjoint-test hypotheses in ECR/PER.
It does not satisfy the small full source or immutable-tag premises
of the original sharp family, and is not a Holder counterexample.

## SEA1. Explicit oscillatory scalar rows

Fix 0<sigma<2, 0<epsilon<1, and the fixed normalized symmetric stable
generator L_sigma. Define its positive Fourier constant by

    L_sigma cos(nv)=-c_sigma n^sigma cos(nv),
    c_sigma=(2-sigma) int_R (1-cos w)|w|^(-1-sigma)dw>0.

The integral is finite at zero and infinity, and the eigenfunction
identity follows directly by the cosine addition formula and scaling.
Let m(t) be a nonconstant C2 function on a bounded time interval and set

    a_n(v)=1+epsilon cos(nv),
    u_n(t,x,v)=m(t)+[2m'(t)/(epsilon c_sigma n^sigma)]cos(nv).

These fields are independent of x and classical; the scalar rows
are smooth, increment even, and have the same positive finite
ellipticity bounds for every n. Uniformly in all v and bounded t,

    u_n ->m(t),
    Gamma_(a_n L_sigma)(u_n)<=C n^(-sigma)|m'(t)|^2. (SEA1.1)

Indeed the squared cosine increment is bounded by
C min(1,n^2 w^2), whose stable integral is C_sigma n^sigma.
Multiplication by the squared amplitude proves the energy bound.
Thus the full energy integral tends to zero under ANY actual law
with this coefficient on a fixed finite time interval. Such laws
exist by the smooth-coefficient construction used in NSR4; each
fixed a_n is bounded, positive and globally Lipschitz.

## SEA2. The exact surviving generator and vanishing fixed source moments

Direct substitution gives

    a_n L_sigma u_n
       =-[2m'(t)/epsilon]cos(nv)-2m'(t)cos^2(nv),
    h_n:=partial_t u_n+v partial_x u_n+a_n L_sigma u_n
       =-m'(t)cos(2nv)-[2m'(t)/epsilon]cos(nv)
                  +[2m''(t)/(epsilon c_sigma n^sigma)]cos(nv). (SEA2.1)

Consequently, for every FIXED smooth compact velocity test psi,

    int psi(v) h_n(t,v)dv ->0,
    int psi(v) a_n L_sigma u_n(t,v)dv
                                   ->-m'(t) int psi(v)dv,     (SEA2.2)

uniformly in t on a fixed compact interval. This is simply decay of
the Fourier coefficients of psi. The same conclusion holds in local
spacetime distributions. The limit field m(t) is nonconstant even
though the full jump energy tends to zero and every fixed smooth
source moment tends to zero.

The scalar transpose is L_sigma(a_n psi). It has oscillatory
components of size n^sigma; no uniform transpose bound has been
paid. Thus (SEA2.2) is precisely a failure of the proposed inference
that a velocity-flat, small-energy error has negligible weak
nondivergence generator. Even scalar coefficients in the already
proved CWH class can exhibit this failure.

The full source is NOT small. At every v with cos(nv)=0 one has
h_n(t,v)=m'(t), so ||h_n(t,.)||_infinity>=|m'(t)|. Nor is a
near-binary immutable tag supplied. The diagnostic therefore does
not rule out a bypass which retains the full original source norm
or its exact actual-law martingale identity.

## SEA3. Adaptive invariant weights repair this special example

Let phi_1,phi_2 be nonnegative smooth probability bumps in two
disjoint bounded velocity intervals with a positive gap. Define

    Z_(n,j)=int phi_j(v)/a_n(v)dv,
    psi_(n,j)(v)=phi_j(v)/(Z_(n,j)a_n(v)).

They are probability tests with common compact support and a uniform
L_infinity bound. Their means remain separated by the fixed gap,
and the exact transpose is

    L_(a_n L_sigma)^* psi_(n,j)=Z_(n,j)^(-1)L_sigma phi_j. (SEA3.1)

This has the uniform weighted L2 bound and zero integral required by
ECR. Their derivatives in v can grow with n; those derivatives never
enter ECR's two spacetime moment identities. Its argument therefore
extends immediately from fixed tests to this sequence of tests,
whose supports, heights, transpose bounds and mean separation are
uniform and which remain independent of t,x.

These adaptive tests detect the source left invisible to every fixed
test: (SEA3.1), u_n=m+O(n^(-sigma)), and int L_sigma phi_j=0 give

    int psi_(n,j) h_n dv=m'(t)+O(n^(-sigma)).          (SEA3.2)

For a coefficient a_n(t,x,v), the analogous formal choice
psi=phi/a_n depends on spacetime. Integrating the PDE then introduces
the unestimated term int u_n (partial_t+v partial_x)psi dv, and its
velocity mean is no longer a spacetime constant. Borel coefficient
regularity supplies neither derivative nor a uniform bound for these
terms. One cannot reuse (SEA3.1) while discarding them.

## SEA4. Exact continuation point

The original sharp family has a stronger small source/martingale
structure than the fixed-test convergence in (SEA2.2). A valid
adjoint-test bypass must exploit that extra structure, or construct
two evolving dual weights and pay their complete spacetime transport
cost. Small full jump energy, evenness, bounded ellipticity and
velocity flattening alone do not justify deleting the transpose
anomaly. No assertion about projected density lower envelopes is
made by this independent calculation.

Exact local references: ECR is
`coupling_recurrent_clock_energy_rigidity.md`,
`96209ddf247914ec5a1e87c4bf8e4f3d44154d0a`; PER is
`coupling_projected_density_energy_rigidity.md`,
`ac35e14f3ae4d9e43c8f68e9fc5bde2601fea36c`; NSR4 is in
`root_nonlocal_subsolution_realization.md`,
`e0d60aaaa37b3b0b3fa403748f12b392847bdce1`. The elementary Fourier
and energy identities used here are derived in full above.
