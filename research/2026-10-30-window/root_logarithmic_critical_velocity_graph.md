# Logarithmically weaker critical velocity graphs have zero terminal mass

Date: 2026-10-30. Author: /root.
Status: complete auxiliary candidate; independent audit requested.
This strengthens the critical-Hölder CEG endpoint. The proof uses rare
one-jump events on disjoint shrinking physical-time annuli of the ORIGINAL
law, not an auxiliary terminal density or a modified limiting process.

## LCG1. Actual law and statement

Let d>=1, 0<sigma<2, 0<lambda<=Lambda, and p=1+sigma. Let (X,V) be
an existing conservative actual kinetic law with

    X_t=X_0+integral_0^t V_u du,

cadlag V, no continuous velocity martingale, zero symmetric-truncation
velocity drift, and predictable jump density k_u(w)|w|^(-d-sigma), where
lambda<=k_u(w)<=Lambda and k_u(w)=k_u(-w). Arbitrary retained past
information and arbitrary initial phase law are allowed. No new rough
martingale problem is being solved.

Fix a deterministic terminal time t>0, a unit vector e, and a Borel
scalar function g on R^d. Suppose locally in x it obeys

    |g(x)-g(y)| <= H |x-y|^(1/p)
                         [log(e/|x-y|)]^beta,          (LCG1.1)

for sufficiently small |x-y|, where 0<=beta<=1/p and the finite H and
admitted distance may depend on the compact spatial set. Then

    P(e dot V_t=g(X_t))=0.                             (LCG1.2)

Consequently a jointly Borel g(t,x), with this local spatial modulus
at each admitted time and with no temporal regularity, has zero graph
occupation. Constants and even the exponent beta in the stated range
may be selected separately on each fixed-time compact patch.

At beta=0, this recovers CEG's critical exponent 1/(1+sigma). At beta=1/p
it also admits the weaker modulus

    H [r log(e/r)]^(1/(1+sigma)).

No quantitative graph-tube probability rate is asserted. Arbitrary Borel
or arbitrary continuous spatial graphs remain outside the conclusion.

## LCG2. Two elementary conditional estimates

All estimates in this section hold conditionally on any deterministic
past sigma field F_s. The upper stable bound and evenness give, for h,a>0,

    P(sup_(s<=u<=s+h)|V_u-V_s|>a | F_s)
                                      <=C min(1,h a^(-sigma)). (LCG2.1)

Split at a fixed small multiple of a. The large jumps have compensator
mass <=C h a^(-sigma). The smaller jumps are a centered square-integrable
martingale with conditional quadratic variation <=C h a^(2-sigma).
Doob and the union bound prove (LCG2.1), without a large-jump moment.
The same proof is valid after conditioning on the full retained history.

More specifically, on an interval of length h, put

    q=h r^(-sigma),
    N_big=number of jumps with |w|>eta r,
    M=the compensated |w|<=eta r martingale, started at zero.

For fixed 0<eta<1 and 0<delta<1,

    E[N_big(N_big-1)|F_s] <=C q^2 eta^(-2sigma),
    P(sup|M|>delta r |F_s) <=C q eta^(2-sigma)/delta^2. (LCG2.2)

The factorial bound follows by compensation of
N(N-1)=2 integral N_- dN and the deterministic upper intensity bound.
The second estimate is the L2 maximal inequality. On every symmetric
finite annulus the compensation drift is zero. Thus the exact path
decomposition is the small martingale plus the uncompensated finite
sum of larger jumps, even when sigma<=1 or the untruncated first moment
is infinite.

## LCG3. A one-jump event with probability proportional to q

Fix delta=1/100. Consider an interval [s,t-h'] with t-s=h and h'<=h/4.
Let a sign B in {-1,1} be F_s-measurable. Designate as desired jumps
those with

    tau in [s+(1/2-delta)h, s+(1/2+delta)h],
    |w-B r e|<delta r.                                 (LCG3.1)

Their expected number, conditionally on F_s, is at least c0 q, where
c0>0 depends only on d,sigma,lambda and the fixed delta. This is the
pointwise lower kernel bound integrated over the displayed mark ball
and time window. The sign may depend on the past; both balls have the
same structural lower bound. No independence of future coefficients is
used.

Choose eta<1-delta so small that the second bound in (LCG2.2) is at most
c0 q/4. This is possible because sigma<2. Next choose a structural q_*>0
so small that, whenever q<=q_*, the first bound in (LCG2.2) is also at
most c0 q/4. Let E be the event of exactly one large jump, that jump being
desired, and sup|M|<=delta r on [s,t-h'].

Indeed, if N_des denotes the desired count,

    P(N_big=1,N_des=1|F_s)
      >=E[N_des|F_s]-E[N_big(N_big-1)|F_s].             (LCG3.2)

Pointwise, the subtracted expression is <=0 when N_big>=2, equals one
on the desired single-jump event, and is zero on the other zero/one
cases. Subtracting the small-martingale bad event therefore proves

    P(E|F_s)>=c0 q/2,            q<=q_*.                (LCG3.3)

The order of choices is material: delta is fixed, eta is then fixed,
and q is made small last. A first-order union bound for ANY other large
jump would not prove this assertion; the factorial count pays the
intersection with a desired jump at order q^2.

## LCG4. Choose a sign that defeats the graph

For now assume (LCG1.1) has one global H and one uniform small-distance
range. Given the past at time s=t-h, put

    x_c=X_s+h V_s,
    x_+=x_c+(h r/2)e,       x_-=x_c-(h r/2)e,
    R_+=(e dot V_s+r)-g(x_+),
    R_-=(e dot V_s-r)-g(x_-).

Suppose the spatial scale h r lies in the admitted modulus range and

    omega(h r):=H (h r)^(1/p)[log(e/(h r))]^beta <=r/8. (LCG4.1)

Then R_+-R_-=2r-[g(x_+)-g(x_-)]>=15r/8. Choose the F_s-measurable
sign B for which |R_B| is largest, breaking ties by a fixed rule. It
satisfies

    |R_B|>=15r/16.                                    (LCG4.2)

On the event E of LCG3, write its unique large jump as w at time tau.
For u in [s,t-h'], the exact decomposition gives

    V_u=V_s+w 1_(u>=tau)+M_u.

Set Y=X_(t-h')+h' V_(t-h'), the future free-flight endpoint from that
stage's actual endpoint. By integrating the displayed identity,

    Y=x_c+(t-tau)w+integral_s^(t-h') M_u du+h'M_(t-h').

The chosen time and mark windows and sup|M|<=delta r imply

    |V_(t-h')-(V_s+B r e)|<=2delta r,
    |Y-x_B|<=3delta h r.                              (LCG4.3)

The constants are deliberately conservative. Define the future bad event

    F_bad={sup_(t-h'<=u<=t)|V_u-V_(t-h')|>delta r}.

On its complement,

    |V_t-(V_s+B r e)|<=3delta r,
    |X_t-x_B|<=4delta h r<=h r.                       (LCG4.4)

For sufficiently small admitted distances, the displayed logarithmic
modulus is increasing. By (LCG4.1), (LCG4.2) and (LCG4.4),

    |e dot V_t-g(X_t)|
       >=15r/16-3delta r-r/8>0.                       (LCG4.5)

Thus E outside F_bad is disjoint from the terminal graph. Importantly,
E is measurable at the EARLIER time t-h', whereas the future bad event
is paid separately by (LCG2.1).

## LCG5. A sequence with infinitely many trials and summably small future errors

Choose h_*>0 small enough that h_*<min(t/2,1), and for all sufficiently
large integers n put

    h_n=h_*/(n!)^2,
    L_n=log(1/h_n),
    r_n=A h_n^(1/sigma) L_n^(beta p/sigma),
    q_n=h_n r_n^(-sigma)=A^(-sigma)L_n^(-beta p).       (LCG5.1)

Here A is a finite constant, chosen sufficiently large depending on H
and the structural parameters. We use only n>=n0; increasing n0 costs
nothing. In particular r_n and h_n r_n tend to zero,

    h_(n+1)/h_n=(n+1)^(-2)<=1/4,
    L_n is comparable to n log n.                    (LCG5.2)

To verify (LCG4.1), note that

    log(e/(h_n r_n))
      =1+(p/sigma)L_n-log A-(beta p/sigma)log L_n.

For large n it lies between positive structural multiples of L_n.
Hence

    omega(h_n r_n)/r_n <=C H A^(-sigma/p).             (LCG5.3)

Choose A so the last quantity is <=1/8 and so q_n<=q_* for every
sufficiently large n. This also works at beta=0, when q_n=A^(-sigma)
is constant. All remaining distance and cutoff requirements hold after
increasing n0.

Apply LCG3--4 on the disjoint adjacent intervals

    [t-h_n,t-h_(n+1)],        n>=n0,

choosing its sign from the history at t-h_n. Call the stage event E_n.
Since beta p<=1,

    sum_n q_n=infinity;                              (LCG5.4)

at the endpoint it is the divergent series sum 1/(n log n). From
(LCG3.3), E_n occurs infinitely often almost surely. For completeness,
iterated conditioning gives, for every N<=M,

    P(intersection_(n=N)^M E_n^c)
                       <=product_(n=N)^M(1-c0 q_n/2),

which tends to zero as M tends to infinity. Take the union over N.
No independence assertion is needed.

Meanwhile (LCG2.1), conditionally at t-h_(n+1), gives

    P(F_(bad,n))
       <=C delta^(-sigma) h_(n+1) r_n^(-sigma)
       =C delta^(-sigma) q_n/(n+1)^2.                 (LCG5.5)

This is summable because q_n is bounded. The ordinary first
Borel--Cantelli lemma shows that only finitely many future bad events
occur. Almost surely there is therefore a stage E_n, in fact infinitely
many, whose entire remaining future is good. Each such stage excludes
the terminal graph by (LCG4.5). This proves (LCG1.2) under the global
modulus premise.

## LCG6. Local spatial hypotheses and time measurability

Fix the terminal time t and a compact spatial ball. A function satisfying
(LCG1.1) on a slightly larger ball is bounded there. Multiply a smooth
spatial cutoff, equal to one on the smaller ball, by g on the larger
ball and extend by zero. The resulting function has a global modulus
of the form (LCG1.1), with a larger finite constant and a smaller admitted
distance. The Lipschitz cutoff contribution Cr is bounded by a constant
times r^(1/p)[log(e/r)]^beta at small r. Pairs straddling the cutoff
support are controlled on its positive collar by the same local estimate.
The global result thus gives zero graph mass on the smaller ball.
Exhaust space by countably many balls.

This reasoning is performed at a fixed deterministic t; its constants
need not be uniform in t. For a jointly Borel g(t,x), the graph event is
jointly measurable, so Tonelli gives zero time occupation whenever the
spatial hypothesis holds at almost every physical time. In particular
no derivative, continuity, or variation assumption on t ->g(t,x) appears.

## LCG7. The reusable scale-sequence criterion

The proof uses only an increasing spatial modulus omega near zero and
sequences h_n,r_n tending to zero with

    h_(n+1)<=h_n/4,
    omega(h_n r_n)<=r_n/8,
    q_n=h_n r_n^(-sigma)<=q_*,
    sum q_n=infinity,
    sum q_n h_(n+1)/h_n<infinity.                     (LCG7.1)

Under these exact conditions the same zero-graph conclusion holds.
Additional iterated logarithmic moduli can be tested against (LCG7.1);
no blanket Osgood-type conclusion is claimed without constructing its
sequences and checking the modulus at the perturbed receiving positions.

## LCG8. What this does and does not settle

PSH restricts a one-dimensional singular spatial base to a Borel velocity
graph. LCG shows that any such graph carrying actual occupation must
fail the displayed logarithmically weakened critical modulus on every
positive-mass piece to which a legitimate fixed-time extension applies.
It does not prove that the PSH graph has that modulus or admits such a
countable cover. NHC's free-transport counterdiagnostic shows why bounded
normal-current divergences alone do not supply any positive-Hölder cover;
that example does not have the actual full stable activity used here.

The exact target remains unresolved. This is an actual-law graph exclusion,
not a density theorem for arbitrary spatial sets or an assertion that
source traces are uniformly integrable.

## Source and provenance record

The strict-above-critical graph estimate is inherited TNG,
../../terminal_nonlinear_graph_bound.md,
fcf2fc5957e6124e56b687d773763916b551e28f, read in full.
The critical endpoint CEG was jointly proposed by /root and
/root/scalar_defect and written in scalar_critical_terminal_velocity_graph.md,
ecf6e60e5fc904a227ada3495850d37162c718cf. Its support proof is different:
LCG's rare one-jump annuli are entirely under the original law.
The conditional upper estimates are the elementary stable maximal/count
bounds already used in TNG and PTC; their exact proofs are reproduced
in LCG2--3 to expose every probability scale.
