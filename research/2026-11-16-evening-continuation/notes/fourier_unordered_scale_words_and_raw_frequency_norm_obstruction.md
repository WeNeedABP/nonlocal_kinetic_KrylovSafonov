# Unordered physical scales and the norm a resummation must retain

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Abbreviation: UWO26, version 1.
Status: two explicit finite-family calibrations; independent review requested.

The setting is the SAME outgoing-phase Fourier-measure proper class as
TCS26/ACF26. These facts do not refute a weighted spacetime-resonance
resummation, and are not target counterexamples. They exclude two
specific shortcuts: imposing monotone physical-scale visits and using
an unweighted finite-Lp velocity-frequency norm.

## 1. Any prescribed permutation of physical scales has a substantial word

Fix d=1, 0<sigma<2, a0>0, 0<kappa<a0, and
1/(1+sigma)<gamma<1. Put N=5^L,

    k_read=N^{1/(1+sigma)}, a_N=N^{-sigma/(1+sigma)}.

Choose ANY m distinct scales from
{5^j: ceil(gamma L)<=j<=L-1}, in ANY prescribed order
k_1,...,k_m. Put k_{m+1}=0, t0=3/4, and d0=1/10. Define

    zeta_read=N t0-k_1,
    zeta_l=k_{l+1}-k_l, 1<=l<=m,
    B_read={1/k_read<|w|<2/k_read},
    B_l={1/k_l<|w|<2/k_l}.

For large L the bands are pairwise disjoint. Use the ONE full row

    q_N(t,x,v,w)=a0-kappa[
       1_{B_read}(w)cos(Nx+(zeta_read-tN)v)
          +sum_{l=1}^m 1_{B_l}(w)cos(zeta_l v)].           (UWO1)

Its fixed bounds are a0-kappa and a0+kappa. Every other mark retains
a0. All phase functions are smooth, mark dependence is even, and the
finite mark union has finite intensity. Thus the genuine full-row
interlacing law exists. Start X uniformly on T_x and V from the full
Cauchy probability, so the initial characteristic function is
1_{n=0}exp(-|eta|), nonnegative at every frequency.

Consider the selected backward word: read sign -1, followed by all
m velocity modes with sign +1 in the prescribed order. On

    t in [t0,t0+d0/N], xi=N(t-t0) in [0,d0],

the first interaction makes the spatial frequency zero and the
velocity frequency k_1+xi. Immediately before the lth velocity
interaction it is EXACTLY k_l+xi; afterward it is k_{l+1}+xi.
The final initial-velocity factor is exp(-xi).

Restrict the TRUE waiting ages to

    a_N<=tau1<=2a_N,
    k_l^{-sigma}<=tau_{l+1}-tau_l<=2k_l^{-sigma}.

This is a rectangle in the gap variables with Jacobian one. Its
total age is at most 2a_N+2m N^{-gamma sigma}, which tends to zero
uniformly over m<=L. Hence for large N it lies inside the actual
ordered-age simplex at every time in the displayed window.

By stable scaling, the read symbol is at least c_read k_read^sigma
and each write symbol is at least c_write k_l^sigma, with positive
structural constants. Each symbol cancels its own waiting-interval
length. The complete baseline action is at most C0+C1m: before the
read it is bounded by 2^{1+sigma}/(1+sigma), each write interval
costs at most 2(1+d0)^sigma, and the final free interval costs at
most d0^sigma.

Including the exact 2^{-(m+1)} sign factor and the actual Cauchy
initial factor proves that this SINGLE word contributes at least

    c0 c1^m                                                     (UWO2)

to |R_{m+1}(t;N,0)| throughout the window. Constants are independent
of m,N and the chosen permutation. For q=a0-kappa times the cosines,
all Duhamel terms have the same nonnegative sign because the initial
characteristic function is nonnegative. Thus the actual law also
retains the selected contribution kappa^{m+1}c0c1^m.

This extends LGC's selected-word calculation to arbitrary
frequency/physical-mark mismatch. It does not put ALL permutations
into one fixed row with the same weight; the phase assigned to a
band depends on its prescribed successor. No factorial multiplicity
is claimed.

In particular, significant words need not have monotone physical
scales, and may make arbitrary self-avoiding up/down visits without
revisiting a band. A scale-tree proof cannot simply import the
descending order of LGC's matched-write example.

Also, a uniform bound C^K/K! for EACH word cannot follow from the
time simplex alone: UWO2 contradicts it for large K with N chosen
large enough. This does not refute a factorial arising from a
properly weighted SUM over ordered physical-scale records.

## 2. Exact row contraction of the positive frequency representation

For amplitude kappa=|epsilon| put rho=kappa/a0<1. At observation
time t, use outgoing frequency state (xi,omega) at backward age b,
whose current velocity argument is eta=b xi+omega. An interaction
j adds the signed vector

    (n_j,zeta_j-t n_j)

to this state, while eta follows its true affine free evolution.
The positive off-diagonal rates are kappa A_j(eta)/2 for each sign.
Since sum_j A_j(eta)<=|eta|^sigma, the remaining rate

    a0|eta|^sigma-kappa sum_j A_j(eta)

is nonnegative killing. Thus the complete positive word expansion
is a killed frequency-jump chain with full stable clock a0|eta|^sigma.
This is an auxiliary Fourier representation, not an alteration of
the physical process.

At each event of that stable clock, the chance of an interaction
rather than killing is at most rho. Therefore, even after any
retained frequency history, the probability of at least r further
interactions before killing or the time horizon is at most rho^r.
Explosion before killing has zero probability by this bound.

Consequently the entire positive surviving row mass is at most
one, and its tail over word lengths K>=r is at most rho^r.
The expected number of interactions is at most rho/(1-rho).
These are stronger row-level bounds than summing separate
rho^K bounds with a geometric prefactor.

They do not control a spatial/time COLUMN or a resonance-weighted
Schur norm. Repeated and nonmonotone scale excursions can be
resummed at row level; transferring that contraction to the
appropriate observation-weighted norm is still a mathematical
obligation.

## 3. Raw velocity-frequency Lp fails at every finite p

A candidate Hardy argument must retain more than unweighted
Lebesgue measure in velocity frequency. The following uses the
exact finite-horizon first interaction, including both free faces.

Fix h>0 and take k_j=5^j k0, j=1,...,J, with k0 sufficiently large
depending only on h,a0,sigma. Let B_j={1/k_j<|w|<2/k_j} and use the
velocity-only phases cos(k_j v) on those bands. These are still
finite full-row members of the same proper class.

For a nonnegative test f define the NORMALIZED one-interaction
transfer at zero spatial frequency by

    (T_h f)(eta)=a0 sum_j int_0^h [A_j(eta)/2]
          exp(-a0 c|eta|^sigma)
          sum_{e=+1,-1}
             exp(-a0(h-c)|eta+e k_j|^sigma)
                       f(eta+e k_j) dc.                    (UWO3)

This is the exact first Duhamel coefficient times a0. Its real
amplitude is rho T_h. The outgoing symbol is evaluated BEFORE
the shift, as required by DWG.

Dropping the last exponential and using sum_j A_j<=|eta|^sigma
gives T_h 1<=1. Thus its L-infinity row norm is at most one.

Take f(eta)=exp(-|eta|), the genuine characteristic function of
the same Cauchy velocity source. On each disjoint interval
I_j=k_j+[-d0,d0], the negative sign lands in [-d0,d0]. The final
free exponential and f are bounded below by structural constants.
Stable scaling gives A_j(eta)/|eta|^sigma>=c_sigma there, and

    1-exp(-a0 h|eta|^sigma)>=c_h

after choosing k0 large. Integrating the first true clock in UWO3
therefore gives

    T_h f>=c>0 on every I_j,                              (UWO4)

with c independent of J and the individual high frequencies.
For every finite p>=1,

    ||T_h f||_{Lp(deta)}>=c(2d0 J)^{1/p},
    ||f||_{Lp(deta)}=(2/p)^{1/p}.                          (UWO5)

Its weak-L1 size likewise grows at least cJ. Thus there is NO
uniform finite-Lp or weak-(1,1) bound for this raw transfer as the
number of physical mark bands grows, despite its exact L-infinity
row contraction.

For the negative-amplitude actual row and this nonnegative initial
characteristic function, all words are nonnegative, so the full
actual velocity characteristic function is at least rho T_h f.
This calibration is not merely an arbitrary non-characteristic test.

The obstruction concerns raw velocity frequency. It does not
exclude a mixed spacetime-resonance norm which retains the first
common beta budget, the observed spatial block, and physical-time
averaging. Such a norm, or a weak-type estimate in that norm with
Lp norm approaching the row norm at an endpoint, remains a concrete
constructive resummation route.

## Sources and remaining action

TCS26 v1 094d76e2b37a50ce824fb5d25022ebdc122c27a1 and ACF26 v1
09f827b0385eb485262575435cbbd0ca34382c6c give the exact word and
common-prefix upper interfaces. LGC v1.1
ea1b7936b2d74108e6f540d9ba51bee3b8b55aae supplies the matched
descending-word predecessor, with its proper-class scope intact.
The calculations above are independent explicit extensions.

The next positive obligation is a weighted resonance resolvent
which respects the genuine clock law and common first-age/time
variables. Neither monotone-word ordering nor an unweighted
velocity-frequency Hardy estimate can supply it.
