# Averaged affine shear columns at a fixed physical time

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **ASC**, version 1.
Status: complete candidate proper-class column estimate; independent
audit requested. Its small-contrast assumption remains. Section 6
records why this does not yet supply an all-contrast bootstrap.

This is a stronger Fourier trace norm that is compatible with the
known singular full-phase laws. Averaging a terminal shear is different
from averaging the physical time: the recorded physical interaction
times are now common from the first step. Consequently the reciprocal
column argument loses no first-time-cell factor and gives every block
decay exponent below one.

## 1. Exact theorem and extra hypothesis

Use FMP v1's explicit Borel Fourier-measure row in any dimension d>=1:

    q(r,x,v,w)=a0+epsilon Re int b(r,w,xi,zeta)
                          exp(i[xi.x+zeta.v]) Gamma_(r,w)(dxi,dzeta),
    Gamma_(r,w)(R^(2d))<=1, |b|<=1, a0>epsilon>=0.              (ASC1)

Both data are even in the physical mark. The complete stable measure
has symbol |eta|^sigma, 0<sigma<2, and X'=V. There are no frequency
moments, finite-library, state-Lipschitz, time-modulus or finite
physical-activity assumptions. The representation and its variation
reserve are substantive extra premises.

Let mu_T be the actual phase law at elapsed physical time T, from
an arbitrary finite signed initial phase measure of total variation
at most M. Write its joint characteristic function as Phi_T(k,eta).
For fixed h>0, T in [h,2h], a scalar A in R, and S,Z in R^d, define

    B_N(T;A,S,Z)
      =int_0^1 int_(N<=|k|<2N)
                  |Phi_T(k+S,(tau+A)k+Z)| dk d tau.             (ASC2)

For every 0<delta<1 there is a structural small-contrast threshold
such that

    sup_(T in [h,2h], A,S,Z) B_N(T;A,S,Z)<=C_h M N^(-delta),
    sup_(T in [h,2h], A,S,Z) int_0^1 int_(N<=|k|<2N)
          |Phi_T(k+S,(tau+A)k+Z)|^2 dk d tau
                                             <=C_h M^2 N^(-delta) (ASC3)

for all N>=1. The threshold depends on d,sigma,a0,delta, and the
final constant also depends on the positive physical-time strip.
It is uniform in A,S,Z and in the Fourier data.

For S=Z=0 this gives densities of the actual projected laws

    Law(X_T+(tau+A)V_T)

for almost every tau. Their densities satisfy the same annular
interpolation consequences as RFC26:

    rho in L_tau^2 H_y^u, 0<=u<delta/2,
    rho in L_tau^q C_b^alpha,
    1<=q<1+delta/d, 0<=alpha<(d+delta)/q-d.                    (ASC4)

The constants are uniform in A and T in the stated strip. A
particular exceptional shear may still have a singular projection.
No density conditional on terminal velocity, and no full-phase
Lebesgue density, is asserted.

## 2. Backward frequency words and a common first physical time

Fix T,A,S,Z. For terminal frequencies

    kappa=k+S, eta=(tau+A)k+Z,

the exact backward word after signed labels at recorded physical
times r_i has prefix sums

    S_j=sum_(i<=j) e_i xi_i,
    Z_j=sum_(i<=j) e_i(zeta_i+r_i xi_i).

On a free older physical interval its frequencies are

    H_j=k+S+S_j,
    eta_j(r)=(tau+A+T)k+Z+T S+Z_j-r H_j.                    (ASC5)

This follows directly by propagation eta to eta+(T-r)kappa and
the same signed Fourier-label update as FMP/PTF. In particular every
coefficient of k and every remaining center is recorded except the
external variables (k,tau).

Choose epsilon<c<a0 and reserve d0=a0-c. The positive holding
clock is the same full affine clock as RFC5, and each Fourier label
is routed with Gamma_(r,w) at the recorded new physical time r.
Unlike RFC26, the terminal physical time T is fixed across all
external inputs. The first record is simply r=T-s, with s the
sampled waiting time. Thus no shift by an external terminal time,
and no partition into time cells of width |k|^(-sigma/(1+sigma)),
is needed.

## 3. Fixed reciprocal chart and reference posterior

On a sign-fixed coordinate box

    N_i<=sign_i k_i<2N_i, N_i=2^(n_i)>0,
    N0=max_i N_i,

put u_i=1/k_i. Its domain U has volume
`2^(-d) product_i N_i^(-1)` and

    product_i N_i^2<=dk/du<=4^d product_i N_i^2.             (ASC6)

Start the reference input uniformly on the convex product
Omega0=U times (0,1), with volume V0=|U|. At any recorded physical
time r, the components

    F_i=N_i[1+u_i(S+S_j)_i],
    E_i=N_i[(tau+A+T-r)
                         +u_i(Z+T S+Z_j-r(S+S_j))_i]            (ASC7)

are affine on the SAME joint input (u,tau), and
`|E|+|F|^(1/(1+sigma))` is comparable within a structural factor
to the true clock radius `|eta_j(r)|+|H_j|^(1/(1+sigma))`.

Apply the CFR affine-radius convex partition at every step,
including the first. On its cells the radius is comparable to a
constant, and the complete clock is dominated by the corresponding
fixed Q reference with structural constant D. The new physical time
and mark are output data; frequency routing is therefore independent
of the remaining input conditional on those outputs. The retained
condition r_new>0 also depends only on recorded physical times.
The reference posterior stays uniform on a recorded convex cell.

Consequently, with V_j its volume and L_j the true-prefix likelihood,
the same CFR/RFC induction gives for 0<beta<1 and p>1,

    E_Q[1_alive V_j^(-beta)]<=C_beta^j V0^(-beta),
    E_Q L_j^p<=D^((p-1)j).                                    (ASC8)

The constants do not depend on A,S,Z. Their presence only changes
affine intercepts and slopes, to which the partition theorem is
uniform. Zero clock radius occurs on an ambient-null set; H_j
cannot vanish identically on a positive-volume reciprocal cell.

## 4. Long free interval and the block exponent

For an order-K word choose its first free interval of length at
least T/(K+1). If j interactions precede it, norm equivalence for
affine functions of physical time gives an extracted reserve factor

    F=exp[-b_K(|k+S+S_j|^sigma
                    +|(tau+A+T)k+Z+T S+Z_j|^sigma)],
    b_K>=c_(d,sigma,h,d0)(K+1)^(-(1+sigma)).                   (ASC9)

Sum the older suffix by the exact c-clock bound, as in RFC26.
For every fixed recorded history, the inverse reciprocal Jacobian
and integration in tau along the vector k give

    int_(Omega0) F^(p') du d tau
       <=A_K/[N0 product_i N_i^2],
    A_K<=C(K+1)^((d+1)(1+sigma)/sigma).                       (ASC10)

Indeed |k|>=N0 on the box, so the tau integral is at most
`C b_K^(-1/sigma)/N0`, uniformly in both centers and A. The
remaining translated k integral of
`exp[-p' b_K|k+S+S_j|^sigma]` is at most C b_K^(-d/sigma).
This proves ASC10, with no bound on the frequency labels.

Conditional reference averaging, the inequality min(1,x)<=x^beta,
and Holder with theta=beta/p' yield the same prefix estimate as
RFC22. Multiply by V0 and the outer Jacobian, and sum the at most
K+1 long-interval choices. One obtains

    int_0^1 int_(coordinate box) W_K(k,tau) dk d tau
       <=C_h c^(-K)(K+1)^P (D C_beta)^(K/p')
                       N0^(-theta) product_i N_i^(1-theta).     (ASC11)

The case j=0 is included by the same deterministic ASC10 bound
with no likelihood or posterior updates. Unlike RFC23, there is
no factor ell^(-theta) from a partition of physical terminal times.

Sum every coordinate box meeting N<=|k|<2N. The tiny nonzero
coordinates are included, since

    sum_(n_i<=m) product_i 2^((1-theta)n_i)
       =[2^((1-theta)m)/(1-2^(-(1-theta)))]^d.

Only a bounded number of maximal scales N0 comparable to N occur.
Thus

    int_0^1 int_(N<=|k|<2N) W_K dk d tau
       <=C_h c^(-K)(K+1)^P (D C_beta)^(K/p')
                                     N^[d-(d+1)theta].          (ASC12)

## 5. Actual-law summation and projected densities

For a desired delta in (0,1), choose

    theta=(d+delta)/(d+1),
    beta=(1+theta)/2, p'=beta/theta>1,
    c=a0/2,

and impose the structural threshold

    (epsilon/c)(D C_beta)^(1/p')<=1/2.                         (ASC13)

FMP supplies the actual full-activity characteristic expansion with
the same geometric remainder as in RFC26. Multiply ASC12 by
epsilon^K and sum every order. Its exponential reserve absorbs
the polynomial in K and proves the first ASC3 bound. The actual
law satisfies |Phi_T|<=M, which proves the squared bound.

Alternatively the complete proof can first be made for physical
perturbation cutoffs and passed to the same FMP law at each fixed
T,k,eta. Fatou on the finite annulus and shear interval then gives
ASC3. No uniform phase modulus over the coefficient class is used.

For S=Z=0, the characteristic function in ASC2 is exactly that of
the projected measure X_T+(tau+A)V_T. The scalar annular L1/Linfinity
interpolation and Fourier inversion in RFC26 now apply with tau
as the averaging variable. They give ASC4. Low frequencies use
|Phi_T|<=M. This identifies densities of the actual projections;
it does not select an artificial reference law.

## 6. Research receipt: why this is not an all-reserve bootstrap

Two tempting stronger interfaces fail for already known reasons.
First, smoothness of only the spatial marginal cannot control the
joint frequencies in an older suffix. For example

    mu(dx,dv)=rho(x)dx delta_(v=-x/t)

has a smooth spatial marginal but muhat(k,t k)=1. This is the
elementary focal-law issue already present in earlier repository
work, not a new counterexample theorem.

Second, universal conditional spatial densities given terminal
velocity are incompatible with HPS's actual focal carrier
`x+c(t)v in N_t`. For almost every t the set N_t is Lebesgue-null,
and its x-section is null for EVERY fixed v. Thus those conditional
spatial laws are singular, despite smooth starts and arbitrarily
small contrast. The exact HPS coefficient lies in ASC1: at each
physical mark at most one shell is active, so its Fourier measure
has mass at most one. A bootstrap whose endpoint is an integrable
`k -> ||muhat^x(k,dv)||_TV` is therefore not a universal option.

ASC's averaged traces can survive one singular focal shear and do
not imply that forbidden conclusion. Nonetheless their use as an
initial-law norm does not yet create additive smoothing. If the only
new information inserted at the terminal end of a reference history
is a bound C N^(-delta_old) for its full affine trace, the same
negative-volume/Holder step gives an output exponent of the form

    delta_new=(d+delta_old)theta-d, theta<1.                    (ASC14)

This is a loss, not an increment. The clock constants still require
ASC13 for a positive exponent by this proof. A claimed bootstrap
that simply adds the already proved marginal gain across Markov
time slices would be unjustified. A genuinely new norm inequality
or a cancellation retained before the positive majorant would be
needed to reach every strict reserve epsilon/a0<1.

## Exact sources and provenance

- FMP v1, `fourier_measure_full_activity_martingale_problem.md`,
  **f61c863c3375a4b1fafcf8c65dceda872340ddc6**; matching root audit
  **0b02deaf61f031ad5797c7af79dff6864a9435e5**.
- RFC26 v1, `fourier_reciprocal_frequency_columns_for_timewise_measure_rows.md`,
  **5d6b0db80435203876afb7475a595f3931a4049e**; the common reciprocal
  chart, complete clock and convex-posterior estimates are used with
  the modified first-step geometry proved above.
- CFR, `../../2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
  **2e3a9f0d9fbad985aba2f755fc876d95b40967ec**; matching audit
  **d364de737e1cfd4dc1c6dacb68d2d269c0e047d7**.
- HPS, `../../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`,
  **8f244906d70a0c2a365decf155a6e44f2c2261c4**; the complete source
  and its matching audits **1fc903ca6bb5f8b6101983b27b4e517ccd49129c**
  and **e46d8b275a618e469bc8e4825b1a031e2ffdcf5f** were reopened
  for the precise carrier and actual-law scope in section 6.

The new proof is the fixed-physical-time affine-shear variant of
the reciprocal argument. It does not enlarge the previously known
general-row small-contrast Holder regime. Its additional output is
an actual averaged projection norm and an explicit audit of the
still-unclosed bootstrap interface.
