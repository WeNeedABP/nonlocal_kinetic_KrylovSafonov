# Bounded high-moment mark factors with a same-law one-sided tail

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **MOM28**, version 1.
Status: complete approximation and parameter candidate; independent audit requested.
The full binary physical current remains an independent unproved obligation.

The new point is to permit a structural widening of the APPROXIMATING
row interval, while keeping the actual law unchanged. A small polynomial
moment correction then gives much faster observed-generator accuracy
than a positive averaging operator alone. The large-mark tail is paid
one-sidedly by CSP's monotone gradient, not as an absolute residual
divided by its small density exponent.

## 1. A bounded finite-factor moment correction on one cube

Let Q be a cube of side ell contained in a cubical annulus

    a<=|w|_infinity<2a,

and let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Normalize nu on Q to a
probability m_Q. Its density relative to normalized Lebesgue measure
is between two positive structural constants, uniformly in a,Q.

Fix an integer m>=2. Let Phi=(Phi_alpha)_(0<=alpha_i<=m) be the
tensor Legendre basis on the rescaled cube, orthonormal for normalized
Lebesgue measure. Elementary polynomial bounds give

    sup_Q ||Phi||_2 <=C(m+1)^d,
    sup_Q ell ||grad Phi||_[op,2] <=C(m+1)^(d+2).      (MOM1)

For the second bound one can apply the univariate Markov inequality
to every unit linear combination of the basis and use the first bound.
The weighted Gram matrix

    G=int Phi Phi^T dm_Q

has structural upper and lower spectral bounds.

For each actual source (t,z), let lambda<=q(t,z,w)<=Lambda. Divide Q
into n^d equal fine cubes and let q_0 be its m_Q-conditional expectation
on that partition. Set

    d_Q=int (q-q_0) Phi dm_Q,
    a_Q=G^(-1)d_Q,
    q_tilde=q_0+Phi^T a_Q.                            (MOM2)

The source coefficients are linear measurable functions of the
actual q. Conditional expectation is self-adjoint for m_Q, so

    ||d_Q||_2
       =||int q(Phi-E[Phi|fine partition])dm_Q||_2
       <=C Lambda n^(-1)(m+1)^(d+2).

Consequently

    ||Phi^T a_Q||_infinity
                   <=C Lambda n^(-1)(m+1)^(2d+2).     (MOM3)

Choose

    n=ceil[C_0 (Lambda/lambda)(m+1)^(2d+2)]

with C_0 structurally large. Then

    3lambda/4<=q_tilde<=Lambda+lambda/4,              (MOM4)
    int_Q (q-q_tilde) P(w)nu(dw)=0                    (MOM5)

for EVERY tensor polynomial of coordinate degree at most m.
In particular all total-degree-m Taylor polynomials are matched.
The constant moment is included. No derivative of q is used.

For an even q, pair Q with -Q, use reflected bases and partitions,
and reflect the corrected row. Boundary values can be chosen evenly;
all identities concern the actual stable measure.

The exact finite-factor count on Q is at most

    n^d+(m+1)^d.

Indeed q_0 uses the fine-bin indicators and the correction uses Phi.
Normalize Phi by C(m+1)^d. The mark-feature vector has a uniform
pointwise Hilbert norm, whereas the source-vector squared norm is
at most C Lambda^2 n^d. This estimate includes the correction;
it is not an assertion that all its individual features are positive.

## 2. High derivatives of the actual two-oblique stable kernel

Let K_h be FRA/PEA's probability kernel, 0<h<=1, with its unchanged
second family b_2=1, a_2=lambda/4. The first leg may tend to zero.
For the physical velocity injection D_0 w=(0,w), the following
bound is uniform in that first leg:

    ||partial_e^k K_h||_1
         <=C^k k^(k/sigma) h^(-k/sigma), k>=1,       (MOM6)

where partial_e is any unit mark-direction derivative of
K_h(. -D_0 w). Multivariate directional Taylor bounds follow with
another structural constant to power k.

Here is the dependence on k, not just the fixed-order assertion.
At h=1, condition the second stable family on its positive
sigma/2-stable subordinator. Its Gaussian covariance is bounded
below by c min(S_1,S_2) times the phase identity, where S_1,S_2
are clock masses on two separated time intervals. For a Gaussian,
the directional L1 derivative of order k is at most

    C^k sqrt(k!) lambda_min(Cov)^(-k/2).

If S has Laplace transform exp(-c t^(sigma/2)), then for q>0

    E S^(-q)
       =Gamma(2q/sigma)/[(sigma/2)Gamma(q)] c^(-2q/sigma).

This follows directly by integrating the inverse-power Laplace
formula. With q=k/2 and Stirling's bounds, the Gaussian mixture
estimate is at most C^k k^(k/sigma). The minimum of the two clock
masses costs only the sum of their inverse moments. Convolution
with the first family's probability measure cannot increase an
L1 derivative norm. Finally the exact kinetic scaling of K_h
gives the factor h^(-k/sigma). This proves MOM6.

Set kappa_h=C_kappa h^(-1/sigma), with one fixed structural C_kappa.

## 3. Whole-shell activation with one fixed source-label vector

Fix an observation interval h_0<=h<=1, write

    Z=1+log(1/h_0),

and choose a mark-width parameter A>=2 and m>=2. Put

    r_min=C_kappa^(-1) h_0^(1/sigma)
                              2^(-m/(2-sigma)).      (MOM7)

Use dyadic cubical annuli between r_min and a dyadic upper endpoint
larger than 2A/C_kappa. Their number obeys

    J<=C[Z+m+log A].

Partition each annulus into cubes of side a/L, where

    L=ceil[C_1 A(m+1)^(1/sigma)].                    (MOM8)

Use MOM2 on every cube, with the SAME coefficients for all h.
At a given h activate precisely the whole annuli whose inner radius
a satisfies kappa_h a<=A. On active annuli use q_tilde; on all other
marks use the constant baseline lambda. Denote this approximating
row q_h.

Only the mark feature vector is masked as h varies. One fixed
source vector b(t,z), containing ALL cube/bin/moment coefficients
and the baseline, is used over the entire declared interval:

    q_h(t,z,w)=<b(t,z),c_h(w)>.

It obeys the uniform structural bounds MOM4 (with lambda itself
on inactive marks). The Hilbert factor can be chosen with

    ||c_h(w)||<=1,
    R_H^2<=C [Z+m+log A] A^d
                       (m+1)^[d/sigma+2d^2+2d].     (MOM9)

The rank has the same polynomial bound. Reflection preserves the
exact mark evenness.

This h dependence does not change the posterior labels. The
auxiliary potential uses

    p_h=P_h mu_t,   n_h=P_h(b(t,.)mu_t).

Its h derivative differentiates P_h, not b. At a fixed h the physical
coefficient estimate uses c_h only through its uniform norm and
ellipticity. PEA2.4, PEA3.1/3.3 and the small-leg comparison do not
differentiate c_h. Thus the mask is compatible with that analytic
interface. It is not being represented as one new actual law with
an h-dependent generator.

## 4. The literal same-law bulk and core residual

Keep the original actual law and row q. Pair the observed generator
before estimating it. On an active macrocell, MOM5 cancels its
degree-m Taylor polynomial in w. The integral Taylor formula and
MOM6 give an L1 remainder at most

    C nu(Q) [C kappa_h a/L]^(m+1)
                              (m+1)^((m+1)/sigma)/(m+1)!.

Sum the cells, then sum the active dyadic annuli. Because m+1>sigma,
the series in a^(m+1-sigma) is dominated by its largest scale.
With MOM8 and C_1 sufficiently large this gives

    ||e_bulk(t,h)||_1<=C kappa_h^sigma 2^(-m).        (MOM10)

The factor coming from the top scale is A^(-sigma) times
[C A(m+1)^(1/sigma-1)/L]^(m+1), so the dyadic summation
does not introduce r_min^(-sigma). This is important.

On the inner core q_h=lambda and ordinary paired Taylor control gives

    ||e_core(t,h)||_1
       <=C kappa_h^2 r_min^(2-sigma)
       <=C kappa_h^sigma 2^(-m).                    (MOM11)

Both are actual signed L1 residuals of the observed equation.
They hold for each probability population, with its mass as a
multiplier for a subpopulation. Therefore, on a physical strip [0,T],

    int_(h_0)^1 int_0^T
          (||e_bulk||_1+||e_core||_1) dt dh
                                  <=C T Z 2^(-m).  (MOM12)

The original row is not replaced in the process. All residuals
in MOM10--12 remain in the physical density equation.

## 5. The outer tail is one-sided, with no reciprocal exponent cost

Every inactive outer annulus lies beyond a radius comparable to
A/kappa_h. There q_h=lambda, so the omitted physical row is the
NONNEGATIVE multiplier q-lambda. Its true incoming terms are kept.

Let H_tilde_delta be CSP28's declared-floor monotone repair, with
beta_i=partial_i H_tilde_delta. It has

    beta_i>=0,
    sum_i p_i beta_i<=H_tilde_delta.

The exact tail source contribution is bounded below by its loss:

    sum_i int beta_i e_tail,i
       >=-C Lambda kappa_h^sigma A^(-sigma)
                                      int H_tilde_delta. (MOM13)

The receiving terms are nonnegative because beta_i, q-lambda and
the probability kernel are nonnegative. No receiver is killed or
refitted. The tail is finite activity at every fixed h>0, so this
calculation is literal at a fixed positive floor.

If delta log M_density is bounded, CSP also gives
0<=H_tilde_delta<=C(p_0+p_1). Hence the total adverse tail over the
physical/auxiliary rectangle is at most

    C T Z A^(-sigma).                               (MOM14)

This estimate is ONE-SIDED. It is not an absolute L1 source bound,
and no division by delta belongs in MOM14.

## 6. The precision/exponent feedback can now be paid algebraically

Put

    D=[Z+m+log A] A^d
                   (m+1)^[d/sigma+2d^2+2d].

The safe PEA exponent recorded in RQP28 can be chosen as

    delta=c D^(-(1+1/sigma)).                        (MOM15)

This is only the exponent available for the same bounded-factor
analytic interface. It does not supply the missing binary current.

For example take

    A=Z^b, b>1/sigma,       m=ceil(sqrt(Z)).

Then D and 1/delta grow only polynomially in Z,
delta Z tends to zero, and the CSP bounded-gradient charge for
MOM12 is at most

    C T Z 2^(-m)/delta ->0.

Meanwhile MOM14 tends to zero because Z A^(-sigma)->0.
Thus the particular approximation-precision/exponent obstruction
in RQP8 is removed for EVERY fixed d>=1 and 0<sigma<2.

This conclusion concerns the paid observed sources only. A full
signed binary physical estimate, its coefficient potential and all
auxiliary faces are still necessary. No unrestricted phase AC
claim follows, and the AVS obstruction is untouched.

## 7. Provenance and exact remaining obligation

PEA: research/2026-10-29-window/root_factorized_power_occupation.md,
blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54.
FRA: research/legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md,
blob 2f510031b18ab0f23d485fe1b806a6c45185c454, especially FRA6.1a.
RQP28 v1: notes/root_bounded_power_residual_and_factor_precision_feedback.md,
blob 62246ec1d8e1772094cf98426f5eef508fa34f3b.
CSP28 v2: notes/product_concave_signed_binary_power_and_small_density_correction.md,
blob 63c7990674ab58bf8a66cecf64aeb09c3c618a56.

The bounded polynomial correction, its rank, the explicit high-derivative
growth and the resulting residual calibration are derived here.
Root identified the legal whole-shell h mask and the one-sided tail
use in the same fixed-label PEA interface.

Next mathematical action: prove a complete binary physical-current
inequality for the fixed posterior vector, with the literal bulk/core
residual and the one-sided tail retained. The approximation theorem
does not perform that step.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
