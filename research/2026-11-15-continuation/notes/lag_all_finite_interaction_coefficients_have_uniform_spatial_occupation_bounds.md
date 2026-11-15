# Every fixed interaction coefficient has a uniform spatial occupation bound

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **FIO**, version 1.
Status: complete fixed-order candidate; independent audit requested.
No bound for the analytic sum in the coefficient amplitude is claimed.

Provenance: /root suggested retaining the finite-horizon affine-clock
factor in FAE. /root/independent_route independently supplied the
bounded-prefix finite-clock envelope and checked the large-prefix
mass/density calculation while this proof was being developed. The
component invariant, its logarithmic-moment iteration, and the complete
fixed-order application below were derived by /root/lag_flux. These
contributions are collaborative; their checks are not an independent
audit of the resulting theorem.

## 1. Exact theorem and the remaining amplitude-sum gap

Retain the complete actual DBI/DWG setting: x in T^d, unwrapped v in
R^d, global X'=V, and the normalized full stable symbol |eta|^sigma,
0<sigma<2. The ONE row is

    q_epsilon(t,x,v,w)=a_0+epsilon sum_j 1_(B_j)(w)
                    cos[n_j.x+(zeta_j-t n_j).v],
    a_0>0, |epsilon|<a_0,

where the finite even mark sets B_j are pairwise disjoint with finite
union intensity, n_j in Z^d and zeta_j in R^d are arbitrary. All other
marks retain the full baseline. In particular there is NO phase/mark
matching assumption, sparse-spectrum condition, or initial density
assumption. Let the initial phase measure have total variation at most M.

Let R_K(t;n,0) be the coefficient of epsilon^K, rather than the Kth
derivative, in the actual spatial characteristic function. For every
fixed integer K>=1, h>0 and dyadic N>=1,

    int_h^(2h) sum_(N<=|n|<2N) |R_K(t;n,0)|^2 dt
       <=C_(d,sigma,a_0,h,K) M^2 (1+log N)^(K-1)/N. (FIO1)

Consequently EVERY fixed Taylor coefficient belongs uniformly to
L2_t H_x^s on a positive-age strip for every s<1/2. The constants may
grow rapidly with K. An explicit finite recursion for them is given
below; no summable growth in K is asserted. In particular FIO1 cannot
be summed in epsilon to recover that whole Sobolev range. LGC gives
an actual full-law obstruction to such a conclusion.

The new step beyond KSU is a common prefix decomposition that survives
arbitrarily large intermediate spatial frequencies. It retains both
arrival mass and arrival-age density, with a separate scalar width
for each component. Mark budgets are attached BEFORE any parameter
supremum, and their sums are bounded uniformly in mark subdivision.

## 2. Exact positive prefix densities

Fix a damping constant c>0, an observed lattice frequency in
D_N={n:N<=|n|<2N}, and observation time t. All times used below lie in
[0,T_*], where T_*=max(1,2h+1). Write

    A_j(eta)=int_(B_j)[1-cos(eta.w)]nu_sigma(dw),
    beta_j(R)=R^(-sigma)int_(B_j)min(R^2|w|^2,1)nu_sigma(dw),
    sum_j A_j(eta)<=|eta|^sigma,  sum_j beta_j(R)<=C_(d,sigma).

For a signed prefix W=((j_1,e_1),...,(j_m,e_m)) put

    S_W=sum e_l n_(j_l), Z_W=sum e_l zeta_(j_l),
    eta_W(u)=u(n+S_W)+Z_W-tS_W.

Let f_W(a;n,t) be its nonnegative DWG arrival density at its last
backward age a, including all earlier holding damping with constant c,
but not yet the final free interval. The first density and the exact
next-prefix recursion are

    f_(j,e)(a)=(1/2)A_j(a n)
                    exp[-c|n|^sigma a^(1+sigma)/(1+sigma)],

    f_(W,j,e)(b)=(1/2)A_j(eta_W(b)) int_0^b
       exp[-c int_a^b |eta_W(u)|^sigma du] f_W(a)da. (FIO2)

They are zero outside 0<a<t. Crucially, eta_W(u) depends on the fixed
prefix and on n,t, but not on its preceding arrival age a. Formula
FIO2 is the actual OUTPUT-symbol orientation. All densities here are
positive expansion weights, not claimed native phase-law densities.

For finite families the exact formula follows from bounded-perturbation
Duhamel calculus. Every decomposition and bound below is positive, so
countable auxiliary shell partitions are justified by Tonelli and
monotone convergence.

## 3. The common component invariant

An arrival component f with fixed current prefix (S,Z) has a budget
(B,ell) if, SIMULTANEOUSLY for every n in D_N and every 0<=t<=T_*,

    f>=0, supp_a f subset [0,t],
    int_0^t f(a;n,t)da<=B,
    esssup_a f(a;n,t)<=B/ell.                    (FIO3)

The numbers B>=0 and 0<ell<=T_* do not depend on n,t. The component
itself may depend arbitrarily on n,t. Its shell restrictions may also
depend on those parameters. Such dependence does not invalidate FIO3.

At each transition we split the literal outgoing density into positive
components and supply a common budget for EACH component. We never
take a parameter supremum after summing uncontrolled branch budgets.

Set L_N=N^(-sigma/(1+sigma)) and R_N=N^(1/(1+sigma)). KSU4 gives a
first-generation decomposition with ell=L_N and

    B_(j,e)<=C beta_j(R_N),       sum_(j,e)B_(j,e)<=C. (FIO4)

The same pointwise first-age envelope bounds both its density and
its integrated mass. Since T_*>=1 and N>=1, ell<=T_* as required.
All descendant widths below are no larger than their parent width,
so ell<=L_N throughout the construction.

## 4. Two exact scalar tools

### 4.1 Finite affine transition probability

For y,H in R^d, r=|y|+|H|^(1/(1+sigma)), and 0<=T<=T_*, FAE1 gives

    int_0^T A_j(y+uH) exp[-c int_0^u|y+sH|^sigma ds]du
        <=C min(1,T_* r^sigma) beta_j(r).         (FIO5)

Both sides are zero if r=0. This bound includes the complete physical
mark set and the exact affine clock; it is not a frozen-frequency
waiting approximation.

Define E_j(r)=min(1,T_* r^sigma)beta_j(r). The dyadic physical-shell
calculation in KSU6 gives two common-envelope bounds:

    sum_j sup_(0<r<=C_* N) E_j(r)<=C(1+log N),
    sum_j sup_(A/C_*<=r<=C_* A) E_j(r)<=C, A>0.  (FIO6)

Here C_* is any fixed positive constant, absorbed in C. To verify the
first assertion, the contribution of a physical shell of reciprocal
radius k is bounded by

    sup_(0<r<=C_*N) min(1,T_*r^sigma)
                       min((r/k)^(2-sigma),(k/r)^sigma).

For k below the fixed scale T_*^(-1/sigma), this is at most T_*k^sigma.
For k above C_*N it is at most (C_*N/k)^(2-sigma). Between them there
are only C(1+log N) dyadic scales. The disjoint shell fractions sum
to at most one before these suprema are taken. The second assertion
has geometric tails on both sides of one fixed-ratio scale interval.

### 4.2 The affine age operator

For lambda(u)=|y+uH|^sigma define

    K_c f(b)=lambda(b)int_0^b exp[-c int_a^b lambda(u)du]f(a)da.

The FAE3 column and row bounds imply, whenever FIO3 holds,

    int_0^t K_c f(b)db<=B/c,
    K_c f(b)<=B/(c c_e ell), c_e=2^(-sigma-2).     (FIO7)

There is also the finite row bound

    K_c f(b)<=(B/ell)T_*lambda(b).

Thus the outgoing marked density satisfies

    g_j(b):=(1/2)[A_j(eta(b))/lambda(b)]K_c f(b)
       <=C(B/ell)E_j(|eta(b)|),                  (FIO8)

with zero values when lambda=0. This supplies the SAME finite-clock
envelope for density that FIO5 supplies for mass. No incoming age/time
independence is used.

## 5. One transition preserves the invariant with controlled log moments

Write

    u_ell=1+log(T_*/ell)>=1.

For each fixed integer m>=0, the outgoing components can be assigned
budgets (B_alpha,ell_alpha), with ell_alpha<=ell, such that

    sum_alpha B_alpha u_(ell_alpha)^m
                          <=C_m B u_ell^(m+1).   (FIO9)

The constants C_m depend only on d,sigma,c,T_* and m. They are
independent of the prefix frequencies, N, mark count and mark cutoff.
The proof has the following exhaustive cases.

### 5.1 Bounded spatial prefix

Suppose |S|<=4N. For n in D_N, |n+S|<=6N. If |Z|<=C_*N for a
sufficiently large structural C_*, then throughout a,b,t in [0,T_*]
both |eta(b)| and the incoming effective radius

    |eta(a)|+|n+S|^(1/(1+sigma))

belong to [0,C'_*N]. Take the common mark budget
e_j=sup_(0<r<=C'_*N)E_j(r). FIO5, integrated against f(a), proves
int g_j<=C B e_j. FIO8 proves ||g_j||_infinity<=C B e_j/ell.
Assign B_(j,e)=C B e_j and ell_(j,e)=ell to both signed children.
FIO6 bounds their total budget by C B(1+log N).

If |Z|>C_*N, increase C_* so that both radii instead lie in a fixed
ratio interval around |Z|. The second bound in FIO6 gives total budget
C B with the same width. These are COMMON e_j for every n,t in the
stated parameter domain, not separately optimized prefix bounds.

Since ell<=L_N and T_*>=1,

    1+log N<=C_sigma u_ell.

Both subcases therefore give FIO9.

### 5.2 Large prefix, distant velocity center

Suppose |S|>4N. Then |n+S| is between |S|/2 and 3|S|/2. If
|Z|>C_*|S| for a sufficiently large constant depending on T_*, both
the instantaneous and effective radii again lie in one fixed-ratio
interval around |Z|. The preceding common-envelope argument assigns
the same width and total budget C B. This gives FIO9.

### 5.3 Large prefix, bounded relative velocity center

It remains that |S|>4N and |Z|<=C_*|S|. Then the instantaneous radius
|eta(b)| is at most C'_*|S| for all n,t,b. Partition its nonzero values
into dyadic shells R<=|eta(b)|<2R. This is a partition of the ACTUAL
outgoing age density; the indicator may depend on n,t. The zero set
has no contribution, since A_j(0)=0.

On such a shell,

    A_j(eta(b))/|eta(b)|^sigma<=C beta_j(R).

FIO7 yields the component density bound C B beta_j(R)/ell and the
component mass bound C B beta_j(R). Independently, the affine map
b -> b(n+S)+Z-tS spends at most C R/|S| units of age in that shell:
project it on the direction n+S and use the enclosing ball of radius 2R.
Multiplying this length by the density bound gives the second mass
bound C B beta_j(R)R/(|S|ell).

Put

    m_R=min(1,R/(|S|ell)),
    B_(j,e,R)=C B beta_j(R)m_R,
    ell_(j,e,R)=ell m_R.                          (FIO10)

With one sufficiently large structural C, these budgets satisfy BOTH
parts of FIO3. The density bound remains valid because B_child/ell_child
=C B beta_j(R)/ell. The mass bound keeps the actual narrow-slab factor.
The signed children have the same estimates; their fixed factor two
is absorbed in C.

For R>=|S|ell, there are at most C[1+log(T_*/ell)] permitted dyadic
shells, since R<=C'_*|S|. Each such shell retains the parent width.
After summing j by the disjoint budget sum_j beta_j(R)<=C, their
weighted total is at most C B u_ell^(m+1).

For R<|S|ell, the m_R decrease geometrically. Index them so that
2^(-r-1)<m_R<=2^(-r), r=0,1,... . Then

    u_(ell_child)=u_ell+log(1/m_R)
                      <=u_ell+(r+1)log 2.

Their weighted sum is at most

    C B sum_(r>=0)2^(-r)[u_ell+(r+1)log 2]^m
       <=C B D_m u_ell^m,
    D_m=sum_(r>=0)2^(-r)[1+(r+1)log 2]^m<infinity. (FIO11)

This is an explicit admissible dependence on m. It proves FIO9 in the
last case and completes the transition invariant. Arbitrarily small
shells are summed, not deleted. Arbitrarily large phase shifts have
disappeared from the budget constants.

## 6. Common budgets at every fixed prefix length

Construct the preceding positive component decomposition separately
for each literal prefix, then concatenate the decompositions. Let
M_(j,m) be the sum of B_alpha u_(ell_alpha)^m over all components after
j interactions. FIO9 gives the exact bound

    M_(j+1,m)<=C_m M_(j,m+1).

The first-generation bound FIO4 has

    M_(1,m)<=C [1+log(T_*/L_N)]^m.

Consequently, for each fixed j>=1,

    M_(j,0)<=C [prod_(r=0)^(j-2) C_r]
                     [1+log(T_*/L_N)]^(j-1)
             <=C_j(1+log N)^(j-1).               (FIO12)

An empty product is one. One may take C_r=C_*[1+D_r] with D_r from
FIO11, enlarged by the fixed constants of the first two cases. This
specifies a finite recursion for the order constants. It is not a
geometric or factorial-denominator estimate.

The budgets are all common in n,t before any lattice/time summation.
Identical-phase mark subdivision changes the decomposition but does
not change these estimates: every sum over physical mark children
uses either a disjoint beta budget or its common finite-clock envelope.
There is no raw sum of pth powers of arbitrarily refined labels.

## 7. Extract one long free interval and finish the fixed-order bound

Use the exact DWG order-K positive weight with damping a_0. Partition
its age simplex by the first free interval whose length is at least
t/(K+1). If it is the jth free interval, then j interactions precede
it, with j=0,...,K. Its length is at least h/(K+1).

For j>=1, affine norm equivalence on that interval, whose endpoints
lie in [0,2h], gives an AGE-INDEPENDENT lower bound

    J_word>=c_(sigma,h,K)
                   [|n+S_j|^sigma+|Z_j-tS_j|^sigma]. (FIO13)

For example, norm equivalence first controls |n+S_j| and the affine
value at its left endpoint; that endpoint is bounded by 2h, so their
combination controls the intercept Z_j-tS_j as well. The constant is
uniform over every possible location of this long interval.

Let Z_K^j(t,n) denote the corresponding positive word mass. The exact
row-mass inequality DWG8 gives Z_K^j<=a_0^(-K), hence its contribution
to |R_K|^2 is at most M^2 a_0^(-K) Z_K^j. The square of the sum of the
K+1 partial coefficients is at most (K+1) times the sum of their
squares.

Split exp(-a_0 J) into two factors with damping c=a_0/2. Use one
factor only for FIO13. In the other, sum ALL K-j older interactions
conditional on the current prefix and arrival age. DWG8 bounds this
literal suffix by c^(-(K-j)). No coefficient or law is changed.
The remaining prefix density is exactly the one in FIO2 with this c.

Apply its component budgets from FIO12. The resulting bound is a
positive sum of

    C_(a_0,K) B_alpha
       exp[-c_(sigma,a_0,h,K)|n+S_alpha|^sigma
            -c_(sigma,a_0,h,K)|Z_alpha-tS_alpha|^sigma]. (FIO14)

For EVERY fixed pair S,Z, the integral over t in [h,2h] and sum over
n in D_N of the exponential in FIO14 is at most C_K/N. If |S|>=N/2,
project on S for the time integral, obtaining C_K/N, and sum the
translated spatial lattice. If |S|<N/2, then |n+S|>=N/2; keep half
its exponential for the lattice sum and use the other half to absorb
N. This is the same explicit dichotomy as DWG5--7, with no word weight
left inside the parameter supremum.

Thus the jth part is at most C_K M^2 M_(j,0)/N. For j=0 the long
initial interval instead gives exp(-c_K|n|^sigma), and its whole
dyadic block is at most C_K M^2/N after the suffix row-mass bound.
Sum j=0,...,K and use FIO12. This proves FIO1.

At n=0 all positive-order coefficients vanish because the first symbol
A_j(0) is zero. Multiplying the dyadic estimate by N^(2s) and summing
therefore proves the stated L2_t H_x^s assertion for every fixed K and
s<1/2, including the complete low-frequency contribution.

## 8. Exact continuation point

All finite interaction orders now have a uniform spatial occupation
estimate in the full dense, unmatched finite-row class. The retained
logarithmic power is consistent with LGC's descending-subset lower
construction. What is NOT established is sufficiently controlled
growth of C_K to sum the amplitude series at any structural positive
Sobolev exponent for every fixed contrast reserve a_0-|epsilon|>0.

FIO11 records exactly where the present proof loses order constants:
it charges large-scale visits by a logarithmic factor at every step
and small-scale concentration by separate logarithmic moments. A
stronger ordered-scale or joint-prefix estimate would have to improve
that repeated charge without discarding the common component budgets.
No phase-TV estimate, unweighted label-energy substitute, or first-order
truncation can replace this remaining step.

## Exact inputs

- DWG v1, `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- KSU v1, `lag_second_interaction_has_a_logarithmic_joint_age_schur_bound.md`,
  blob `195cf3402445997e8c26f92b6d8e652b7490c0a1`.
- FAE v1, `lag_finite_affine_prefix_clocks_and_their_mark_weighted_age_energy.md`,
  blob `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`.

The proof uses their full actual mark symbols and the same unwrapped
linear transport. It is not automatically a statement about PCE's
different periodic-velocity transport outside the target velocity ball.
