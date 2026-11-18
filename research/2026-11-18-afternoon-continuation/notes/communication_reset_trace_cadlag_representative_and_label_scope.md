# RCT30 — Actual reset traces of càdlàg representatives

Date: 2026-11-18. Author: `/root/communication`.
**Proved same-law trace identity and scoped finite-activity diagnostic.**

This is an addendum to RCU30,
`communication_reset_ball_borel_trace_criterion.md`, frozen blob
`988de9b1070187afb02e2716e7f0484f55284b7d`.
It isolates a useful sufficient replacement for RCU's uniform-integrability
premise, and explains why the immutable label's bounded martingale does
not automatically supply the required trace of a singular normal.
No unrestricted stable-law trace theorem is claimed.

## 1. Keep the actual reset law and the same descendants

Use RCU's notation and hypotheses. The ORIGINAL flagged reset process has
compensator `a_* eta(dv')dt`; X is continuous; V is càdlàg. Source times
belong to a deterministic buffered interval J. Receiving velocities are
restricted to a bounded ball C0 compactly contained in C, and
`sigma_T` is the actual first future velocity exit from C.
No future event is compensated.

Let F be a bounded Borel scalar or finite-dimensional vector field on
time-position space. Suppose there is a bounded càdlàg adapted process M
such that

`F(t,X_t)=M_t` for `dt dP`-almost every time.                 (1)

For every fixed exponent q>0, there is the exact trace identity

`lim_(h down 0) (1/h) E sum_(flagged T in J) 1_(V_T in C0)
   integral_0^(h wedge sigma_T)
     |F(T+s,X_(T+s))-F(T,X_T)|^q ds
 = E sum_(flagged T in J) 1_(V_T in C0) |M_T-M_(T-)|^q.`     (2)

The same statement holds along any sequence h decreasing to zero. Its
right side is finite because M is bounded and the expected reset count
is finite. The martingale property is NOT needed for (2).

**Proof.** The process `F(t,X_t)` is predictable: X is continuous and
adapted, and the map `(t,omega)->(t,X_t(omega))` is predictable-measurable.
The process `M_(t-)` is predictable too. A càdlàg function has at most
countably many jumps, so (1) also gives `F(t,X_t)=M_(t-)` almost
everywhere for ordinary time. The actual reset compensator, applied only
to this sending observable, implies

`F(T,X_T)=M_(T-)` at every flagged reset, almost surely.     (3)

Indeed the expected sum of its bounded absolute discrepancy, with or
without the receiving restriction C0, is zero. Continuity of X permits
the true value X_T in this predictable sending expression.

For almost every original path, (1) fails on a set of time Lebesgue
measure zero. Multiplying by the finite number of actual source records
does not change this: the future integrand in (2) may be replaced by
`|M_(T+s)-M_(T-)|^q`. For each selected reset, right continuity gives

`(1/h) integral_0^(h wedge sigma_T)
 |M_(T+s)-M_(T-)|^q ds -> |M_T-M_(T-)|^q`,

since `sigma_T>0`. The summands are dominated by `(2||M||_infinity)^q`.
Dominated convergence over the finite expected actual reset count proves
(2). All future marks remain in the original process. □

In particular, a bounded càdlàg representative which is continuous at
the selected reset times gives the field-specific Borel trace required
by RCU, without any uniform-integrability assertion for general F.

## 2. The martingale interpretation and what the bit already supplies

If M is a bounded square-integrable martingale, the right side of (2)
for q=2 is its genuine selected-reset jump energy,

`E sum_(T in J) 1_(V_T in C0) |Delta M_T|^2`.               (4)

It is at most the total expected quadratic variation on the buffered
interval, and hence at most the terminal-minus-initial second-moment
budget (with the usual starting-time convention). This bounds the trace;
it does not make it zero. A small-energy approximation can be useful only
if its approximation errors at the TRUE birth and descendant measures
are separately controlled. Ordinary `L^1(rho)` approximation alone does
not control the descendant error, which is precisely RCU's missing gate.

For the actual CWG/NRS graph, the immutable bit satisfies

`theta(t,X_t)=I` for ordinary time almost surely.

Taking `M_t=I` in (2) proves that its same-path reset trace is already
ZERO. More directly, predictable birth compensation gives
`theta(T,X_T)=I` at each actual reset; the future graph identity gives
the same I almost everywhere on every selected future segment.
Every bounded function of I has the same property.

The PSH/RMG normal field `n(t,x)` is a different object. The known relation
is `n(t,X_t) dot (1,V_t)=0` for ordinary time. It does not furnish a
càdlàg representative of `n(t,X_t)`, let alone a representative with zero
reset jumps. Nor is n known to be a function of the immutable bit. Thus
the bit's bounded martingale property cannot be inserted as a substitute
for the normal-field hypothesis in RCU Section 4.

## 3. An actual bounded-jump kinetic calibration

The distinction persists for a genuine kinetic process with a constant
fresh reset channel, a bounded-jump velocity MARTINGALE, uniformly
positive predictable velocity quadratic variation, and two exact
immutable spatial labels. The example deliberately lacks the infinite
small-mark stable lower bound of the research problem.

Work in one dimension on `[0,T_*]`, where `T_*=1/8`. Let B be equally
likely to be -1 or 1, set `X_0=B,V_0=0`, and let N be a rate-one Poisson
random measure with independent receiving law
`eta=Uniform[-1,1]`. Define

`dV_t=V_t dt + integral_(u in [-1,1]) (u-V_(t-)) N(dt,du)`,
`dX_t=V_t dt`.                                             (5)

At each original mark V is reset to the fresh independent u. Between
marks it solves `dV=Vdt`. Since `integral u eta(du)=0`, the continuous
drift cancels the compensator drift, and exactly

`dV_t=integral (u-V_(t-)) [N(dt,du)-dt eta(du)]`.             (6)

Thus V is a bounded square-integrable martingale on this horizon. Indeed
`|V_t|<=exp(T_*)`, every jump has size at most `1+exp(T_*)`, and

`d< V >_t/dt=integral (u-V_(t-))^2 eta(du)
             =1/3+V_(t-)^2`,                              (7)

which lies between `1/3` and `1/3+exp(2T_*)`.
The actual compensator is absolutely continuous in physical time and
the reset receiving density is positive on the whole interior ball.

Also `|X_t-B|<=T_* exp(T_*)<1/2`. Therefore

`I=1_(B=1)=1_(X_t>0)` for EVERY time t.                     (8)

The label is an exact immutable bounded martingale and a Borel function
of present position. Its two colored position supports are separated.
For any Student observation Z with a finite positive fractional moment,
the noisy threshold error is `O(epsilon^beta)` for an admissible beta>0;
in particular the complete logarithmic-width Brier integral is finite.
This follows from the deterministic distance at least 1/2 from the
threshold and Markov's inequality for `epsilon |Z|`.

Nevertheless the bounded Borel covector

`n_0(t,x)=0`, `n_x(t,x)=1_(x in {-1,1})`                    (9)

is nonzero on a positive amount of projected occupation and satisfies
`n_0+n_x V=0` for ordinary time. Before the first reset, X=B and V=0.
After it, the fresh velocity is nonzero almost surely; between the
finitely many subsequent resets, X is strictly monotone. Its visits to
the two points -1 and 1 therefore have zero ordinary duration. Hence
the claimed annihilation relation holds exactly.

Take any source interval `J=[a,b]` inside `(0,T_*)` with a future buffer,
`C0=(-1/2,1/2)`, and `C=(-2,2)`. All velocities remain in C. At an actual
FIRST reset T in J whose fresh velocity lies in C0, the birth normal is
1, but the normal is zero for almost every future ordinary time. The
normalized trace in (2), for this normal, is consequently

`eta(C0) integral_a^b exp(-t)dt > 0`.                       (10)

Other actual resets contribute zero: after the first reset the occupation
of the two special points is zero, so predictable compensation excludes
later resets there. Equivalently, `n_x(t,X_t)` has the càdlàg
ordinary-time representative `M_t=1_(t<T_first)`, whose actual first
reset jump is -1. Formula (2) gives (10) immediately.

Since RCU proves UI implies zero normal trace, (10) also demonstrates
failure of RCU's UI for a COMPATIBLE family of actual reset descendants,
not merely an abstract conditional-count array.

## 4. Exact scope and remaining mathematical input

This example does not have the required nondegenerate stable Lévy
intensity at arbitrarily small marks. It is not an unrestricted-target
counterexample, not a counterexample to NRS's full coefficient bounds,
and not the Gaussian-product bounded-mark law of BJM. Its purpose is
precise: continuous kinetic position, fresh Poisson resets, bounded
velocity martingales, positive bracket density, and an immutable bit
with the existing numeric label-width property do NOT by themselves
force the required normal trace.

A valid continuation can prove a zero-selected-jump càdlàg representative
for the ACTUAL normal, control an approximation in both actual receiving
and birth measures, or establish RCU's UI using the complete small-mark
stable evolution. The label trace alone is already paid and cannot be
counted again as that missing input.
