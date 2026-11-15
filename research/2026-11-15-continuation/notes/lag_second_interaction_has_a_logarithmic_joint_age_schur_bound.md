# The second interaction has a logarithmic joint-age Schur bound

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **KSU**, version 1.
Status: complete second-coefficient argument; independent audit requested.
The prefix estimate permits arbitrary phase/mark mismatch. It is not an
all-order occupation theorem and does not resolve the target.

## 1. Exact scope and result

Use the actual full-row DBI/DWG setting: x is in T^d, v is unwrapped,
X'=V globally, and the normalized stable measure has symbol |eta|^sigma,
0<sigma<2. The finite even mark sets B_j are pairwise disjoint and their
union has finite stable intensity. The ONE coefficient is

    q_epsilon=a_0+epsilon sum_j 1_(B_j)(w)
                       cos[n_j.x+(zeta_j-t n_j).v],
    a_0>0, |epsilon|<a_0, n_j in Z^d, zeta_j in R^d.

All other marks retain the full constant row. No relation between a
phase frequency and its physical mark set is assumed. Let the initial
phase measure have total variation at most M. Write R_2(t;n,0) for the
coefficient of epsilon^2 in the ACTUAL spatial characteristic function;
it is one half of the second amplitude derivative.

For h>0 and every dyadic N>=1,

    int_h^(2h) sum_(N<=|n|<2N) |R_2(t;n,0)|^2 dt
             <= C M^2 (1+log N)/N.                 (KSU1)

Here and below constants depend only on d,sigma,a_0,h, and on explicitly
fixed scalar envelope constants. They are independent of mark count,
the finite mark-union intensity, all phase frequencies, and every mark
cutoff. Thus the second coefficient belongs to L2_t H_x^s on this
strip for every s<1/2, uniformly over the same family.

The concurrent LGC construction by /root and /root/independent_route
has a c log N/N lower bound already at order two in d=1. It therefore
calibrates the logarithmic loss in KSU1. KSU's upper proof was derived
after that lower mechanism was communicated; it is an independent
argument about the upper prefix budget, not a separate discovery of
the lower example.

## 2. Band budgets and an affine-clock envelope

For an even mark set B define, with beta_B(0)=0,

    A_B(eta)=int_B [1-cos(eta.w)]nu_sigma(dw),
    beta_B(R)=R^(-sigma) int_B min(R^2|w|^2,1)nu_sigma(dw), R>0.

Then beta_B is bounded structurally and, for pairwise disjoint B_j,

    sum_j beta_(B_j)(R)<=C_(d,sigma).              (KSU2)

The full small and large marks are included in this radial integral.

Fix c>0. For y,H in R^d set

    R=|y|+|H|^(1/(1+sigma)).

The following complete one-transition bound holds:

    int_0^infinity A_B(y+bH)
       exp[-c int_0^b |y+uH|^sigma du]db
                         <=C_(d,sigma,c) beta_B(R). (KSU3)

If R=0 both sides are zero. Otherwise put b=R^(-sigma)s. The normalized
constant and slope have bounded norms, with at least one bounded below.
The affine norm equivalence used in DBI5/DWG4 gives

    int_0^s |y/R+u H/R^(1+sigma)|^sigma du
                                    >=c_sigma min(s,s^(1+sigma)).

Also |y+bH|<=R(1+s), so the mark integrand is at most
C(1+s)^2 int_B min(R^2|w|^2,1)nu. The remaining scalar s integral is
finite. This proves KSU3 without comparing the shift H to a mark scale.

For N<=|n|<2N put

    L=N^(-sigma/(1+sigma)),       R_0=N^(1/(1+sigma)).

The first backward waiting-age factor has the POINTWISE envelope

    A_(B_j)(a n) exp[-c |n|^sigma a^(1+sigma)/(1+sigma)]
        <= C beta_(B_j)(R_0) L^(-1) psi(a/L),       (KSU4)

where psi(u)=(1+u^2)exp(-c' u^(1+sigma)), u>=0, and c'>0 is structural.
Indeed a|n| is at most 2R_0(a/L), the centered mark bound is quadratic
or bounded, and R_0^sigma=L^(-1). This common envelope is the useful
replacement for an intermediate phase total-variation norm.

## 3. The joint waiting-age/time-cell Schur lemma

Here is the central statement. Fix S,Z in R^d, delta=1/N, and let the
observation cell [T,T+delta] range over a fixed bounded time interval
containing [h,2h]. Define

    F_B(n,t)=int_0^infinity L^(-1)psi(a/L)
       beta_B(|a(n+S)+Z-tS|+|n+S|^(1/(1+sigma)))da.

Then for every disjoint family B_j,

    sum_j sup_(N<=|n|<2N,T)
          delta^(-1) int_T^(T+delta) F_(B_j)(n,t)dt
                         <=C(1+log N).           (KSU5)

The supremum may range over REAL vectors n in the annulus, so it is
stronger than the lattice statement needed later. There is no bound
on S or Z. Averaging BOTH the preceding waiting age and one observation
cell before the supremum is essential.

### 3.1 Dyadic physical marks

Use shells E_l={2^(-l-1)<|w|<=2^(-l)}, k_l=2^l, and write

    theta_(B,l)=nu(B intersect E_l)/nu(E_l),
    g(s)=min(s^(2-sigma),s^(-sigma)), s>0, g(0)=0.

Stable radial scaling gives

    beta_B(R)<=C sum_(l in Z) theta_(B,l) g(R/k_l),
    sum_j theta_(B_j,l)<=1.                       (KSU6)

All sums are positive, so truncation and monotone convergence justify
every interchange. It suffices to control the sum over l of the
supremum of the averaged scalar g(R/k_l).

Split the waiting age into a in [qL,(q+1)L], q=0,1,... . Its density is
at most L^(-1)w_q, where

    w_q=C(1+(q+1)^2)exp(-c'' q^(1+sigma)),
    sum_q w_q[1+log(q+2)]<infinity.                (KSU7)

On each such interval use uniform a and uniform t in its observation
cell. Put H=n+S and

    Y=aH+Z-tS,       R=|Y|+|H|^(1/(1+sigma)).

For a scalar projection along H, conditioning on t shows
P(|Y|<=r)<=min(1,2r/(|H|L)). Conditioning on a and projecting along S
similarly gives min(1,2r/(|S|delta)). Either valid estimate may be used.
Adding the nonnegative floor in R only improves these small-ball bounds.

We use one elementary consequence: if P(R<=r)<=C min(1,r/U), then
for 0<k<=U,

    E g(R/k)<=C_sigma (k/U)^alpha,
    alpha=min(1,sigma)/2>0.                       (KSU8)

To check it, split R<=k and the dyadic annuli 2^j k<R<=2^(j+1)k.
The resulting sum has size (k/U)^min(1,sigma), with one logarithm
when sigma=1; the stated smaller alpha absorbs that logarithm. If
R<=D deterministically, then for k>=D,

    E g(R/k)<=(D/k)^(2-sigma).                   (KSU9)

These two geometric tails show that only C[1+log_+(D/U)] intermediate
dyadic scales can contribute without decay.

### 3.2 Large prefix slope

Suppose |S|>=4N. Then |H|>=|S|/2, so KSU8 applies uniformly with
U=c|S|L. Also |H|^(1/(1+sigma))<=C|S|L, because |S|>=N.
Write a=qL+s and use the common center Z_q=Z+qLS. Uniformly in n,T,

    |Y-Z_q|<=D_q,
    D_q=C_h[|S|+(q+1)NL],
    |H|^(1/(1+sigma))<=C D_q.

If |Z_q| is a sufficiently large multiple of D_q, all R are between
two fixed multiples of |Z_q|, and the sum of dyadic suprema of g is
bounded by a constant. Otherwise all R<=C D_q, and

    D_q/U<=C_h[L^(-1)+q+1].

KSU8--9 therefore bound that sum by
C[1+log N+log(q+2)], uniformly in arbitrary large |S| and |Z|.
In particular no log|S| or log|Z| remains.

### 3.3 Bounded prefix slope

Suppose |S|<4N. If |H|>=N/2, the a-interval gives a small-ball scale
at least NL/2>=1/2. If |H|<N/2, then |S|>=N/2, and the t-cell gives
a small-ball scale at least |S|delta>=1/2. Thus KSU8 holds with a
fixed structural U for EVERY n in the annulus, using whichever of
these two cases occurs.

With the same common center Z_q, now

    |Y-Z_q|+|H|^(1/(1+sigma))<=C_h N(q+2).

If |Z_q| dominates this right side, again R stays in one fixed scale
range. Otherwise KSU9 applies with D=C_h N(q+2). The sum of dyadic
suprema is again at most C[1+log N+log(q+2)].

Finally insert KSU6, sum the disjoint theta budgets, and then sum q
using KSU7. This proves KSU5. The proof treats the waiting-age tails
as positive integrals; no tails have been discarded.

## 4. Apply the lemma to the exact second word

The exact DBI/DWG expansion is used with its OUTPUT-symbol orientation.
For the first signed shift put S=e n_j, Z=e zeta_j, e in {+1,-1};
for the second put S'=f n_k, Z'=f zeta_k. With 0<a<b<t define

    N_1=n+S, N_2=n+S+S',
    eta_0(u)=u n,
    eta_1(u)=u(n+S)+Z-tS,
    eta_2(u)=u N_2+Z+Z'-t(S+S').

The positive word weight is

    (1/4) A_j(a n) A_k(eta_1(b)) exp[-a_0 J],
    J=int_0^a |eta_0|^sigma+
             int_a^b |eta_1|^sigma+int_b^t |eta_2|^sigma.

Its initial characteristic-function factor has modulus at most M.
DWG8 supplies the exact positive row-mass bound

    sum_(j,e,k,f) int_(0<a<b<t)
         (1/4)A_j(a n)A_k(eta_1(b))exp[-cJ]da db<=c^(-2). (KSU10)

This is used only pointwise at the same n,t; it is never multiplied
blindly by a separate unweighted word estimate.

Partition the age triangle according to which of a, b-a, t-b is at
least t/3. Ties may be assigned in any fixed order. Each of the three
partial coefficients has modulus bounded by its positive word mass
times M. Its square is consequently bounded by a structural constant
times M^2 times that same positive mass, by KSU10. The square of their
sum is at most three times the sum of their squares.

### 4.1 Long first interval

If a>=t/3, its damping is at most exp(-c_h |n|^sigma). Keep half of
that damping, and sum all remaining positive weights using KSU10
with c=a_0/2. The result is exponentially small in N; its whole
dyadic spatial block and time integral are bounded by C M^2/N.

### 4.2 Long middle interval

If b-a>=t/3, the affine norm equivalence, uniformly for 0<a<b<2h,
gives

    int_a^b |eta_1(u)|^sigma du
                       >=c_h[|n+S|^sigma+|Z-tS|^sigma].

Keep half this localization. Sum the second mark and its remaining
waiting time by sum_k A_k<=|eta_1|^sigma, obtaining at most C.
Integrate the first age using KSU4. The partial coefficient is bounded
by

    C M sum_(j,e) beta_j(R_0)
             exp[-c_h|n+e n_j|^sigma-c_h|e zeta_j-t e n_j|^sigma].

Weighted Cauchy--Schwarz and KSU2 reduce its squared block integral
to the corresponding weighted exponential sum. When |e n_j|>=N/2,
the time integral is at most C/N and the translated lattice sum is
bounded. Otherwise |n+e n_j|>=N/2, and its exponential absorbs the
whole block cardinality and a factor N. This part is at most C M^2/N.

### 4.3 Long final interval: the genuine prefix interface

If t-b>=t/3, write u=t-r in the final action. Its affine velocity
argument becomes tn+Z+Z'-rN_2. The final damping therefore obeys

    exp[-a_0 int_b^t |eta_2(u)|^sigma du]
       <=exp[-c_h|n+S+S'|^sigma-c_h|tn+Z+Z'|^sigma]. (KSU11)

Integrate the remaining second age from a to infinity. KSU3 gives
beta_k(|a(n+S)+Z-tS|+|n+S|^(1/(1+sigma))). KSU4 then handles the
first age. The squared partial coefficient, using KSU10 as above,
is at most

    C M^2 sum_(j,e,k,f) beta_j(R_0) F_(B_k)(n,t)
        exp[-c_h|n+S+f n_k|^sigma-c_h|tn+Z+f zeta_k|^sigma]. (KSU12)

For any nonnegative function F and |n|>=N, projection along n and
partition into time cells of width delta=1/N show

    int_h^(2h) F(t)exp[-c_h|tn+z|^sigma]dt
       <=(C_h/N) sup_T delta^(-1)int_T^(T+delta)F(t)dt. (KSU13)

Indeed the supremum of the exponential on successive cells decays
as exp(-c|j|^sigma) away from its scalar focal time, and those weights
have a finite sum. The cells may be enlarged to a fixed bounded time
interval. The finitely many N for which delta is not small compared
with h are absorbed into the structural constant using KSU10.

The lattice sum of exp[-c_h|n+S+f n_k|^sigma] is uniformly bounded.
Apply KSU13, then KSU5 to the sum over k, then KSU2 to the sum over j.
KSU12 is bounded by C M^2(1+log N)/N. Together with the first two
parts, this proves KSU1.

## 5. What has and has not been advanced

The exact second coefficient now has a uniform occupation estimate
without a phase-TV premise or a phase/mark matching restriction. Its
logarithmic loss agrees with the native lower mechanism in LGC. The
new ingredient is a common prefix budget after averaging the previous
waiting age AND the final time resolution; taking the mark-scale
supremum earlier would incorrectly retain dependence on huge phase
shifts or on arbitrarily fine mark cutoffs.

At order three and above, the incoming waiting-age density is itself
a correlated prefix kernel. KSU4 is not automatically available at
that interface. Iterating KSU5 would require a precise class of joint
age/time envelopes closed under the next interaction, with summable
growth in the order. Neither an ordered-log factorial nor a full-law
positive Sobolev exponent is proved here. Those are the next concrete
obligations. The original target remains unresolved.

## Exact source bindings

- DBI: `alternate_dense_multifocal_first_interaction_spatial_occupation.md`,
  blob `86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38`.
- DWG: `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- LGC: `alternate_velocity_carriers_force_logarithmic_and_power_losses_in_dense_spatial_occupation.md`,
  blob `3f658826f863d0fd3bb5edf7e52697e017274103`.

DBI and DWG were read completely before relying on their exact formulas.
The LGC lower statement was communicated by its authors and is used
only for scope comparison, not as an input to any upper estimate.
