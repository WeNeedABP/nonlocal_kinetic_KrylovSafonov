# GFO36 — Odd geometric shells rule out arbitrarily small L2-based velocity losses

21 November 2026 UTC. Author: `/root/direct_proof`.
**New exact auxiliary obstruction; independent audit requested.**

The previously audited IM2/CSI construction uses qualitative frequency
separation and does not quantify negative Sobolev regularity. Here one
fixed odd geometric frequency list gives an elementary positive Fourier
system. It proves failure of uniform H^{-s} and B_{2,infinity}^{-s}
bounds for a fixed positive range of small s. A separate scaling and
Fourier-thickness argument transfers a weaker positive range to literal
real-velocity laws from one fixed smooth compact initial distribution.

This is an obstruction to a proposed auxiliary velocity-regularity
route. It is not spatial concentration, not a Hausdorff-dimension theorem,
and not a counterexample to backward kinetic Holder regularity.

## 1. An admissible fixed geometric family

Fix `0<sigma<2`, `0<lambda<Lambda`, and any ODD integer `B>=3`.
Set

    a0=(lambda+Lambda)/2,
    epsilon0=(Lambda-lambda)/2,
    delta=epsilon0/a0 in (0,1),
    n_j=B^(j-1),             j=1,2,... .                         (G1)

In scalar real velocity, with source periodic of period 2*pi, use

    k_N(v,w)=a0+epsilon0 sum_(j=1)^N
                    1_(1/n_j<=|w|<2/n_j) cos(n_j v).            (G2)

The shells are disjoint, so `lambda<=k_N<=Lambda`; the row is even
in the increment w. Every jump integral is over real w. The torus is
used only for the periodic velocity projection, not as the physical
velocity space in the later literal kinetic construction.

For each finite N, IM Section 2 constructs a unique smooth invariant
probability pi_N for this circle generator. That construction applies
to ANY finite disjoint integer frequency list; it does not require the
qualitative inductive choices used later in IM2. In particular it
applies to G1. Write its normalized-Haar density as rho_N and

    m_N(k)=integral exp(i k v) pi_N(dv),        k in Z.

Define the positive numbers/functions

    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw,
    q(r)=integral_(1<=|w|<2) (1-cos(r w))|w|^(-1-sigma)dw,
    r_j(k)=n_j^sigma q(k/n_j)/(c_sigma |k|^sigma),   k!=0.       (G3)

All are given by these convergent integrals; no gamma-function
normalization is needed. Since the mark shells are disjoint,

    0<=sum_(j=1)^N r_j(k)<=1                              (G4)

for every nonzero integer k. This simply compares the selected-shell
integral of the nonnegative function `1-cos(k w)` with its full stable
integral.

## 2. Odd parity converts stationarity into a positive contraction

The exact stationary Fourier equation from IM is

    m_N(k)=-(delta/2) sum_j r_j(k)
                              [m_N(k+n_j)+m_N(k-n_j)], k!=0,
    m_N(0)=1.                                                (G5)

Every n_j is odd. Therefore

    c_N(k)=(-1)^k m_N(k)

satisfies

    c_N(k)=(delta/2) sum_j r_j(k)
                              [c_N(k+n_j)+c_N(k-n_j)], k!=0,
    c_N(0)=1.                                                (G6)

Regard the zero coordinate as a fixed boundary value. On bounded
complex sequences on `Z\{0}`, the right side of G6 is an affine
contraction with norm at most delta<1, by G4. Its linear part and its
boundary inhomogeneity are nonnegative real. Starting iteration from
zero therefore shows that its unique bounded fixed point is real
and nonnegative. Since the actual Fourier coefficients already give
a bounded fixed point, this proves

    c_N(k)>=0 for every k.                                   (G7)

Thus no cancellation has been discarded. Equivalently, shifting the
invariant probability by pi gives nonnegative Fourier coefficients.
The same contraction also gives uniqueness of any probability
annihilating the generator on trigonometric polynomials.

## 3. Exponentially many controlled Fourier coefficients

Set

    r_* = min_(1<=r<=B/(B-1)) q(r)/(c_sigma r^sigma)>0,
    a_* = delta r_*/2 in (0,1).                              (G8)

Continuity and strict positivity of q away from zero prove r_*>0.
For a nonempty subset S of {1,...,N}, put

    k_S=sum_(j in S) n_j,       m=|S|.

Let j be its largest digit. Then

    1<=k_S/n_j<=1+sum_(l<j)n_l/n_j < B/(B-1).

Keeping only the nonnegative term `c_N(k_S-n_j)` in G6 gives

    c_N(k_S)>=a_* c_N(k_S-n_j).

Iterating through its digits, and using c_N(0)=1, proves

    |m_N(k_S)|=c_N(k_S)>=a_*^m.                              (G9)

The integers k_S are distinct because base-B digits are zero or one
and B>=3. Also `0<=k_S<=B^N`. Consequently

    sum_(0<=k<=B^N) |m_N(k)|^2 >=(1+a_*^2)^N.               (G10)

No limit in a frequency ratio and no rate of qualitative homogenization
have been used. This is valid for every finite N at the single fixed B.

## 4. Exact stationary negative-regularity threshold

Use the Fourier definition

    ||rho_N||_(H^{-s}(T))^2
             =sum_(k in Z) (1+k^2)^(-s)|m_N(k)|^2.

For s>0, G10 gives

    ||rho_N||_(H^{-s}(T))^2
       >=2^(-s) B^(-2sN)(1+a_*^2)^N.                       (G11)

In particular these norms diverge whenever

    0<s<s_per:=log(1+a_*^2)/(2 log B).                       (G12)

The same strict range rules out a uniform
`B_{2,infinity}^{-s}(T)` bound. Indeed such a bound would imply that
the squared L2 norm of a smooth low-frequency cutoff at radius R is
at most `C_s R^(2s)` for R>=2. Choose a cutoff equal to one on
`|k|<=B^N`; G10 contradicts that estimate under G12.

This is specifically the L2-based negative-regularity scale. It does
not contradict a `B_{1,infinity}^{-s}` bound for finite measures;
those are much weaker and do not furnish the same averaging input.

For `0<s<1/2`, the Fourier weight in G11 is equivalent, at high
frequencies, to the scalar Riesz energy of order `1-2s`, with a
bounded low-frequency correction. Thus the family has unbounded
Riesz energy for the corresponding orders near one. This does NOT
rule out uniformly bounded positive Riesz energies of smaller order.

## 5. A nested stationary limit, with no dimension overclaim

The infinite row k_infinity is well-defined pointwise because at most
one selected shell contains any fixed nonzero w. It has the same
bounds and increment symmetry. For every smooth periodic test phi,
paired second differences give

    ||(L_infinity-L_N)phi||_infinity
       <=C ||phi''||_infinity sum_(j>N)n_j^(sigma-2)
       <=C_B ||phi''||_infinity B^((sigma-2)N).                (G13)

The full generator of a smooth test is therefore continuous in its
source variable, being a uniform limit of the finite generators.
Any weak subsequential limit pi of pi_N annihilates L_infinity on
smooth periodic tests. The infinite version of the contraction G6
has norm at most delta, so this probability is unique and the entire
sequence converges weakly to it.

For any fixed finite subset S, pass G9 to that limit. In particular

    |pihat(B^j)|>=a_* for every j>=0.                         (G14)

The Riemann--Lebesgue lemma implies that pi is not absolutely
continuous. G11 also proves that pi has infinite H^{-s} norm under
G12. These conclusions do not establish that pi is purely singular,
or that its Hausdorff dimension is below one. Infinite high-order
Riesz energy and nondecaying Fourier coefficients do not imply either
of those stronger claims.

Only the stationary probability identity is used here. If an actual
stationary martingale law for the infinite row is desired, it may be
obtained by a separate compactness passage from the stationary finite
laws using G13 and the uniform stable characteristics. No assertion
of pathwise uniqueness for that infinite-row law is needed for G11
or for the finite-N real construction below.

## 6. Fixed smooth real initial data: a quantitative global H^{-s} failure

We now work in real velocity and retain literal kinetic transport.
Fix dimension d>=1, a time buffer `0<t0<T`, and ONE smooth compactly
supported initial phase probability f0 on `R^(2d)`.

For d=1 use the rows G2 with a velocity period scale ell_N. For d>1
use the exact coordinate lift from CSI:

    K_N(v,v+w)=k_N(v_1/ell_N,w_1/ell_N)|w|^(-d-sigma).          (G15)

The coefficient bounds are still lambda,Lambda. Its first-coordinate
velocity projection is the scalar generator sped up by a fixed
positive factor c_(d,sigma), from integrating out transverse marks.
All finite-N real laws exist by the inherited finite-shell interlacing
construction and preserve the common smooth initial density.

The circle projection has a uniform destination-reset channel at
rate `gamma_d ell_N^(-sigma)`, where gamma_d>0 is independent of N.
The finite-N reset coupling therefore gives, in sup-event TV,

    sup_(t>=t0) TV(Law(V_(t,1)/ell_N mod 2*pi),pi_N)
                      <=exp(-gamma_d ell_N^(-sigma)t0).       (G16)

Choose ell_N, for all sufficiently large N, by

    gamma_d ell_N^(-sigma)t0=N log(2/a_*)+log 4.               (G17)

Thus ell_N is comparable to N^(-1/sigma), with structural constants.
The row scaling does not alter lambda or Lambda. A characteristic
function differs by at most twice sup-event TV, so G9 and G16 imply,
uniformly for t0<=t<=T and every subset S,

    |E exp(i k_S V_(t,1)/ell_N)| >=a_*^(|S|)/2.               (G18)

The extra 2 in G17 ensures that this holds simultaneously even for
the smallest lower bound a_*^N. It is not merely a fixed TV accuracy
used to infer exponentially small Fourier coefficients.

Choose any `0<beta0<min(sigma,1)`. The full original stable upper row
and the fixed compact initial support give

    sup_(N,t<=T) E|V_t|^beta0 <=C.                            (G19)

This follows by the usual split into large marks and the compensated
small-jump martingale, then integration of the maximal tail. It is
uniform in ell_N and in every frequency. Hence, for the Fourier
transform of the actual d-dimensional velocity probability nu_(N,t),

    |nuhat_(N,t)(xi)-nuhat_(N,t)(eta)|
                              <=C |xi-eta|^beta0.             (G20)

At the frequency centers `xi_S=(k_S/ell_N,0,...,0)`, G18 holds.
By G20 it continues to hold, with constant 1/4 in place of 1/2, on
balls of radius

    r_S=c a_*^(|S|/beta0),                                  (G21)

where c>0 is fixed sufficiently small, say at most 1/4. For large N
these balls are pairwise disjoint: their centers are separated by at
least 1/ell_N>=1. Their volumes are a constant times
`a_*^(d|S|/beta0)`.

Consequently the GLOBAL real velocity Sobolev norm satisfies

    ||nu_(N,t)||_(H^{-s}(R^d))^2
      >=C ell_N^(2s) B^(-2sN)
                       (1+a_*^(2+d/beta0))^N,                (G22)

uniformly for t0<=t<=T. Fourier normalization constants are absorbed
in C. To verify the weight, every ball center has magnitude at most
B^N/ell_N and its radius is at most 1/4, so
`(1+|xi|^2)^(-s)>=C ell_N^(2s) B^(-2sN)` throughout all of them.

Since ell_N^(2s) decays only polynomially in N, G22 diverges for

    0<s<s_real:=log(1+a_*^(2+d/beta0))/(2 log B).               (G23)

The integrated squared norms on [t0,T] diverge as well. Smooth
finite-N densities have finite individual L2 norms by the finite-rate
perturbation construction, so the conclusion is a failure of a
uniform bound, not an undefined norm convention.

The same positive range rules out uniform global
`B_{2,infinity}^{-s}(R^d)` bounds. For instance, a uniform bound at s
would imply a uniform H^{-(s+eta)} bound for every eta>0; choose
s+eta<s_real and use G22. Equivalently use the low-frequency ball
sum in the proof of G22 directly.

The position is always the true real process

    X_t=X_0+integral_0^t V_r dr.

No velocity torus is inserted into this identity. We make no claim
that G22 localizes into a fixed compact velocity box with the same
threshold: its proof is a global Fourier argument, and mere tail
probability control would not justify that additional claim. It also
does not assert concentration of the spatial-only occupation.

## 7. What remains open for velocity averaging

This result closes the particular possibility that the unrestricted
actual row class might have uniform arbitrarily small L2-based negative
velocity losses. At every strict contrast there is a positive forbidden
range G23 even from one fixed smooth real initial law.

It leaves three genuinely different questions:

* Uniform Riesz energy of some small structural positive order remains
  compatible with all the bounds above; the archived terminal
  concentration estimate supplies such exponents.
* A spatial averaging estimate with a specified larger velocity loss,
  a different integrability scale, or an additional actual-source
  weight is not contradicted by G22.
* Neither a fixed-compact localized version of G22 nor a quantitative
  Hausdorff-dimension deficit is proved here.

The precise new ingredient is odd parity in the exact invariant Fourier
system. The source coefficients remain smooth for each finite N, and
the same fixed ellipticity tuple is used throughout.

## Exact inherited sources checked

* `research/legacy-root/notes/undated/invariant_measure_probe.md`,
  `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`: finite-list construction,
  stationary Fourier equation, and uniform reset component. Its
  qualitative IM2 frequency choices are not used in G1--G14.
* `research/2026-11-03-window/alternative_common_start_phase_density_obstruction.md`,
  `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`: the literal real-law lift,
  full-dimensional projected row, reset coupling, and uniform tails.

Both full sources were read again before this derivation. Their earlier
audits are not being relabeled as audits of the present new parity and
negative-regularity argument.
