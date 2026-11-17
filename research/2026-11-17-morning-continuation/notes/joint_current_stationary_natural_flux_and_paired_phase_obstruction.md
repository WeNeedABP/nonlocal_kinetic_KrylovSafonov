# Stationary natural flux excludes the literal paired-phase Riesz cascade

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: SFM27, version 1.
Status: complete auxiliary candidate, independent reconstruction requested.
The exact finite Fourier test below rules out one proposed stationary
paired-phase product. It does not rule out general phase corrections or
resolve the nonstationary spatial-color graph in CWG.

## 1. Scope: scalar position, full real velocity, full natural row

Let `x` be the scalar torus of period `2pi`, let `v` lie in `R^D`, and fix
a unit vector e. Put `r=e.v` and use the genuine transport `x'=r`. Velocity
is NOT periodized and the transport is not replaced by a periodic velocity
function. Let

    g(v)=c <v>^(-D-sigma),       0<sigma<2,
    eta(v)=g(v)^2/integral g^2,
    q(t,x,v,w)=q(t,x,v,-w),      lambda<=q<=Lambda.

The full natural velocity generator is

    L_q^g f(v)=(1/[2g(v)]) integral q(t,x,v,w)
      {g(v+w)[f(v+w)-f(v)]
                    +g(v-w)[f(v-w)-f(v)]}|w|^(-D-sigma)dw.  (SFM1)

This paired formula includes the canonical drift and every receiving tail.
It equals `g^(-1)L_q(gf)-f g^(-1)L_qg`. We do not declare the transformed
row itself increment even, nor discard its nonsymmetric first moment.

Suppose a probability `mu(dx,dv)` is the constant one-time phase measure
in a forward solution on a positive physical-time interval for
`r partial_x+L_q^g`. The row may depend on time. The forward equation with
compact velocity tests is sufficient; no Markov uniqueness, phase density,
or unweighted velocity moment is required below. Stationarity refers to
this phase measure, not to the coefficients or an unrevealed environment.

## 2. A bounded full-row test gives the exact Fourier constraint

Set

    f(v)=r/(1+r^2),        h(v)=r f(v)=r^2/(1+r^2).

There is a finite `C0=C0(D,sigma,Lambda)` such that

    sup_(t,x,v) |L_q^g f(v)|<=C0.                          (SFM2)

Here and below g has the fixed normalization and shape in Section 1;
normalization cancels from its ratios. To verify all tails, first note that
`|grad log g|+|D^2 log g|` is bounded. On `|w|<=1`, write each ratio as
`1+[g(v+-w)/g(v)-1]`. The centered f difference costs
`||D^2 f|| |w|^2`; each remaining product costs
`C ||Df|| |w|^2`. The paired q is legitimate because its ORIGINAL
increment coefficient is even. Integration gives a fixed multiple of
`integral_0^1 s^(1-sigma)ds`.

For the whole large-mark region,

    sup_v integral_(|w|>1) [g(v+w)/g(v)]
                                   |w|^(-D-sigma)dw < infinity. (SFM3)

For `|v|<=2` this follows from a positive lower bound for g(v) and the
integrability of g. For `|v|>2`, split at `|w|=|v|/2`. On the inner
region the ratio is bounded; on the outer region the kernel is at most
`C <v>^(-D-sigma)`, canceling the reciprocal g(v), and `integral g(v+w)dw`
is finite. Boundedness of f pays both receiving differences. This proves
SFM2 without a velocity cutoff or a missing exit/receiver term.

Define the positive spatial measure

    E(dx)=integral h(v) mu(dx,dv).                         (SFM4)

Integrate the stationary forward identity over any fixed physical-time
interval of length H, divide by H, and test with `psi(x)f(v)`. Since `rf=h`
is bounded, no first moment is needed. Compact velocity cutoffs may be
removed: their C2 norms remain bounded, their transport factors are bounded
by one, SFM2's proof gives a common generator bound, and the pointwise
paired integrals converge by domination. Consequently

    partial_x E = B,
    B(dx)=(1/H) integral_0^H integral L_q(t,x,v)^g f(v)
                                                    mu(dx,dv)dt,
    ||B||_TV<=C0.                                        (SFM5)

Signs: stationarity says `integral psi' dE+integral psi dB=0`, which is
exactly SFM5. For `hat E(n)=integral exp(-inx) E(dx)`,

    i n hat E(n)=hat B(n),       |n hat E(n)|<=C0.         (SFM6)

This holds for every integer n, every allowable time-dependent row, and
any stationary forward probability in the stated scope. It is the finite
Fourier test used below. The row bound cannot acquire a frequency-dependent
constant because SFM2 uses one fixed bounded test f.

## 3. A qualitative native stationary density consequence

For completeness, SFM5 implies that E has a BV density on the circle.
Indeed, periodic mollifications E_delta have derivative L1 norm at most
C0, have mass at most one, and hence have L-infinity norm at most
`(2pi)^(-1)+C0`. Weak-star compactness identifies a bounded BV density.
Thus

    E(A)<=C1 |A| for every Borel spatial set A.           (SFM7)

Also, every stationary measure in Section 1 satisfies

    mu{e.V=0}=0.                                         (SFM8)

Here is a direct proof for the full natural generator at every sigma.
Take a smooth `0<=chi<=1`, equal to one near zero and supported in
`[-1,1]`, and put `chi_delta(v)=chi(r/delta)`. The same paired estimate,
now splitting marks at delta, gives

    sup_(t,x,v) delta^sigma |L_q^g chi_delta(v)|<=C.       (SFM9)

On marks at most delta, the bounded local g ratio/score and the derivatives
of chi_delta give `C(delta^(-2)+delta^(-1))|w|^2`; on marks between delta
and one use bounded receiving differences and local g ratios; beyond one
use SFM3. This proves SFM9 uniformly for `0<delta<=1`.

For fixed v with r nonzero, once `delta<|r|/2` the departure value and its
derivatives vanish. Its receiving support is confined to
`|r+e.w|<=delta`, away from w=0. Dominated convergence in that finite
receiving integral therefore gives

    delta^sigma L_q^g chi_delta(v) ->0                   (SFM10)

uniformly over allowed q (in the sense of the common positive upper
integral tending to zero). If r=0, all receiving differences are
nonpositive. Restricting to a fixed cone with `2delta<|e.w|<3delta` and
`|w|<4delta` gives, for small delta, the uniform negative bound

    delta^sigma L_q^g chi_delta(v)<=-c_lambda<0.          (SFM11)

The ratio of g at such nearby points has a uniform lower bound, even at
large v. The cone has positive angular volume in every D.

The stationary identity for chi_delta has no transport term. After
multiplication by delta^sigma, SFM9--11 and dominated convergence away
from r=0 show that its zero integral is at most
`-c_lambda mu{r=0}+o(1)`. This proves SFM8. The argument uses the paired
natural operator directly; it does not treat its canonical drift as an
extra arbitrary bounded drift below order one.

If A is Lebesgue null, SFM7 says `integral_(A x R^D) h dmu=0`. Since h
is strictly positive unless r=0, all mass over A must have r=0; SFM8 then
implies `mu_X(A)=0`. Therefore

    mu_X << dx.                                          (SFM12)

This is a scalar stationary natural-row statement. For several torus
position coordinates it also applies to any lattice scalar projection,
after integrating the other coordinates, whenever the literal transport
along that projection is e.V. It does NOT prove joint spatial absolute
continuity in multiple coordinates. For a nonstationary phase law the
missing term is the time derivative of the f-weighted moment; SFM5--6
cannot then be used unchanged.

## 4. The exact paired-phase ansatz and its Fourier coefficient

Fix `0<a<1`, integers `k_j>=1`, and arbitrary real velocity frequencies
`ell_j`. Assume strong spatial dissociation

    k_j > 2 sum_(i<j) k_i,       j>=2.                    (SFM13)

On Haar probability `dx/(2pi)` times the fixed full velocity receiver eta,
consider the explicitly positive finite product

    dmu_N=(1/Z_N) eta(v)dv dx/(2pi)
      product_(j=1)^N [1+a cos(k_j x+ell_j r)]
                       [1+a cos(k_j x-ell_j r)].          (SFM14)

No invariance is presumed. We ask whether some admissible original even
row q_N could make THIS finite density stationary under SFM1.

Put `b=a^2/2`, so `0<b<1/2`, and expand one factor pair:

    1+2a cos(k_j x) cos(ell_j r)
                         +b cos(2k_j x)+b cos(2ell_j r).  (SFM15)

Its spatial frequencies are `0,+-k_j,+-2k_j`. The zero coefficient is

    A_j(r)=1+b cos(2ell_j r),     1-b<=A_j<=1+b,

and the `+2k_j` coefficient is the positive constant `b/2`.
By SFM13, any zero sum of the available signed spatial frequencies has
all its coefficients zero: at the largest nonzero index, k_j exceeds
the total possible lower-frequency contribution. Similarly the only
representation of `2k_N` has coefficient 2 at N and zero at all lower
indices. Hence the following identities are EXACT:

    Z_N=integral eta(v) product_(j<=N) A_j(r)dv,

    hat E_N(2k_N)=[b/(2Z_N)]
                    integral h(v)eta(v) product_(j<N) A_j(r)dv. (SFM16)

There is no asymptotic orthogonality, phase-density assumption, or
uncomputed Galerkin remainder. Let

    m_h=integral h(v)eta(v)dv>0,
    R_a=(1-b)/(1+b)>1/3.

Positivity in SFM16 gives

    hat E_N(2k_N)>= [b m_h/(2(1+b))] R_a^(N-1).       (SFM17)

Because the k_j are positive integers, SFM13 also gives
`k_N>=3^(N-1)`. One way to see this is to put
`S_j=sum_(i<=j)k_i`; then `S_j>=3S_(j-1)+1`, starting with `S_1>=1`,
which implies `k_N>=2S_(N-1)+1>=3^(N-1)`.

Combining SFM6 and SFM17, stationarity of mu_N would require

    C0 >= 2k_N hat E_N(2k_N)
        >= [b m_h/(1+b)] [3R_a]^(N-1).               (SFM18)

Since `3R_a>1`, this fails for all sufficiently large N with the SAME
ellipticity tuple and the SAME fixed amplitude a. In particular even
allowing q_N to depend on every phase and on the mark cannot repair this
literal paired product. The obstruction is already a single bounded
velocity moment of its stationary forward equation.

For one pair N=1 with arbitrary frequency k, the sharper direct condition
is `C0>=b m_h k/(1+b)`. Thus fixed-amplitude opposite phases cannot be
inserted at arbitrarily large spatial frequency even before a cascade.
The velocity frequencies ell_j, and any proposed balance
`ell_j^sigma approximately k_j`, do not enter or weaken this constraint.

## 5. Variable amplitudes bounded away from one

Let the jth pair in SFM14 instead have amplitude a_j with
`0<a_j<=a_*<1`, and write `b_j=a_j^2/2`, `b_*=a_*^2/2<1/2`,
`R_*=(1-b_*)/(1+b_*)>1/3`. The exact coefficient argument yields

    2k_N hat E_N(2k_N)
      >= [b_N m_h k_N/(1+b_N)]
                              product_(j<N) [(1-b_j)/(1+b_j)]
      >= [b_N m_h/(1+b_*)] [3R_*]^(N-1).             (SFM19)

If EVERY prefix mu_N were stationary for some row with the same fixed
bounds, SFM6 would therefore force

    b_N <= [C0(1+b_*)/m_h] [3R_*]^(-(N-1)).           (SFM20)

The amplitudes a_N then have a summable geometric majorant. The original
positive phase products converge uniformly and remain bounded above and
below by positive constants, because `sum a_N<infinity` and `a_N<=a_*<1`.
Their normalized laws cannot tend to a singular Riesz limit. This conclusion
only concerns the literal paired product and uniform amplitude bound stated
here; it does not classify arbitrary stationary solutions.

## 6. Provenance and remaining scope

The following inherited sources were read in full before this test:

- SOA, `../../2026-10-30-window/scalar_stationary_kinetic_ou_spatial_ac.md`,
  `d7392f7d01a3cdf5a0d9f9b6396c949cddb9a65f`.
- QSP, `../../2026-10-30-window/cutoff_stationary_ou_spatial_krylov.md`,
  `016d604d7cc1aef8288c425f35e3f171df9f37d9`.
- SAE, `../../2026-10-30-window/scalar_stationary_spatial_equivalence_and_tags.md`,
  `21b006a66e56446b271a1c868f7e213fa2f086e4`.
- Planar stationary Holder theorem in arbitrary velocity dimension,
  `../../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
  `ca515cb48068f2035f7e33d02cae35c98bcd2384`.
- PGE26, `../../2026-11-16-evening-continuation/notes/fourier_product_group_exact_stationary_entropy_benchmark.md`,
  `ec5a78a77cc9704bf92bef2fcf3d60bcb60d16f6`.
- SSC26 review of the genuine nonkinetic shell law,
  `../../2026-11-16-evening-continuation/audits/fourier_review_stationary_shell_path_closure_and_entropy_scope.md`,
  `5bc391e6cee4e8eeaf019791f1f44183c1261e77`.

QSP already uses a bounded positive stationary flux and obtains a stronger
quantitative scalar density estimate for its original kinetic OU class.
SFM2--12 give the explicit full-natural-row stationary interface, without
asserting a new general normal-current theorem. SFM16--20 are the concrete
new finite paired-phase calculation. PGE's geometry has no spatial transport;
the shell singular law concerns velocity or an outgoing kinetic coordinate.
Neither supplies the missing stationary phase moment balance in SFM6.

A construction using additional non-product phase terms might arrange the
required cancellation or concentrate a phase-dependent velocity conditional.
It would have to satisfy SFM6 and SFM12, and it cannot use a scalar stationary
singular marginal. A multi-position or genuinely time-dependent construction
is outside this probe. No resolution or refutation of the exact target is
claimed.
