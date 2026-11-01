# Two fixed focal planes: exact resets and a calibrated ladder compiler

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: explicit admissible constructions and lower bounds in d=1.
The compiler proved here is restricted to the buffered descending
geometric ladder described below. It is not a compiler for arbitrary
packets, and it supplies no failure of spatial L2 occupation or of the
general Holder target.

Let 0<sigma<2, p=1+sigma, a0>epsilon>0, and
nu(dw)=|w|^(-1-sigma)dw. Both fixed focal times in this note are

    tau_0=0,       tau_1=-1.

Every nonzero Fourier write belongs to one of the two planes

    m+s n=0,       or       m+(s+1)n=0.               (TFC1)

Neither focus lies in the terminal observation interval [1,2].

## TFC1. Exact algebra of a two-focus pure-velocity write

At physical time s make the first write

    (n_1,m_1)=(-A,sA),

and at an earlier physical time u<s make the second write

    (n_2,m_2)=(A,-(u+1)A).

If the pre-first state is (X,Y), the post-second state is exactly

    (X, Y+(s-u)X-A).                                 (TFC2)

Indeed the first write changes X to X-A and Y to Y+sA. Free motion
adds (s-u)(X-A), and the second write adds -(u+1)A. The A-dependent
terms sum to -A. Thus, relative to free motion over s-u, the pair is
exactly the virtual write (0,-A), with no small-separation approximation.

This algebra alone does not compare rates or probabilities. Those are
paid below by separate calibrated mark bands and flight durations.

## TFC2. A two-event reset at any fixed nonfocal terminal time

For a terminal center t_k in [1,3/2] and a large spatial frequency N,
take the first write at physical s to be

    n_1=-N(t_k+1),       m_1=-s n_1,

and the second write at u<s to be

    n_2=N t_k,          m_2=-(u+1)n_2.

Starting from terminal (t,N,0), after the two writes the state is

    (Xi,Eta)=(0,N(t-t_k)),                            (TFC3)

independently of the event times s,u. For example the ordinary oblique
coordinate eta+s xi starts at tN; the first group changes it by zero,
and the second changes it by -n_2=-N t_k. Their total spatial write is
-N. At t=t_k this is an exact reset to (0,0).

Put H=N^(-sigma/p). The first event can occur throughout
[t_k-2H,t_k-H], on physical marks of size N^(-1/p). Its incoming
velocity frequency is comparable to N H=N^(1/p), so its integrated
free hazard is bounded and its time times mark-rate scale is one.
After this event the velocity frequency is comparable to N. Let the
second event follow after a backward duration in [N^(-sigma),2N^(-sigma)],
on marks of size N^(-1). Its hazard and time times mark-rate scale
are likewise bounded. Both selected Fourier branches therefore cost
only c epsilon each, with c independent of N.

The explicit same-coefficient implementation in TFC3--5 proves this
statement, including uniform cosine lower bounds. In particular there
are actual coefficients supported on just the two fixed planes TFC1
whose characteristic at (t_k,N,0) is at least c epsilon^2 for arbitrarily
large N. Thus no uniform pointwise spatial Fourier decay away from the
finite focal set {0,-1} follows merely from belonging to its two planes.
This is a pointwise obstruction; its occupation mass still has to be
counted, as below.

## TFC3. One actual coefficient containing all selected subset words

Choose A_min sufficiently large that

    4 A_min^(-sigma)/(1-4^(-sigma))<=1/8.

Use the levels A_j=A_min 4^j, 0<=j<J, with J maximal subject to

    A_(J-1)<=N^(1/p)/100.

Thus J=(log N)/(p log 4)+O(1). For every level use two symmetric,
disjoint physical mark bands

    W_(j,0)={w:(1/20)/A_j<=|w|<=(1/16)/A_j},
    W_(j,1)={w:(1/10)/A_j<=|w|<=(1/8)/A_j}.

Bands of different levels are also disjoint: the upper endpoint at
level 4A is at most (1/32)/A, below the lower endpoint (1/20)/A at
level A. On these bands put, respectively,

    k(s,x,v,w)=a0-epsilon cos(-A_j x+s A_j v),
    k(s,x,v,w)=a0-epsilon cos(A_j x-(s+1)A_j v).       (TFC4)

These implement the two writes in TFC2 for every physical time.

For the outer pair use two further symmetric mark bands

    W_out,0={w:(1/2)N^(-1/p)<=|w|<=(3/5)N^(-1/p)},
    W_out,1={w:(1/20)/N<=|w|<=(1/16)/N}.

They are disjoint from each other and from all inner bands for large N.
In fact the lowest inner mark endpoint is at least 5N^(-1/p), whereas
the outer first band ends at (3/5)N^(-1/p).

Choose centers t_k in [1,3/2] separated by 4H, including t_1=1. Their
number is comparable to H^(-1). Define the disjoint time intervals

    I_k=[t_k-2H,t_k-H],
    J_k=[t_k-(5/2)H,t_k-H/2].

On W_out,0 during I_k put the negative cosine with
n_1=-N(t_k+1), m_1(s)=-s n_1. On W_out,1 during J_k put the negative
cosine with n_2=N t_k, m_2(s)=-(s+1)n_2. Use k=a0 on inactive portions
of those bands and on all other marks.

At every (s,w) there is at most one cosine. The perturbation has Fourier
variation exactly epsilon where active and zero elsewhere. The kernel
is Borel, increment-even, and lies in [a0-epsilon,a0+epsilon]. Every
write satisfies one of TFC1's two fixed-plane relations. For each finite
N there are finitely many bands, all bounded away from zero. The actual
law from (X_0,V_0)=(0,0) can be constructed by the baseline stable jumps
outside those bands and bounded-rate interlacing inside them.

Because all Fourier perturbation weights are negative, the Duhamel
operator is minus a positive operator S. Its exact characteristic is

    f_N=sum_(r>=0) S^r F_0,

with convergence in the bounded Fourier norm since ||S||<=q. Here the
free characteristic F_0 is strictly positive. All words therefore have
nonnegative contributions; unselected words cannot cancel the lower
bounds below.

## TFC4. Selected subset histories and their uniform rate bounds

For a subset E of the J levels write S_E=sum_(j in E) A_j. Fix small
constants delta_0,e_0>0, independent of N, and consider

    |xi-N|<=delta_0,
    |t-(t_k+S_E/N)|<=e_0/N.                          (TFC5)

The total level sum is at most (4/3)A_(J-1), so S_E/N<=H/75.
The first event is integrated over s_0 in I_k. The second outer event
occurs at s_1=s_0-h_0 with h_0 in [N^(-sigma),2N^(-sigma)]. For large N,
2N^(-sigma)<=H/2, so s_1 belongs to J_k and selects the correct second
outer cosine.

Write xi=N+delta and N(t-t_k)=S_E+e. After the outer pair the exact
state at physical time s_1 is

    Xi=delta,
    Eta=S_E+e+(t-s_1)delta.                           (TFC6)

Now order the selected levels in decreasing order. For each next level A,
wait a backward duration in [A^(-sigma),2A^(-sigma)], select its first
branch on W_(j,0), wait another duration in that same interval, and
select its second branch on W_(j,1). TFC2 removes A exactly while
restoring Xi=delta. After any number of completed pairs, the state is

    Xi=delta,
    Eta=S_remaining+e+(t-s)delta.                     (TFC7)

The sum of all inner pair durations is at most
4 A_min^(-sigma)/(1-4^(-sigma))<=1/8, independently of the subset size.
For large N all these event times stay in [1/2,2]. The original time
constraint of the Duhamel simplex is therefore respected for every
independent choice of the displayed duration intervals.

When a level A is next, the remaining sum is between A and 4A/3. Thus
the incoming velocity on its first band is comparable to A. During
the intermediate flight its exact form is

    S_remaining+s A+e+(t-s)delta,

so it is again comparable to A because 1/2<=s<=2. The spatial frequency
there is delta-A, but this creates no unaccounted velocity error: it is
already included in the exact formula. On the two inner bands the
absolute cosine arguments stay in fixed compact subintervals of (0,pi).
For example, after reducing delta_0,e_0 relative to A_min, the first
argument lies between .04 and .09, and the second between .13 and .45.
Hence 1-cos(Eta w) has a uniform positive lower bound for both mark
signs and both selected Fourier branches.

Each inner band has nu mass comparable to A^sigma, each allowed duration
has length A^(-sigma), and the integrated free hazard on each flight is
bounded above by a structural constant. Each of its two interactions
therefore contributes at least c epsilon.

For the first outer event, t-s_0 is comparable to H, its incoming
velocity is comparable to N^(1/p), and its band mass is comparable to
N^(sigma/p). Its free hazard is O(N^sigma H^p)=O(1), and its allowed
time length is H. Its cosine argument stays, for large N, in a compact
subinterval such as [.4,1.4] of (0,pi).

During the short outer intermediate flight, the exact velocity is

    N(t+s t_k)+(t-s)delta,

which lies between fixed positive multiples of N. Its free hazard is
O(N^sigma N^(-sigma))=O(1), and its selected mark band has mass
comparable to N^sigma and a uniformly positive cosine factor. Thus
the second outer interaction also contributes at least c epsilon.

After every selected level has been removed, Xi=delta and
Eta=e+(t-s)delta. The remaining free characteristic before physical
time s is bounded below by a fixed c_0>0. This factor is not raised to
the number of levels. All constants can therefore be chosen independent
of N,k,E and its cardinality, yielding

    f_N(t,xi,0)>=c_0(c epsilon)^(2(|E|+1))
                       throughout the bin TFC5.       (TFC8)

This proves the promised rate-compatible restricted compiler. It pays
two actual interactions for every virtual ladder subtraction and two
for the outer reset. It neither pairs arbitrary incompatible Fourier
atoms nor ignores an intermediate flight.

## TFC5. Full-series Sobolev exponent loss already occurs with two foci

Different subsets have distinct sums, separated by at least A_min,
because their base-four digits are zero or one. Choosing 2e_0<A_min
makes their terminal time bins disjoint. The centers belonging to
different k are separated by 4H, while all subset offsets are at most
H/75. Thus all bins in TFC5 are mutually disjoint in time, with a common
fixed-width frequency interval about N.

There are order H^(-1) outer cells, and every time-frequency bin has
measure comparable to 1/N inside [1,2]. The empty-subset bin at the
first center t_1=1 may be clipped to half its length, which only changes
that fixed comparison constant. Squaring TFC8 and summing the bins gives

    integral_1^2 integral_(N-delta_0)^(N+delta_0)
                                      |f_N(t,xi,0)|^2 dxi dt
       >=C epsilon^4 N^(-1/p)
                       sum_(j=0)^J binom(J,j)(c epsilon)^(4j)
       =C epsilon^4 N^(-1/p)[1+(c epsilon)^4]^J.       (TFC9)

The empty subset is included: it is exactly the outer two-write reset
from TFC3, with terminal center t_k. For fixed positive epsilon,

    TFC9 >=C' epsilon^4 N^(-delta_two),
    delta_two=[1-log_4(1+(c epsilon)^4)]/p.            (TFC10)

Decrease c if necessary so c a0<=1/2. Then
0<delta_two<1/p. It follows that a coefficient-uniform full-series
occupation H^b bound fails for b>delta_two/2, including a nonempty
interval below the fixed-order threshold 1/(2p).

This is a quantitative limitation on uniform high Sobolev gains in
the two-fixed-focus packet class. The lower bound still tends to zero;
it proves no failure of L2 occupation, no singular spatial occupation,
and no failure of Holder regularity. For each fixed N the coefficient
has bounded spatial Fourier support, so the positive reset theorem
also supplies spatial smoothing with constants allowed to depend on N.

The construction explains why simply replacing one fixed focal plane
by finitely many fixed planes loses the single-focus conserved-frequency
argument: two groups already implement cheap compatible pure-velocity
excursions and all descending ladder subset chronologies. A general
finite-focus occupation upper bound would need to control those loops
and their packing, rather than claim a common conserved zeta.
