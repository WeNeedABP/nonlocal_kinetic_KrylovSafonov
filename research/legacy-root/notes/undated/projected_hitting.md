# Projected occupation, jump hitting, and a slab bound

Status: auxiliary results only. The exact target in `checkpoint.md` is
unresolved. These arguments were derived and self-checked by the
`nonlocal_bridge` worker; no independent audit of this file has yet occurred.
The process statements assume that a process with the indicated compensator
already exists. They do not construct a process for a merely measurable
kernel or prove a stochastic representation of the target's solution.

Write `sigma=2s`. Let `V_t` be a cadlag pure-jump semimartingale, with zero
continuous local-martingale covariance and zero compensated velocity drift
under symmetric truncation, whose predictable
jump compensator, before the stated exit time, is

\[
k_t(w)|w|^{-d-\sigma}\,dw\,dt,
\qquad \lambda\leq k_t(w)\leq\Lambda,\qquad k_t(w)=k_t(-w).
\]

Use the symmetric compensated convention at small jumps and let
`X_t=X_0+integral_0^t V_u du`. All events and stopping times below use the
usual complete right-continuous filtration.

## PH1 — Projected nonconcentration implies a large-set hitting bound

**Status: CHECKED conditional implication.** The projected occupation
hypothesis below is unproved for the full target kernel class.

Let `U=B_R` in velocity and `W=B_L` in position. Stop at the first exit
`tau_D` of `(X,V)` from `W x U`, and fix a time horizon T. Suppose a function
`omega(q)`, tending to zero as `q->0+`, satisfies

\[
\mathbb E\int_0^{T\wedge\tau_D}1_B(t,X_t)\,dt
\leq\omega(|B|)
\tag{PO}
\]

for every Borel set `B subset [0,T] x W`. The estimate is to be uniform in
the allowed starting state and kernel if the conclusion is used uniformly.
Suppose also `P(tau_D<=T)<=epsilon_D`.

For a Borel set `G subset [0,T] x W x U`, define its good projection

\[
A=\{(t,x):|G_{t,x}|\geq|U|/2\},
\qquad G_{t,x}=\{v:(t,x,v)\in G\}.
\]

Fubini's theorem gives

\[
|([0,T]\times W)\setminus A|
\leq\frac{2|([0,T]\times W\times U)\setminus G|}{|U|}.
\tag{PH1.1}
\]

Put

\[
q=\lambda 2^{-d-\sigma-1}|B_1|R^{-\sigma}.
\]

Let `tau_G` be the first-entry debut into G and put
`P_G=P(tau_G<min(T,tau_D))`. This event includes entry by continuous motion.
The strict inequalities remove irrelevant horizon and domain-boundary ties.
Then

\[
P_G\geq
\frac{qT}{1+qT}
\left[1-\epsilon_D-
\frac{\omega(|([0,T]\times W)\setminus A|)}T\right].
\tag{PH1.2}
\]

The displayed lower bound is obtained from jumps landing inside G; enlarging
the event to include entry at the horizon can only increase its probability.

**Proof.** At a time before exit and first entry into G, the velocity is in
U. On `(t,X_t) in A`, the predictable intensity of jumps whose new velocity
lies in `G_{t,X_t}` is at least

\[
\int_{G_{t,X_t}}\lambda|v'-V_{t-}|^{-d-\sigma}\,dv'
\geq\lambda(2R)^{-d-\sigma}|U|/2=q.
\]

The Lévy compensation identity, stopped at the first entry into G, shows
that the expected integrated landing intensity is at most `P_G`: at most
one such jump is counted, and entry could alternatively be continuous.
There is almost surely no jump at the deterministic terminal time because
the compensator is absolutely continuous in time. A landing inside G cannot
be a domain-exit jump, since both spatial and velocity target sets are open
subsets of the domain. Use the predictable stopped indicator `1_{t<=tau}`;
its values at single stopping times do not change the time integral.
The statement follows first for jump counts restricted to
`epsilon<=|w|<=1/epsilon` in this same process, and then by
monotone convergence, so possible singularities of a fiber at the current
velocity cause no upper-integrability assumption.

Before first entry or exit, the expected time in A is at least

\[
T(1-\epsilon_D-P_G)
-\mathbb E\int_0^{T\wedge\tau_D}1_{A^c}(t,X_t)dt.
\]

Multiply by q, apply (PO), and move `qT P_G` to the left to obtain
(PH1.2). A first-entry debut that is not attained causes no problem: if it
is strictly before both horizon and exit, actual points of G occur before
those bounds by the definition of an infimum. Stopping the counted jumps
at the debut can only decrease their number.

In particular, if `epsilon_D<=1/4` and the projected bad-set occupation is
at most `T/4`, then

\[
P_G\geq\frac{qT}{2(1+qT)}>0.
\]

Thus a modulus for **only (t,X_t)** would suffice for this first large-set
hitting step. A density estimate for the full `(t,X_t,V_t)` law is not used.

## PH2 — The required short-time confinement is elementary

**Status: CHECKED process estimate, conditional on process existence.**
If `|V_0|<=R/2`, then

\[
\mathbb P\left(\sup_{0\leq t\leq T}|V_t-V_0|\geq R/2\right)
\leq C_{d,\sigma}\Lambda T R^{-\sigma}.
\tag{PH2.1}
\]

For a stopped process the same estimate applies up to the stop. Split the
jumps at `R/4`. The expected number of larger jumps is at most
`C Lambda T R^{-sigma}`. The smaller compensated jumps form a square
integrable martingale with quadratic variation expectation at most
`C Lambda T R^{2-sigma}`. Evenness removes the finite-annulus drift, and
Doob's L2 maximal inequality bounds the probability of a displacement
`R/2` by the right side, after changing C.

If also `|X_0|<=L/2` and `TR<=L/2`, then remaining in `B_R` in velocity
keeps the position in `B_L`; hence the domain exit probability has the same
bound. Choosing T as a sufficiently small constant times `R^sigma/Lambda`
and choosing the position radius to contain the corresponding ballistic
displacement makes the confinement error in PH1 at most `1/4`.
For the usual intrinsic geometry one can take `L=R^{1+sigma}` and
`T=theta R^sigma`, with `theta<=1/2` and
`C_{d,sigma}Lambda theta<=1/4`.

## PH3 — A uniform velocity-slab occupation estimate

**Status: CHECKED direct barrier proof, conditional on process existence.**
There exist `p in (0,min(1,sigma)]` with `p<sigma`, and `delta=sigma-p>0`,
depending only on `d,sigma,lambda,Lambda`, such that for `T<=1`, a unit
vector e, a real number b, and `0<epsilon<=1`,

\[
\mathbb E\int_0^{T\wedge\tau}
1_{\{|e\cdot V_t-b|\leq\varepsilon\}}\,dt
\leq C\varepsilon^\delta
       (1+|e\cdot V_0-b|^p).
\tag{PH3.1}
\]

Here tau can be a stop before which the compensator hypotheses hold.
For `sigma>1`, one can take `p=1` and `delta=sigma-1`.
For `sigma<=1`, choose p below and sufficiently close to sigma as below.
This estimate concerns geometric slabs; it does not assert uniform
integrability over arbitrary velocity sets, which can be highly fragmented.

**Barrier.** Project the jump intensity onto e. Integration over its
orthogonal complement yields an even one-dimensional jump kernel between
`lambda c_{d,sigma}|u|^{-1-sigma}` and
`Lambda c_{d,sigma}|u|^{-1-sigma}`. Set

\[
\phi_\varepsilon(y)=(\varepsilon^2+y^2)^{p/2}.
\]

For a suitable p, its generator satisfies, for every y,

\[
L\phi_\varepsilon(y)
\geq c(\varepsilon^2+y^2)^{(p-\sigma)/2}\geq0.
\tag{PH3.2}
\]

When `sigma>1` and `p=1`, convexity makes every symmetric second difference
nonnegative. If `R=(epsilon^2+y^2)^{1/2}` and `|u|>=2R`, that second
difference is at least `|u|`. Its tail integral gives (PH3.2).

For `0<sigma<=1`, restrict p initially to `[sigma/2,sigma)`, put
`R=(epsilon^2+y^2)^{1/2}`, and write `a=y/R`, `b_0=epsilon/R`, so
`a^2+b_0^2=1`. In normalized jump coordinates the second difference is

\[
\Delta(u)=(b_0^2+(a+u)^2)^{p/2}
          +(b_0^2+(a-u)^2)^{p/2}-2.
\]

For `|u|<=1/2`, the arguments' Euclidean norm is at least `1/2`, so a
uniform second derivative bound gives `Delta(u)>=-C_sigma u^2`.
For `1/2<|u|<4`, use `Delta(u)>=-2`. Both negative contributions have
bounded integrals against `|u|^{-1-sigma}`, uniformly in a,b_0 and in the
allowed p range. For `|u|>=4`,

\[
\Delta(u)\geq2^{1-p}|u|^p-2>0.
\]

The integral of this lower bound over the positive half-line from 4 to
infinity is

\[
\frac{2^{1-p}4^{p-\sigma}}{\sigma-p}
-\frac{2\,4^{-\sigma}}\sigma,
\]

which tends to infinity as `p` increases to sigma. Choosing p sufficiently
close to sigma makes its lower-ellipticity contribution dominate all
upper-ellipticity negative contributions by a fixed positive margin.
Restoring the factor `R^{p-sigma}` proves (PH3.2).

**Dynkin bound.** The barrier is smooth for fixed epsilon and has growth
of order p, with `p<sigma` and `p<=1`. The small-jump martingale has a
uniform second-moment bound; jumps larger than one have uniformly bounded
p-moment intensity. Subadditivity for the p power therefore gives

\[
\mathbb E|e\cdot V_{T\wedge\tau}-b|^p
\leq C(1+|e\cdot V_0-b|^p)
\]

for `T<=1`. Dynkin's identity for `phi_epsilon`, justified by truncation
and these moment bounds, bounds the expectation of the time integral of
its generator by the same right side. On the slab,
`(epsilon^2+y^2)^{(p-sigma)/2}` is at least a fixed multiple of
`epsilon^{p-sigma}`. Equations (PH3.2) and this observation prove (PH3.1).

## What is actually weaker, and what remains open

The projected modulus (PO) asks less than a uniform-integrability estimate
for the full occupation measure. For example, with an x-independent kernel,
take a bounded spatial initial density independent of the velocity path.
Conditional on that entire path, `X_t` is just a translation of the initial
position. Its density is bounded by the initial spatial density's supremum,
so (PO) holds with a linear modulus. Velocity laws may simultaneously
concentrate. The invariant-measure construction in
`invariant_measure_probe.md`, if its separate audit succeeds, supplies
actual such concentrating velocity families. Thus that obstruction does
not automatically defeat the projected route.

The needed version of (PO), however, is uniform also for deterministic
starting positions and for x-dependent kernels. Neither the independent
initial-position argument nor PH3 proves that version. PH3 controls thin
velocity resonances and might supply an input to a velocity-averaging
argument, but no quantitative averaging estimate converting it to (PO)
has been proved here. In particular, no assertion is made that (PO) is a
logical consequence of, or logically equivalent to, the target Hölder
estimate. It is a more narrowly focused **candidate sufficient mechanism**
for one hitting step, with the remaining stochastic construction and
growth/oscillation arguments explicitly outstanding.
