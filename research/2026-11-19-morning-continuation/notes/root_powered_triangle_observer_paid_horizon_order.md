# Exact horizon amplification with a transport-paid triangular observer

Date: 2026-11-19 UTC. Author: `/root`.
Identifier: **HAT32**, version 1.
Status: written auxiliary theorem; independent audit requested.
The arbitrary-row native signed-current problem remains open.

## 1. The new combination and its exact scope

TAF32 gives a triangular stable observer whose positive transport
commutator dominates its auxiliary-age generator. SLO32 obtains sharp
horizon/amplitude convolution order by changing the scaling of a stable
observer, but its all-slope copy is not paid by the original physical
single-slope jumps. The present construction combines these two useful
properties: a positive power of the age is inserted into the triangular
amplitude, and the transport commutator pays the entire resulting age
generator. The finite remaining difference is also a positive jump
generator. This is an identity of Levy measures, not just Fourier
coercivity.

Neither the favorable commutator itself nor bounded-Hilbert-factor
regularity is new here. The relevant precursors are TSA v2, TAF32, SLO32,
and the already established HFA theorem. The new claim is the simultaneous
exact horizon amplification and positive physical payment below. It does
not sum an infinite mark-dependent coefficient diagonal.

## 2. Definition, true age generator, and scaling

Fix `d>=1`, `0<sigma<2`, `m>0`, and `0<epsilon<=m`. Set

    nu(dw)=|w|^(-d-sigma)dw,
    D_u w=(u w,w),
    L_u f=(1/2)int delta_(D_u w)^2 f nu(dw),
    psi(eta)=int(1-cos(eta.w))nu(dw).

For an amplitude parameter b>0 and h>0 define the symmetric stable
Levy measure and its convolution generator by

    M_h^b = b h^epsilon int_(-h)^0 (1+u/h)^m (D_u)_*nu du,
    mathcal M_h^b = b h^epsilon int_(-h)^0 (1+u/h)^m L_u du. (HAT1)

The observer K_h^b has characteristic function

    Khat_h^b(xi,eta)
       =exp[-b h^epsilon int_(-h)^0
                    (1+u/h)^m psi(eta+u xi)du].          (HAT2)

This is an ordinary probability convolution on R^(2d). Its true age
generator A_h^b has Levy weight, for z=u/h in (-1,0),

    b h^(epsilon-1) (1+z)^(m-1)
                              [epsilon+(epsilon-m)z].  (HAT3)

There is no missing boundary atom at u=-h, since the original weight
vanishes there. The derivative is locally integrable at that endpoint
for every m>0. Formula HAT3 is nonnegative. Consequently

    partial_h(K_h^b*F)=A_h^b(K_h^b*F)                   (HAT4)

for test data, and in the ordinary distributional sense for finite
measures. The operators commute as convolutions.

Let rho_h=(b h^(1+epsilon))^(1/sigma). Changing u=h z in HAT2
shows that K_h^b is the push-forward of a fixed smooth density by

    (x,v) -> (h rho_h x, rho_h v).                     (HAT5)

Indeed the fixed exponent int_-1^0 (1+z)^m psi(eta+z xi)dz is bounded
below by c(|xi|^sigma+|eta|^sigma), by homogeneity and compactness of
the frequency sphere; it vanishes only at zero. Fourier inversion
therefore gives a smooth density and

    ||K_h^b||_infinity
       <=C_(d,sigma,m) b^(-2d/sigma)
                       h^(-d-2d(1+epsilon)/sigma).     (HAT6)

This changes the ordinary kinetic smoothing scale. The altered power
and its constants must be retained in every endpoint estimate.

## 3. Exact physical commutator and payment

Write T=partial_t+v.grad_x; physical t and auxiliary h are independent.
For each fixed h, integration by parts in the slope variable yields

    T(K_h^b*F)=K_h^b*(TF)
                    +(C_h^b-b h^epsilon L_0)(K_h^b*F), (HAT7)

where C_h^b is the positive stable generator with Levy measure

    (b m h^(epsilon-1)) int_(-h)^0
                       (1+u/h)^(m-1) (D_u)_*nu du.     (HAT8)

For sigma<=1 the fundamental theorem may be applied to the locally
absolutely continuous one-dimensional function
u -> psi(eta+u xi); the endpoint identity is then continuous in
frequency. No illegitimate pointwise derivative at its possible zero
is needed. The Fourier multiplier of the commutator is
xi.grad_eta[-log Khat_h^b], fixing the sign in HAT7.

Subtracting HAT3 from HAT8 gives the exact positive difference

    C_h^b-A_h^b=((m-epsilon)/h) mathcal M_h^b.           (HAT9)

Suppose an actual forward measure has the increment-even physical
row q(t,z,w) in [lambda,Lambda]. On a declared age interval 0<h<=H
choose b H^epsilon<=lambda/2. After convolution, the physical
constant part and commutator contain the positive common generator

    G_h=(lambda-b h^epsilon)L_0+C_h^b.

At the level of Levy measures,

    G_h>=A_h^b,
    G_h-A_h^b=(lambda-b h^epsilon)L_0
                         +((m-epsilon)/h)mathcal M_h^b. (HAT10)

Every extra direction in the true auxiliary age flow is therefore
paid by the physical transport commutator and the retained constant
velocity row. At epsilon=m the second term vanishes exactly; a
strictly positive vertical common row still remains.

If P=mu*K_h^b, the full equation can equivalently be written

    (T-partial_h)P
       =int L_0,w[(q_w mu)*K_h^b-b h^epsilon P]nu(dw)
                      +((m-epsilon)/h)mathcal M_h^b P. (HAT11)

Here L_0,w denotes the single paired mark action including its factor
1/2. Any real source, sink, receiving receipt, or stop is convolved
and carried on the right as well. The original q_w remains at its
actual sender. HAT11 neither identifies color-conditioned coefficients
nor substitutes a new physical process for the original law.

## 4. Sharp horizon/amplitude convolution order

For 0<r<R and kappa>0,

    K_R^b=K_r^(kappa b)*J for a probability convolution J
           if and only if kappa<=(R/r)^epsilon.        (HAT12)

For sufficiency, compare the Levy measures. On their common slope
range -r<u<0 their positive densities have ratio

    (R/r)^epsilon [(1+u/R)/(1+u/r)]^m
                                            >=(R/r)^epsilon. (HAT13)

Outside that range only the larger-horizon measure contributes.
Thus M_R^b-kappa M_r^b is a nonnegative Levy measure, whose symmetric
infinitely divisible law gives J.

For necessity, the characteristic function of any possible J is the
quotient exp[-D(xi,eta)] of the two nonvanishing stable characteristic
functions. D is real and sigma-homogeneous. Each positive integer nth
root of this quotient is its characteristic function evaluated at
n^(-1/sigma)(xi,eta), hence is also a characteristic function. The
quotient is therefore infinitely divisible. Uniqueness of the symmetric
Levy representation forces M_R^b-kappa M_r^b to be nonnegative.
The slope/mark map (u,w)->(uw,w) is injective for w!=0. The essential
infimum in HAT13 is exactly (R/r)^epsilon as u increases to zero.
If kappa exceeds it, the signed difference is negative on a genuine
interval of slopes and a mark annulus. This proves necessity.

The factor J need not have been assumed infinitely divisible. That
property was derived from the homogeneous quotient. No Gaussian
covariance-order argument is being used.

## 5. A fixed-prior, fixed-feature logarithmic telescope

Let vector measures F=(F_1,...,F_N) be fixed during the h comparison,
and let Phi be a nonnegative convex function with finite integrals
in the formula below. Hilbert-valued coefficient numerators are also
allowed when these integrals are defined. Set

    V_b(h)=int Phi(K_h^b*F).

Translation invariance and Jensen give contraction under every
probability convolution. If L>1 and L^epsilon>=kappa>1, HAT12 gives

    0<=V_b(h)-V_(kappa b)(h)
                   <=V_b(h)-V_b(Lh).

Hence, for every 0<delta<H,

    int_delta^H [V_b(h)-V_(kappa b)(h)]dh/h
                                      <=(log L)V_b(delta). (HAT14)

The exact shifted-interval calculation keeps the coarse face at
[H,LH]; its sign is favorable. For overlapping end intervals the
same cancellation, or direct monotonicity, gives the displayed bound.

Examples include the nonnegative Pearson perspective Q^2/P, positive
power coefficient perspectives on their convex cones, and a
nonnegative convex binary-information perspective. The latent prior,
physical time, coefficient feature and feature measure must be the
same at the two compared ages/amplitudes. HAT14 is not a telescope
for changing physical histories or newly entering physical marks.

## 6. Costs that have not disappeared

The age-dependent amplitude makes coefficient-energy comparisons cost
at least the corresponding scale factor `1/(b h^epsilon)`, whenever
one pays a fixed physical coefficient direction from A_h^b. It cannot
be declared uniform down to h=0. The sharper two-endpoint coefficient
paths of GCE32 can remove a prior-moderation penalty for a fixed
feature, but do not remove this amplitude or an infinite diagonal
feature count.

If the physical coefficient is split as q-b h^epsilon, this shifted
label depends on h. A fixed-label Jensen identity should instead use
the original q feature: its output increments are identical, since
b h^epsilon is spatially constant. Differentiating a potential of
the shifted label itself would require the explicit amplitude
derivative term; it is not silently omitted here.

HAT12--14 close the specific conflict between SLO's exact horizon
order and its unpaid extra directions. They do not give a generic
scalar density estimate for arbitrary mark-dependent rows: MEB32
and SDC32 retain the actual mark-entry/diagonal obstruction. They
also do not prove the signed native binary-history estimate. That
is the next use to test, with all fine/coarse faces and the actual
native source still present.

## Exact provenance

- TAF32 v1: `receiving_triangular_stable_auxiliary_flow.md`, blob
  `88b7ad126f2be716c60122ff614419979e816454`.
- SLO32 v1: `root_full_slope_stable_horizon_telescope.md`, blob
  `3b6118142e5b1ee25932e86809cb5461f671c2de`.
- TSA v2: `../../2026-11-09-signed-current/notes/two_slope_stable_auxiliary_flow_and_energy_interface.md`,
  blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`.
- GCE32 v1: `receiving_global_coefficient_coercivity_and_endpoint_paths.md`,
  blob `d1f127a5dba55df27e3a6bbef390a25aa3a5551b`.
- HFA: `../../legacy-root/notes/2026-10-27a/hilbert_factorization_adjoint_entropy_20261027a.md`,
  blob `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`.
