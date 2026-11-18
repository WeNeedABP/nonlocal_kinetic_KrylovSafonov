# Ordinary spatial occupation on branching time sets at high contrast

18 November 2026. HCT29 v1. Actual-law high-contrast countertest.
It builds on the single-focus HFP29 v1, blob
2dc370a92b11b428d032105262af5e03e1411552. Its reset device and
time-tree argument are given here.

## Statement

Fix \(d\ge1,\ 0<\sigma<2\) and write \(a=(\sigma-1)_+\).
For **each**
\[
                  \theta>{a\over a+d(1+\sigma)}                      \tag{1}
\]
there exist one fixed \(\lambda>0,\ \Lambda=1\), one deterministic
increment-even coefficient \(q(t,x,v,w)\in[\lambda,1]\), one actual
kinetic law from \((0,0)\), a positive-age bounded time strip, and
Borel sets \(E_n\) in the strip, such that
\[
 |E_n|\to0,\qquad
 { {\mathbb E}\int 1_{E_n}(t,X_t)\,dt \over |E_n|^\theta}\to\infty .  \tag{2}
\]
In particular no common positive projected Krylov power works at
every contrast when \(\sigma\le1\), even when its prefactor is allowed
to depend on contrast. For \(\sigma>1\), (1) is stronger than HFL29's
single terminal layer. The examples fix the tuple and row **after**
the proposed power is chosen. They allow smaller tuple-dependent
powers and do not refute the exact classical Hölder target.

## 1. A capped deterministic reset

Choose \(0<p<1\). The two even bump controls of HFP29 section 1 can
be chosen with contraction for \(p\) and for a second exponent
\(0<p_0<\min(p,\sigma)\). Indeed take their relative bump radius
\(\vartheta\) so \(\vartheta^u+(2+\vartheta)^u<2\) at both exponents.
Their auxiliary gap process \(G\), run above a smooth positive
activation floor, satisfies
\[
 \Pr_g(\sup |G|>A)\le (|g|/A)^p,\qquad
 \Pr_g(S_\eta>t)\le C|g|^{p_0}t^{-p_0/\sigma}.                      \tag{3}
\]
Here \(S_\eta\) is the first hit of the target core of radius \(\eta\).
The \(p\)-estimate follows from the nonnegative supermartingale
\(|G|^p\), regardless of the size of \(p\) relative to \(\sigma\).
For the time estimate sum the \(p_0/\sigma\) moments of the holding
times, using the geometric contraction on surviving embedded states.
After the first hit, the probability of later exceeding \(e>\eta\)
is at most \((\eta/e)^p\). These estimates refer to the **uncapped**
two-bump correction. Its multiplier relative to
\(\nu(dw)=|w|^{-d-\sigma}dw\) is at most \(1/2\), its marks obey
\(|w|\le(1+\vartheta)|G|\), and its total rate away from the core is
a constant times \(|G|^{-\sigma}\).

For all sufficiently small \(\rho>0\) set \(M=\rho^{-1}\).
We construct a finite duration \(D\ge1\) and a smooth-in-state
auxiliary stage multiplier \(q^0\in[0,1/2]\) with two properties.

* Whenever it accepts a controlled mark, \(|v|\le M/4,\ |w|\le M/4\)
  just before that mark. Thus the postvelocity is at most \(M/2\)
  on **every** controlled acceptance.
* From every start \(|v|\le1,\ |x|\le2D\), the stage ends inside
  \(\{|X_D|<\rho^{1+\sigma}/2,\ |V_D|<\rho/2\}\) with probability
  \(1-C\rho^p\). The constant \(C\) is independent of \(\rho\).

Write \(e=\rho^p\). Use smooth cap factors in \(v,w\), one on
\(|v|,|w|\le M/8\) and zero outside the asserted caps; use an even
factor in \(w\). The following successful uncapped controls stay in
the region where these caps are one. Finite constants called \(C_j\)
in the cap probabilities below are independent of \(\rho,D\).
All waiting times, floors and the full duration are chosen only once
for the normalized stage.

First target the *intermediate* time \(D/3\). At times \(0\le t\le U_1\)
let \(h=D/3-t,\ F=X+hV\) and apply the two-bump correction to \(F/h\)
with activation decided by \(|F|/\eta_1\). Between jumps \(F\) is
constant. In time \(d\tau=h^\sigma dt\) it has the gap law (3).
Initially \(|F_0|\le 3D\). For \(D\ge12U_1\), the operational time
is at least \((D/4)^\sigma U_1\). Choose \(U_1\) large enough
(independent of \(D\)) that the time failure bound in (3) is at most
\(e\). Choose \(\eta_1\) so after its hit the chance to exceed
\(|F|=1\) is at most \(e\). The chance ever to exceed \(c M D\)
is at most \(C_1\rho^p\), for any fixed small \(c>0\).
For this interval the exact identity is
\[
 V_t-V_0=F_t/h-F_0/(D/3)-\int_0^t F_l/(D/3-l)^2\,dl .              \tag{4}
\]
Thus on the stated good event \(|V|,|w|\le M/8\) throughout, taking
\(c\) sufficiently small then \(\rho\) sufficiently small. At \(U_1\)
the cancellation \(V_0-F_0/(D/3)=-3x_0/D\) and \(|F_{U_1}|\le1\)
give \(|V_{U_1}|\le 8\) when \(D\) is sufficiently large compared with
\(M U_1\). Turn the control off through \(D/3\). Its actual ballistic
flight gives \(|X_{D/3}|\le1,\ |V_{D/3}|\le8\). No large rough
velocity bound is carried as the initial size of the second gap.

On the next interval of length \(U_2\), correct \(G=V\). Choose
\(U_2\) using initial bound 8 and (3) so the time failure is at most
\(e\). Choose the floor so that the post-hit probability of exceeding
\(D^{-1}\) is at most \(e\). With further failure at most
\(C_2\rho^p\) the gap stays below \(c'M\) throughout, for \(c'\)
small enough that the mark and state caps are inactive. At its end
\(s=D/3+U_2\), \(|V_s|\le D^{-1}\) and \(|X_s|\le 1+MU_2\).
Increasing \(D\) does not require a larger \(U_2\).

Finally apply the forecast correction with \(h=D-t,\ F=X+hV\) on
\([s,s+1]\). Now \(|F_s|\le K=2+MU_2\). Choose a floor yielding
post-hit size \(<\rho^{1+\sigma}/4\) with failure at most \(e\).
Choose \(B_3\ge K\) with \((K/B_3)^p\le e\). For all sufficiently
large \(D\), \(h\ge D/2\), the time failure from (3) is at most \(e\),
and (4) based at \(s\) gives \(\sup|V|<\rho/4\) if \(\sup|F|\le B_3\).
All marks stay within \(M/8\) on this event. Turn the control off
until \(D\). These successive choices are consistent: choose
\(U_1,U_2,K,B_3\) first, next \(D\) satisfying all lower bounds,
then the second activation floor depending on \(D\).
The margins and the union bound prove the reset claim.

All active marks of this one capped finite stage have a fixed positive
physical floor \(r_*>0\). The multiplier with its finite cutoffs and
time windows is uniformly Lipschitz in state, as in HFP29 section 3.
The deterministic **actual** row is \(q^\lambda=\lambda+q^0\),
\(0<\lambda\le1/2\). Add an independent \(\lambda\)-stable driver to
the actual process and use common proposals for the controlled marks.
Up to the first disagreement their velocities differ by that driver
and their positions by its integral. Stopping at baseline excursion
\(u\) gives total comparison failure bounded by
\[
        C_{\rm stage} u + C\lambda D u^{-\sigma}.
\]
The finite constant may depend on every normalized choice at this
point. This follows by integrating the Lipschitz disagreement rate
over \(|w|\ge r_*\); all proposals retain their physical marks.
First choose \(u\) small enough to preserve the stated output margins
in the wider box \(Q(\rho)=B_{\rho^{1+\sigma}}\times B_\rho\) and make
the first term at most \(e\), then choose \(\lambda\) small enough.
The same stage therefore succeeds into \(Q(\rho)\) with probability
at least \(1-C\rho^p\), uniformly for the entire input class above.
The cap on every accepted *controlled* mark holds also on failed
paths. Further reduction of \(\lambda\) preserves all the estimates.

## 2. A deterministic time tree with many children

Choose
\[
   0<\tau<\min(1,\sigma),\qquad \tau<p<1,\qquad
   B=\lfloor\rho^{-\tau}\rfloor .
\]
For sufficiently small \(\rho\), \(B\ge2,\ B\rho^\sigma\le1/2\).
Put \(g=B^{-1}-\rho^\sigma\), so \(g\ge\rho^\sigma\), and
\(H=D/g\). The root interval has length \(H\). Each parent interval
of temporal length \(H r^\sigma\), where \(r=\rho^n\) at generation
\(n\), is divided chronologically into \(B\) repetitions of
\[
       \text{reset gap of length }D r^\sigma,\qquad
       \text{child interval of length }H(\rho r)^\sigma .
\]
The lengths add to the parent length. On each reset gap place the
single capped stage in the coordinates
\((t/r^\sigma,x/r^{1+\sigma},v/r,w/r)\), with local time zero at its
left endpoint. On the remaining limiting Cantor set use the constant
\(\lambda\) row. This defines one deterministic measurable full row;
the controlled mark subsets of different gaps are disjoint in time.

First stop the subdivision at finite depth \(N\), using just the
constant row inside its leaves. The whole finite process is an
interlacing with one global independent \(\lambda\)-stable driver
\(J^\lambda\). For any child of scale \(r'\), inside its entire subtree
**every** controlled acceptance has postvelocity \(\le M r'/2\).
Within that interval, conditionally on any history at entry, the chance
that the baseline driver moves by more than \(r'\) from its entry
value is at most \(C\lambda H\). Choose the fixed \(\lambda\) still
smaller so this is at most \(\rho^p\). If entry is in
\(Q(r')=B_{(r')^{1+\sigma}}\times B_{r'}\), then on this baseline
event
\[
 \sup_{\rm child}|V|\le M r',\qquad
 \sup_{\rm child}|X|\le (1+MH)(r')^{1+\sigma}.                      \tag{5}
\]
Indeed after the most recent controlled mark the velocity consists
of its capped postvelocity and a difference of two baseline driver
values; before the first mark, use the entry velocity. This argument
requires no successes in the descendant reset gaps.

Now start any parent at scale \(r\) in \(Q(r)\). The first gap meets
the normalized reset input \(|v|\le1,\ |x|\le2D\). Suppose a gap has
delivered the desired next \(Q(\rho r)\) and (5) holds through that
child. At the next gap's entrance, in **parent** coordinates,
\[
 |v|\le M\rho=1,\qquad
 {|x|\over D}\le {\rho^{1+\sigma}\over D}
                  +{M\rho^{1+\sigma}\over g}\le 2 .                 \tag{6}
\]
Thus each of at most \(B\) successive gaps and prior child envelopes
costs at most \(C\rho^p\) failure, conditionally upon the preceding
successes and arbitrary prior history. Reaching \(Q(\rho r)\) at the
entrance of any *specified* child has probability at least
\(1-CB\rho^p\ge3/4\) when \(\rho\) is sufficiently small.
This conditional calculation applies at every depth uniformly in
\(N\); it does not demand simultaneous success in \(B^n\) leaves.
Consequently any level-\(n\) interval, \(N\ge n\), has starting
probability at least \((3/4)^n\) in \(Q(\rho^n)\).
Using (5) on this particular interval gives, at **each** of its times,
\[
 \Pr\{|X_t|\le (1+MH)\rho^{n(1+\sigma)},\
           |V_t|\le M\rho^n\}\ \ge (3/4)^n(1-\rho^p).              \tag{7}
\]

## 3. One law over the complete tree

The finite-depth laws are tight in \(D([0,H];\mathbb R^d)\) for
velocity and \(C([0,H];\mathbb R^d)\) for position. Indeed a true
stopping-time increment over duration \(b\) has velocity maximal
tail \(C b u^{-\sigma}\) above \(u\), uniformly in depth, by the
large-mark bound and the compensated small-jump \(L^2\) inequality
with paired truncated drift zero. This supplies Aldous tightness and
compact containment; \(X=X_0+\int V\) gives tightness and this same
identity in any limit. Each deterministic time is a.s. a continuity
time of any limit, using the same bound on a neighborhood of that time.

For a smooth compactly supported phase test, its paired velocity
generator is uniformly bounded for all these rows and the limiting
row. On the gaps up to any fixed level \(k\), it is a bounded
continuous function of state and piecewise continuous in time, since
the gap coefficient has smooth fixed positive floors and bounded
caps; the constant stable part has the same spatial continuity.
The remaining time intervals have total length
\(H(B\rho^\sigma)^k\to0\). Therefore the martingale identities on
each finite set of observation times pass to every weakly convergent
subsequence, first fixing \(k\), then letting \(k\to\infty\).
The transport term also passes using compact smooth tests. This gives
an actual conservative martingale law with the displayed deterministic
kinetic Lévy kernel, no continuous martingale part, and zero paired
truncation drift. This construction does not assume uniqueness.

At each deterministic \(t\) in (7) the displayed closed box retains
the same lower probability in the limit by Portmanteau. Initializing
with closed boxes instead of open ones only affects the favorable
reset margins, already chosen strictly interior.

## 4. Occupation exponents

Let \(S_n\) be the union of the \(B^n\) level-\(n\) time intervals and
\(r_n=\rho^n\). All are in the positive-age strip \([D,H]\) for
\(n\ge1\). Endpoints shared between intervals have zero physical time.
Set
\[
 \gamma=\sigma-{\log B\over|\log\rho|}>0,\qquad
 \beta_0={|\log(3/4)|\over|\log\rho|},\qquad
 E_n=S_n\times B_{2(1+MH)r_n^{1+\sigma}} .
\]
Then \(|S_n|=H r_n^\gamma\), and (7) gives
\[
      \mu^{t,X}(E_n)\ge c r_n^{\gamma+\beta_0},\qquad
                |E_n|\asymp r_n^{\gamma+d(1+\sigma)}.              \tag{8}
\]
Taking \(\tau\) close enough to \(\min(1,\sigma)\), then \(\rho\)
sufficiently small, makes \(\gamma+\beta_0\) arbitrarily close to
\((\sigma-1)_+\). Relation (8) proves (1)--(2). A single kinetic
time rescaling sends \(H\) to one if desired. The same row and law
are used at every depth \(n\); only \(E_n\) changes.
