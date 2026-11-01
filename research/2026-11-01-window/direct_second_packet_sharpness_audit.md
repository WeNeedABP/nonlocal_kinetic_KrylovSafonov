# Compatible coefficients attain the second-order shell logarithm

Date: 2026-11-01. Auditor/derivation: `/root/direct_route/audit_ock`,
independently checking the construction proposed by `/root/direct_route`.
Status: **PASS**, with the explicit choices and domain checks below.
This is sharpness of a finite-order Fourier estimate, not a singular-law
construction or a resolution of the full Neumann summation problem.

## SPS1. Statement

Fix d=1, 0<sigma<2, a0>epsilon>0, p=1+sigma, and 0<a<b. For every
sufficiently large N there is ONE admissible Borel coefficient with
per-mark Fourier total variation at most epsilon and an initial point
mass at (x,v)=(0,0), such that its exact Duhamel operator satisfies

    integral_a^b dt integral_N^(N+delta_xi)
                      |T^2F0(t,xi,0)|^2 dxi
           >=c epsilon^4 N^(-1/p) log N.               (SPS1)

Here delta_xi,c>0 are independent of N. The lower bound matches the
power and logarithm in the uniform second-order shell upper bound.
The coefficient is fixed across all time/frequency bins used at this N;
no frequency is selected depending on the terminal Fourier test.

## SPS2. A single admissible coefficient

Let delta=min(a/4,(b-a)/8,1), eta=1/100, and
delta_xi=eta/(1+b). Put H=N^(-sigma/p). Choose centers t_k with spacing
4H in [a+2delta,b-2delta], and define the disjoint outer-time cells

    I_k=[t_k-2H,t_k-H].

For sufficiently large N their number K_N is at least c_(a,b)H^(-1).
Choose A_min>=1 large enough that

    2 A_min^(-sigma)/(1-4^(-sigma))<=delta/2.

Use levels A_j=A_min 4^j, j=0,...,J_N-1, where J_N is maximal subject
to A_(J_N-1)<=N^(1/p)/20. Thus J_N>=c_sigma log N for large N.
The slightly smaller 1/20 ceiling also accommodates the fixed-order
subset extension below.

The outer mark band and the inner level bands are

    W_out={w: (1/2)N^(-1/p)<=|w|<=(3/5)N^(-1/p)},
    W_j={w: 1/A_j<=|w|<=(11/10)/A_j}.

All these bands are disjoint. Different W_j are separated by their
factor-four scale ratio; the smallest inner |w| is at least
20N^(-1/p), far above W_out.

On W_out and s in I_k set the Fourier perturbation to

    epsilon cos[-N x+N(s-t_k)v].

On W_j, at EVERY time, set it to epsilon cos(-A_j v). Set the perturbation
to zero elsewhere. Add the baseline a0. This defines one real increment-even
Borel coefficient in [a0-epsilon,a0+epsilon]. At each time and mark there
is at most one cosine, with positive Fourier atoms of mass epsilon/2 at
each of its two opposite frequencies, so the total variation is epsilon.
For each N this is a finite collection of mark bands away from zero, and
its actual-law existence is also covered by the finite-rate interlacing
construction in BCS3.

All Fourier atoms have positive weights. With initial point mass at the
origin, F0 is a positive real exponential. The positive Duhamel kernel
therefore makes every word contribution to T^2F0 nonnegative. It is
legitimate to retain only the branches specified next.

## SPS3. Constant lower bound on each compatible output bin

Fix k,j and let

    xi in [N,N+delta_xi],
    t in J_(k,j)=[t_k+A_j/N-eta/N,t_k+A_j/N+eta/N].

For the later interaction take any s in I_k, w1 in W_out, and the
Fourier atom (n1,m1)=(-N,N(s-t_k)). Then h=t-s is comparable to H,
uniformly in k,j,N; for large N, 0.9H<=h<=2.2H. The outer phase
h xi w1 stays, in absolute value, in a fixed interval such as [0.4,1.5].
Thus 1-cos(h xi w1) is bounded below by a positive constant. Its damping
exp[-a0 c_sigma h^p |xi|^sigma/p] is also bounded below uniformly,
because H^p N^sigma=1.

The post-interaction frequencies are

    X=xi-N,
    A=h xi+N(s-t_k)=N(t-t_k)+h X.

Consequently |X|<=delta_xi and |A-A_j|<=2eta. This cancellation holds
throughout the whole cell I_k; it does not require selecting s depending
on the test xi or t.

For the earlier interaction choose the elapsed middle duration

    kappa=s-u in [A_j^(-sigma),2A_j^(-sigma)],

the mark w2 in W_j, and Fourier atom (n2,m2)=(0,-A_j). All these u are
positive and buffered: the total possible earlier displacement is at
most delta/2, while s>=a+2delta-2H. The middle endpoint frequency is

    B=A+kappa X,

so |B-A_j|<=3eta. During the middle flight the velocity frequency stays
between 0.9A_j and 1.1A_j, and its duration is at most 2A_j^(-sigma).
The full middle damping is therefore bounded below by a positive constant.
The inner phase |B w2| lies in a compact interval such as [0.9,1.3],
so its mark factor is bounded below as well.

After the earlier shift, X2=X and Y2=B-A_j. Hence

    integral_0^u |Y2+r X2|^sigma dr<=b(4eta)^sigma,

and F0(u,X2,Y2) has a uniform positive lower bound. No initial characteristic
phase is lost, because that characteristic is identically one.

Finally the actual integration volumes balance their stable rates:

    |I_k| nu(W_out)=c_sigma H N^(sigma/p)=c_sigma,
    A_j^(-sigma) nu(W_j)=c_sigma.

Both selected Fourier atoms contribute epsilon/2. All four damping/mark
factors above are uniformly positive. Thus

    T^2F0(t,xi,0)>=c epsilon^2                    on every J_(k,j)
                                                  and the fixed xi interval.
                                                               (SPS2)

## SPS4. Counting disjoint bins proves SPS1

Within one cell, adjacent centers differ by
(A_(j+1)-A_j)/N=3A_j/N, much more than the bin width 2eta/N. Across
different cells, all bins belonging to t_k lie between t_k and
t_k+H/10 for large N, whereas consecutive t_k differ by 4H. Thus all
J_(k,j) are disjoint and lie in [a,b]. Their total length is

    K_N J_N (2eta/N)>=c H^(-1)N^(-1)log N
                           =c N^(-1/p)log N.

Integrating the square of SPS2 over these bins and the common frequency
interval of length delta_xi proves SPS1. This is sharpness for the
actual operator with one compatible coefficient, not merely the enlarged
supremum kernel used in SPK's upper bound.

## SPS5. A compatible fixed-order subset extension

The SAME coefficient also gives, for each fixed integer r>=2 and large
enough N,

    integral_a^b dt integral_N^(N+delta_xi)
                         |T^rF0(t,xi,0)|^2 dxi
      >=(c epsilon)^(2r) N^(-1/p) binomial(J_N,r-1),   (SPS3)

after adjustment of a structural prefactor independent of N,r.

For a subset of r-1 distinct levels, set S=sum A_j and place the output
bin at t_k+S/N, with the same width 2eta/N. Select the outer branch as
before, giving velocity frequency S+O(eta). Then write the selected
negative levels in decreasing order. At a flight whose next written
level is A_j, the remaining sum lies between A_j and (4/3)A_j. Choose
its duration in [A_j^(-sigma),2A_j^(-sigma)] and its mark in W_j.
Both its damping and mark factor have fixed positive lower bounds:
the mark phase stays, for example, in [0.9,1.6].

The total duration of ALL such inner flights is at most
2 A_min^(-sigma)/(1-4^(-sigma))<=delta/2, independent of r. The small
spatial frequency X is unchanged by inner writes, so its accumulated
velocity-frequency error is also uniformly small. After the final write
the remaining frequencies are bounded exactly as in SPS3, and the free
payoff remains uniformly positive. Every flight/mark integration has
constant rate-volume product. This proves T^rF0>=(c epsilon)^r on each
selected output bin, after reducing c if necessary to absorb the single
free-payoff constant.

All subset sums are distinct and separated by at least A_min, because
they have base-four digits zero or one. Their maximum is at most
(4/3)A_(J_N-1)<=N^(1/p)/15, so they remain within the same disjoint
cell neighborhoods. There are binomial(J_N,r-1) subsets of size r-1,
which proves SPS3 by the previous bin count.

For fixed r this realizes the power (log N)^(r-1), with the combinatorial
factor 1/(r-1)! arising from the number of COMPATIBLE distinct subsets.
It does not prove a corresponding factorial denominator in the general
upper bound, which permits all coefficient measures and all repeated
shifts.

If all cosine amplitudes are changed to -epsilon, write T=-S with S a
positive Fourier integral operator. Then the exact Neumann series is
sum_(r>=0) S^r F0, and all its terms are nonnegative. The selected lower
bounds remain valid and no alternating cancellation occurs in that
modified family. This observation alone gives no divergent occupation
norm or singular measure: the disjoint subset counts and their small
amplitudes must still be summed quantitatively.

## Audit verdict and limit

The proposal's time-cell cancellation, stable mark/time balances,
buffering, positivity, and bin count are all valid. The second-order
shell logarithm and power are attained within the permitted coefficient
class. The fixed-order subset extension is compatible as well. No claim
about summing arbitrary high-order packets or the unrestricted target
follows from this lower family.
