# Relative-frequency coupling cannot discard its reset exit

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact one-generator diagnostic for the PRC coupling gate.
It does not refute a frequency-integrated covering estimate or the
original kinetic theorem.

Fix d=1, 0<sigma<2, a0>epsilon>0, p=1+sigma, and terminal time T>0.
For N large set H=N^(-sigma/p). Use just the outer band from SPS,

    W_N={w:(1/2)N^(-1/p)<=|w|<=(3/5)N^(-1/p)},
    I_N=[T-2H,T-H],

and the actual coefficient

    k_N(s,x,v,w)=a0-epsilon cos[-N x+N(s-T)v]
                                      on I_N times W_N,
    k_N=a0 elsewhere.                                 (FTE1)

Its Fourier variation is epsilon, it is increment-even, and it lies
between a0-epsilon and a0+epsilon. The coefficient has finite mark
activity beyond its constant baseline, so actual-law construction is
immediate by interlacing. Start that law at (0,0). Its exact Fourier
solution is the nonnegative series f_N=sum A_N^r F0.

## FTE1. A reset exits the PRC tube with nonvanishing probability

In the positive killed frequency representation, start at terminal
(xi,eta)=(N,0). Before the first accepted frequency shift, elapsed
backward time r gives velocity frequency eta=rN. At a time s=T-r in
I_N, the selected Fourier shift is

    (n,m)=(-N,N(s-T))=(-N,-rN).

It resets BOTH frequency coordinates exactly to zero. The selected
mark phase rNw stays in a fixed compact interval away from 2pi Z for
r in [H,2H] and w in W_N. The selected accepted rate is therefore at
least c epsilon N^(sigma/p), while all baseline rates on this interval
are at most C N^(sigma/p). The integrated hazard before this interval
is also uniformly bounded, since N^sigma H^p=1. Consequently this
selected first common event has probability at least c epsilon.

Couple the chain to a second chain started at (N+D,0), with 0<D<N/2,
using PRC's common physical-time construction. Before any event their
relative velocity-frequency difference is exactly D/N. If the same
selected shift is accepted, the two post-jump states are

    (0,0) and (D,rD).

The relative tube |Delta eta|<=u|eta_1| is immediately left for every
finite u. The common accepted mark rate has the same uniform positive
lower bound when D/N tends to zero. Therefore

    P(tube exit before death or boundary)>=c epsilon,   (FTE2)

even along D/N->0. The small mismatch bound in PRC remains correct;
the significant event here is a MATCHED jump followed by tube exit.
No conclusion that tube exit itself is rare follows from row continuity.

## FTE2. The resulting actual characteristic is not uniformly continuous
## on relative high-frequency scales

The selected one-write contribution at (T,N,0) resets the two frequencies
to zero and has the same rate-volume lower bound as above, so

    f_N(T,N,0)>=c epsilon.                             (FTE3)

For the terminal spatial frequency N+D, every possible Fourier word
changes that coordinate only by integer multiples of N. Its final
spatial frequency therefore has magnitude at least D. All accepted
frequency shifts occur at physical times in I_N, so the earliest such
time is at least T/2 for large N. Free positive-time coercivity then
bounds the payoff of EVERY word by exp(-c_T D^sigma), independently
of its final velocity frequency. The zero-write term obeys the same
bound. Summing the geometric positive word masses gives

    f_N(T,N+D,0)<=exp(-c_T D^sigma)/(1-q),
    q=epsilon/a0.                                     (FTE4)

For example choose D=N^(1/2). The relative input distance tends to
zero, the value at N stays bounded below, and the value at N+D tends
to zero. Thus a uniform relative-frequency modulus for the full
survival characteristic would be false, even in this simple actual
coefficient family.

These peaks are localized in ordinary frequency and terminal time;
SOD/FOP's integrated estimates remain compatible with them. A possible
full upper bound must measure or pack the reset locations across
initial frequencies and times. It cannot replace that task with a
pointwise bound on PRC's tube-exit probability.
