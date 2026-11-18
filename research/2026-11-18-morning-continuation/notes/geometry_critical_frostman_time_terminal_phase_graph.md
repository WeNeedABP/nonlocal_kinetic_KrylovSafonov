# The exact critical Frostman observation clock can have singular spatial sections (CFT29)

Put \(\gamma=1+1/\sigma\) and \(s_*=\gamma^{-1}=\sigma/(1+\sigma)\).
For every \(d\ge1,\ 0<\sigma<2,\ 0<\lambda<\Lambda\) there is
a deterministic Borel original even multiplier
\(q(t,x,v,w)\in[\lambda,\Lambda]\), a Borel time set
\(E\subset(1/2,1)\) of dimension exactly \(s_*\) with
\(\mathcal H^{s_*}(E)=\infty\), and a Borel subset
\(\mathcal N\subset E\times\mathbb R\) such that each section
\(\mathcal N_T\) has spatial Lebesgue measure zero. Actual
conservative laws of this row exist from every starting probability.
For every fixed \(T\in E\) and every such law,
\[
  P(X_T^1\in\mathcal N_T)=1,\qquad
 (X_T^2,\ldots,X_T^d,V_T)=b(T,X_T^1)\quad\hbox{almost surely}       \tag{1}
\]
for one Borel decoder \(b\). In particular there is a probability
\(\vartheta\) compactly supported in \(E\) with
\(\vartheta(I)\le C|I|^{s_*}\), for which the actual joint spatial
occupation is singular with respect to \(\vartheta(dt)dx\).

Thus FTK29's threshold \(\alpha>s_*\), with sufficiently small
contrast depending on \(\alpha\), is strict even for arbitrarily
small *positive* contrast. Here the stable mark multiplier depends
on the mark shell, and the spatial null sections can depend on
the observation time. FCG29 needed only a scalar state multiplier
and used one common null set on its Cantor set, whose
\(\mathcal H^{s_*}\) measure was zero. Both results concern
Lebesgue-null time sets.

## 1. Independent mark bands permit simultaneous physical grids

Fix \(a,\epsilon\) as in
[FCG29](geometry_fractal_horizons_full_terminal_phase_graph.md),
blob \(8a9e631492924f47355d66c13e979dea25cdaf0a\), with
\([a-\epsilon,a+\epsilon]\subset[\lambda,\Lambda]\) and
\(0<\epsilon<a/8\). Its two-cosine calculation supplies
\(S,d_0,c_1,C_1^*>0\) for clock lengths in \([S,2S]\).
Choose one fixed enumeration of all coordinate/rational-cut pairs
for the \(2d-1\) real coordinates on the left of (1).

Take dyadic spacings \(h_n=2^{-K(n+n_0)^2}\) and
\(m_n=1+\lfloor\sqrt{\log(n+2)}\rfloor\). For each level-\(n\)
grid endpoint \(R\) and \(1\le j\le m_n\) use the stage
\[
     I_{n,j,R}=[R-u,R-u/Q),\qquad
           u=h_n Q^{-(j-1)},\qquad R\in h_n\mathbb Z.               \tag{2}
\]
Only intervals in the physical time domain are needed. Stages of
one level inside each macro grid cell are disjoint. Different
levels need not be disjoint in time. The fixed large \(Q\ge2\)
and the initial constants in \(h_n\) are specified in order below.

Give each pair \(n,j\) its own even mark annulus
\[
        W_{n,j}=\{\,c_-u^{1/\sigma}<|w|<c_+u^{1/\sigma}\,\}.
\]
On this annulus and its stage (2) set
\[
 q(t,x,v,w)=a-\epsilon\chi_n(H_j(x,v)-c_j)
                   \cos(k_{n,j}[x_1+(R-t)v_1]) .                   \tag{3}
\]
Here \(H_j,c_j\) denote the coordinate and cut assigned to \(j\);
\(\chi_n\) is a smooth sign, saturated outside \([-1/n,1/n]\).
Set \(q=a\) on all unassigned time/mark pairs. The integer
\(k_{n,j}\) is the ceiling of the frequency that gives clock
length \(S\) in (2) for
\(d\theta=c_{d,\sigma} k_{n,j}^{\sigma}(R-t)^\sigma dt\).
For all \(Q\ge2\) and small \(h_1\),
\(k_{n,j}u^\gamma\) is bounded above and away from zero by fixed
constants depending only on \(S,d,\sigma\), and every clock length
lies in \([S,2S]\).

In a stage put \(F_t=X_t^1+(R-t)V_t^1\), \(k=k_{n,j}\).
The exact operational drift of \(C_l=\cos(lkF)\) is
\(-l^\sigma \bar q_l C_l\,d\theta\), where
\(\bar q_l\) is the actual row averaged with the nonnegative
weight \(1-\cos(lk(R-t)w_1)\) against the stable mark measure and
normalized by its total. This uses increment evenness. Hence
\(|\bar q_2-a|\le\epsilon\), retaining FCG29's uniform second
cosine bound. Let \(b_{n,j}(t)\) be the fraction of the **first**
cosine weight in \(W_{n,j}\).

Choose small fixed \(\eta,\delta>0\), with
\(C S\eta^{1+\sigma}+2S\delta<d_0\). The clock mass where
\(R-t<\eta u\) is at most \(C S\eta^{1+\sigma}\), uniformly in
\(Q\ge2\). On the remainder
\(k(R-t)u^{1/\sigma}\) lies in a fixed compact subset of
\((0,\infty)\). By scaling the integrable stable symbol
\((1-\cos z_1)|z|^{-d-\sigma}\), choose \(c_-\) small and \(c_+\)
large so \(b_{n,j}(t)\ge1-\delta\) there. In particular
\(\int_{I_{n,j,R}}(1-b_{n,j})d\theta\le d_0\).
For the sign \(\ell\in\{-1,1\}\) of the coordinate minus its cut
at stage start, let \(D\) indicate any saturation/sign discrepancy
in the true stage history, as in FCG29. Then
\[
        |\bar q_1-(a-\epsilon\ell C_1)|
               \le 2\epsilon(D+1-b_{n,j}).
\]
This is exactly the deterministic integrated error allowed in the
two-cosine proof of FCG29 §1. Consequently
\[
 E[\ell\cos(k F_{R-u/Q})\mid\mathcal F_{R-u}]
               \ge c_1-C_1^* E[D\mid\mathcal F_{R-u}].              \tag{4}
\]
The complement of this one band can carry infinitely many active
other codes. Its *entire* symbol weight is included in the bound.

The actual remaining forecast fluctuation satisfies, conditionally
on \(\mathcal F_{R-u/Q}\),
\[
       P(k|X_R^1-F_{R-u/Q}|>z)
                      \le C z^{-\sigma} Q^{-(1+\sigma)}.             \tag{5}
\]
Indeed use the original maximal tail for
\(\int(R-t)dV_t^1\), whose stable clock is at most
\(C(u/Q)^{1+\sigma}\), and \(k^\sigma u^{1+\sigma}\le C\).
First fix \(z<c_1/8\), then take \(Q\) so large that the expected
cosine replacement error, at most \(z+2Cz^{-\sigma}Q^{-(1+\sigma)}\),
is below \(c_1/2\). Also require
\(c_+Q^{-1/\sigma}<c_-\). Finally take \(K,n_0\) large so that
\(h_{n+1}<h_n Q^{-m_n}\) at every level. All mark annuli are now
disjoint, all stated clock and frequency bounds hold, and the
\(k_{n,j}\) are strictly increasing in \(n\) for any fixed \(j\)
when present. Equations (4)–(5) yield the same positive conditional
gain, at least \(c_1/2-C_1^*E[D|\mathcal F_{R-u}]\), for
\(\ell\cos(k X_R^1)\) observed at the *macro* endpoint.

## 2. The time set has positive measure at the exact dimension

Let
\[
   L_n=n^{-1}(h_n Q^{-(m_n-1)})^\gamma.
\]
Take \(E\) to consist of the \(T\in(5/8,7/8)\) lying in infinitely
many open intervals \((R,R+L_n)\) at their respective grids.
Remove all dyadic grid endpoints, a countable set. Since
\(k_{n,j} L_n\le C/n\) for all \(j\le m_n\), every qualifying grid
episode will be observable from the physical position at \(T\).

Here are the critical-measure details. The interval
\((R,R+L_n)\) is a ball centered at \(R+L_n/2\). Enlarging its
radius to \((L_n/2)^{s_*}\) covers a right-neighborhood of
\(R\) of length
\[
                 c h_n Q^{-(m_n-1)} n^{-s_*}.
\]
For Lebesgue measure on any period interval, a sufficient event is
that the next
\(\lceil\log_2(C Q^{m_n}n^{s_*})\rceil\) binary digits after place
\(K(n+n_0)^2\) are all zero. Such digit blocks are disjoint for
all large \(n\), since their lengths are \(O(\log n)\).
They are independent under Lebesgue measure, and their
probabilities are bounded below by \(c Q^{-m_n} n^{-s_*}\).
This series diverges because \(s_*<1\) and \(Q^{m_n}=n^{o(1)}\).
The enlarged limsup has full Lebesgue measure on every bounded
interval.

Apply Beresnevich–Velani, *A Mass Transference Principle and the
Duffin–Schaeffer conjecture for Hausdorff measures*, Annals of
Mathematics 164 (2006), Theorem 2, with ambient dimension one and
dimension function \(r^{s_*}\). Its input is the preceding
full-Lebesgue limsup of the radius-\(r^{s_*}\) balls in every
interval. Its output is full \(\mathcal H^{s_*}\) measure in every
interval for the original limsup, hence infinite
\(\mathcal H^{s_*}\) measure in our buffered interval. For the
global-ball enumeration one may use all centers in \([-n,n]\) at
level \(n\); each level is then finite, radii tend to zero, and
every bounded spatial interval is eventually included. The
auxiliary grid outside physical \([0,1]\) plays no role in the
coded time region. The countable deletion has zero
\(\mathcal H^{s_*}\) measure. An upper dimension bound \(s_*\)
follows by covering with at most \(C/h_n\) balls of length \(L_n\)
at each level and summing every strictly larger power. The Borel
form of Frostman's lemma now gives a nonzero finite measure with
compact support in \(E\) and growth \(Cr^{s_*}\); normalize it.
See the primary mass-transference statement and Mattila, *Fourier
Analysis and Hausdorff Dimension*, Theorem 2.7.
<https://annals.math.princeton.edu/wp-content/uploads/annals-v164-n3-p06.pdf>
<https://doi.org/10.1017/CBO9781316227619>

## 3. A Borel decoder on the qualifying horizons

Fix \(T\in E\), and from its infinitely many qualifying levels
choose recursively the first whose macro grid start \(R-h_n\)
is later than the preceding selected macro endpoint. This selects
infinitely many disjoint episodes: every preceding endpoint is
strictly less than \(T\), and later eligible grid starts tend to
\(T\). The selection is Borel in \(T\), using only countably many
explicit comparisons. For a fixed coordinate/cut pair \(j\), all
but finitely many selected levels have \(m_n\ge j\).

In these disjoint episodes take the stage sign and discrepancy \(D\)
for pair \(j\). The macro-endpoint observables and the discrepancies
are adapted by their respective macro ends, with conditional
expectations taken at their actual stage starts. Thus the bounded
martingale differences for both quantities have zero limiting
Cesàro average, as in FCG29 §1. If the terminal coordinate differs
from this cut, càdlàg convergence at the deterministic horizon
with no fixed jump implies the actual discrepancy eventually
vanishes and the sign stabilizes. The positive conditional gain
proved after (5) yields positive lower cosine average for a
positive terminal side and negative upper average for a negative
side. On each actual path,
\[
  k_{n,j}|X_T^1-X_R^1|
          \le k_{n,j}L_n\,\sup_{[0,1]}|V|
                            \longrightarrow0 .
\]
Every cosine in this conclusion may therefore be observed at
\(X_T^1\).

For each pair take the Borel bit determined by whether the
corresponding lower average of \(\cos(k_{n,j}x)\) along the
\(T\)-selected subsequence is positive. Taking the supremum of
all positive rational cuts for each real coordinate recovers its
value, with finite defaults off the decoded law. This defines the
claimed Borel \(b(T,x)\). For fixed \(T,j\) these distinct integer
cosines are orthogonal on a period interval. The square-subsequence
second-moment argument in FCG29 §2 gives zero Cesàro limit for
Lebesgue-a.e. \(x\), irrespective of the particular fixed
subsequence. Define \(\mathcal N\) by nonzero upper absolute
average for at least one of the countably many cuts. Its sections
are null. At least one cut differs from the actual terminal
coordinate, so (4)–(5) imply (1). Fubini against the above
\(\vartheta\) gives singularity of the true spatial occupation,
including in higher dimension by the first-coordinate null section.

## 4. Original-law realization

The time/phase/mark field (3) is deterministic Borel, increment-even,
and between the original positive bounds. Retain finitely many of
the disjoint annuli, using \(a\) elsewhere. These rows have an
additive stable lower baseline on small unassigned marks and a
finite nonnegative residual after extracting the appropriate
deterministic baseline on the finitely many active annuli. More
explicitly use the global baseline multiplier
\(a-\epsilon 1_{\cup W_{n,j}}\), with the union over retained
bands. Its stable-comparable deterministic driver can be built
by thinning an isotropic stable measure, while the remaining actual
nonnegative additions are supported away from zero and bounded in
total rate. Finite-rate interlacing gives an actual conservative
law from every prescribed initial distribution.

The generators of these increasing finite-band truncations converge
on smooth compact tests uniformly because the omitted mark radii
tend to zero and their paired error is at most
\(C\|D_v^2\phi\|_\infty\int_{|w|<r_{\rm tail}}
 |w|^{2-d-\sigma}dw\). Each fixed finite-band generator is
continuous in phase and piecewise measurable in time with finitely
many time boundaries. Uniform stable tightness, convergence of the
kinetic transport integral, and localized smooth martingale tests
therefore give an actual limiting law with the specified kernel,
no continuous velocity martingale and zero symmetric drift. This
is the usual finite-annulus construction, without a uniqueness
claim for the limiting rough row. Conversely the argument of
sections 1–3 depends only on those exact characteristics.

The temporal growth exponent of this observation law is strictly
below one. The construction does not give singular ordinary
physical-time occupation or a counterexample to the stated
classical Hölder estimate.
