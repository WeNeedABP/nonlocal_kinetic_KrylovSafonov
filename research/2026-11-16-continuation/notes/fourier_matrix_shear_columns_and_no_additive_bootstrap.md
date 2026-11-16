# Matrix shear columns and the remaining Markov-slice obstruction

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **MSA**, version 1.
Status: complete candidate auxiliary Fourier estimate; independent audit
requested. No all-contrast overlap or unrestricted target conclusion.

## 1. A genuinely multidirectional averaged trace

Use FMP v1's actual full-activity law in dimension d, with stable baseline
a0, Fourier-measure perturbation size e<a0, and all the exact hypotheses
there. Let Phi_T(k,eta) be its characteristic function from an arbitrary
finite signed phase measure of total variation at most M. Fix h>0 and
T in [h,2h]. Let B have independent entries uniform on [-1,1].

For every 0<delta<d there is a structural small e/a0 threshold for which

    sup_(T,A,S,Z) E_B int_(N<=|k|<2N)
       |Phi_T(k+S,(A+B)k+Z)| dk <=C_h M N^(-delta),       (MSA1)

for N>=1. Here A is ANY real d by d matrix and S,Z are arbitrary phase
frequency centers. The threshold and constant are uniform in these
parameters and in the Fourier-measure data. The squared version holds
with M^2. No physical cutoff, state Lipschitz modulus or frequency
moment is imposed.

For S=Z=0 the projected law is that of X_T+(A+B)^T V_T. For almost
every B it has a density, with the same annular consequences as ASC:

    rho in L_B^2 H_y^u, 0<=u<delta/2,
    rho in L_B^q C_b^alpha,
    1<=q<1+delta/d, 0<=alpha<(d+delta)/q-d.                (MSA2)

In dimension TWO one needs only TWO scalar parameters: replace B by

    B=u I+v J,  (u,v) uniform on [-1,1]^2,
    J=[[0,-1],[1,0]].                                    (MSA3)

All conclusions hold with the same form and 0<delta<2. In dimension
one this reduces to an ordinary scalar shear and gives no improvement
over ASC's delta<1. Adding two scalar multiples of the same one-
dimensional velocity does not create two independent directions.

The additive baseline extension ABA26 applies term by term. It is not
needed for the derivation below.

## 2. Uniform pushforward of the shear parameters

For fixed k with N<=|k|<2N, choose a coordinate j with
|k_j|>=N/sqrt(d). Conditional on every entry in row i except B_ij,
the scalar (Bk)_i has a uniform density on an interval of length
2|k_j|. Its unconditional density is consequently bounded by
1/(2|k_j|). Different rows of B are independent. Thus the vector Bk
has a density f_k satisfying

    0<=f_k(eta)<=C_d N^(-d),
    supp f_k subset [-C_d N,C_d N]^d.                    (MSA4)

This estimate uses the largest coordinate, so no angular sectors or
small-coordinate summation are omitted. For the two-dimensional
family MSA3, the linear map (u,v)->uk+vJk has determinant |k|^2.
Its pushforward density is exactly 1/(4|k|^2) on its parallelogram,
and obeys MSA4.

For any nonnegative function W of the two terminal phase frequencies,
MSA4 implies

    E_B int_(N<=|k|<2N) W(k+S,(A+B)k+Z)dk
      <=C_d N^(-d) int_(Omega_N)
                         W(k+S,Ak+eta+Z)dk d eta,          (MSA5)

where Omega_N is the convex product box
[-2N,2N]^d times [-C_d N,C_d N]^d. Its volume is comparable to
N^(2d). The enlargement is made only after applying MSA4 on the
original annulus. Thus no false density estimate at k=0 is used.

## 3. The full phase-frequency convex reference

Fix A,S,Z,T. Keep (k,eta) uniform on Omega_N as the external latent
input. At terminal frequencies kappa=k+S and eta_term=Ak+eta+Z,
the exact physical-time word after recorded labels has

    H_j=k+S+S_j,
    Y_j(r)=(A+T I)k+eta+Z+T S+Z_j-r H_j,
    S_j=sum_(i<=j) e_i xi_i,
    Z_j=sum_(i<=j) e_i(zeta_i+r_i xi_i).                    (MSA6)

These are affine functions of the SAME 2d-dimensional input at every
step. Since T is fixed, the first and later physical times are all
recorded outputs. Frequency routing with Gamma_(r,w) is therefore
output-only, exactly as in ASC. The true horizon retention also depends
only on recorded physical times.

CFR Sections 2--3 apply in this ambient dimension. Their proof requires
only that scalar affine marginals of a uniform convex law are log-
concave; that fact holds in every finite ambient dimension. The radius
still has only 2d scalar affine components, so its dyadic shell partition
uses the same at most 4d first-violated half-spaces. Nothing in the
proof requires the ambient dimension to be d+1.

Consequently, for 0<beta<1 and p'>1, with theta=beta/p', the reference
has the same bounds

    E_Q[1_alive V_j^(-beta)]<=C_beta^j V0^(-beta),
    E_Q L_j^p<=D^((p-1)j),  1/p+1/p'=1,                  (MSA7)

where V0=|Omega_N|. Here epsilon<c<a0 in the earlier notation means
e<c<a0, and D is the complete affine-clock domination constant at c.
The reference input posterior stays uniform on a recorded convex cell;
the actual input posterior need not be uniform.

## 4. Long-interval integration and all-order summation

Split the baseline damping as a0=c+d0. For an order-K word choose its
first free interval of length at least T/(K+1), after j interactions.
Extract its d0 damping BEFORE discarding the simplex-piece condition,
and sum the older suffix by the exact c-clock bound, just as in
CFR18/RFC26. The resulting prefix factor is bounded by

    F=exp{-b_K[|k+S+S_j|^sigma
           +|(A+T I)k+eta+Z+T S+Z_j|^sigma]},
    b_K>=c_(d,sigma,h,d0)(K+1)^(-(1+sigma)).                (MSA8)

For any fixed recorded centers, the affine map from (k,eta) to the
two vectors inside MSA8 has determinant one. Thus

    int_(Omega_N) F^(p') dk d eta
       <=int_(R^(2d)) F^(p') dk d eta
       <=C b_K^(-2d/sigma)=:A_K.                         (MSA9)

The constant does not depend on A or the history. This is the extra
independent frequency direction that a second scalar shear lacks in
dimension one.

Condition on an alive reference history and use its uniform convex
posterior. The same negative-volume and Holder calculation gives

    E_P[1_alive F]
      <=A_K^theta (D C_beta)^(j/p') V0^(-theta).

Restoring the initial volume, summing at most K+1 choices of the long
interval and including j=0 gives

    int_(Omega_N) W_K(k+S,Ak+eta+Z)dk d eta
      <=C_h c^(-K)(K+1)^P (D C_beta)^(K/p')
                                        N^[2d(1-theta)]. (MSA10)

Here W_K is the actual positive order-K majorant supplied by FMP.
The j=0 contribution satisfies the same deterministic integral bound
MSA9 and needs no posterior or likelihood step.

Combining MSA5 and MSA10 gives

    E_B int_(N<=|k|<2N) W_K(k+S,(A+B)k+Z)dk
      <=C_h c^(-K)(K+1)^P (D C_beta)^(K/p')
                                          N^[d-2d theta]. (MSA11)

Choose theta=(d+delta)/(2d)<1, choose beta in (theta,1), let
p'=beta/theta, take c=a0/2 and require

    (e/c)(D C_beta)^(1/p')<=1/2.                         (MSA12)

The exact FMP expansion is absolutely identified with the full-activity
law. Multiply MSA11 by e^K and sum all orders; the geometric factor
absorbs the polynomial in K. This proves MSA1. The actual bound
|Phi_T|<=M proves its squared version. Fourier inversion and the
same annular interpolation as ASC/RFC26 prove MSA2 and identify the
densities with the original projected laws.

At any strict reserve e/a0<1 one can instead take c in (e,a0), fix
beta and take p' sufficiently large to sum MSA10--11. The resulting
theta may be too small for any negative power in MSA11. This fact
is recorded only to distinguish the summable proper-class estimate
from a density or overlap conclusion; no new energy taxonomy is
needed here.

## 5. Why this has not supplied additive smoothing or overlap

The improvement from delta<1 to delta<d comes from averaging d
independent velocity-frequency directions. It does not prove that
regularity gains add across Markov time slices. After an earlier
slice, an initial Fourier-energy bound controls large translated
frequency integrals. The extracted factor MSA8 may localize on a
region where the frequency shifted into that earlier transform is
near zero. That transform can then be close to its mass even for
smooth initial data. The present proof cannot multiply its annular
gain by an independent long-interval gain.

In particular the conditional-uniform-cell/Holder step is still
load-bearing. It still requires theta>1/2 for a positive matrix-
shear column exponent, while summability at a large reserve may
force theta below that range. The extra parameters improve the
available trace norm; they do not remove this restriction.

Two joint projected observables are not an alternative shortcut.
In dimension one, if tau1 differs from tau2, the map

    (X,V)->(X+tau1 V,X+tau2 V)

is invertible. A Lebesgue density for that joint observable would
be a full-phase density, which the HPS actual laws disprove in this
row class. MSA averages ONE projected observable over parameters
and makes no such joint-density assertion.

Finally, even actual projected densities and positive-dimensional
supports do not establish overlap of two actual cohorts: their
supports may be disjoint. This estimate supplies no lower bound
for a common spatial component. That lower/overlap obligation at
general contrast remains the next substantive gate.

## Exact sources and provenance

FMP v1, `fourier_measure_full_activity_martingale_problem.md`,
blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`; RFC26 v1,
`fourier_reciprocal_frequency_columns_for_timewise_measure_rows.md`,
blob `5d6b0db80435203876afb7475a595f3931a4049e`; ASC v1,
`fourier_averaged_affine_shear_columns_and_bootstrap_scope.md`,
blob `69e6c650373a7f96b9e9c9099ba725d76e452b5a`, with root audit
`1b6079b35c1f1d6f350cbe430195da6dd7c56297`.

The complete CFR proof was reread at
`research/2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
blob `2e3a9f0d9fbad985aba2f755fc876d95b40967ec`; its independent
audit is `../audits/lag_audit_common_convex_frequency_time_column_estimate.md`,
blob `d364de737e1cfd4dc1c6dacb68d2d269c0e047d7`.

The author derived this matrix pushforward/ambient-convex extension
after the parent requested a genuinely multi-parameter shear test.
Independent audit is requested; the existing smallness and overlap
obligations have not been removed.
