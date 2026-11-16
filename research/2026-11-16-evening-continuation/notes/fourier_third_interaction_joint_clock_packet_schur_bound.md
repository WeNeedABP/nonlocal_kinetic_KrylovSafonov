# A two-clock packet bound closes the third dense interaction

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Abbreviation: TCS26, version 1.
Status: complete third-coefficient candidate; independent audit requested.

This continues DBI/DWG/KSU within their Fourier-measure PROPER CLASS.
It does not sum all orders, remove the contrast restriction in RFC26,
or prove the unrestricted target. The exact waiting-age simplex is
retained in the formulas. Every later positive-domain enlargement is
stated; no factorial from that simplex is claimed afterward.

## 1. Exact class and result

Work on T_x^d with unwrapped V in R^d, X'=V, and full isotropic stable
reference normalized by symbol |eta|^sigma, 0<sigma<2. Retain the ONE row

    q_epsilon(t,x,v,w)=a0+epsilon sum_j 1_{B_j}(w)
                     cos[n_j.x+(zeta_j-t n_j).v],

where a0>0, |epsilon|<a0, the even B_j are pairwise disjoint with
finite union intensity, n_j are integer vectors, and zeta_j are
arbitrary real vectors. There is no frequency/mark matching premise.
All other marks retain the complete baseline. Each finite family
has an actual interlacing construction. At each mark the perturbing
Fourier-measure norm is at most |epsilon|, but this outgoing-phase
class is narrower than arbitrary time-dependent Fourier routing.

Let the initial phase measure have total variation at most M.
Let R_K(t;n,0) be the coefficient of epsilon^K in its ACTUAL spatial
characteristic function, not the Kth amplitude derivative. For h>0,

    int_h^{2h} sum_{N<=|n|<2N} |R_3(t;n,0)|^2 dt
                    <=C M^2 (1+log N)^2/N, N>=1.            (TCS1)

Constants depend only on d,sigma,a0,h, independently of mark count,
mark-union intensity, phase frequencies, or their mismatch with marks.
This gives uniform L2_t H_x^s for every s<1/2 at this third order.

Exact sources read completely, all in
../../2026-11-15-continuation/notes/:

- DWG, alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md,
  b3c885b1c7139248ccd5c09a50dadd30cf8cbd82.
- KSU, lag_second_interaction_has_a_logarithmic_joint_age_schur_bound.md,
  195cf3402445997e8c26f92b6d8e652b7490c0a1.
- LGC v1.1, alternate_velocity_carriers_force_logarithmic_and_power_losses_in_dense_spatial_occupation.md,
  ea1b7936b2d74108e6f540d9ba51bee3b8b55aae.

Section 4 is the new correlated two-clock prefix estimate. The
elementary KSU inputs it uses are reconstructed below.

## 2. Mark budgets and the adaptive clock envelope

Define

    A_B(eta)=int_B [1-cos(eta.w)]nu_sigma(dw),
    beta_B(R)=R^{-sigma}int_B min(R^2|w|^2,1)nu_sigma(dw),

with beta_B(0)=0. Disjointness gives sum_j beta_{B_j}(R)<=C.
For E_k={2^{-k-1}<|w|<=2^{-k}}, set
theta_{B,k}=nu(B intersect E_k)/nu(E_k) and

    g(s)=min(s^{2-sigma},s^{-sigma}), s>0, g(0)=0.

Then

    beta_B(R)<=C sum_k theta_{B,k}g(R/2^k),
    sum_j theta_{B_j,k}<=1.                                (TCS2)

The full small and large physical marks are present.

Fix b0>0. For incoming affine frequency y+cH let
R=|y|+|H|^{1/(1+sigma)}. There is one structural integrable Psi with

    A_B(y+cH)exp[-b0 int_0^c |y+uH|^sigma du]
               <=C beta_B(R) R^sigma Psi(cR^sigma).        (TCS3)

If R=0 the left side is zero. Otherwise rescale u=R^{-sigma}v.
Affine norm equivalence on the compact normalized constant/slope set
gives

    int_0^s |y/R+vH/R^{1+sigma}|^sigma dv
                           >=c_sigma min(s,s^{1+sigma}).

Also |y+cH|<=R(1+cR^sigma), and the centered mark bound is at most
C R^sigma beta_B(R)(1+cR^sigma)^2. Thus one can take
Psi(s)=C(1+s)^2 exp[-c min(s,s^{1+sigma})].
On 2^ell<=R<2^{ell+1}, adjacent-radius comparison gives

    left side of TCS3
       <=C beta_B(2^ell)2^{ell sigma}Psi_*(c2^{ell sigma}),  (TCS4)

for one structural integrable Psi_*.

For N<=|n|<2N put L=N^{-sigma/(1+sigma)}, R0=N^{1/(1+sigma)}.
The first free interval has the COMMON envelope

    A_B(an)exp[-b0 |n|^sigma a^{1+sigma}/(1+sigma)]
                         <=C beta_B(R0)Gamma_N(a),
    Gamma_N(a)=L^{-1}psi(a/L),
    psi(u)=(1+u^2)exp(-c u^{1+sigma}).                      (TCS5)

Here R0^sigma=L^{-1}. On a in [qL,(q+1)L] its density is <=w_q/L,
where

    sum_{q>=0} w_q[1+log(q+2)]^2<infinity.                  (TCS6)

## 3. Scalar packets with an arbitrary independent bounded extra age

Put delta=1/N. Let t be uniform on a cell [T,T+delta] in a fixed
bounded interval containing [h,2h], and let a be independent uniform
on [qL,(q+1)L]. Let c have ANY independent probability distribution
on [0,2h]. For arbitrary fixed S,Z define

    R_{S,Z}(a+c,t;n)
       =|(a+c)(n+S)+Z-tS|+|n+S|^{1/(1+sigma)}.             (TCS7)

Suprema below range over REAL n with N<=|n|<2N and those time cells.
The following sums are OUTSIDE their suprema:

    sum_ell {sup P(2^ell<=R_{S,Z}(a,t;n)<2^{ell+1})}^{1/2}
                       <=C[1+log N+log(q+2)],              (TCS8)

    sum_k {sup E[g(R_{S,Z}(a+c,t;n)/2^k)^2]}^{1/2}
                       <=C[1+log N+log(q+2)].              (TCS9)

The second bound is uniform over the independent distribution of c.

Proof: put H=n+S. If |S|>=4N, then |H|>=|S|/2. Conditional on c,t,
projection along H gives the small-ball bound
P(R<=r)<=C min(1,r/U), U=c0|S|L. Relative to the COMMON center
Z_q=Z+qLS, all remaining variation, including c in [0,2h], and the
floor |H|^{1/(1+sigma)} are bounded by

    D=C_h[|S|+(q+1)NL],  D/U<=C_h[L^{-1}+q+1].

If |S|<4N, either |H|>=N/2 and the a interval supplies small-ball
scale >=cNL>=c, or |H|<N/2 and |S|>=N/2, so the t cell supplies
scale >=c|S|delta>=c. Here use fixed U>0 and D=C_h N(q+2).
These estimates are independent of c's law.

If |Z_q| is much larger than D, every R lies in one fixed-factor
annulus about |Z_q|, yielding bounded geometric sums. Otherwise
R<=C D, while the same small-ball bound holds. For TCS8, the low
dyadic tail is bounded by C(2^ell/U)^{1/2}, and the high tail
vanishes. Only O(1+log_+(D/U)) intermediate scales remain.
For TCS9, the low tail obeys
E[g(R/2^k)^2]<=C(2^k/U)^gamma for a fixed
0<gamma<min(1,2sigma), by splitting into dyadic R annuli.
Above C D it is <=(C D/2^k)^{2(2-sigma)}.
The square roots of both tails are summable, proving TCS8--9.

Combining TCS2, TCS9 with c=0, and TCS6 also gives the one-prefix bound

    sum_j sup delta^{-1}int_T^{T+delta}int_0^infinity
        Gamma_N(a)beta_{B_j}(R_{S,Z}(a,t;n)) da dt
                                      <=C(1+log N).        (TCS10)

No phase total-variation premise is used.

## 4. The two-clock weighted prefix bound

Fix the first prefix S1,Z1. Put H1=n+S1,
y1=aH1+Z1-tS1, and R1=|y1|+|H1|^{1/(1+sigma)}.
For every second mark j assign arbitrary fixed S_j,Z_j; in the
application they are the true first-plus-second signed prefixes.
Define, for 0<t<=2h,

    F_{j,k}(n,t)=int_{a>0,c>0,a+c<t} Gamma_N(a)
       A_{B_j}(y1+cH1)
       exp[-b0 int_0^c |y1+uH1|^sigma du]
       beta_{B_k}(R_{S_j,Z_j}(a+c,t;n)) dc da,              (TCS11)

and extend F by zero outside this physical time range. Then

    sum_{j,k} sup_{n,T}delta^{-1}int_T^{T+delta}F_{j,k}(n,t)dt
                                      <=C(1+log N)^2.      (TCS12)

This statement keeps the actual second waiting time c and the true
preceding age a. Its sum/sup ordering is exactly the one needed below.

Proof: split a into the q blocks of TCS6 and split the ACTUAL R1 into
dyadic bands. On R1 in [2^ell,2^{ell+1}), use TCS4. The second
waiting density is bounded by

    C beta_{B_j}(2^ell)2^{ell sigma}Psi_*(c2^{ell sigma}).

The original simplex forces c<t<=2h. Retain 0<c<2h, and drop the
remaining a+c<t constraint only in this POSITIVE upper bound.
Enlarge a to its full q block. These majorizations discard potential
simplex-volume gains; they do not assert an ordered-log factorial.

The displayed c density has bounded total mass on [0,2h]. After
normalizing it, if nonzero, it defines an independent probability
nu_ell which does not depend on a,t,n or j. Its bounded mass is
absorbed into C. Let I_ell be the R1-band indicator.

Using TCS2 for the THIRD labels, positivity and disjointness give

    sum_k sup E[I_ell beta_{B_k}(R_{S_j,Z_j})]
        <=C sum_m sup E[I_ell g(R_{S_j,Z_j}/2^m)]
        <=C P_ell^{1/2}
              sum_m {sup E[g(R_{S_j,Z_j}/2^m)^2]}^{1/2}
        <=C P_ell^{1/2}[1+log N+log(q+2)],                  (TCS13)

where P_ell=sup P(R1 in [2^ell,2^{ell+1})).
Expectations use independent uniform a,t and c~nu_ell.
The middle step is Cauchy--Schwarz; I_ell is independent of c.
TCS9 is uniform in j and nu_ell, even though the prefix S_j,Z_j
changes with j.

Multiply by beta_{B_j}(2^ell), sum the SECOND labels by their common
budget, then sum ell using TCS8 for the FIRST prefix. Finally sum q
with w_q. TCS6 proves TCS12.

Every sum/sup interchange is an upper bound of positive quantities.
The first-prefix band probability survives until after Cauchy. If it
were discarded earlier, the sum of adaptive clock scales would be
infinite. No pointwise row-mass bound is multiplied blindly by an
unweighted word-localization estimate.

## 5. The exact third word and its four long-interval cases

For a signed word use the TRUE backward ages 0<tau1<tau2<tau3<t.
Let S_j,Z_j be its signed prefixes, N_j=n+S_j, S_0=Z_0=0. On the
jth free interval the actual velocity argument is

    eta_j(b)=bN_j+Z_j-tS_j.

With tau0=0,tau4=t its positive weight is P exp(-a0 J), where

    P=2^{-3}prod_{l=1}^3 A_{B_{j_l}}(eta_{l-1}(tau_l)),
    J=sum_{j=0}^3 int_{tau_j}^{tau_{j+1}}|eta_j(b)|^sigma db.

Its initial characteristic factor has modulus <=M. The exact
positive row-mass bound is

    sum_words int_simplex P exp(-bJ)d tau <= b^{-3}, b>0.   (TCS14)

It follows recursively by sum_j A_j<=|eta|^sigma and integration
of that exact clock, with DWG's output-symbol orientation.

Partition the original simplex by a free interval of length >=t/4,
assigning ties once. If W_l is the positive mass of one part, its
coefficient squared is <=C M^2 W_l by TCS14; summing four parts
costs only another fixed factor. Split the damping into two halves.
One half gives long-interval localization; the other keeps all
waiting-clock integrals with damping a0/2.

### 5.1 Long first interval

When tau1>=t/4, retain exp(-c_h|n|^sigma) and bound the rest by
TCS14 at a0/2. Its entire frequency block/time integral is
exponentially small in N, hence <=C M^2/N.

### 5.2 Long second interval

When tau2-tau1>=t/4, affine norm equivalence gives

    exp[-c_h(|n+S1|^sigma+|Z1-tS1|^sigma)].

Integrate the final two interactions by their row-mass bound and
apply TCS5 to the first age. The remaining first-label sum has
weight beta_{B_{j1}}(R0) times this exponential.
If |S1|>=N/2, its time integral is <=C/N and its translated lattice
sum is bounded. Otherwise |n+S1|>=N/2 and the spatial exponential
absorbs the block cardinality and N. The first beta labels sum
uniformly, giving <=C M^2/N.

### 5.3 Long third interval

When tau3-tau2>=t/4, the localization is

    exp[-c_h(|n+S2|^sigma+|Z2-tS2|^sigma)].

Integrate the final interaction by its row-mass bound. Integrate
the second waiting clock by the integral of TCS3 and use TCS5
for the first. The remaining prefix weight is

    beta_{B_{j1}}(R0)int Gamma_N(a)
                 beta_{B_{j2}}(R_{S1,Z1}(a,t;n))da.

For |S2|<N/2 the spatial exponential absorbs the whole block
and N, and the second beta labels sum pointwise. Otherwise
projection along S2 and time cells of width 1/N give, for F>=0,

    int_h^{2h} F(t)e^{-c_h|Z2-tS2|^sigma}dt
       <=(C_h/N)sup_T delta^{-1}int_T^{T+delta}F(t)dt.

The translated spatial lattice factor has bounded sum. Apply
TCS10 to the second labels, and then the common first-label
budget. This part costs <=C M^2(1+log N)/N.

### 5.4 Long final interval

When t-tau3>=t/4, put b=t-r in the final action to obtain

    exp[-c_h(|n+S3|^sigma+|tn+Z3|^sigma)].                (TCS15)

Integrate the third waiting time by TCS3. Its remaining cost is
EXACTLY beta_{B_{j3}}(R_{S2,Z2}(tau2,t;n)), with the TRUE
preceding age tau2=a+c. TCS5 handles the first age. The remaining
two-clock weight is TCS11: its S_j,Z_j is the first-plus-second
prefix. Cosine signs only double the corresponding label budgets.

Projection along n gives the weighted time-cell bound

    int_h^{2h} F(t)e^{-c_h|tn+Z3|^sigma}dt
       <=(C_h/N)sup_T delta^{-1}int_T^{T+delta}F(t)dt.

For each word the spatial sum of exp(-c_h|n+S3|^sigma) is a
uniformly bounded translated lattice sum. TCS12 now controls
the sums of the last TWO labels of their OWN weighted cell
suprema. The first label has the common beta(R0) budget.
The result is <=C M^2(1+log N)^2/N.

These four cases prove TCS1. Finitely many N whose 1/N time cells
are not small relative to h are absorbed by TCS14 and their finite
frequency-block cardinalities.

## 6. Remaining all-order obligation and contrast scope

KSU gives one logarithm at order two. TCS12 keeps the correlated
preceding clock through its dyadic band and uses its fractional
band probability before summing; this gives two logarithms at
order three. No independent remainder law has been substituted.

This is a FIXED-order bound. The positive enlargements in Section 4
do not supply 1/2!, an ordered-log factorial, or any summable
all-order amplitude majorant.

At order four and beyond one must retain several nested actual
clock-band indicators. A possible induction norm is a sum of
independent clock packets carrying their JOINT band restrictions,
with fractional-power band sums only AFTER the common first-age
and physical-time-cell average. Holder with an increasing number
of factors may provide fixed-order bounds, but its constants,
exponents, and losses of ordered-simplex structure must be tracked.

Even C^K(1+log N)^{K-1}/N WITHOUT a factorial would not give an
amplitude sum uniform at large N for any fixed nonzero epsilon.
A genuine ordered-log factorial would exponentiate |epsilon|log N,
and one would still have to verify that the resulting power leaves
a positive gain at the requested contrast. Neither assertion is
proved here, and a formal series does not remove contrast smallness.

LGC's fixed-order binomial/logarithmic lower losses and its full-law
positive power loss also show that one cannot preserve the first
coefficient's full Sobolev range in the complete law. The actual
common all-order prefix bound and the arbitrary-contrast native
communication gate remain open.
