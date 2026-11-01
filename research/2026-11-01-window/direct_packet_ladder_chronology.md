# A compatible ladder chronology bound and its amplification limit

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved restricted chronology lemma. Its mark/level calibration and
constant incoming spatial frequency X=0 are explicit. No arbitrary-packet
spatial occupation upper bound follows from it.

## PLC1. All permutations of distinct geometric levels

Let A_1,...,A_k be distinct members of a geometric ladder {B^j}, B>1,
or more generally let their decreasing rearrangement satisfy
A_(i+1)<=r A_i with r=1/B<1. For a permutation pi define

    P_pi=product_(i=1,...,k)
                    A_(pi_i)/(sum_(j=i,...,k) A_(pi_j)),
    Z_sigma(E)=sum_(permutations pi of E) P_pi^sigma.

Then

    Z_1(E)=1,
    Z_sigma(E)<=1,                                      sigma>=1,
    Z_sigma(E)<=product_(m=1,...,k) C_m
                  <=C_infinity^(k-1),                  0<sigma<1, (PLC1)

where

    C_m=[(1-r)/(1-r^m)]^sigma
                            (1-r^(sigma m))/(1-r^sigma),
    C_infinity=(1-r)^sigma/(1-r^sigma).

In particular the sum has exponential rather than factorial growth,
uniformly over every selected subset and its gaps. For a one-element
subset it equals one.

The identity at sigma=1 does not need geometric spacing. P_pi is exactly
the probability of a size-biased sampling permutation: choose the next
remaining level with probability A_j divided by the remaining sum. Those
probabilities sum to one over all complete permutations. Raising their
values to a power sigma>=1 and summing proves the second assertion.

## PLC2. Proof of the stronger concave-power and closed-product bound

For a state E with m remaining levels, write S=sum_E A_j and p_i=A_i/S
in decreasing order. Its next-step power weight is sum_i p_i^sigma.
Among m positive probability vectors with p_(i+1)<=r p_i, the normalized
geometric vector

    g_i=(1-r)r^(i-1)/(1-r^m),       i=1,...,m,

is the least concentrated. To check this directly, fix l<m. The ratio
condition gives lower bounds p_i>=p_l r^(i-l) for i<=l and upper bounds
p_i<=p_l r^(i-l) for i>l. Hence

    (sum_(i>l) p_i)/(sum_(i<=l) p_i)
                         <=(r^l-r^m)/(1-r^l),
    sum_(i<=l) p_i >= (1-r^l)/(1-r^m)=sum_(i<=l)g_i.

Thus p majorizes g. For 0<sigma<1, concavity gives

    sum_i p_i^sigma<=sum_i g_i^sigma=C_m.

This last implication can be verified without an external majorization
theorem: prefix domination implies
sum_i(p_i-t)_+>=sum_i(g_i-t)_+ for every t, since each positive-part sum
is the maximum over prefix length l of (prefix sum)-lt. Therefore
sum_i min(p_i,t)<=sum_i min(g_i,t). Integrate against
sigma(1-sigma)t^(sigma-2)dt and use
x^sigma=sigma(1-sigma)integral_0^infinity min(x,t)t^(sigma-2)dt.

The recursion

    Z_sigma(E)=sum_(j in E)(A_j/S)^sigma Z_sigma(E\{j})

now proves Z_sigma(E)<=product_(m=1)^k C_m by induction. Also C_1=1 and
C_m<=C_infinity: for x=r^m, the needed inequality
1-x^sigma<=(1-x)^sigma follows from concavity on [0,1]. This proves PLC1.

There is an alternative explicit product from inversions. If j larger
levels remain when A is chosen, then A/S<=r^j. The sum of these j values
is the inversion count relative to decreasing order. Thus for any sigma>0,

    Z_sigma(E)<=product_(m=1)^k
                      [1+r^sigma+...+r^(sigma(m-1))].  (PLC2)

Insert the next label into each possible position to prove this generating
function. PLC1 is sharper in the regimes stated above. Neither product
is claimed to be the exact partition function except at sigma=1.

## PLC3. Exact rate estimate for a calibrated mark band

The chronology weight comes from the following explicit one-dimensional
constant-frequency flight. Its incoming velocity frequency is S!=0 and
its spatial frequency is X=0, so the free damping over a duration tau is
exp(-a0 c_sigma |S|^sigma tau). A selected write of size +/-A is assigned
only to the calibrated band

    W_A={w:l/A<=|w|<=L/A},       0<l<L<infinity.

The Fourier mass of that selected write at each mark/time is at most
epsilon. Integration of the entire possible flight duration gives

    K_A(S)
      <=epsilon/[a0 c_sigma |S|^sigma]
                       integral_(W_A)(1-cos(Sw))|w|^(-1-sigma)dw
      <=C_band q Psi_sigma(A/|S|),                    (PLC3)

where q=epsilon/a0 and

    Psi_sigma(x)=x^sigma,             0<x<=1,
    Psi_sigma(x)=x^(-(2-sigma)),      x>=1.

Indeed substitute y=A w. On l<=|y|<=L the remaining integral is bounded
by C min((S/A)^2,1). The constants are explicit finite band integrals:
one may take

    C_band=max(2 integral_(l<=|y|<=L)|y|^(-1-sigma)dy,
                (1/2)integral_(l<=|y|<=L)|y|^(1-sigma)dy)/c_sigma.

Extending a finite time interval to the full positive axis only enlarges
this upper bound. Arbitrary time dependence of the coefficient is harmless
provided the selected Fourier mass remains at most epsilon on that band.

For positive subtraction with S equal to the sum of the remaining distinct
levels, every selected A satisfies A<=S. Multiplying PLC3 along a permutation
and applying PLC1 gives the compatible all-permutation bound

    total weight of these k-write chronologies
       <=(C_band q)^k Z_sigma(E)
       <=(C_band q)^k max(1,C_infinity^(k-1)).          (PLC4)

This is the requested no-factorial bound for the positive ladder model.
It keeps the same assigned mark bands and frequencies throughout each word.

The actual row contraction already gives a possibly sharper q^k bound on
the TOTAL mass of all accepted k-event paths when their bands are disjoint.
PLC4 has a different use: it explicitly retains the penalty for choosing
a small remaining level before a larger one, which is lost when a trace
estimate replaces all available writes by a pointwise frequency supremum.

## PLC4. Repeats must be counted as physical writes, not labeled copies

Allow multiplicities m_j of each distinct geometric level A_j and put
S=sum_j m_j A_j. There is one action "write -A_j" per active Fourier atom,
not m_j separate actions of the same mass. The correct recursion is

    Z(m)=sum_(j:m_j>0)(A_j/S)^sigma Z(m-e_j),
    Z(0)=1.

Since S>=sum_(j:m_j>0) A_j, the same geometric row bound yields exponential
growth C_infinity^(sum m_j) for sigma<1 and a bound one for sigma>=1.
For a single repeated level with multiplicity K, the sole word has weight
1/(K!)^sigma. Counting labeled identical copies as K! separate Fourier
choices would be an artificial overcount: identical atoms in a Fourier
measure merge, and the per-mark total variation budget does not grow with
the number of labels attached to them.

Without geometric separation, the abstract distinct-level partition can
grow much faster. Equal labeled weights formally give
Z_sigma=(k!)^(1-sigma). This explains why PLC1's concave-power estimate
cannot simply be used for arbitrarily dense, individually reweighted levels.
Actual overlapping mark bands must then retain their shared variation budget.

## PLC5. Signed excursions and a restricted small-q amplitude bound

For signed writes, S can change to S+A_j as well as S-A_j; it is no longer
the positive sum of unused levels, so the permutation interpretation fails.
An almost-canceling write may send S close to zero at order-q cost. At
S=0 and X=0 the event hazard vanishes, so no further write occurs until
some additional drift mechanism is introduced.

Within the CALIBRATED geometric ladder, PLC3 nevertheless pays both tails.
For any S!=0,

    sum_j Psi_sigma(A_j/|S|)
      <=1/(1-B^(-sigma))+1/(1-B^(-(2-sigma))).          (PLC5)

The first term pays A_j<=|S| and the second pays A_j>|S|. This holds for
finite ladders and for the full two-sided ladder. The bands can be chosen
disjoint by requiring B>L/l.

More quantitatively, fix 0<=theta<2-sigma and include both write signs.
Since |S+/-A|/|S|<=1+A/|S|, PLC3 gives the weighted row estimate

    sum_(j,sign) K_(j,sign)(S) |S+sign A_j|^theta
                               <=C_theta q |S|^theta, (PLC6)

where one valid constant is

    C_theta=2^(theta+1) C_band
       [1/(1-B^(-sigma))+1/(1-B^(-(2-sigma-theta)))].

Thus if q C_theta<1, the positive calibrated-ladder upper kernel K satisfies

    sum_(n>=0) K^n(|.|^theta)(S)
                        <=|S|^theta/(1-q C_theta).    (PLC7)

At theta=0 the actual unweighted row contraction q is better; the interest
of PLC6--7 is control of amplification in positive powers of the current
frequency. For theta>0 define the weight to be zero at S=0, where no
constant-frequency event is possible. These are restricted ladder-word
bounds, not estimates for a kinetic spatial trace or arbitrary affine flights.

## PLC6. Why the amplification tail does not extend to arbitrary packets

The penalty (|S|/A)^(2-sigma) for A>>|S| depends essentially on placing
the write A on marks |w|~1/A. The full per-mark Fourier class imposes NO
such relation between a Fourier write and the physical mark.

For a direct countertest fix S0>0, choose a mark band

    W={w:1/S0<=|w|<=(11/10)/S0},

and put the coefficient a0-epsilon cos(A v) on that band, with arbitrary
A>>S0, and a0 elsewhere. This is one admissible increment-even coefficient
with the same variation budget. At incoming velocity frequency S0 and
X=0, the selected +A write has integrated first-event weight

    [epsilon/(2a0 c_sigma S0^sigma)]
                      integral_W(1-cos(S0w))|w|^(-1-sigma)dw
                          >=c_sigma epsilon/a0,

independent of A/S0. Thus arbitrary amplification need not have any
decaying level-ratio cost. The calibrated tail PLC3 cannot be imported
into the full coefficient class merely from stable activity.

The restricted chronology lemma shows exactly where a useful exponential
word count is available, including repeats and signed calibrated excursions.
A general upper bound must additionally control uncalibrated writes and
their later return to the small free-payoff frequencies, or find another
same-coefficient mechanism. No such arbitrary-packet renormalization bound
is established here.
