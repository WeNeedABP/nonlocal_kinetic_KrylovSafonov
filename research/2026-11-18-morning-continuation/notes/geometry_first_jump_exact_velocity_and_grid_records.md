# Coupling genuine first-jump records at the same time and velocity

18 November 2026. FJR29 v1. Auxiliary theorem and native application.
An independent review is requested. Use SFB29 v1
(f59f3ef98ad76cebb2c74072f73eb5d89923dd6e).

## 1. Common receiving submeasures

Take two existing kinetic laws as in SFB29, with possibly different
predictable rows satisfying the same global structural bounds, and
initial supports in a fixed compact. They may be conditionals on
different original colors. Fix \(0<a<b<\infty\) within their horizons,
a compact target cube of positive volume in position, and a fixed
open ball \(U\) of positive volume in *receiving* velocity.
There exist a single finite positive symmetric increment subchannel,
a compact path bound and structural constants \(c,\varepsilon>0\) such
that for \(0<\ell\le\ell_0\) the two genuine first-subchannel-jump
record laws admit a joint **subprobability** measure with:

* mass at least \(c\ell^{\sigma-\varepsilon}\);
* identical physical times in \([a,b]\) and identical POST velocities in \(U\);
* two distinct possible positions in one cube of diameter at most \(\ell\);
* pre-jump physical paths in a fixed compact, independent of \(\ell\).

Each marginal of this joint measure is dominated by the corresponding
original **unconditional** law of its first record, with its actual
time and postjump velocity. It is enough to couple terminal records.
There is no assertion that the two interpolating paths are coadapted.

If these laws are tracked up to large kinetic-box exits, retain paths
whose full pre-jump compact, target cube, and receiving ball lie inside
the box. In a sequence of increasing boxes this holds for all large
indices after the fixed constants have been chosen. An extension of the
original driving law with the same structural bounds may be used outside
the box when supplied by the native construction. One need not replace a
true exit by a projected receiver. No assertion of existence of such an
extension from the target's bare hypotheses is made here.

## 2. An even state-independent tag and the survival change of measure

Apply SFB29 with bounds \(\lambda/2,\Lambda\) and the stated input compacts
and ages. Let \(B\) exceed its velocity bound. It also gives a fixed
position bound by flight on \([0,b]\). Choose
\(R>B+\sup_{v'\in U}|v'|+1\) and \(j>0\) small enough that
\[
 J(dw)=j\,1_{\{|w|<R\}}\,dw
         \ \le\ (\lambda/2)|w|^{-d-\sigma}\,dw .
\]
Let \(\kappa=J(\mathbb R^d)>0\). Every physical mark is kept. By independent
marking, label it with the predictable probability
\(j1_{|w|<R}/[q_t(w)|w|^{-d-\sigma}]\). The labelled marks have compensator
\(dt\,J(dw)\). The first labelled time \(\tau\) is a stopping time in the
enlarged filtration. Independent marking can be realized with fresh
independent uniforms attached to the countably many jumps, revealing
each only at its jump. It preserves any original bounded submartingales
and supermartingales. The same mark set and density work for both laws.
The choice of \(B\) first, from a theorem uniform over the range
\([\lambda/2,\Lambda]\), avoids dependence of \(B\) on this choice of \(J\).

On the finite horizon \(b\), \(M_t=e^{\kappa t}1_{\{\tau>t\}}\) is a
bounded martingale. Its differential is the sum of the survival drift
and the negative compensated first-label count. In particular, the
probability of a label at any given deterministic time is zero.
Let \(\widehat{\mathbb P}\) have terminal density \(M_b\) relative to
the original law. Its restriction through any \(t\le b\) has density
\(M_t\). Under this one measure the physical process on \([0,b]\)
has no labelled jumps and its jump compensator is
\[
       (q_t(w)|w|^{-d-\sigma}\,dw-J(dw))\,dt .                      \tag{1}
\]
For justification, let \(N_U\) be the unlabelled point measure and
test its integral with any bounded nonnegative predictable test
supported away from zero. Project \(M_b\) to each jump time. At
unlabelled jumps \(M_t=M_{t-}\), so compensation under the original
law gives the integral of \(M_{t-}\) times the test against (1).
Projecting to the predictable sigma field gives exactly (1) under
\(\widehat{\mathbb P}\). Monotone extension permits all nonnegative
tests. In the semimartingale formula with fixed symmetric truncation
the difference of small-jump compensator drifts is
\(\int_{|w|\le1}wJ(dw)=0\). The physical compensated small marks,
kinetic flight, and absence of a continuous martingale part thus have
precisely the SFB hypotheses. This argument does not require a new
Markov selection or uniqueness for an SDE.

## 3. Compensation at the original first mark and coupling the records

For a nonnegative test \(F(t,x,v')\) the original post-first-mark
measure on \([a,b]\), restricted to a predictable pre-jump compact
gate \(G_{t-}\), is
\[
 \int_a^b e^{-\kappa t}\,
    \widehat E\!\left[1_{G_{t-}}\int J(dw) F(t,X_t,V_{t-}+w)\right]dt .
                                                                        \tag{2}
\]
Indeed, stop the label count at the first tag and compensate under
the original law, with factor \(1_{\{\tau\ge t\}}\). At deterministic
times the survival density above gives (2). Choose the predictable
gate requiring the prehistory to remain in the fixed SFB velocity
and position compacts, enlarged by a margin. When this gate holds,
every destination in \(U\) satisfies \(|v'-V_{t-}|<R\). Thus the actual
record measure dominates
\[
           j e^{-\kappa t}\,dt\, 1_U(v')\,dv'\, \mu_t(dx),
 \qquad \mu_t(D)=\widehat{\mathbb P}(X_t\in D,\ G_{t-}).
                                                                        \tag{3}
\]
The substitution is made inside the compensation identity for an
original event. The field at the receiver is its genuine value at
\((t,X_t,v')\).

Under the survival measure, SFB29 gives
\(\mu_t(B_u(y))\ge c_0u^{d+\sigma-\varepsilon}\) for every center
in the fixed target cube and all small \(u\), uniformly for
\(t\in[a,b]\). This supplies lower bounds on every cell of a grid
with side comparable to \(\ell/\sqrt d\). Use disjoint half-open
cells contained in the target cube. Each contains a ball with
comparable radius, and at least \(c_1\ell^{-d}\) cells fit.
For a cell \(C\) let \(m_i(t,C)=\mu_{i,t}(C)\).
The smaller cell mass is at least \(c_2\ell^{d+\sigma-\varepsilon}\).

For each \(t,C\), give the pair of normalized restrictions
\(\mu_{0,t}|_C/m_0\) and \(\mu_{1,t}|_C/m_1\) their product law with
total weight \(\min(m_0,m_1)\), interpreting a zero mass as weight
zero. Couple \(v'\) to itself and \(t\) to itself using the common
factor in (3). This is measurable by the ordinary time marginal
kernel and finitely many cell evaluations. Summing the cells
preserves submarginal domination and gives the claimed mass after
integration over \(t,v'\). Its lower bound is a positive constant
times \(\ell^{\sigma-\varepsilon}\).

## 4. Consequence for the two original native colors

Suppose these laws and absolute-time conventions are precisely the
actual original low/high BSH28 laws with sharp same-time modulus and
true stopped hinge deficits \(D_i\). Retain their original conditional
initial masses. BSH28 and OCC28 (source blobs
7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3 and
00fbd8098b5e1de5db9ad162782bb52ec5c7c87c) give
\(0\le D_i\le\delta\) supermartingales of initial weighted expectation
at most \(C_H\alpha+o_j(1)\). Stop the original processes at
\(\tau\wedge b\) with their usual box-exit convention. Since all
deficits are nonnegative and each coupled receiving marginal is an
actual submeasure, the integral of the two POST deficits against this
record coupling is at most \(C_H\alpha+o_j(1)\). This uses ordinary
optional sampling for each marginal separately. Replacing an original
population with a conditional survivor would not give this bound.

At equal post velocities and positions within \(\ell\), the BSH sharp
modulus and OCC's disjoint hinge calculation give the lower deficit
\[
  \min\!\left\{\delta,\,
       [1-(1+C\alpha)\ell^{\alpha/(1+\sigma)}-o_j(1)]_+\right\}.
\]
The actual record comparison therefore gives
\[
 c\ell^{\sigma-\varepsilon}
  \min\!\left\{\delta,\,
       [1-(1+C\alpha)\ell^{\alpha/(1+\sigma)}-o_j(1)]_+\right\}
       \ \le C_H\alpha+o_j(1).                                      \tag{4}
\]
Every classical error is removed at fixed \(\alpha,\ell\) first.
For fixed small \(\ell\) and fixed \(\delta\), the deficit divided
by \(\alpha\) grows like \(\log(1/\ell)/(1+\sigma)-C\) as
\(\alpha\downarrow0\). The extra power
\(\ell^{\sigma-\varepsilon}\) ultimately defeats that logarithm.
Thus (4) gives an actual near-phase lower record construction in
the same receiving population, and leaves a quantitative deficit
between the subcritical power and a nonvanishing overlap. Only a
stronger simultaneous spatial coupling, or further spatial
source information, could eliminate that deficit by this route.
