# Sharp limiting labels have finite transverse pair crossings

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: auxiliary candidate; independent audit requested.
Inputs: LSP and SCL4 of
`../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`
at repository commit `334618b78943dc99502a3a640645c4ce9b95ac32`.
No conditional crossing-time absolute continuity is proved.

## SFC1. Deterministic finite-zero lemma

Let Y be continuous on [0,T], let W be cadlag, and let

    Y_t-Y_s=integral_s^t W_u du.

For any p>0 put

    D=inf_(t rational in [0,T), and t=T)
                 (|W_t|+|Y_t|^(1/p)).

If D>0, then Y has finitely many zeros on [0,T]. Indeed, infinitely many
zeros have an accumulation point t*. Continuity gives Y_t*=0. If they
approach t* from the right, the right limit W_t* must be zero: otherwise
W keeps a strict fixed sign on a right neighborhood and Y is strictly
monotone there. If they approach from the left, the same argument uses
W_(t*-) and shows that left limit is zero. In either case rational times
approaching t* have |W|+|Y|^(1/p) tending to zero, contradicting D>0.
The argument also covers accumulations at either endpoint.

Apply this with Y=X^0-X^1 and W=V^0-V^1. SCL4 gives for every coupling
of the opposite-tag limiting path laws

    P(D<exp(-R))<=C/R,   R sufficiently large.

Thus D>0 almost surely, and the number of spatial meetings is finite
almost surely under EVERY such coupling. This consequence uses the sharp
failure-family information retained in SCL; it is not asserted for an
arbitrary stable kinetic law carrying an unquantified label.

## SFC2. Under the independent actual pair law every meeting is transverse

Now take independent copies conditional on the two initial tags, with the
product filtration. Each retains its actual predictable jump compensator,
and their relative velocity has the even density K_0(w)+K_1(-w), with
stable bounds. The two processes have no simultaneous jumps almost surely,
by the absolutely continuous time compensators and independence.

For almost every deterministic t, the opposite-tag spatial laws are mutually
singular by LSP. In particular

    P(Y_t=0)=0 for almost every t.

For each epsilon>0, the compensator of either copy's jumps larger than
epsilon is bounded above by C_epsilon dt. Since Y is continuous and
adapted, the predictable test 1_{Y_t=0} gives

    E sum_(t<=T) 1_{Y_t=0, |Delta V^i_t|>epsilon}=0.

Taking epsilon through a countable sequence decreasing to zero shows that
neither velocity jumps at any spatial meeting, almost surely. At a meeting
W is therefore continuous, and D>0 forces W!=0 there. The position
difference has a nonzero two-sided derivative and changes sign. Each
meeting in (0,T) is a genuine transverse crossing; endpoint meetings do
not affect the counting assertions below.

For a nonnegative compactly supported mollifier phi_r, the usual one-variable
change of variables near each of these finitely many simple zeros now gives
pathwise, on compact intervals whose endpoints are not meetings,

    lim_(r->0) integral phi_r(Y_t)|W_t|dt
         = number of spatial crossings.               (SFC2.1)

This is a pathwise identity. It does not license an expectation limit or
absolute continuity of the conditional distribution of those crossing times.

## SFC3. A moment-free small-oscillation count

The independent actual pair has the decomposition, at any 0<delta<1,

    W_t=W_0+M_t^delta+J_t^delta,

where M^delta is the compensated sum of jumps of size at most delta,
and J^delta is the uncompensated sum of larger jumps. The annular drift
vanishes by evenness. Only the NUMBER of large jumps is used; their sizes
need not have a first moment. The actual stable upper bound gives

    E <M^delta>_T <= C T delta^(2-sigma),
    E N_J^delta <= C T delta^(-sigma).                (SFC3.1)

Starting at time zero, partition the path of M^delta at its successive exits
from the delta-ball centered at its value at the last partition time. Let
N_M^delta be the number of completed exits before T. Every completed exit
has increment magnitude at least delta. Orthogonality of square-integrable
martingale increments at these stopping times, first for a bounded number
of exits and then by monotone convergence, gives

    delta^2 E N_M^delta <= E <M^delta>_T,
    E N_M^delta <= C T delta^(-sigma).                (SFC3.2)

The stopping times have no finite accumulation: otherwise a cadlag path
would have infinitely many displacements of size delta in an arbitrarily
small one-sided neighborhood. The exit argument does not require bounded
initial W, since M^delta starts at zero.

Interlace this partition with the large-jump times of J^delta. On each open
resulting interval J^delta is constant and M^delta remains within delta
of one fixed value, so the range of W there has diameter at most 2delta.
On {D>=4delta}, every spatial crossing has |W|>=4delta. The crossing
directions alternate; therefore an open partition interval contains at
most one crossing. The finitely many partition boundary times contribute
at most one crossing each. If N denotes the crossing count,

    N 1_{D>=4delta} <=2(N_M^delta+N_J^delta)+3,
    E[N 1_{D>=4delta}] <= C(1+T delta^(-sigma)).       (SFC3.3)

This estimate is valid at every stable order and uses no full velocity
moment. It is an expectation bound only after imposing a positive phase
clearance.

## SFC4. Logarithmic crossing-count tails, and their precise limitation

Combine (SFC3.3) with the SCL phase-clearance probability, taking
4delta=exp(-R). For sufficiently large R and n,

    P(N>n) <= C/R + C(1+T exp(sigma R))/n.

Taking R=log(n)/(2sigma) yields

    P(N>n) <= C/log(n) + C n^(-1/2).                 (SFC4.1)

Constants depend on the structural parameters and fixed horizon. Hence

    E[(log(2+N))^q]<infinity,   every 0<q<1.          (SFC4.2)

Neither finite E N nor a crossing-time density follows. The free singular
translation diagnostic in PCT4 has at most one transverse crossing for
each pair and nevertheless singular conditional crossing-time laws and
singular-BV CDF ranks. Thus the present finite-crossing theorem, even with
its actual stable source and quantitative count bound, leaves the decisive
time-trace step open. Its value is to isolate that missing step after all
pathwise accumulation and nontransversality have been removed for the sharp
limiting family.
