# Vector spatial frequencies obey the same positive Fourier-measure test

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: VFM27, version 1.
Status: short auxiliary corollary; independent audit requested.
Frozen input: PFM27 v1,
`joint_current_positive_fourier_velocity_measure_kinetic_bound.md`,
blob `9fcdd85a97f805e670c945fbc02c61395c7ac308`, independently audited in
`../audits/alternative_audit_positive_fourier_velocity_measure.md`,
blob `7e1ce017bc4b59ef5a9839bd1750ff13ce6fec32`.
PFM's bytes and audit remain unchanged.

## 1. Full position and one fixed lattice frequency

Let the actual position be `X in T^d`, velocity `V in R^D`, and transport
`X'=PV`, where `PP^T=Id_d`. Use the SAME full D-dimensional natural row and
conservative forward law as PFM. Fix any nonzero `K in Z^d` and set

    k=|K|,        e=P^T K/|K|,        r=e.V.

Then `|e|=1` and the transport derivative of `K.X` is exactly `k r`.
No lower-dimensional natural law is declared. The bounded velocity tests
`f_c=(r-c)/(1+(r-c)^2)` and `h_c=(r-c)f_c` have the same uniform Cb2 norms
as in PFM. Rotating the fixed mark region in PFM5 gives the same positive
lower bound, since the original ellipticity constants and the fixed radial
ground are rotationally uniform. Therefore PFM3--7 hold with constants
independent of the lattice direction K/|K|.

Suppose the complete K-th velocity Fourier measure satisfies

    integral_(T^d) exp(-iK.X) mu_t(dX,dv)
                              =exp[-i phi(t)]alpha_t(dv),
    alpha_t>=0.

The test `zeta(t) sin[K.X-phi(t)] f_c0(v)` now gives exactly PFM10, with
k replaced by |K|. The sine identities, bounded transport factor, common
rational-center null set, and choice `c=phi'/|K|` are unchanged. Thus

    |K| integral h_c(t) dalpha_t <=Cf.                    (VFM1)

If `alpha_t>=delta_t mu_t^V`, positive age gives

    |K| delta_t kappa_a <=Cf.                             (VFM2)

This is a one-frequency test inside the FULL position space. It neither
reduces a multidimensional row to a scalar natural process nor proves a
joint spatial density.

## 2. Opposite-phase products in arbitrary spatial directions

Take nonzero lattice vectors K_j satisfying

    |K_j|>2 sum_(i<j)|K_i|,      j>=2,

arbitrary C1 phases phi_j(t), arbitrary measurable vectors
`L_j(t) in R^D`, and amplitudes `0<=a_j<=1`. Form the probability density
relative to Haar measure on T^d times the fixed receiver eta,

    product_(j<=N)[1+a_j cos(K_j.X-phi_j+L_j.V)]
                   [1+a_j cos(K_j.X-phi_j-L_j.V)],

with its exact positive normalization Z_N(t). Put b_j=a_j^2/2. The available
spatial vectors from pair j are `0,+-K_j,+-2K_j`, with zero coefficient
`A_j=1+b_j cos(2L_j.V)` and highest positive coefficient
`(b_j/2)exp(-2i phi_j)`.

The norm separation proves the required uniqueness by the triangle
inequality: at the largest nonzero digit, its norm is at least |K_j|,
while every lower contribution has total norm less than |K_j|. Thus the
zero coefficient is the product of A_j, and the coefficient at 2K_N is
exactly the positive measure

    alpha_N,t(dv)=[b_N eta(v)/(2Z_N(t))]
                                     product_(j<N)A_j(t,v)dv.

As before,

    alpha_N,t >=[b_N/(2(1+b_N))]mu_N,t^V.

If this density were an actual forward law on one fixed positive-age
interval for any allowed original even row, VFM2 at 2K_N would force

    a_N^2 |K_N| <=3 Cf/kappa_a.                           (VFM3)

The constants are independent of N, every spatial direction, and all phase
and velocity frequencies. Multiple spatial coordinates do not rescue this
literal positive paired product.

For N>=2, the norm separation gives
`|K_N|>2*3^(N-2)|K_1|`; no integer-valued norm is assumed. Thus forward
solvability of every prefix forces `sum a_N<infinity` by VFM3. The same
common base-density domination argument as PFM applies. Only the final
coefficient of each prefix is isolated; the stated condition is not used
to assert extra lower-index coefficient identities.

For a general complex Fourier coefficient, FMD27's signed/imaginary defect
identity also extends with these substitutions. This corollary supplies no
estimate of that defect from the original-color nearbit or receiving fidelity.
That is the remaining interface for a more general code construction.
