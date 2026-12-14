# Axis packet coding for kinetic jump laws

11 December 2026. Version APC1. Author /root/counterexample.
Candidate lemma for the exact classical counterexample. Requires independent audit.
This is a new construction. All estimates on the laws below concern actual
jump realizations, with the stated large-mark truncation only for the
comparison estimates.

## 1. Parameters and assertion

Take

    d = 64, P = 10000, sigma = 1/P, B = 10^8,
    b a sufficiently large fixed integer, lambda = b^(-512 B),
    tau_j = b^(-j), r_j = b^(-Pj), l_j = tau_j r_j,
    theta = b^(-8000), eps = b^(-4), zeta = b^(-2P),
    rho_j = b^(-P(B+4)) r_j.

Here and below the finitely many lower bounds on b are independent of n.
We first fix b, then take n large. Use levels j=1,...,n, set r_0=1,
and use a calendar t in [0,1] with forward flight dX=V dt.
The initial phase of each of two laws may be specified deterministically,
independently of all random design parameters.

There are random designs of two extra nonnegative finite jump rate
densities p_c(t,x,v,w), c in {0,1}, with the following properties.

* Each realized p_c is smooth with locally bounded derivatives at
  fixed n, even in w and supported in |w|<=2 b^4 r_1. Uniformly
  in n and the designs,

      p_c <= C(b) |w|^(-d-sigma),   integral p_c dw <= C(b) b^n.

* For each design let P_c be the actual law with velocity rate

      lambda 1_{|w|<=1} |w|^(-d-sigma) dw + p_c(t,x,v,w) dw,

  no other velocity motion, and the stated forward flight. The baseline
  jump process has finite variation, since sigma<1. There is a Borel
  decoder D_n(t,x,v) in {0,1}, depending only on the designs, such that
  for every fixed t in [b^(-.002 n),1] and each c,

      E_design P_c{ D_n(t,X_t,V_t) != c } <= b^(-1.02 n).            (1)

  The same design distribution and decoder work at all these times.
  No assertion of pathwise retention at every time is needed here.

* Uniformly in n and designs, the expected total absolute velocity jump
  sum on [0,1] under either such law is bounded by C(b).

The baseline restriction to |w|<=1 is explicit. The omitted marks may be
added by an independent Poisson process of rate lambda |S^(d-1)|/sigma.
For a coupling up to the first such mark this costs at most that rate on
the whole time horizon, not the rate multiplied by b^n. The common-row
selection and classical PDE realization are separate steps.

## 2. The random design and actual jump mechanism

For each level j and coordinate h=1,...,d pick a uniform phase
phi_(j,h) on [0,tau_j), independently over the pairs. These phases
can be common to the two laws. For each pair and each c pick two
independent uniform offsets A_(c,j,h), D_(c,j,h) on [0,1), all
independent of the phases and of each other. They are used repeatedly
over all periods. Fix the design for the definition of its two laws.
For one law write A,D for the relevant offsets.

At every start u=phi_(j,h)+k tau_j, k an integer, put T=u+eps tau_j.
There are two pulses for this pair,

    (u,u+zeta tau_j),   (T,T+zeta tau_j).                             (2)

Use the portions in [0,1], including any straddling intervals. The
proposal times in each pulse are Poisson, independently over pulses,
periods, and pairs, with intensity

    (40 log b)/(zeta tau_j) * psi((t-start)/(zeta tau_j)),

where psi is a fixed nonnegative smooth function supported compactly in
(0,1), of integral one. This is a deterministic intensity given the
phases. There are no state-dependent rejections. Every proposal is an
actual extra jump.

For a first pulse let y=(x_h+(T-t)v_h)/l_j-A and c_* = l_j/(T-t).
For a second pulse let y=v_h/r_j-D and c_* = r_j.
Given the pre-jump phase, choose an integer k' with smooth weights
pi_(k')(y) summing to one and supported where |y-k'|<3/4. Such a
partition is obtained by translating a bump positive on [-1/2,1/2]
and dividing by the sum. Use a fresh fair sign S independent of this
choice and of all other signs. Make the velocity jump

    w = S c_* (k'-y) e_h + eta,                                      (3)

where eta has a smooth even probability density supported in
|eta|<=rho_j, obtained by scaling a fixed smooth bump. The density is
the sum over pulses of their intensities times these conditional mark
densities. In particular it is even at the actual sender. The first
pulse moves the spatial coordinate forecast at T toward its prescribed
grid for one sign. The second does the analogous velocity operation.

The dependence on y of the conditional mark density is periodic and
smooth, by the partition and reindexing. Time derivatives of the first
pulse formula may contain powers of v, due to the moving forecast.
The bounds on derivatives here are local in v and global in x. On the support of a pulse, |w|<=2 b^4 r_j.
For level j its density summed over axes is <=C(b) tau_j^(-1) r_j^(-d).
At a given nonzero mark w only the levels with r_j>=|w|/(2 b^4)
contribute. Summing the geometric series proves the uniform density
bound. The integrated rate bound follows by summing C(b) b^j.
At fixed n there are a.s. finitely many proposals. The law is constructed
by following the independent baseline and flight between proposals, and
using (3) at them. All additional random inputs can be sampled with
independent uniforms. The expected total absolute jump size is bounded by

    lambda |S^(d-1)|/(1-sigma)
       + C(d) (log b) b^4 sum_(j>=1) (b^j+2) r_j <= C(b),             (4)

since each pair has at most b^j+2 intersecting periods.
No global bound on derivatives is assumed.

## 3. Short losses and long marks at one observation time

Fix t in the asserted range. Put W_j=[max(0,t-2 tau_j),t]. Only
levels j with tau_j<=t are tested, so their most recent start u is
nonnegative. For each tested axis and level we seek two congruences

    v_h/r_j = D mod 1,      (x_h+(T-t)v_h)/l_j = A mod 1,            (5)

up to small errors and explicit corrections below, with T from the
most recent start of that axis and level at or before t.
All counts and estimates in Sections 3-5 concern one law, averaged
over the random design and actual path. Constants may depend on the
fixed parameters d,P,B and bumps, with b dependence shown as needed.

For a pulse proposal of level i at time s<=t, the coarser-to-finer
levels it could disturb are j>i with s in W_j. If nonempty they form
[i+1,e] with length m=e-i; otherwise put m=0. For a baseline mark
r_(i+1)<|w|<=r_i with i=0,...,n use instead j>=max(1,i) with s in W_j.
If nonempty set m=e-i+1. This counts an extra harmless index 0 if i=0.
If empty put m=0. Smaller baseline marks are treated in Section 4.
For both types call marks with m>B long. Those with 1<=m<=B are short.
These definitions use actual times and the preassigned pulse level,
not the size of a proposed main-axis displacement.

The following events hold simultaneously except on a set of probability
<=b^(-1.05 n), for b and n sufficiently large. The estimates below
also include the ordinary failures in Section 4.

(a) At most 2n tested axis-level pairs have t-u<=3 tau_(j+1).
Omit these pairs. For any unomitted pair both pulses are over by
t-2 tau_(j+1). Indeed eps+zeta<1/b. The indicators are independent
over pairs, with probabilities at most 3/b. Their total has moment
E b^(.8 count) <= exp(o_b(1)n), giving the assertion by Markov.

(b) For at most n other tested pairs, one of the two pulses at that
start has more than 200 log b proposals or has no plus sign. Omit
these pairs. Conditional on phases, the unomitted complete pulses have
independent Poisson counts of mean 40 log b. The probability of no plus
sign is b^(-20) and the upper count tail is at most
b^(-(200 log 5-160)) by the exponential moment. Apply Markov to
b^(2 count) with the same exp(o_b(1)n) bound.

(c) Each short pulse mark erases only its own coordinate h at its
affected levels [i+1,e]. The number of pairs erased by their union
is at most 2n. Indeed for each (i,h) this is at most the largest
short m in that group, or zero. By averaging its random phase, the
mean number of proposals within 2 tau_(i+a) of t is at most
160 (log b) b^(-a), for a>=1. This uses the mean intensity per cycle,
including both pulses. Thus the largest short m has that upper tail
at a, and its .8-exponential moment in base b is
1+O((log b)b^(-.2)). These variables are independent over (i,h)
because the proposal clocks are independent and their intensities
depend only on their own phases. Markov gives the assertion.

(d) Erase every coordinate in the affected levels of each short
baseline mark. At most n pairs are erased. The expected count of
marks in bin i with length m>=1 of a specified exact value a is
<=C lambda b^(2-a), using intensity <=C lambda b^(i+1) and age
<=2 tau_(i+a-1). For a<=B the Poisson exponential formula gives

    log E b^(2d sum_short m)
       <= C (n+1) lambda sum_(a=1)^B b^(2-a+2da) = o_b(1)(n+1).

Use d sum_short m as an upper bound on the erased pairs.

(e) The total length L of all long marks of both kinds is <=1.1 n.
Conditional on the phases, even the peak rate of all proposals of
level i is <=C (log b) b^(i+2P). Hence the mean count at any exact
length a>B in that group is <=C(log b) b^(2P-a). The baseline estimate
above still applies. The Poisson exponential formula, conditional on
phases, gives

    log E[b^(.99 L) | phases]
        <= C (n+1) (log b) sum_(a>B) b^(2P-.01a) = o_b(1)(n+1).

This uses B much greater than 200P. The resulting failure probability
is b^(-1.089 n+o_b(1)(n+1)), sufficient also after the union bound.
There is no independence assumption between the various items (a)-(e).

For every long mark erase its last affected level e in all coordinates.
For j<e in its affected interval the mark has age <=2 tau_(j+1).
At every remaining tested pair, by (a), this puts the entire jump
after both pulses. It is therefore an additive disturbance to both
congruences (5), with coefficients 1 and T-s. In particular no
linearization of a receiving jump inside a reset is needed.

## 4. Small external variation on the remaining levels

For each j use the following scalar upper bound F_j on W_j.

* Sum 2 b^4 r_i for each pulse proposal of i>j.
* Sum rho_i for each pulse proposal of i<=j with j-i<=B.
* Sum |w| for each baseline mark of size <=r_(j+1).

Take the sums only over times in W_j. Except on an event of
probability <=b^(-2n), there are at most n/d levels with

    F_j > b^(-9000) r_j.                                               (6)

Erase all coordinates of these levels. Here is the estimate including
simultaneous effects of the same jumps at many levels. Put
S_* = sum_(j=1)^n b^9000 F_j/r_j. Conditional on the phases this is a
Poisson integral with nonnegative weights. Each single pulse proposal
has total weight at most

    C b^(9004) sum_(h>=1) b^(-Ph)
       + b^(9000-P(B+4)) sum_(h=0)^B b^(Ph) <= C b^(-996).

Each baseline mark has total weight <=C b^(9000-P) by geometric summation
up to the largest j with |w|<=r_(j+1). At each fixed j the conditional
mean number of level i proposals in W_j is at most

    C (log b) (1+b^(i-j)),

since at most 2+b^i 2 tau_j periods can intersect this interval per
axis. Consequently the expected contribution of finer pulse levels to
S_* at j is at most C (log b) b^(9004+1-P), while the second pulse
sum contributes <=C (log b) b^(9000-4P). The baseline contribution
is bounded by C lambda b^(9000+1-P) from integrating its first moment.
Thus E[S_* | phases]<=C n (log b) b^(-995). For b large and each
possible weight a, b^(200a)-1<=400(log b)a. The Poisson exponential
formula gives E[b^(200 S_*) | phases]<=exp(o_b(1)n). More than n/d
exceptions in (6) require S_*>n/d, and 200/d>3. This proves (6).
All Poisson integral formulas here follow by first taking finite bins,
then nonnegative simple-function approximation and monotone convergence.

At a pair still under test, consider the interval from its latest start
u to t. The two own-axis pulses of this level are the only such pulses
there. Apart from them and the long marks identified in Section 3, the
sum of absolute increments in the relevant coordinate is at most F_j.
Indeed a coarser short pulse in the same coordinate would have erased
the pair. For a different coordinate only the very small eta in (3)
can enter, and a short pulse with s in W_j has j-i<=B. Any coarser
pulse with j-i>B and s in W_j is long. Other axes of the same level
also contribute only eta. Short baseline marks affecting this j would
have erased it. The same bound includes the own pulse eta errors.
The main impulses of long marks after the two pulses will be corrected
in their entirety, including their eta errors.

## 5. Actually attained congruences

Write dist for distance to the integers. Along free flight the first
phase y for its fixed T and the second phase y stay constant. A velocity
jump w adds respectively (T-s)w_h/l_j and w_h/r_j at its time s.
This formula is valid for the full finite-variation flight, including
all baseline small marks. Throughout [u,t], |T-s|<=2 tau_j.

During the first pulse a plus sign resets the first phase exactly to
an integer apart from the eta error, while a minus sign at worst doubles
its distance to the integers, apart from this same error. The second
pulse has the analogous effect on the second phase. These facts follow
from y+(k'-y)=k' and dist(2y-k')<=2 dist(y), without any assumption
about how k' is chosen beyond the specified support. At least one
plus sign occurs in each pulse and at most 200 log b jumps occur in
either. Thus for each phase, after its own pulse, the total effect
of the small errors, including the subsequent uncorrected small
variation up to t, is at most

    2^(200 log b+2) b^(-9000) < theta/10.

For the first phase there is also the direct effect of the second
main pulse; since |T-s|<=zeta tau_j there and each principal impulse
has size <=r_j, this is at most 200(log b) zeta < theta/10.
All long marks affecting the pair occur after both pulses. Therefore
at every surviving pair the two quantities

    [v_h - sum w_h]/r_j - D,
    [x_h + (T-t)v_h - sum (T-s)w_h]/l_j - A                            (7)

evaluated at (X_t,V_t) have distance at most theta/4 to the integers.
Each sum is over the long marks whose affected intervals contain j.
These identities use each actual mark at its actual time; there is
no independent replacement of its subsequent dynamics.

## 6. A finite net of corrections

Let N be the number of long marks. On the length event,
N<=1.1 n/B. A descriptor lists each mark's type (pulse or baseline),
initial level i, length m, and discretized velocity increment and age.
The endpoint e is i+m for a pulse and i+m-1 for a baseline mark.
For each mark we may use |w|<=2 b^4 r_i and 0<=t-s<=2 tau_e.
Take a Euclidean net for w with error at most theta r_e/1000
and an age net with error at most

    theta tau_e r_e/(1000 b^4 r_i).

They can be taken as regular finite meshes, with number of joint
choices per mark at most

    b^((d+1)(P(e-i)+8000+8)).                                         (8)

Indeed a ball of radius R in dimension d has such a mesh of size at
most (1+C_d R/error)^d, and the one-dimensional interval is simpler.
The fixed constants are absorbed by taking b large.

For each level set H_j=sum_(marks with e>=j) r_e/r_j, counting
multiplicities. Since sum_j H_j<=2N, erase also every level with
H_j>1. Together with the deletion of the last e of each mark this
erases at most 3dN<=n pairs. At every remaining j the replacement
by its net changes each normalized expression in (7) by less than
theta/10. For the spatial expression, each mark before division by
l_j costs at most

    2 tau_j theta r_e/1000
       + 3 b^4 r_i theta tau_e r_e/(1000 b^4 r_i),

using |T-s|<=2 tau_j and the bound on the rounded w. Summing uses
tau_e<=tau_j and H_j<=1. The velocity estimate follows immediately
from H_j<=1. Thus the net is sufficient without an n-dependent
refinement for repeated or overlapping long marks.

The number of descriptors of total length <=1.1n is at most
b^(73 P n). To see this, order their initial indices nondecreasingly.
For given N there are at most 2^(n+N+1) such index lists, at most
2^(floor(1.1n)+1) ordered positive length lists, and at most 2^N type
lists. Index ties can use any ordering as the ordered lengths and
marks are enumerated. Summing over N costs at most 2^(O(n)) including
all these combinatorial factors. The exponent in base b from (8)
is at most

    (d+1) [1.1 P n + (8000+8) 1.1 n/B] < 72 P n.

No independence of listed disturbances from either design is used.

## 7. The decoder and the two error estimates

For a proposed color c and a given observation (t,x,v), use the
tested levels tau_j<=t, most recent starts, and their two grid offsets.
Accept c if some descriptor above makes both distances in (7) at most
theta at at least 50n distinct axis-level pairs. The sums apply
exactly to the interval specified by each descriptor, and s is obtained
from the rounded age. The definition uses no actual path, no hidden
information on the omitted pairs, and no sign or count information.
It is a finite Borel test; the meshes may be fixed independently of t,
using the displayed size and age upper bounds. Decode to the unique
accepted color if unique, and to zero otherwise.

At the correct color, at most d(.002n+1) pairs are untested due to
time. Items (a)-(d) erase at most 2n+n+2n+n=6n further pairs.
Section 4 erases at most n and the long endpoint and net deletions
at most n. This leaves more than 50n pairs for n large. On the events
proved above the descriptor from the actual long jumps makes all
these pairs pass, by Sections 5 and 6. Their union of exceptional
probabilities is at most b^(-1.05 n).

Under law c, condition on all phases, the offsets of c, and the
proposal and other random inputs used to construct its actual path.
The other color's offsets remain independent uniforms for every pair.
For any fixed descriptor and any fixed subset of 50n tested pairs,
the probability that all its tests pass for that other color is
at most (2 theta)^(100n), as there are two independent offsets per
pair. Consequently false acceptance has probability at most

    b^(73 P n) 2^(d n) (2 theta)^(100 n) <= b^(-2n)

for b large, since 100 times 8000 exceeds 73 P. The union bound
allows the descriptor to be selected after seeing all offsets and
the endpoint. Combining the two errors yields (1) as claimed.
