# All fixed interaction orders admit a clock-packet bound

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Abbreviation: ACF26, version 1.
Status: complete auxiliary candidate; independent review requested.

This extends TCS26's third-order bound to every FIXED Taylor order,
with explicit order growth. It is not a convergent all-order amplitude
theorem. The exact class is TCS26's finite disjoint-mark outgoing-phase
Fourier-measure proper class, not arbitrary measurable target rows.

## 1. Statement and sources

Retain the full row, actual law, normalization and R_K convention of
TCS26 v1, fourier_third_interaction_joint_clock_packet_schur_bound.md,
blob 094d76e2b37a50ce824fb5d25022ebdc122c27a1. Its independent root
audit is b20bd30323aa4c0e80187dc639e3fc90e46996f1.

In particular the phase is n_j.x+(zeta_j-t n_j). Its fixed outgoing
focal labels make every prefix affine in the SAME physical observation
time. Arbitrary time-dependent label routing is not inserted.
All original stable marks and real unwrapped velocities remain.

For K>=1, N>=1, and h>0, there are constants C and A depending only
on d,sigma,a0,h, with A also chosen explicitly below, such that

    int_h^{2h} sum_{N<=|n|<2N}|R_K(t;n,0)|^2 dt
       <= M^2 C^K (K+1)^A
                    (K+log N)^{K-1}/N.                   (ACF1)

One may take A=1+(d+1)(1+sigma)/sigma after increasing C.
As usual R_K is the Taylor COEFFICIENT; the Kth derivative is K!R_K.
For every fixed s<1/2 this implies

    ||R_K||_{L2([h,2h];H_x^s)}
       <= M C_s^K (K+1)^{A/2} sqrt((K-1)!).             (ACF2)

Neither inequality claims that the actual full marginal belongs to
this Sobolev space at an arbitrary nonzero amplitude. In particular,
the majorant supplied by ACF2 does not converge when multiplied by
any fixed nonzero amplitude and summed in K.

The proof uses the exact DWG word and row-mass formulas cited in
TCS26, plus the clock envelopes and scalar packet geometry proved
there. The extension below reconstructs the order dependence.

## 2. Scalar band envelopes with a fractional power

Write L=N^{-sigma/(1+sigma)}, delta=1/N. Let a be uniform on
[qL,(q+1)L], t uniform on a time cell of width delta in the fixed
bounded observation interval, and let c be independent of a,t with
ANY distribution on [0,2hm]. Here m>=0 is an integer; c=0 is allowed.

For fixed S,Z define

    R=|(a+c)(n+S)+Z-tS|+|n+S|^{1/(1+sigma)}.

For 0<alpha<=1 there are deterministic dyadic majorants
P_ell=P_ell(S,Z,q,m,N) and G_k=G_k(S,Z,q,m,N,alpha) such that,
uniformly over REAL N<=|n|<2N, time cells and the law of c,

    P(2^ell<=R<2^{ell+1})<=P_ell,
    E[g(R/2^k)^{1/alpha}]<=G_k,

and

    sum_ell P_ell^alpha + sum_k G_k^alpha
       <= C[alpha^{-1}+log N+log(m+q+2)].                  (ACF3)

Here g(s)=min(s^{2-sigma},s^{-sigma}) as in TCS2. The majorants do
NOT depend on the clock distributions which create the bounded c.
This stronger placement of the uniformity is what allows the
backward label/band summation below.

To verify ACF3, repeat TCS Section 3 with the longer c interval.
If |S|>=4N, the a variable gives U=c0|S|L, while variation from
the common center Z_q=Z+qLS, including the complete c range, is
bounded by

    D=C_h[(m+1)|S|+(q+m+1)NL].

If |S|<4N, the same a/t dichotomy gives fixed U>0 and
D=C_h N(q+m+2). The floor is included in D. In both cases
P(R<=r)<=C min(1,r/U), uniformly over c. If |Z_q| dominates D,
R lies in a common fixed-factor annulus. Otherwise R<=C D,
and

    1+log_+(D/U)<=C_h[1+log N+log(m+q+2)].

An explicit band majorant in the second case is
min(1,C2^ell/U) for 2^ell<=C D and zero above, after adjusting
endpoint constants. Its alpha-power sum has lower tail O(1/alpha),
a logarithmic intermediate count, and no upper tail.

For G_k, use g<=1. At scales 2^k<=U, a dyadic annular decomposition
gives E[g(R/2^k)]<=C(2^k/U)^gamma for a fixed
0<gamma<min(1,sigma). Therefore E[g^{1/alpha}] is no larger.
After the alpha power this tail sums to O(1/alpha).
For 2^k>=C D use
E[g^{1/alpha}]<= (C D/2^k)^{(2-sigma)/alpha};
its alpha power has an order-independent summable upper tail.
The far-center case is identical with a common fixed-factor annulus.
These are simultaneous majorants for all c laws, proving ACF3.

## 3. Exact prefix functional before the last transition

Fix K>=2 and the first signed prefix S1,Z1. Put m=K-2.
The first waiting age is a, and subsequent waiting gaps are
c_2,...,c_{K-1}>0. Let

    b_j=a+c_2+...+c_j, b_1=a,
    H_j=n+S_j,
    y_j=b_j H_j+Z_j-tS_j,
    R_j=|y_j|+|H_j|^{1/(1+sigma)}.

Here S_j,Z_j are the TRUE signed prefixes of the first j labels.
For a fixed sequence of labels j_2,...,j_K define

    F_word(n,t)=
       int_{a>0,c_r>0,b_{K-1}<t} Gamma_N(a)
          product_{r=2}^{K-1}
            {A_{B_{j_r}}(y_{r-1}+c_r H_{r-1})
             exp[-b0 int_0^{c_r}|y_{r-1}+uH_{r-1}|^sigma du]}
          beta_{B_{j_K}}(R_{K-1})
                  dc_2...dc_{K-1} da.                    (ACF4)

For K=2 the product and gap integrations are empty, giving exactly
TCS10's one-prefix functional. The definition is zero outside
0<t<=2h. Its original waiting-age simplex is explicit.

The common prefix claim is

    sum_{j_2,...,j_K} sup_{n,T}
       delta^{-1}int_T^{T+delta}F_word(n,t)dt
                               <=[C(K+log N)]^{K-1}.      (ACF5)

The two signs of each cosine can be included in the label sum
by changing C. No common frequency support or mark matching is
assumed.

## 4. Product dominating packets retain all band correlations

Partition the first age into its q blocks, with the TRUE first-clock
bound Gamma_N(a)<=w_q/L from TCS6. For every r=2,...,K-1, partition
the ACTUAL incoming R_{r-1} into bands

    I_{r-1,ell_{r-1}}=1_{2^{ell_{r-1}}<=R_{r-1}<2^{ell_{r-1}+1}}.

TCS4 bounds the rth waiting density on that band by

    C beta_{B_{j_r}}(2^{ell_{r-1}})
       2^{ell_{r-1}sigma}Psi_*(c_r2^{ell_{r-1}sigma}).      (ACF6)

The actual simplex gives 0<c_r<2h. Retain each of these bounds,
then enlarge the remaining condition b_{K-1}<t to the resulting
rectangle only as a POSITIVE majorization. The first age is
enlarged to its full q block. These steps deliberately forgo
any ordered-simplex factorial.

After all ell's are fixed, the dominating c densities have
uniformly bounded mass and may be normalized. They are independent
under this PRODUCT REFERENCE measure, with supports [0,2h].
They are NOT asserted to be independent actual waiting times.
Every indicator I_{j,ell_j} remains in the integrand; it carries
the original correlation with the common a,t and earlier gaps.

Take alpha=1/(m+1)=1/(K-1). For the last mark use its radial
decomposition TCS2. Holder with m+1 factors gives

    E[(product_{j=1}^m I_{j,ell_j}) g(R_{m+1}/2^k)]
       <=(product_{j=1}^m P_{j,ell_j}^alpha) G_k^alpha.     (ACF7)

The marginal extra age in R_j is c_2+...+c_j, a sum supported
in [0,2hm] and independent of a,t in the dominating product
measure. Hence ACF3 supplies P_{j,ell_j} uniformly over all
already fixed clock scales. It depends on its TRUE prefix
S_j,Z_j, but not on any choice of their clock distributions.
The same is true of the last G_k.

Summing the final mark j_K by disjointness, followed by k,
costs at most

    B_q=C[K+log N+log(K+q)].

The remaining factors are

    product_{r=2}^{K-1} beta_{B_{j_r}}(2^{ell_{r-1}})
       product_{j=1}^{K-2} P_{j,ell_j}^alpha.

Now sum BACKWARDS. The last remaining label j_{K-1} has the
common beta budget at 2^{ell_{K-2}}, while P_{K-2,ell_{K-2}}
depends only on the PRECEDING prefix. Thus that label sum costs
C. Sum ell_{K-2} using ACF3, costing B_q. Repeat with
j_{K-2}, then ell_{K-3}, down to j_2 and ell_1. This proves
a bound C^K B_q^{K-1} for the q block, including all normalized
clock masses. Absorb the structural exponential factor into C.

Finally sum its actual w_q. The fast first-clock tail gives

    sum_q w_q[K+log N+log(K+q)]^{K-1}
                       <=[C(K+log N)]^{K-1}.              (ACF8)

For example, w_q has an exponential tail even after any fixed
polynomial factor; log(K+q)<=log K+q, and the L^{K-1} norm of
q under that tail is O(K). Minkowski proves ACF8.
This establishes ACF5 with its stated sum/sup order.

The backwards order is essential: summing a band before the
subsequent mark would lose the common beta budget. Discarding
all band indicators before Holder would instead produce
infinitely many uncontrolled clock scales.

## 5. From prefixes to the Kth coefficient

Use DWG's exact word formula on 0<tau1<...<tauK<t.
Let W_K be the entire positive word weight at damping a0.
The exact row-mass estimate is W_K<=a0^{-K}. Since the initial
characteristic factor has modulus <=M,

    |R_K(t;n,0)|^2<=M^2 a0^{-K} W_K(t,n).                  (ACF9)

Partition the ORIGINAL simplex according to a free interval
of length at least t/(K+1). There are K+1 choices; ties are
assigned once. Split the damping equally. One half retains
all waiting-clock factors with damping a0/2; the other gives
the long-interval frequency localization.

Uniformly over interval endpoints in [0,2h], affine norm
equivalence gives the weaker but convenient localization
constant

    kappa_K=c_h(K+1)^{-(1+sigma)}.

If the long interval follows prefix j<K, its factor can be
bounded by

    exp[-kappa_K(|n+S_j|^sigma+|Z_j-tS_j|^sigma)].

For the final interval it can be bounded by

    exp[-kappa_K(|n+S_K|^sigma+|tn+Z_K|^sigma)].

The first-interval case directly gives exp(-kappa_K|n|^sigma).
These bounds follow by rescaling an interval of length
h/(K+1); converting its intercept back to age zero costs
only the displayed additional power of K.

For j>=1, integrate the later K-j interactions by their
positive row-mass bound at damping a0/2. Integrate the jth
waiting clock using the integral of TCS3. Its remaining cost
is the last beta factor of the j-prefix functional. The
first label has the COMMON beta(R0) budget from TCS5.
Apply ACF5 with j in place of K to the intermediate labels.
For j=1 there is no logarithmic prefix cost.

The spatial lattice sum is bounded by

    C(1+kappa_K^{-d/sigma}).

When the time slope has magnitude >=N/2, the weighted
1/N-cell argument costs

    (C/N)(1+kappa_K^{-1/sigma}).

When that slope is smaller, the spatial frequency has
magnitude >=N/2; its exponential absorbs N^{d+1} at the
same polynomial cost. The first interval uses that case
directly. Thus every long-interval choice costs at most

    C_h(K+1)^{(d+1)(1+sigma)/sigma}/N

times its true prefix bound. All row-mass and clock constants
are at most C^K. Summing K+1 choices and using j<=K proves
ACF1 with A=1+(d+1)(1+sigma)/sigma.

No waiting-clock simplex factor is credited in this step.
The full source-time and incoming-symbol orientation remain
those of DWG.

## 6. The coefficient norm and the precise factorial gap

Dyadically sum ACF1 with Sobolev weight N^{2s}, s<1/2.
For a fixed a_s>0, the scalar series is bounded by

    sum_{ell>=0} exp(-a_s ell)(K+ell)^{K-1}
                                 <=C_s^K (K-1)!.

One direct proof uses x^{K-1}/(K-1)!<=exp(x) with
x=a_s(K+ell)/2, then sums the remaining geometric tail.
The harmless log(2) factors are absorbed into C_s.
The zero mode vanishes for K>=1 by mass conservation
(or can be bounded separately by ACF9).
This proves ACF2.

ACF2 supplies a square-root-factorial UPPER bound on the
coefficient norms. It does not say that the actual norms
grow at that rate. But the corresponding majorant

    sum_K |epsilon|^K C_s^K (K+1)^{A/2}sqrt((K-1)!)

diverges for every epsilon!=0, so this estimate alone
justifies no all-order amplitude sum.

The missing property is stronger than a fixed-order prefix
estimate. One needs a norm retaining enough ordered-clock
structure to give a genuinely summable full amplitude
resolvent, or a separate actual-law communication mechanism.
A claimed ordered-log factorial must be proved before the
positive simplex enlargements used above; it cannot be
recovered afterward.

Even a bound with an additional 1/(K-1)! at the dyadic
squared-norm level would require a careful amplitude
Cauchy/Schwarz summation and a contrast-dependent power
calculation. It would not automatically show that a
positive gain survives every |epsilon|<a0.

The established advance is ACF5 and ACF1 for every FIXED
order in the stated proper class. The actual arbitrary-
contrast full-law spatial density/overlap and the
unrestricted classical target remain unresolved.
