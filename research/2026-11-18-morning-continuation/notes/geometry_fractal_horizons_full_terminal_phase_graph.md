# Actual terminal graph and spatial singularity on a fractal set of horizons (FCG29)

Fix \(d\ge1,\ 0<\sigma<2,\ 0<\lambda<\Lambda\). There are a
deterministic scalar state multiplier \(\lambda\le q(t,x,v)\le\Lambda\)
and a compact \(E\subset(1/2,1)\) with
\[
                    \dim_{\rm H} E=\frac{\sigma}{1+\sigma}
\]
with the following properties. For the original even kernel
\(q(t,x,v)|w|^{-d-\sigma}\) an actual conservative kinetic law exists
from every initial distribution. There are a **single** spatial
Lebesgue-null Borel set \(B\subset\mathbb R\) and a **single** Borel
map \(b:\mathbb R\to\mathbb R^{2d-1}\) such that for every
deterministic \(T\in E\), and for every actual law of the coefficient,
\[
  X_T^1\in B,\qquad
  (X_T^2,\ldots,X_T^d,V_T^1,\ldots,V_T^d)=b(X_T^1)
                         \quad\hbox{almost surely}.                  \tag{1}
\]
For \(d=1\) the positional part in this list is empty. The same
construction can include any prescribed countable set of additional
positive horizons in \((0,1]\), even a dense one, allowing the
decoder to depend on the extra horizon. One spatial null set can
still be used after a countable union.

The quantifier in (1) is probability one for each indicated
deterministic horizon. It also holds simultaneously almost surely on
any fixed countable subset, or for almost every horizon under any
given finite measure supported on \(E\). We do not assert a pathwise
statement simultaneously at every member of the uncountable set.
The earlier JFG construction gave a single-time common state
multiplier and a graph for \(\exp(iV_T)\) from \(X_T\). This
construction decodes the real phase coordinates, works for arbitrary
positive contrast, and gives the fractal and countable horizon
assertions. GVC29's tube estimate implies that its exact graph
decoders cannot in general have the critical spatial modulus there.

## 1. A real coding interval with bounded contamination

Fix \(a\) strictly between \(\lambda,\Lambda\). Use a fixed
\(0<\epsilon<a/8\) so \([a-\epsilon,a+\epsilon]\subset
[\lambda,\Lambda]\). All the channels below use this same interval.
On a physical interval \(I=[l,r]\), choose a focus time \(R\ge r\),
an integer \(k\ge1\), and one of the real coordinate functions \(H\)
in (1) together with a rational cut \(c\). Write
\[
       F_t=X_t^1+(R-t)V_t^1,\qquad C_m(t)=\cos(m k F_t).
\]
The prescribed multiplier on that interval is
\[
     q_I(t,x,v)=a-\epsilon\,\chi_n(H(x,v)-c)
                          \cos(k[x_1+(R-t)v_1]),                   \tag{2}
\]
where \(-1\le\chi_n\le1\) is smooth and equals \(\operatorname{sgn}u\)
whenever \(|u|\ge1/n\). The index \(n\) will tend to infinity
along each intended coding sequence. Other channels are allowed to
replace (2) on a deterministic subset of \(I\).

In the operational parameter
\(d\theta=c_{d,\sigma}k^\sigma(R-t)^\sigma dt\), integration by
parts gives \(dF=(R-t)dV^1\), and the actual drift of \(C_m\) is
\(-m^\sigma q C_m\,d\theta\). This is the ordinary full isotropic
stable symbol at the true sending multiplier, with no replacement
of the trajectory. Require the total length of \(I\) in \(\theta\)
to lie in \([S,2S]\), where \(S\) is a sufficiently large fixed
constant. Require the scaled measure of the contaminated times
within \(I\) to be at most a sufficiently small fixed \(d_0>0\).

Let \(\ell=\operatorname{sgn}(H(X_l,V_l)-c)\in\{-1,1\}\) with an
arbitrary choice at zero, and let \(D_I\) be the indicator that
\(\chi_n(H(X_t,V_t)-c)\) ever differs from \(\ell\) on the interval.
The actual law satisfies
\[
 E[\ell C_1(r)\mid\mathcal F_l]\ \ge\ c_1-C_1^* E[D_I\mid
 \mathcal F_l],\qquad c_1>0,                                       \tag{3}
\]
uniformly in the starting state and all other channels. To see this,
conditional on the past at \(l\) the second cosine obeys
\[
       |E C_2(\theta)|\le e^{-2^\sigma a\theta}+\epsilon/a
\]
by variation of constants and \(|q-a|\le\epsilon\) everywhere.
Hence \(E C_1^2=(1+E C_2)/2\ge1/4\) for \(\theta\) greater than a
fixed \(s_0\). Write \(q=a-\epsilon\ell C_1+D_\theta\), where
\(|D_\theta|\le2\epsilon(1_{\rm contaminated}+D_I)\).
The first cosine equation, after multiplication by \(\ell\), gives
at \(\theta=L_I\in[S,2S]\)
\[
 E[\ell C_1(L_I)]\ge -e^{-aS}
   +\frac{\epsilon}{4a}(1-e^{-a(S-s_0)})
   -2\epsilon d_0-(2\epsilon/a)E D_I .
\]
Taking \(S\) large first and \(d_0\) small proves (3).
These conditional scalar integral equations follow from bounded
martingale tests. The full-path value \(D_I\) is used only to bound
a conditional expectation of a drift; it is never used in the row.

Suppose now a specified deterministic horizon is approached by
chronologically disjoint intervals \(I_n\) with the preceding
properties. Use a deterministic assignment \(j(n)\) of the countable
coordinate/rational-cut pairs so that each pair occurs infinitely
often. For each fixed pair use its subsequence. On paths for which
the limiting value of \(H\) is different from its cut, if all these
intervals approach \(T\) from the past, the càdlàg velocity and its
absence of a jump at deterministic \(T\) show that eventually
\(D_{I_n}=0\) and \(\ell_n\) equals the terminal sign. The original
compensator has no fixed-time atoms.

Along this subsequence the bounded differences
\(\ell_n C_1(r_n)-E[\ell_n C_1(r_n)\mid\mathcal F_{l_n}]\)
have Cesàro mean tending to zero almost surely. The same is true for
\(D_{I_n}-E[D_{I_n}\mid\mathcal F_{l_n}]\).
Indeed the differences are adapted at each interval end and centered
given its start, which includes all preceding ends. Apply the
martingale convergence theorem to their sum weighted by their
reciprocal subsequence index and then Kronecker's lemma.
Consequently (3) implies positive lower Cesàro mean at least
\(c_1\) for the cosines on a positive terminal side of the cut and
negative upper Cesàro mean at most \(-c_1\) on its negative side.
The value exactly at a rational cut requires no decision.

## 2. A Cantor set on which the *same* spatial record decodes the phase

Let \(\gamma=1+1/\sigma\). Start with a compact interval of length
\(L_0\) inside \((1/2,1)\). Choose \(h_n>0\) supergeometrically
decreasing, with \(L_n=h_n^\gamma/n\); for example choose
\(\log(1/h_n)=A(n+n_0)!\) with large initial constants. In every
retained level-\((n-1)\) interval place
\(B_n=\lfloor L_{n-1}/(3h_n)\rfloor\) child blocks at regular
spacing \(3h_n\), fully inside the parent. Each consists of a
coding interval of physical length \(h_n\) followed immediately
by a retained closed child interval of length \(L_n\).
Half-open boundary choices in the time coefficient are immaterial.
Make the initial constants large enough that \(B_n\ge2\)
throughout. Descendant coding intervals lie inside the retained
child, so all the coding intervals over all levels are disjoint up
to endpoints. Denote by \(E\) the intersection of the successive
retained unions.

In every level-\(n\) coding interval focus at its right endpoint
\(R=r\). Take one common integer
\[
    k_n=\left\lceil
       \left(\frac{S(1+\sigma)}{c_{d,\sigma}h_n^{1+\sigma}}
       \right)^{1/\sigma}\right\rceil .
\]
For small \(h_1\) the clock length is in \([S,2S]\);
\(k_n\) are strictly increasing and \(k_nL_n\le C/n\).
Use (2) with the same cut index \(j(n)\) in every block of a level.

Each \(T\in E\) has one deterministic ancestral coding interval at
every level. At its right endpoint \(F_r=X_r^1\).
As \(T-r\le L_n\), along every bounded càdlàg sample velocity path
\[
          k_n|X_T^1-X_r^1|\le k_n L_n\,\sup_{t\le1}|V_t|
                                      \longrightarrow0.              \tag{4}
\]
Thus the actual signed averages proved in section 1 use
\(\cos(k_n X_T^1)\) itself, obtained from the *same* sequence of
frequencies for every branch. For each cut define its spatial bit
to be one when the lower Cesàro limit of
\(\cos(k_n x)\) over the indices of this cut is positive. This is a
Borel function of \(x\) alone. For each coordinate take the supremum
of its rational cuts with bit one, with an arbitrary finite default
for ill-defined infinite values. All strict cuts below and above the
true terminal coordinate were decoded correctly simultaneously, so
this gives precisely that real coordinate, including when it is
rational. This proves the graph assertion.

For Lebesgue-a.e. \(x\), every one of the above countably many
subsequence averages is zero. On a period interval this follows from
orthogonality of the distinct integer-frequency cosines: the squared
\(L^2\) norm of a mean of \(N\) terms is at most \(C/N\).
Use the squares \(N=j^2\), Borel–Cantelli, and bounded interpolation
between squares; then extend by periodicity. At each terminal phase
there is at least one unequal rational cut, so (3) forces a nonzero
upper absolute average for some subsequence. The common Borel union
of these exceptional spatial sets is Lebesgue null. This proves
the first assertion in (1).

For the dimension, put \(N_n=\prod_{i\le n}B_i\). The choice of
\(h_n\) gives
\[
   \log N_n\sim\log(1/h_n),\qquad
   \log(1/L_n)\sim\gamma\log(1/h_n).
\]
Indeed all preceding logarithmic sizes sum to
\(o(\log(1/h_n))\). The cover by the \(N_n\) retained intervals
gives the upper bound \(1/\gamma\). Put uniform mass \(1/N_n\)
on every level-\(n\) cell. For \(L_n\le r\le h_n\) an interval of
length \(r\) meets at most a fixed number of these cells, and
\(1/N_n\le C_\theta L_n^\theta\) for any \(\theta<1/\gamma\).
For \(h_n\le r\le L_{n-1}\) it meets at most
\(C(1+r/h_n)\) children in a bounded number of parents, and
\(B_n h_n\ge c L_{n-1}\). The mass estimate is therefore
\(C r/(N_{n-1}L_{n-1})\le C_\theta r^\theta\).
This proves the lower dimension bound by the mass-distribution
principle.

The dimension is maximal for the following specific disjoint-window
mechanism: if disjoint coding intervals have durations \(h_I\) and
their robust terminal neighborhoods have lengths at most
\(C h_I^\gamma\), the limsup of the neighborhoods has zero
\(\mathcal H^{1/\gamma}\) measure because \(\sum_I h_I<\infty\).
No upper bound for all possible original rows follows from this count.

## 3. Adding arbitrary countably many extra horizons to the same row

Enumerate the distinct extra horizons \(T_i\notin E\). For each
one choose a small interval \(U_i=(T_i-\Delta_{i,1},T_i)\).
Choose it to avoid all earlier extra horizon points and \(E\),
with \(|U_i|\le2^{-i}\). Its closure can first be taken in the
complement of \(E\) and of the finitely many earlier extra points.
It then meets only finitely many original Cantor coding blocks:
all level-\(n\) blocks are within \(L_{n-1}\) of \(E\), and every
fixed level is finite. It also meets only finitely many coding
blocks for each earlier extra horizon, as those accumulate only
at that earlier point. Shrink \(U_i\) further so its intersection
with every such earlier block has earlier operational measure at
most \(d_0 2^{-i}\). This is possible since there are finitely many
bounded clock densities locally. If an earlier time is exactly a
boundary of \(U_i\), an additional shrinkage is harmless.

Inside \(U_i\) take the consecutive blocks
\([T_i-\Delta_{i,n},T_i-\Delta_{i,n+1})\), where
\(\Delta_{i,n+1}/\Delta_{i,n}\le2^{-n-2}\). Focus throughout at
\(R=T_i\). Choose strictly increasing integers \(k_{i,n}\) by
rounding the frequency that gives operational length \(S\) up to
the next integer, shrinking \(\Delta_{i,1}\) if necessary to have
length in \([S,2S]\). Use the same repeated coordinate/cut sequence.
Where schedules overlap give the largest extra index priority, and
use \(q=a\) if infinitely many \(U_i\) contain that time. The latter
set is Lebesgue null. Each block loses at most \(d_0\) of its own
scaled clock to later schedules, as required in section 1.

The forecast at the right endpoint \(r_n=T_i-\Delta_{i,n+1}\)
satisfies, for any \(u>0\),
\[
 P\{k_{i,n}|X_{T_i}^1-F_{r_n}|>u\}
    \le C u^{-\sigma} k_{i,n}^\sigma
                  \Delta_{i,n+1}^{1+\sigma}
    \le C' u^{-\sigma}
          (\Delta_{i,n+1}/\Delta_{i,n})^{1+\sigma}.
\]
This is the original maximal bound for the stochastic integral
\(\int_{r_n}^{T_i}(T_i-t)dV_t^1\), by splitting transformed jumps
at the indicated threshold. Take \(u=1/n\) and apply
Borel–Cantelli. The same conditional cosine argument and orthogonality
give the decoder and singular set at this \(T_i\).
Countably many such graphs and null sets may be combined as stated.

## 4. Existence for the common deterministic row and scope

Outside the coding times use \(q=a\). All the multipliers are
deterministic Borel functions of the current time and phase alone.
The sum of the ordinary lengths of the Cantor blocks is finite, as
they are disjoint. The total of the extra block lengths is also
finite by the choice of \(U_i\). Hence taking any exhaustive finite
schedule and the indicated priority rule gives coefficients \(q_m\)
converging to \(q\) in \(L^1_t L^\infty_{x,v}\). Each finite
coefficient is piecewise measurable in time, bounded, and globally
Lipschitz in the phase with a finite schedule-dependent constant.
It has an actual kinetic solution driven by an isotropic symmetric
stable process with scalar amplitude \(q_m^{1/\sigma}\). For example,
interlace its finitely many large driving jumps with the usual
Lipschitz compensated small-jump solution obtained by the martingale
isometry and Picard iteration. The positive scalar radial change of
mark gives exactly \(q_m|w|^{-d-\sigma}\); truncation-annulus drift
cancels by evenness.

The uniform stable maximal tail supplies tightness and the stopping-
time increment bound for \(V\), and \(X=X_0+\int Vdt\) passes
continuously at càdlàg limits in the usual Skorokhod coupling. For a
smooth compact test, the generator error from changing \(q_m\) on
the omitted times is bounded in time integral uniformly by
\(\|q_m-q\|_{L^1_tL^\infty}\|\mathcal L_\sigma\phi\|_\infty\).
Fixed finite-schedule generators are continuous in phase off finitely
many time boundaries. Thus their localized martingale identities
pass to a limit by first approximating \(q\) with a fixed finite
schedule. The resulting martingale problem gives exactly the stated
pure-jump characteristics and deterministic kinetic drift, equivalently
by testing the local symbol of the limiting generator. This works from
every initial probability. Conversely the argument in sections 1–3
only used the actual original characteristics, so (1) applies to any
such law.

The set of coded horizons has zero ordinary time measure. Neither
the countably dense extension nor the singular Cantor-time
observations provide a singular ordinary spacetime occupation or an
example violating the target classical estimate.
