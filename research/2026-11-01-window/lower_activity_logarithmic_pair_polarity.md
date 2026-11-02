# Logarithmic pair capacity and finite spatial crossings

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved consequence of the AAP/BLT renormalized actual-row
barrier; independent audit requested. This is a near-constant-row
proper-class result, not a resolution of the unrestricted target.

## LPC1. Scope and statement

Use the exact scope of `carrier_packing_buffered_linear_trace_bv_rank.md`
(BLT): two independent actual scalar kinetic paths, bounded initial
phase, stable order 0<sigma<2, and AAP's one fixed near-constant small-
mark row class, with arbitrary even stable-bounded large marks. Put

    D_t=X_t-X'_t-z,  Y_t=V_t-V'_t,
    k=1+sigma, r(D)=(b|D|)^(1/k),
    S_t=|Y_t|+r(D_t),

where b is AAP's fixed transport scale for the summed pair row.
Fix a buffered strip [s,T], s>0, and a fixed level z in a compact set.
Then, for all sufficiently small epsilon,

    P(inf_(s<=t<=T) S_t<=epsilon)
                      <=C/[log(1/epsilon)].        (LPC1)

The constant has BLT's structural, buffer, horizon and level dependence.
In particular, almost surely there is no t in [s,T] such that

    X_t-X'_t=z and V_t=V'_t.                        (LPC2)

At level z the two paths have only finitely many spatial meetings on
this strip, all transverse, and their total expected number is finite.
The conclusion holds for the original full stable tails at every
sigma; no finite first velocity moment is assumed.

## LPC2. The same renormalized potential at an optional terminal time

Take M_q=M_*/q and W_q=U_q-M_*/q exactly as in BLT2, with
0<q<=q_0<q'<sigma. The deterministic all-row inequality is retained
through D convolution of width delta and centered Y convolution of
width eta. Discarding its nonnegative crossing term, stopped Ito gives

    E W_(q,delta,eta)(tau)
      >=E W_(q,delta,eta)(s)
        -E integral_s^tau E_(q,delta,eta)(D_t,Y_t)dt
        -C_q T eta^(1+q)/delta,                    (LPC3)

for any bounded stopping time tau>=s. Here E is the nonnegative
large-mark error; it is zero if the full global AAP row is used.

BLT's error estimate is uniform in q and in mollifier shifts of size
at most one. Its expectation up to tau is bounded by its expectation
over the entire deterministic buffered strip, because it is nonnegative.
Thus ordinary spatial PTC pays this OPTIONAL stopping just as it paid
BLT's deterministic endpoints. No future event is inserted into a
jump compensator.

BLT4--5 give a uniform lower bound for the initial expectation in
LPC3. At ANY bounded stopping time, the positive part of W has the
uniform upper bound

    (W_(q,delta,eta)(tau))_+
       <=C[1+sup_(s<=u<=T)|Y_u|^q'
                   +sup_(s<=u<=T)|D_u|^(q'/k)].     (LPC4)

The upper-row maximal moment estimate makes its expectation finite,
uniformly in q,delta,eta<=1. For each fixed q and smoothing parameters,
the usual localization is removed using these sub-stable moments;
one may equivalently use the original positive U before subtracting
the same constant at both endpoints. This is the already paid AAP/BLT
Ito argument with a bounded optional terminal time.

## LPC3. A negative endpoint on a near-origin hit

Let L=log(1/epsilon), choose q=1/L, and take epsilon small enough
that q<=q_0. Stop on first entry into S<epsilon, or at T. Write H for
the event that this entry occurs by T, including S_T<epsilon.
Right continuity gives S_tau<=epsilon on H. Boundary conventions can
instead use the entry into S<2epsilon; this bounds the closed hitting
event in LPC1 with the same constants.

Choose the D smoothing width so that (b delta)^(1/k)<=epsilon, and
then choose the Y smoothing width eta<=epsilon. On H, every state
sampled by these two mollifiers satisfies

    |Y_shifted|+r(D_shifted)<=3epsilon.

For a Gaussian G, the even profile there obeys

    B_q<=epsilon^q E[3(1+|1+G|)]^q
        <=exp(q C) epsilon^q.                     (LPC5)

The last inequality holds uniformly in 0<q<=q_0: the logarithmic
moment generating function of log[3(1+|1+G|)] divided by q is bounded
on this interval. The odd profile has absolute value at most B_q.
Therefore, on H,

    W_(q,delta,eta)(tau)
       <=(M_*/q)[exp(qC)epsilon^q-1]
                          +exp(qC)epsilon^q
       <=-c L+C,                                   (LPC6)

with c>0 independent of epsilon. For example, for L>=2C the bracket
is at most exp(-1/2)-1. This estimate holds directly for the smoothed
test. It does not require assigning a value to the odd interface at
D=0 or passing an endpoint through that discontinuity.

On H's complement, the expected positive part is bounded by LPC4.
Consequently

    E W_(q,delta,eta)(tau)
                        <=-c L P(H)+C.             (LPC7)

Combining LPC3 with its uniformly paid initial and error terms, then
letting eta->0 at fixed q,delta, yields P(H)<=C/L. The centered
commutator vanishes in this ordered limit. There is no need to send
delta->0 in this argument: its width was already chosen small enough
relative to epsilon and all the bounds are uniform in that choice.
Using 2epsilon for the open entrance proves LPC1. Any actual zero of
S belongs to every such entrance event, so LPC2 follows by epsilon->0.

## LPC4. No velocity jump occurs at a fixed spatial meeting level

The process D is continuous and predictable. For each n, the actual
compensator of pair velocity jumps with |w|>1/n is bounded by a finite
constant C_n dt. Hence

    E sum_(s<t<=T) 1_(D_t=0)1_(|Delta Y_t|>1/n)
       <=C_n integral_s^T P(D_t=0)dt=0.             (LPC8)

Spatial PTC supplies the zero probability in the last equality.
The countable union in n shows that Y has no nonzero jump at a time
when D=0. This is an ordinary predictable compensator calculation,
not a compensation of a future crossing event.

At a zero of D, LPC2 and LPC8 therefore give
Y_(t-)=Y_t!=0. Since Y is cadlag, D has left and right derivatives
Y_(t-) and Y_t there; it is strictly monotone in a sufficiently small
two-sided neighborhood of the zero. Thus every zero is isolated and
is a genuine transverse crossing. An infinite zero set in a compact
strip would have an accumulation point. The corresponding one-sided
derivative would be zero there, contradicting the same conclusion.
The endpoint cases are paid by the one-sided derivatives; fixed-time
spatial atoms are absent in any event.

BLT's linear one-sided tube already pays the expected number of all
right-moving visits and, by reflection, left-moving visits. Since
there are no tangencies, these are all the meetings. This proves the
finite expected total count claimed in LPC1.

## LPC5. Exact limits of the conclusion

The assertions are for each fixed deterministic level z, not
simultaneously for all real levels. Taking countably many buffered
strips proves pair phase noncollision for every strictly positive time
at a fixed z. If both paths start at the same phase, the initial time
itself is excluded from this statement.

Finite pair crossings and actual BV ranks do not identify the velocity
on the rank-variation trace with its ordinary occupation representative.
The free smooth/Cantor diagnostic already has finite pair crossings
and a whole ordinary graph. The lower floor is used here through the
near-constant barrier and PTC, but no mixed source/trace domination has
been proved. The unrestricted research target remains unresolved.

## LPC6. Retained angular slack gives a critical spatial pair potential

There is a second quantitative consequence of the same renormalization.
In AAP6 choose M_* in M_q=M_*/q large enough to retain a strictly
positive regular margin, not merely a nonnegative one. The even
margin is c q(1+|u|)^q and the odd regular cost is at most
C(1+|u|)^q. After the kinetic scaling this yields

    (Y partial_D+L_K)U_q
      >=2delta_0(D)|Y|^(1+q)
          +c r(D)^(q-sigma)(1+|Y|/r(D))^q
          -E_q(D,Y).                              (LPC9)

The error E_q is the same uniformly integrable local-floor error
already paid by BLT. The bulk term is nonnegative and locally
integrable in D; its worst D exponent is -sigma/(1+sigma)>-1.
Retain it through the two test mollifiers and the stopped Ito
argument. The renormalized endpoint bounds remain uniform in q.
After removing the centered velocity smoothing, then the D smoothing
by Fatou, we obtain a uniform bound on its ordinary time integral.
Finally q->0 gives

    E integral_s^T |X_t-X'_t-z|^(-sigma/(1+sigma))dt
                                                   <=C. (LPC10)

The integral is interpreted as infinity at an exact zero, which
does not affect the time integral at the isolated meeting times.
Constants are uniform for z in a compact set. The same conclusion
holds for the fixed projections in PLT.

In particular the time-averaged projected pair occupation of a
spatial interval of width rho is at most C rho^(sigma/(1+sigma)).
At z=0 this is a finite spatial pair-energy statement for the ordinary
marginals at almost every buffered time. It is not a bounded density,
and it does not identify the separate crossing measure with ordinary
occupation. Its derivation uses the SHIFTED AAP angular margin; the
centered strict-contrast construction has the joint potential stated
in SCL7 instead.
