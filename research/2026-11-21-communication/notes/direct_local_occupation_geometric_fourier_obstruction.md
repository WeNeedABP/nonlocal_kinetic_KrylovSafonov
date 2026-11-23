# LGO36 — Fixed-compact actual occupation has a positive negative-Sobolev threshold

21 November 2026 UTC. Author: `/root/direct_proof`.
**New local strengthening of GFO36; independent audit requested.**

GFO's positive parity system can be applied directly to a compactly
localized, time-integrated ACTUAL kinetic law. A complete even-row
commutator is lower order than the stationary Fourier multiplier.
Choosing the common microscopic frequency exponentially large in the
number of shells makes that error smaller than every retained subset
coefficient. This proves a positive obstruction threshold in a fixed
compact, from one fixed smooth initial phase law, without a torus
transport convention or a stationary initial law.

No concentration of the spatial-only occupation, no target
counterexample, and no Hausdorff-dimension conclusion is asserted.

## 1. Structural constants and the exact finite family

Fix `d>=1`, `0<sigma<2`, `0<lambda<Lambda`, an odd integer `B>=3`,
and `0<t0<T`. Fix ONE smooth compactly supported initial probability
f0 on real phase space. Use the GFO constants

    a0=(lambda+Lambda)/2,
    epsilon0=(Lambda-lambda)/2,
    delta=epsilon0/a0 in (0,1),
    n_j=B^(j-1),   j=1,...,N,
    r_j(k)=n_j^sigma q(k/n_j)/(c_sigma |k|^sigma),   k!=0,
    a_*=(delta/2) min_(1<=r<=B/(B-1)) q(r)/(c_sigma r^sigma)>0. (L1)

The integrals q and c_sigma are exactly GFO G3. In particular
`sum_j r_j(k)<=1`. The smooth scalar periodic invariant from GFO
has transformed Fourier sequence c_N^*(k), with

    c_N^*(0)=1,
    c_N^*(k)=(delta/2) sum_j r_j(k)
                       [c_N^*(k+n_j)+c_N^*(k-n_j)],
    c_N^*(k_S)>=a_*^(|S|),
    k_S=sum_(j in S)n_j.                                     (L2)

This is a reference bounded sequence, not the initial or later law
of the actual process below.

For an integer M>=1, define the full d-dimensional row

    K_(N,M)(v,v+w)=k_(N,M)(v,w)|w|^(-d-sigma),

    k_(N,M)(v,w)=a0+epsilon0 sum_(j=1)^N
       1_(1/(M n_j)<=|w_1|<2/(M n_j)) cos(M n_j v_1).           (L3)

The selected slabs in w_1 are disjoint. Thus the full row satisfies
the prescribed lambda,Lambda bounds and is even under w->-w.
All selected perturbations have `|w|>=1/(M n_N)`, so for each
finite N,M they are finite-rate perturbations of additive stable
noise. The real process exists by the same interlacing construction
as CSI and has the literal transport `X'=V`.

Integrating transverse marks gives a fixed constant c_(d,sigma)>0:

    integral_R^(d-1) |(w_1,w_perp)|^(-d-sigma)dw_perp
                        =c_(d,sigma)|w_1|^(-1-sigma).          (L4)

For d=1 use c_(1,sigma)=1. This factor multiplies both parts of the
plane-wave generator and cancels in the normalized recursion below.

## 2. One compact cutoff carries a fixed amount of actual mass

Choose a nonnegative smooth eta supported in `(t0,T)` with
`integral eta=1`. The full stable upper row gives, uniformly in all
N,M, a fixed real phase box containing `(X_t,V_t)` for every t<=T
with probability at least 3/4. Indeed choose a velocity radius by
the true maximal-tail estimate; on that event `X'=V` bounds position
using the common compact initial support.

Choose fixed smooth compact cutoffs, between zero and one, equal to
one on this box, and put `zeta(x,v)=zeta_x(x)zeta_v(v)`. Define the
compactly supported velocity measure

    mu_(N,M)(dv)=E integral eta(t) zeta(X_t,V_t) delta_(V_t)(dv)dt.
                                                                    (L5)

Its total mass m_0 satisfies

    3/4<=m_0<=1.                                            (L6)

The cutoffs and eta do not depend on N or M. Every expectation in L5
uses the actual law with row L3 and the fixed initial f0. No future
gate changes that law. The cutoff is an observable, not a replacement
of any exterior receiving height or jump characteristic.

Write

    m(k)=integral exp(i M k v_1) mu_(N,M)(dv),     k in Z.      (L7)

The different m_0 for different rows is retained explicitly.

## 3. The complete original-row cutoff commutator is lower order

For any real xi and any source phase, let

    R_xi=L_k[zeta exp(i xi v_1)]
                         -zeta L_k[exp(i xi v_1)].            (L8)

Its exact paired form, after factoring exp(i xi v_1), is

    (1/2) integral k(v,w) { cos(xi w_1)
                 [zeta(x,v+w)+zeta(x,v-w)-2zeta(x,v)]
       + i sin(xi w_1)[zeta(x,v+w)-zeta(x,v-w)] }
                                      |w|^(-d-sigma)dw.       (L9)

Every mark is present, including |w|>1. Increment evenness is the
only coefficient regularity used. Smoothness of zeta gives

    |delta_w^2 zeta|<=C min(|w|^2,1),
    |zeta(v+w)-zeta(v-w)|<=C min(|w|,1).

Consequently, uniformly in N,M and the source phase,

    |R_xi|<=C *
       { 1,                         0<sigma<1,
         1+log(2+|xi|),              sigma=1,
         1+|xi|^(sigma-1),           1<sigma<2. }             (L10)

For completeness the only nonconstant radial integral is

    integral_0^1 min(|xi|r,1) r^(-sigma) dr.

Splitting at r=1/|xi| gives L10; the second-difference term and all
large marks have a uniform finite integral. There is no derivative
of the source coefficient, no mark-channel deletion, and no estimate
on an adjoint density in this calculation.

## 4. The actual compact occupation obeys an approximate positive system

Apply the actual martingale identity to
`eta(t) zeta(x,v) exp(i M k v_1)`. Eta vanishes at both temporal
endpoints. For k!=0, the plane-wave part is exactly the GFO Fourier
multiplier, with the common factor c_(d,sigma)M^sigma. The other terms
are the full commutator L8, `eta v.grad_x zeta`, and `eta' zeta`.
The last two are uniformly bounded, because the velocity support
of zeta is fixed. Thus

    m(k)=-(delta/2) sum_j r_j(k)[m(k+n_j)+m(k-n_j)]+e(k),       (L11)

where, for the convenient fixed exponent

    kappa=min(sigma,1)/2>0,

one has

    sup_(k!=0)|e(k)|<=C M^(-kappa).                         (L12)

The denominator is
`a0 c_(d,sigma)c_sigma M^sigma |k|^sigma`. L10 proves L12 for
|Mk|>=1, including sigma=1. The constant depends on the fixed
cutoffs, eta and structural tuple, but not on N,M or k.

Transform by odd parity, `c(k)=(-1)^k m(k)`, and subtract
`m_0 c_N^*(k)`. Both sequences have the same zero coordinate m_0.
The linear part has l-infinity norm at most delta. Therefore

    sup_k |c(k)-m_0 c_N^*(k)|
                           <=C M^(-kappa)/(1-delta).          (L13)

This is a bounded-sequence contraction estimate, not an assumption
that the localized actual Fourier sequence itself is positive.

## 5. A fixed positive local Sobolev threshold

Choose M=M_N to be an odd power of B large enough that

    C M_N^(-kappa)/(1-delta)<=(3/16)a_*^N.                    (L14)

For example, with one fixed D>=1 sufficiently large, take

    L_N=ceil[(N log(1/a_*)+log D)/(kappa log B)],
    M_N=B^(L_N).                                           (L15)

Then M_N is at most a structural constant times `a_*^(-N/kappa)`.
Combining L2, L6, and L13 gives for every subset S

    |m(k_S)|>= (3/8)a_*^(|S|).                              (L16)

There are 2^N distinct such modes and their physical frequencies
are at most M_N B^N.

The measure mu_N:=mu_(N,M_N) has support in the SAME fixed compact
velocity box for every N. Take an integer J large enough that this
box lies strictly inside the torus cube of side 2*pi*J. At Fourier
indices `(J M_N k_S,0,...,0)` of that torus, its Fourier coefficients
are precisely those in L16. Hence

    ||mu_N||_(H^{-s}(T_J^d))^2
        >=C (M_N B^N)^(-2s)(1+a_*^2)^N.                      (L17)

This torus is only an auxiliary Fourier chart for one compactly
supported measure. The physical process remains on real phase space.

Compact-support Fourier sampling gives the uniform comparison

    ||mu_N||_(H^{-s}(T_J^d))<=C_(s,J,zeta_v)
                                      ||mu_N||_(H^{-s}(R^d)). (L18)

One direct proof takes a smooth compact chi equal to one on the
common support. Then `muhat=chihat*muhat`, up to the Fourier
normalization. Rapid decay of chihat and the elementary polynomial
weight comparison bound the weighted sample at each lattice point
by convolution against `(1+|xi|)^(-s)|muhat(xi)|`. Cauchy--Schwarz
and summation of the rapidly decaying lattice kernel give a bounded
map from weighted L2(R^d) to weighted l2(J^{-1}Z^d). Approximation
handles distributions; if the right norm is infinite the inequality
is automatic. This avoids inferring an integral lower bound from
isolated Fourier values without a support hypothesis.

Define the positive structural number

    s_loc = log(1+a_*^2)
                 / [2(log B+kappa^(-1)log(1/a_*))].            (L19)

For every fixed `0<s<s_loc`, L15--L18 show

    ||mu_N||_(H^{-s}(R^d)) ->infinity.                       (L20)

The exponential rate in the squared lower bound is at least

    log(1+a_*^2)-2s[log B+kappa^(-1)log(1/a_*)]>0.

All microscopic frequency choices are explicit in terms of N and a
single constant D. No qualitative two-scale limit or reset-mixing
estimate is used in this local result.

Uniform `B_{2,infinity}^{-s}` bounds also fail for the strict range
L19. A uniform bound at s would imply a uniform H^{-(s+eta)} bound
for every eta>0; choose s+eta<s_loc and use L20. The assertion is
again in the L2-based scale, not B_{1,infinity}^{-s}.

## 6. Consequence for local actual kinetic averaging inputs

For each finite N the actual law from f0 has a phase density
rho_N(t,x,v). Finite-rate perturbation of the additive kinetic stable
evolution preserves L2 on each finite horizon, with a constant that
may depend on N. Thus the individual compact norms below are finite.

Since

    mu_N(v)=integral eta(t) zeta_x(x) zeta_v(v)
                                      rho_N(t,x,v) dx dt,

Hilbert-space Cauchy--Schwarz gives

    ||mu_N||_(H^{-s}_v)
       <=||eta zeta_x||_(L2_(t,x))
          [integral_(supp eta x supp zeta_x)
               ||zeta_v rho_N(t,x,.)||_(H^{-s}_v)^2 dx dt]^(1/2).
                                                                    (L21)

Accordingly the bracket in L21 is unbounded along this fixed-smooth-
start family for each s<s_loc. This is a fixed compact spacetime and
velocity obstruction to a uniform L2-based negative-velocity input,
with the physical source coefficient and all receiving tails unchanged.

For s sufficiently small that `d-2s>0`, the positive Riesz kernel of
order d-2s gives the corresponding high-order compact energy
obstruction by its Fourier identity. This remains consistent with
the inherited uniform positive Riesz energies at much smaller
structural orders. No statement of total failure of positive energy
is intended.

L20--L21 do not rule out a spatial averaging estimate at a larger
specified velocity loss, at a different integrability exponent, or
with an additional native-height or source constraint. In particular
the present family carries no native immutable two-colour field.

## Exact dependencies and new content

* GFO36, `direct_odd_geometric_frequency_negative_sobolev_obstruction.md`,
  `4bc2d6c0d313a9735507cfd9630ac6cb69b899d1`, supplies only L1--L2's
  exact positive reference sequence and the admissible finite family.
* Its independent audit,
  `../audits/particle_audit_odd_geometric_frequency_obstruction.md`,
  `dcb68a2a6f425c2bf5f757e07dfad4da25ab370e`.
* IM, `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, and CSI,
  `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`, provide the finite-rate
  real-law construction and structural maximal tails checked in GFO.

The complete localized commutator, approximate positive recursion,
exponential common frequency choice, compact sampling, and actual
spacetime consequence are new here and need their own independent
audit. GFO's earlier review is not being extended by attribution.
