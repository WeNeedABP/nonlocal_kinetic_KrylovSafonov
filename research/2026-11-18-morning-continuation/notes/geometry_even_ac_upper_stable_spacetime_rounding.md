# Complete-time decoder obstruction with a genuine even upper-stable jump density

18 November 2026. EUD29 v1. A method diagnostic without lower ellipticity.

KTO27 and MTO27 separate weak ballistic approximation from a fixed
Borel spacetime decoder. MTO27 uses centered atomic marks at prescribed
times. Here **one deterministic state-dependent Markov coefficient per
approximation** is increment-even, absolutely continuous in physical
time and mark, and bounded above by one common stable kernel. There
is zero continuous velocity martingale part and zero symmetric-
truncation drift. The structural lower bound is absent.

For every \(0<\sigma<2\), use \(d=1\) and a fixed smooth bounded receiver
density for \(V_0\), positive on an interval, with finite second moment;
take \(X_0=0\). For \(\delta_k=2^{-k}\) tending to zero there are
actual processes on \([0,1]\), \(X'=V\), with full jump compensator
\[
 q_k(t,X_{t-},V_{t-},w)|w|^{-1-\sigma}dw\,dt,\quad
               0\le q_k\le1,\qquad q_k(w)=q_k(-w).
\]
They are kinetic martingales in velocity and obey, on **all** paths,
\[
  \sup_{t\le1}(|V_t-V_0|+|X_t-tV_0|)\le C\delta_k .
                                                                    \tag{1}
\]
Their predictable velocity quadratic variation is at most
\(C\delta_k^{2-\sigma}\) over the whole interval. Yet one fixed
Borel spacetime set \(E\), of Lebesgue measure zero and independent
of \(k\), satisfies on a fixed buffered strip, for every sufficiently
large \(k\),
\[
             {\mathbb E}\int_{1/2}^1 1_E(t,X_t)\,dt\ge c>0 .
                                                                    \tag{2}
\]
The same receiver's ballistic evolution has zero occupation of \(E\).
Positive mass in (2) is sufficient to disprove fixed-Borel transfer;
no claim that the entire law is singular is needed.

## 1. A reliable cascade with summable physical time

Use HFP29 v1, 2dc370a92b11b428d032105262af5e03e1411552, sections 1--2,
**only its auxiliary even two-bump stage**, before the positive stable
floor is inserted. For every \(0<e<1/4\) the stage sends all starts in
\(Q(1)=\{|x|\le1,|v|\le1\}\) into \(Q(1/2)\) with probability at
least \(1-e\), for \(Q(r)=\{|x|\le r^{1+\sigma},|v|\le r\}\).
Its active jumps use a deterministic smooth state multiplier
\(q^0\in[0,1/2]\), with a strictly positive mark floor **within
this finite stage**. The phase and every mark stay on a fixed stage
compact on the successful event identified in that proof.

We shall need a quantitative detail about those choices. Its duration
\(H(e)\), successful \(|v|,|w|\), and successful \(|x|\) are at most
\(C e^{-m}\) for one finite \(m\) independent of \(e\). Indeed fix the
relative bump radius and \(0<p<\min(1,\sigma)\) once. The first gap
has failure \(C H_1^{-p/\sigma}+B_1^{-p}\); choose \(H_1,B_1\) as
fixed powers of \(e^{-1}\). The resulting input to the forecast gap
has size \(K=2+H_1B_1\); choose its outer bound \(B_2\) to be a
constant times \(K e^{-1/p}\). HFP29 (5) requires the remaining
ballistic horizon \(L\) to dominate a constant times
\(1+K e^{-1/p}+B_2\) since the target scale here is always \(1/2\).
These are all polynomial choices. The two positive activation floors
may be as small as needed and impose no extra lower bound on the
duration. The successful velocity and mark bounds follow from the
two cap events and the exact forecast identity; \(|x|\) is bounded
by the input and \(H(e)\sup |v|\).

Take \(e_n=c_0(n+1)^{-2}\) with \(0<c_0<1/8\) and let \(H_n\) be
these stage lengths. We then have fixed polynomial bounds for every
successful stage compact, and
\[
  H_*=\sum_{n\ge0}H_n2^{-n\sigma}<\infty,\qquad
                   p_*=\prod_{n\ge0}(1-e_n)>0.                      \tag{3}
\]
Fix \(\delta=\delta_k\) and \(r_*=\epsilon_0\delta\), with a small
constant \(\epsilon_0>0\) chosen below. Starting at \(t_0=1/4\), place
successive copies of the \(n\)-th stage at scales \(r_n=r_*2^{-n}\)
and durations \(H_n r_n^\sigma\). Their common accumulation time is
\(t_*=t_0+H_*r_*^\sigma<1/2\) for all sufficiently small \(\delta\).

## 2. Deterministic cells, true caps and the entrance population

Use the velocity lattice \(u\in\delta\mathbb Z\), and position lattice
\(a\in\delta^{1+\sigma}\mathbb Z\). A cell with these labels has
ballistic center \(a+(t-t_0)u\). In its own coordinates set
\[
       y=x-a-(t-t_0)u,\qquad b=v-u .
\]
Use the scaled stage multiplier at \((y/r_n^{1+\sigma}, b/r_n,w/r_n)\),
with its locally scaled physical time. Multiply by deterministic smooth
cutoffs supported in
\[
    |b|<\delta/4,\quad |w|<\delta/4,\quad
                           |y|<\delta^{1+\sigma}/4,
\]
equal to one for the three respective one-eighth bounds. Use an even
mark cutoff. Distinct velocity cells have disjoint activating regions;
once \(u\) is fixed the position cutoffs also have disjoint activating
regions. Summing over \(a,u\) therefore keeps \(0\le q_k\le1/2\);
there is one Borel coefficient in the current state and physical time,
with no retained initial cell label in the formula. Set it to zero
outside the stage intervals, in particular before \(t_0\) and at and
after \(t_*\).

On a successful stage its velocities and proposed accepted marks in
the fixed cell are \(O((n+1)^m r_n)\), and its relative positions are
\(O((n+1)^m r_n^{1+\sigma})\) after increasing \(m\) for the polynomial
in (3). Choose \(\epsilon_0\) so that these quantities are below all
three one-eighth thresholds uniformly in \(n\). This is possible
since each of \((n+1)^m2^{-n}\) and
\((n+1)^m2^{-n(1+\sigma)}\) has finite supremum. On these events
the same cell's cap does not alter any controlled acceptance: the
state cutoff is one and both bump supports have their full marks
inside the mark cutoff, by their relative-gap cap. Coupling through
the same finite proposals as in HFP29 establishes each claimed
success probability after inserting the cell cutoffs.

Since there are no moves before \(t_0\), at entrance
\(X_{t_0}=t_0V_0\). A fixed positive mass of receiver velocities obey
both
\[
  |V_0-u|\le r_*,\qquad |t_0V_0-a|\le r_*^{1+\sigma}
                         \quad\hbox{for some }u,a.                    \tag{4}
\]
To see uniformity in small \(\delta\), take a closed interval on which
the initial density is bounded below. Its union of velocity subcells
of radius \(r_*\) has a fixed positive length there. In each such
subcell away from the outer fixed interval boundaries, position-good
intervals have period \(\delta^{1+\sigma}/t_0=o(\delta)\) in the velocity
coordinate, and occupy the fixed fraction \(2\epsilon_0^{1+\sigma}\)
of each complete period. Discarding two incomplete periods per subcell
costs \(O(\delta^\sigma)\) in total length. This proves (4).

Conditionally on (4), retain successes at every subsequent stage
in that same cell. Every finite prefix has conditional probability
at least the corresponding partial product in (3). By continuity
from above, the infinite success event has probability at least
\(p_*\); summability of its stage failure bounds is used here.

## 3. Law at the accumulation time and the Borel test

Before \(t_*\), every compact temporal prefix contains only finitely
many stages with strictly positive active mark floors. A dominating
Poisson construction with thinning gives one actual law on compatible
prefixes. All controlled jumps have \(|w|<\delta/4\), and for every
path the predictable quadratic variation on any interval of length
\(l\) is bounded by \(C l\delta^{2-\sigma}\). Evenness gives zero
compensated drift. The small-jump martingale has an \(L^2\) and a.s.
limit at \(t_*\); use its limit and the continuous integral of velocity
for the terminal state and then continue ballistically. There is no
jump at the accumulation time and no time atom in its compensator.

Every acceptance from velocity cell \(u\) has postvelocity within
\(\delta/2\) of \(u\). No other velocity cell can activate there.
A path initially outside all active velocity zones remains constant
until entering one, which without velocity jumps it cannot do.
Consequently \(\sup|V_t-V_0|\le\delta\) on all paths, even those
which fail a reset or move into a different spatial cell. The kinetic
identity proves (1). Since all motion relative to the ballistic ray
starts after \(t_0>0\), the same errors are \(O_m(\delta t^m)\) for
any fixed \(m\) on \([0,1]\) if a small-time comparison is desired.

On the infinite success event, phase errors from the same cell center
at the successive endpoints are in \(Q(r_n)\) with \(r_n\downarrow0\).
The true limits at \(t_*\) therefore equal
\((a+(t_*-t_0)u,u)\). After \(t_*\) this complete path stays on that
affine position graph. Define
\[
 E=\bigcup_{k,j,m}
 \{(t,x):1/2\le t\le1,\ 
          x=m\delta_k^{1+\sigma}+(t-t_0)j\delta_k\}.
\]
It is a countable union of deterministic graph segments, hence Borel
and null in physical spacetime. Equations (3)--(4) imply (2) uniformly
for large \(k\). The ballistic law from the fixed absolutely continuous
receiver has a spatial density at every \(t>0\) and gives it zero.

This construction pays exactly the absolute-time and absolute-mark
requirements left out of MTO27 (ef88c5fd88e088445c48ad8ad20eb84eb1c92e64)
and retains exact increment evenness. It adds no positive stable floor;
in particular the captured paths can remain ballistic. The original
uniformly positive lower row, the common native classical field, and
the unrestricted Hölder question are untouched by this countertest.