# A positive residual destroys the mean budget of a velocity-return cycle

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Auxiliary process estimate, author checked.** This concerns the particular
scalar reset/doubling coupling, not every possible kinetic coupling. It
explains why the favorable pure-cycle sign below sigma=1 in
`randomized_area_cycle_20261025.md` cannot simply be combined with a bound
on the expected residual noise accumulated before velocity return.

## RT1 — Actual finite-cutoff setup

Fix 0<sigma<2, kappa>0, B>0 and 0<delta<=1/8. From a nonzero difference
q, let the baseline difference jump to 0 and 2q at equal rates
kappa |q|^(-sigma). In addition let it receive independent symmetric
residual proposals with measure

    B 1_(|w|>=delta) |w|^(-1-sigma) dw.

Stop at the first baseline reset to zero, called tau, starting at q=1.
Residual jumps have a continuous size law and do not hit zero exactly.
This is the actual scalar difference construction of SCP2/SCP4, with
two constant additive marginal intensities lambda and lambda+B when
kappa=c_sigma lambda. There is a full common stable component in those
marginals; it cancels from the difference. The residual proposal rate is
finite at every displayed delta. Between residual proposals the usual
reset/doubling construction is nonexplosive before its reset.

Write

    Y_t=int_0^(t wedge tau) q_s ds.

There are positive c,t0,y0, depending on sigma,kappa,B but not delta, such
that

\[
 \mathbb P(\tau>t)\ge {c\over t}\quad(t\ge t_0),
 \qquad
 \mathbb P\left(\sup_{s\le\tau}|Y_s|>y\right)
       \ge c y^{-\sigma/(1+\sigma)}\quad(y\ge y_0).
                                                        \tag{RT1.1}
\]

In particular E tau=infinity at every cutoff, and
E sup_(s<=tau)|Y_s|^p=infinity for p>=sigma/(1+sigma).
No assertion about the sign or tail of the final *signed* area Y_tau is
made; later excursions could cancel earlier spatial displacement.

## RT2 — A single large residual excursion proves the lower bounds

Here are details that do not require a hitting-time asymptotic theorem.
An even residual process with density bounded by B |w|^(-1-sigma)
obeys the elementary maximal estimate

\[
 \mathbb P\{\sup_{s\le h}|M_s|>r\}
       \le C_\sigma B h r^{-\sigma}.                  \tag{RT2.1}
\]

Split at r/2. The larger jumps are counted by their finite Poisson
rate, and the smaller symmetric jumps have bracket at most
C_sigma B h r^(2-sigma). Doob's inequality proves RT2.1, uniformly
in the lower cutoff. The same proof applies after deleting any
symmetric increment band.

Choose h>0 so small that C_sigma B h (1/4)^(-sigma)<=1/8 and
2 kappa (3/4)^(-sigma)h<=1/8. For R>=4 reserve the independent
residual band J_R={R<=|w|<=2R}, whose rate is

    l_R=(2B/sigma)(1-2^(-sigma))R^(-sigma).

Let S be the first J_R proposal time. Then
P(S<=h)=1-exp(-h l_R)>=c h l_R. The residual process with this band
removed is independent of S. By RT2.1 its supremum up to S, conditional
on any S<=h, is at most 1/4 with probability at least 7/8. Up to that jump,
on that event and before a baseline event q remains in [3/4,5/4];
the total baseline event rate is at most 2 kappa (3/4)^(-sigma).
Using its independent exponential clock, the probability that no
baseline event precedes the reserved jump is at least 7/8. Consequently
the first reserved jump is reached before tau, before h, and with
|q_(S-)-1|<=1/4 on an event in F_S of probability at least
c_1 R^(-sigma), uniformly in delta.
At that jump time S<=h,

    R/2 <= |q_S| <= 3R,    |Y_S| <= 5h/4.

Only the noise up to S was used here. Future Poisson increments and
baseline clocks restart in their actual conditional laws.

Put ell_R=a R^sigma, where a>0 is chosen sufficiently small depending
on sigma,kappa,B. For any start with R/2<=|q_S|<=3R, RT2.1 bounds the
probability of a residual increment exceeding R/4 in supremum during
the next ell_R units by C_sigma B a 4^sigma. While that increment is
at most R/4 and no baseline event has occurred, |q|>=R/4, and hence
the total baseline rate is at most 2 kappa 4^sigma R^(-sigma).
Thus a can be chosen so that with conditional probability at least 1/2,
there is no baseline event and the residual supremum is at most R/4
throughout this interval. On this event tau>S+ell_R and q keeps its
sign with |q|>=R/4. In particular

    |Y_(S+ell_R)-Y_S| >= (a/4) R^(1+sigma).

The two displayed events together have probability at least
c_2 R^(-sigma). The bounded initial area cannot cancel more than
5h/4, so for sufficiently large R the spatial supremum is at least
(a/8)R^(1+sigma). Taking R=(t/a)^(1/sigma) proves the first inequality
in RT1.1; taking R=(8y/a)^(1/(1+sigma)), and increasing fixed thresholds
if necessary, proves the second. Tail integration gives the stated
infinite moments.

## RT3 — Comparison with the pure return and exact limitation

For B=0, FE1 without an upper barrier gives

\[
 \mathbb E\tau
 = {1\over 2\kappa}\sum_{j=0}^{\infty}2^{j(\sigma-1)}.
                                                        \tag{RT3.1}
\]

This is finite for sigma<1. RT1 shows that a fixed positive residual,
however small, destroys that mean budget even at each fixed cutoff.
Thus a proof that accumulates a per-unit-time error up to this unbounded
velocity-return stopping time cannot use a uniformly finite E tau.

There is no contradiction with a finite-duration block, with a fractional
capture-time moment, or with a successful coupling using a different
stopping rule. The full target estimate remains unresolved. In particular
these different-constant-kernel diagnostics do not refute regularity for
solutions of one common kernel.
