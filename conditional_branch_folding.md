# Time integration does not bound conditional finite-branch folding

Written by `/root/profile_reviewer`, 2026-10-24.

Status: complete auxiliary diagnostic. This concerns endpoint maps after
conditioning on the other jump data. It is not an unconditional
occupation counterexample for uniformly elliptic kinetic processes.
The construction folds both position and velocity by causal decisions,
so its concentration persists on a fixed receiving-time interval.

## CBF1 — Exact two-mark input and a causal folding program

Work in one space and one velocity dimension, with free transport
`dX=Vdt` between the prescribed jumps. Let two guaranteed accepted
marks a,b range over [1,2], at times -2 and -1, from zero initial state
before time -2. At time zero,

\[
 X_0=2a+b,\qquad V_0=a+b,
 \qquad X_0+V_0=3a+2b\in[5,10].
 \tag{CBF1.1}
\]

For the exact geometric calculation take a,b independently uniform.
Their map to (X_0,V_0) has determinant one and gives a parallelogram of
area one. Densities bounded above and below on this mark square give
the same conclusions up to constants.

Fix N>=1 and epsilon=2^(-N). Choose N+4 deterministic times
`0<s_1<...<s_(N+4)<1/4`, and list in this chronological order the dyadic
numbers

\[
 d_j=8,4,2,1,1/2,\ldots,\varepsilon.
\]

At time s_j propose the fixed negative velocity mark
`w_j=-d_j/(1-s_j)`. Accept it exactly when the current state satisfies

\[
 Y_{s_j-}:=X_{s_j-}+(1-s_j)V_{s_j-}\ge d_j.
 \tag{CBF1.2}
\]

Between these jumps Y=X+(1-t)V is constant. Each accepted jump
decreases Y by exactly d_j. Greedy dyadic subtraction of this list
therefore leaves

\[
 0\le Y<\varepsilon,
 \qquad X_1=Y\in[0,\varepsilon).
 \tag{CBF1.3}
\]

This uses only that Y_0<16. During the first stage the velocity satisfies

\[
 -20\le V\le4,
\]

since the total proposed downward magnitude is at most
`(4/3)(16-epsilon)` and V_0 belongs to [2,4]. No decision reads a
future receiving time; the focus at time one is fixed by the program.

At time one make a guaranteed accepted velocity jump +32. The new
velocity lies in [12,36]. Put `h=epsilon/72`. At N+6 distinct times in
(1,1+h), propose the fixed negative marks

\[
 -32,-16,-8,\ldots,-\varepsilon,
\]

accepting a mark -d exactly when the current V is at least d. The
velocity remains nonnegative and at most 36 throughout this second
stage. The displayed mark sizes are used in descending chronological
order. The same dyadic subtraction, now from a value below 64, gives

\[
 0\le V_{1+h}<\varepsilon,
 \qquad 0\le X_{1+h}<\varepsilon+36h
                         ={3\over2}\varepsilon.
 \tag{CBF1.4}
\]

With no later prescribed jumps, for every t in [1+h,2],

\[
 0\le X_t<3\varepsilon,\qquad
 0\le V_t<\varepsilon.
 \tag{CBF1.5}
\]

Thus all two-mark inputs have been folded into a small phase-space
rectangle, and their spatial concentration persists, for example, on
the fixed interval I=[3/2,2]. This is not a single terminal-focus layer.

## CBF2 — The branch Jacobian is uniform but overlap is large

Fix one complete accept/reject pattern beta. Every accepted mark in
that pattern is a fixed translation, independent of a,b. Hence after
all programmed proposals the exact endpoint map is

\[
 \begin{pmatrix}X_t\\V_t\end{pmatrix}
 =\begin{pmatrix}t+2&t+1\\1&1\end{pmatrix}
       \begin{pmatrix}a\\b\end{pmatrix}
       +c_\beta(t),
 \qquad
 c_\beta(t)=\begin{pmatrix}
 \sum_j(t-t_j)\beta_j w_j+32(t-1)\\
 \sum_j\beta_jw_j+32
 \end{pmatrix}.
 \tag{CBF2.1}
\]

Here the sums run over the optional proposals in both stages. Its
Jacobian determinant is exactly one, for every pattern and receiving
time. The complete-pattern domains in the mark square are Borel
(indeed finite intersections of affine half-spaces), because every
decision is an affine inequality after its preceding pattern is fixed.
They partition the mark square up to their harmless threshold
boundaries.

For uniform mark input, the phase-space endpoint density is therefore
the sum of the indicators of the translated images of these pattern
domains. It is exactly the geometric overlap multiplicity, not a bound
obtained by ignoring the pattern restrictions. By CBF1.5 it has mass one
inside a rectangle of area at most 3 epsilon^2, so

\[
 \|f_t\|_\infty\ge {1\over3\varepsilon^2},
 \qquad
 \int f_t\log f_t\,dx\,dv
     \ge\log {1\over3\varepsilon^2}.
 \tag{CBF2.2}
\]

There are only 2N+10 optional decisions. The upper bound on the number
of patterns is `2^(2N+10)=1024 epsilon^(-2)`, so the lower bound has
the same exponential order as the naive branch count.

Let rho_t be the spatial density. On every t in I its support has
length at most 3epsilon and its mass is one. Therefore

\[
 \int_I\int\rho_t(x)^2\,dx\,dt
     \ge {|I|\over3\varepsilon}={1\over6\varepsilon}.
 \tag{CBF2.3}
\]

The normalized time-space occupation probability `2 dt rho_t(x)dx`
on I is supported on a set of area at most 3epsilon/2, so its entropy
relative to dt dx is at least `log(2/(3epsilon))`. In particular time
integration gives no uniform conditional density, L2 or entropy bound
from the branch Jacobian and causal-decision structure alone.

## CBF3 — Compatibility with even acceptance and positive-probability data

The exact skeleton is a deterministic finite-branch calculation. Its
relevance is not confined to an isolated conditioning configuration.
For every fixed epsilon the same O(epsilon) endpoint bounds persist
on sufficiently small open neighborhoods of all proposal times and
marks, and when the other additive baseline path is sufficiently small.

Here is a direct robustness estimate that does not assume continuity
of the acceptance pattern. Suppose at one dyadic stage the current
quantity y is tested against d, but an accepted decrement differs from
d by at most delta_j, and an intervening additive perturbation has
size at most delta'_j. If before that stage
`-E<=y<=2d+E`, then afterwards

    -(E+delta_j+delta'_j) <= y_new
                  <= d+E+delta_j+delta'_j.

Indeed acceptance leaves y at least -delta_j and decreases its upper
bound by at least d-delta_j; rejection leaves it below d. Inducting
through the finite dyadic list bounds the final remainder by epsilon
plus the sum of the perturbation sizes. This remains valid when some
inputs cross a threshold and change branch.

In the first stage a near-by proposal changes Y by a quantity near
`(1-s_j)w_j=-d_j`. A uniformly small remaining velocity baseline path
also changes its position integral and Y by a uniformly small amount
over the fixed time horizon. At the finitely many decision times, the
sum of these increments is bounded by a constant times the number of
decisions times that path bound. Choose the proposal neighborhoods and
the baseline bound small enough that the total is at most epsilon/100.
The initial two-mark range then stays inside (0,16), and CBF1.3 holds
with an O(epsilon) error. Keep the positive shift in a short window
immediately after time one. Its subsequent starting velocity remains
strictly between zero and 64. Apply the same estimate to the velocity
fold, and use its O(epsilon)-length duration to bound the extra position
motion. The conclusion on the fixed interval I becomes
`|X_t|+|V_t|<=C epsilon`, uniformly for all a,b in [1,2].

For any fixed strict ellipticity interval lambda<Lambda these decisions
can be embedded in an admissible even cutoff coefficient. Use disjoint
small time windows for the optional proposals. In each window take

    k(t,x,v,w)=lambda+(Lambda-lambda)
        1_(|w| in the selected magnitude band) 1_(current gate holds),

and take k=lambda elsewhere. The gate is CBF1.2 in the first stage and
the current-velocity threshold in the second. It is independent of the
sign of w, so the coefficient is increment even. The relevant proposed
marks are negative; their positive counterparts are simply absent on
the selected proposal configuration. All magnitude bands are separated
from zero for each fixed epsilon, so this is a genuine constant-small-
jump finite-remainder coefficient. No mark value is chosen as a
function of the current state.

The actual process uses a full additive lambda-stable baseline and a
finite residual proposal envelope. Condition on one residual proposal
in each specified time/negative-mark window and no other residual
proposal. Acceptance is exactly the gate, since its residual probability
is zero or one. Take the two initial guaranteed marks and the positive
shift from prescribed baseline Poisson rectangles; retain the two
initial mark values as the free variables. Conditional on their time
and magnitude windows, those two marks have independent densities
bounded above and below on [1,2]. The other conditioned baseline data
can have a uniformly small remainder path with positive probability:
exclude its jumps above a sufficiently small threshold and control the
remaining square-integrable compensated martingale. All required
finite Poisson events have strictly positive probability.

Thus for each epsilon there is a positive-probability set of the other
noise configurations on which the remaining two-mark conditional law
has the asserted O(epsilon) occupation concentration. In these nearby
configurations each fixed-pattern map is still affine in the two free
marks. Its determinant is the time separation of the two initial
marks, bounded above and below near one, and the same overlap/entropy
conclusions hold up to fixed constants.

This does not bound the probabilities of those configurations below
uniformly as epsilon decreases. They may be extremely rare. The
construction therefore refutes a cutoff-independent bound asserted
uniformly after conditioning on all the other jump data, or a purely
geometric bound based only on causality and the affine branch
Jacobians. It does not refute an estimate that averages the conditional
folding against the probabilities of those data.

## CBF4 — Relation to the existing obstructions and exact remaining task

MF2 excludes an independence assumption for two opposite biased
microscopic phases in actual occupation laws. MF3 excludes one exact
dissociated Riesz-product ansatz. Neither hypothesis is imposed on
this finite-branch program, whose branches retain their full causal
correlations.

N10 proves actual unconditional concentration at a prescribed terminal
spatial focus, but does not by itself provide a fixed-length interval
of spatial concentration. The conditional program here adds a velocity
fold after its position focus, so both coordinates are small and the
conditional concentration persists. The price is hidden in the
probability of the prescribed noise configuration, not in the
receiving-time integral.

Accordingly, a viable full-class argument by marked endpoint maps must
use quantitative information beyond branch derivatives and the absence
of dependence on a future receiving time. It must average the folding
against the random proposal configurations and the remaining stable
noise, or exploit another genuinely probabilistic constraint. No
probability-weighted bound of that strength is established or refuted
here, and no unrestricted projected occupation or Holder conclusion
is claimed.

## Provenance

The complete MF1–MF3 text and exact N10 construction were read before
this probe. The construction above is new and does not modify either
source. Their verified workspace versions are
`multifocus_probe.md` at `1fd2bf4564b7e1a63f06ba3516b065afda978763` and
`source_checks.md` at `0431ed1fe2049231618fa32c3eb9c891c7ec61e6`.
A separate child reviewer reconstructed both exact folds, the
mark counts and velocity bounds, the branch Jacobian and the persistent
spatial L2 lower bound, without finding a gap in that exact calculation.
The principal worker supplied the explicit perturbation recurrence and
the positive-probability compatible-noise embedding in CBF3. This is a
mathematical diagnostic rather than a full-target candidate or formal
certificate.
