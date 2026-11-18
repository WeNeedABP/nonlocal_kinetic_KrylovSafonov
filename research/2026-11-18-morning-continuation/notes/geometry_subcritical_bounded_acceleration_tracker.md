# A bounded adapted acceleration can track positive ordinary time below order one (BAT29)

Let \(0<\sigma<1\), \(d=1\), and take the **constant** full symmetric
stable row with \(\lambda=\Lambda>0\). There is an actual kinetic law
from \((0,0)\) with \(X'=V\), and an adapted speed \(b_t\) with
\(b_0=0\) and a deterministic global Lipschitz bound, such that
\[
 P\!\left(\left|\left\{t\in[0,1]:
       X_t=\int_0^t b_sds,\ V_t=b_t\right\}\right|\ge1/2\right)>0. \tag{1}
\]
Here the bars on the time set denote Lebesgue measure.
Thus the bounded adapted acceleration result of SVP29 for
\(\sigma\ge1\) cannot be extended below one. Even the time-erased
integral against the fixed null set \(\{0\}\) fails for the tracked
scalar coordinate. This null set is relative to a front selected
from the path, not a deterministic spatial set in the original target.

## A homogeneous deterministic steering law

For a position/speed error pair \((y,w)\ne(0,0)\), let \(\rho>0\)
be determined by
\[
 z=(y/\rho^2,w/\rho)^{T},\quad z^TPz=1,\qquad
 P=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
\]
With \(D=\operatorname{diag}(2,1)\), \(PD+DP=\left(\begin{smallmatrix}
8&3\\3&2\end{smallmatrix}\right)\) is positive definite. Therefore
the left side strictly decreases from infinity to zero as \(\rho\)
runs from zero to infinity. The function \(\rho\) is smooth off the
origin and extends continuously there by zero; it is comparable to
\(\sqrt{|y|}+|w|\). Moreover
\[
          \rho_w=\frac{2(Pz)_2}{z^T(PD+DP)z}
\]
is uniformly bounded, since \(z\) belongs to a fixed compact
ellipsoid away from zero. Thus \(\rho\) is globally Lipschitz in
the velocity coordinate, with constant \(L\), including across
the origin by continuity.

Between impulses evolve \(y'=w,\ w'=a\) with
\(a=-z_1-2z_2\) and set \(a=0\) at the origin. This feedback
satisfies \(|a|\le K\) for a finite constant \(K\). If
\(A=\left(\begin{smallmatrix}0&1\\-1&-2\end{smallmatrix}\right)\),
implicit differentiation yields
\[
       \rho'=\frac{z^T(PA+A^TP)z}{z^T(PD+DP)z}\le-c<0,
       \qquad PA+A^TP=-\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\]
The smooth ODE off the origin reaches the origin within
\(\rho(y_0,w_0)/c\), and is continued constantly there. It cannot
spontaneously depart, since on any nonzero open time interval its
positive \(\rho\) decreases. For a finite sequence of velocity
impulses \(j_i\), concatenate these flows and add \(j_i\) to \(w\)
at its own time. Their total upward effect on \(\rho\) is at most
\(L\sum_i |j_i|\). From zero, pathwise,
\[
        c\,|\{t:(y_t,w_t)\ne(0,0)\}|\le L\sum_i |j_i|.              \tag{2}
\]

## An actual constant-row law and its accelerated front

Let \(V\) be a scalar symmetric stable Lévy process from zero.
At this order
\(S=\sum_{t\le1}|\Delta V_t|<\infty\) almost surely, using finite
activity of the large jumps and the integrable small-jump absolute
sum. The process is the uncompensated jump sum by symmetry.
Let \(V^n\) retain its jumps with magnitude \(>1/n\).
Drive the finite-impulse system by \(V^n\), and denote
\(b^n=-\int a\,dt,\ w^n=V^n-b^n,\ y^n=\int w^n dt\).
The speeds \(b^n\) are adapted to the true Lévy filtration,
uniformly \(K\)-Lipschitz, and (2) bounds the off-origin time by
\(LS/c\). We describe the weak passage to the limit to preserve
adaptedness without a uniqueness premise for infinite-impulse
feedback.

The joint laws of \((V,V^n,b^n,S)\) are tight: \(V^n\to V\)
uniformly almost surely by the finite-variation jump sum, and the
\(b^n\) lie in a fixed compact set of continuous paths.
In a Skorokhod representation of a convergent subsequence the
first two paths have the same limiting \(V\), \(b^n\to b\)
uniformly, and \(S\) in the limit has the original joint law with
\(V\). Hence \(w^n\to V-b\) almost everywhere in time and
\(y^n\to y=\int(V-b)\) uniformly. The indicators of nonzero pairs
are lower semicontinuous under this pointwise convergence.
Fatou gives \(c|\{(y,V-b)\ne(0,0)\}|\le LS\) almost surely.
The limit \(b\) is \(K\)-Lipschitz and naturally adapted in the
joint filtration of \((V,b)\). The process \(V\) remains a Lévy
process there: for each deterministic past time, future increments
of the original \(V\) were independent of the joint past
\((V,b^n)\). Bounded continuous finite-dimensional past and
increment tests pass to the limit because \(b\) is continuous and
\(V\) has no deterministic jumps. A monotone class argument, then
usual augmentation, gives the asserted independence in the joint
filtration. The terminal variable \(S\) is not included in the
initial filtration.

Finally \(P(S\le c/(2L))>0\). Suppress all original jumps larger
than a fixed small \(\delta\), an event of positive probability.
Independently, the expected absolute total of jumps below
\(\delta\) is \(C\delta^{1-\sigma}\); choose \(\delta\) sufficiently
small and use Markov's inequality. On the resulting event (2)
in the limit gives (1), with \(X=\int Vdt\) the unchanged original
kinetic path. Neither a physical acceleration term in its velocity
row nor clairvoyant knowledge of future jumps has been used.
