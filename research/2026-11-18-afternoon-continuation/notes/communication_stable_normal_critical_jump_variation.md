# NCV30 — Stable marks force critical jump variation of a kinetic normal

Date: 2026-11-18. Author: `/root/communication`. Version 2.
**Proved conditional obstruction using the complete small-mark lower bound.**

This supplements RCU30 (`988de9b1070187afb02e2716e7f0484f55284b7d`)
and RCT30 (`aa5af821c4becb0a935b30dc90bfc8d924253014`). Unlike RCT's
finite-activity calibration, the argument below uses the actual stable
lower bound on every small annulus. It does not establish the needed
regularity of the Borel normal in the unrestricted problem.

## 1. Actual law and the precise representative hypothesis

Let `(X_t,V_t)` be one genuine kinetic law on a buffered finite interval,
with X continuous and `dX=Vdt`. Its actual velocity jump measure has
predictable compensator

`q_t(w)|w|^(-d-sigma) dw dt`, `0<sigma<2`,

and assume `lambda<=q_t(w)<=Lambda` for `0<|w|<=1`. The lower bound
gives the divergent drift; the upper bound gives the square-integrable
compensated small-mark limit used for the pathwise conclusion below.
The original increment-even stable class satisfies these assumptions;
no row, physical clock, or future path is replaced.

Suppose a bounded Borel covector `n=(n_0,n_x)` satisfies

`n_0(t,X_t)+n_x(t,X_t) dot V_t=0` for `dt dP`-almost every time. (1)

Assume, additionally, that `n(t,X_t)` has a bounded càdlàg adapted
representative N in ordinary-time occupation:

`N_t=n(t,X_t)` for `dt dP`-almost every time.                  (2)

No semimartingale or martingale property of N is assumed. The
existence of this representative is itself UNPROVED for the PSH/RMG
normal of the unrestricted research law.

Because `N_0+N_x dot V` is càdlàg and is zero almost everywhere in
ordinary time on almost every path, it is identically zero at every
time before the buffered endpoint. Its left limits are zero too.
Consequently at EVERY original velocity mark with increment w,

`N_(x,t-) dot w = -Delta N_t dot (1,V_t)`.                   (3)

This is the true receiving identity. It does not replace an
ordinary-time Borel value by its value at a selected jump: the
càdlàg representative and the zero càdlàg product are the explicit
additional input that justify it.

## 2. An exact annular lower bound

For `M>=0`, `0<epsilon<1`, and any `p>0`, (3) gives on the actual
events `|V_(t-)|<=M` and `epsilon<|Delta V_t|<=1`:

`|Delta N_t|^p >= (M+2)^(-p)|N_(x,t-) dot Delta V_t|^p`.     (4)

Indeed `|(1,V_t)|<=M+2` on these events. Compensation of the
PREDICTABLE right side, followed by the genuine lower bound on q,
yields, on any deterministic time interval J inside the buffer,

`E sum_(t in J, epsilon<|Delta V_t|<=1, |V_(t-)|<=M)
      |Delta N_t|^p
 >= c_(d,p) lambda (M+2)^(-p) j_(p,sigma)(epsilon)
      E integral_J 1_(|V_t|<=M)|N_(x,t)|^p dt`,             (5)

where

`j_(p,sigma)(epsilon)=integral_epsilon^1 r^(p-1-sigma)dr`

equals `log(1/epsilon)` for `p=sigma`, and equals
`[epsilon^(p-sigma)-1]/(sigma-p)` for `p<sigma`.

The angular identity used here is
`integral_(S^(d-1)) |a dot omega|^p domega=c_(d,p)|a|^p`,
with a positive finite constant. At ordinary times, either left or
right versions of N and V give the same integral.
Every sum in (5) involves the original marked jumps. No crossing
or quiet-future event is inserted into the compensator.

The same inequality holds up to a stopping time S when the true
stopping mark is retained: use the predictable sending indicator
`1_(t<=S)`. Its ordinary-time version agrees with `1_(t<S)` only
inside the dt integral.

## 3. Pathwise divergence and the finite-variation consequence

There is a pathwise version of the critical conclusion, stronger than
divergence of an expectation. Fix M and a deterministic compact interval
J. Put

`f_t(w)=1_(t in J)1_(|V_(t-)|<=M)|N_(x,t-) dot w|^sigma`

on `|w|<=1`. This is a bounded predictable marked integrand. Its squared
compensator is finite, uniformly in the lower annular cutoff, because

`E integral_J integral_(|w|<=1) f_t(w)^2 q_t(w)
                       |w|^(-d-sigma)dw dt <= C`,

and the portion on `|w|<=2^(-k)` is at most `C 2^(-k sigma)`.
Here N is bounded and `2sigma-sigma=sigma>0`.
Therefore the compensated annular sums

`Z_k=integral_(t in J, 2^(-k)<|w|<=1) f_t(w) [mu^V-nu^V](dt,dw)`

converge in L2 to a finite random variable. They converge almost surely
along these dyadic cutoffs as well: the L2 tail estimate just displayed
is summable in k, so Chebyshev and Borel--Cantelli apply.

For the SAME actual realization their compensator terms satisfy

`D_k>=c_(d,sigma) lambda (k log 2)
           integral_J 1_(|V_t|<=M)|N_(x,t)|^sigma dt`.       (6a)

Thus on every path for which the last integral is positive, the genuine
noncompensated sums `Z_k+D_k` tend to infinity. Applying (4) at all the
corresponding original marks proves

`integral_J 1_(|V_t|<=M)|N_(x,t)|^sigma dt>0`
`  implies  sum_(t in J)|Delta N_t|^sigma=infinity`,         (6b)

almost surely. A countable exhaustion of M and compact intervals makes
this simultaneous on the full buffered interior. No inference from
infinite expectation to almost-sure divergence is being used.

For a càdlàg path define its jump-p sum

`A_p(T)=sum_(0<t<=T)|Delta N_t|^p`,                          (6c)

including ALL jumps of N, whether or not they coincide with a
velocity mark. If `0<p<=sigma` and `A_p(T)<infinity` almost surely
on every compact subinterval, then

`N=0` for `dt dP`-almost every time.                         (7)

First suppose `E A_p(T)<infinity`. The left side of (5) is at most
this fixed bound. Since `j_(p,sigma)(epsilon)` tends to infinity,
letting epsilon decrease to zero gives

`E integral_J 1_(|V_t|<=M)|N_(x,t)|^p dt=0`.

Exhaust M and J to obtain `N_x=0` in ordinary occupation; (1)
then gives `N_0=0` there as well.

For merely almost-sure finite (6c), (6b) gives the conclusion directly
at p=sigma. Boundedness of all jumps makes finiteness at any p<sigma
imply finiteness at sigma too. Alternatively, localize at
`S_K=inf{t:A_p(t)>K}` and include the true crossing jump.
Since N is bounded, the stopped jump-p sum is at most
`K+(2||N||_infinity)^p`. The stopped form of (5) therefore gives
the same zero occupation before every S_K. On the event of finite
total jump-p sum, these stopping times exhaust the interval.
This proves (7). An initial finite time face may be discarded and
then approached from inside the buffered interval.

In particular, finite sigma-jump variation suffices. If
`1<=sigma<2`, finite total variation of N is already sufficient:
boundedness implies `sum |Delta N|^sigma` is bounded by a fixed
multiple of `sum |Delta N|`. No such implication from finite total
variation is asserted when `sigma<1`.

Equivalently, if a bounded càdlàg representative of a nonzero
ordinary affine normal exists, its jump activity must be at least
the stable critical index: it cannot have finite jump-p sum at any
`p<=sigma`. Formula (5) records the exact logarithmic divergence
at the endpoint p=sigma.

## 4. Application boundary for the singular occupation reduction

PSH/MSR constructs a bounded Borel normal that is nonzero on a
positive singular spatial-time occupation component and annihilates
the full conditional velocity support. Extend it by zero outside
that component. If this particular normal admitted a bounded
càdlàg ordinary-time representative with finite sigma-jump variation,
the theorem would force the singular component to vanish.

Neither property is currently established. A bounded martingale
representative alone would not settle the issue: its finite second
moment controls a quadratic jump sum, whereas `sigma<2`, and
infinite critical sigma-jump variation is compatible with a finite
quadratic budget. The immutable bit has a constant representative,
but the normal is not known to be a function of that bit.

The theorem also applies under compact-local small-mark two-sided
bounds `lambda_M<=q_t(w)<=Lambda_M` whenever `|V_(t-)|<=M` and
`|w|<=1`: replace lambda in (5) by lambda_M, and use Lambda_M in
the square-integrable compensated limit. Thus the positive smooth ground
transform in the actual NRS natural law causes no local difficulty.
This observation does not assert a new path law or require returning
to an independent free-flight continuation.

The concrete next obligation is a source-level regularity estimate
for the ACTUAL normal or a suitable representative approximation.
Ordinary occupation convergence alone does not control its critical
jump sum or the reset trace, as RCU and RCT already demonstrate.

Version 1 is preserved as blob `d40803ae1635963cf97aa2e8a5b31191055f603b`.
Version 2 adds the pathwise compensated-annulus proof suggested by root,
and states explicitly the upper small-mark bound used in that refinement.
