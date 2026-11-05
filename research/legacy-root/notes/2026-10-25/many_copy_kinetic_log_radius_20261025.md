# A many-copy kinetic logarithmic radius with positive full generator

Author: `/root/compactness_rigidity`, 2026-10-25.

Status: author-checked pointwise barrier. This combines the majority-index
idea in `many_copy_log_spread_20261025.md` with a new implicit kinetic
radius. The radius absorbs transport for every sigma in (0,2), including
the velocity-dominant region. It does not pay a spatial-rank selection
boundary or prove projected occupation.

## KLR1. Centered variables and the implicit radius

Take n>=2 phase points in R^d times R^d. Write

\[
 X_i=x_i-\bar x,\quad V_i=v_i-\bar v,\quad
 Z=\sum_i|X_i|^2+\varepsilon^{2+2\sigma},\quad
 S=\sum_i|V_i|^2,
\]

where epsilon>0 is a regularization parameter. Define Q>0 by

\[
 Q^\sigma(Q-S)=Z.                                \tag{KLR1.1}
\]

There is a unique solution Q>S, because the left side increases
strictly from zero to infinity on [S,infinity). Moreover
Q>=S and Q>=epsilon^2. The implicit function theorem makes Q smooth
in the phase variables. All bounds below are uniform in epsilon.

Let `T=sum_i v_i dot partial_(x_i)`. Since T X_i=V_i and T S=0,
putting t=S/Q in [0,1) and a=1+sigma-sigma t gives

\[
 T\log Q={2\sum_i X_i\cdot V_i\over Q^{1+\sigma}a},
 \qquad |T\log Q|\le C_\sigma Q^{-\sigma/2}.
 \tag{KLR1.2}
\]

Indeed `|X|<=sqrt(Z)=Q^((1+sigma)/2)sqrt(1-t)` and
`|V|=sqrt(Q)sqrt(t)`, so the dimensionless factor is at most
`2sqrt(t(1-t))/a`. In particular it remains bounded as t tends to one.

## KLR2. Logarithmic convexity in squared velocity radius

Fix Z>0 and write g(S)=log Q(Z,S). Direct differentiation gives

\[
 Q_S={1\over1+\sigma-\sigma t},\qquad
 {d g\over d\log S}={t\over1+\sigma-\sigma t},\qquad
 {dt\over dS}={(1+\sigma)(1-t)\over Q(1+\sigma-\sigma t)}\ge0.
 \tag{KLR2.1}
\]

Thus g is increasing, and `h(u)=g(exp u)` is increasing and convex.
This is the important feature of the implicit radius. It is valid for
all sigma>0. Consequently, if positive S_+,S_- obey
`log S_++log S_- >=2log S`, convexity gives

\[
 g(S_+)+g(S_-)\ge2g(S).                           \tag{KLR2.2}
\]

Limits at zero can be taken because g has a finite limit there for
Z>0. The S=0 case is immediate from monotonicity.

## KLR3. Full coordinate-jump generator

Let particle i jump by w in its physical velocity. In the centered
velocity vector this adds `e_i(w)`, with components
`(delta_(ij)-1/n)w`. Put l^2=1-1/n, so

\[
 |e_i(w)|^2=l^2|w|^2,\qquad
 \langle V,e_i(w)\rangle=V_i\cdot w.
\]

At each physical source let the i-th kernel be any measurable even
function k_i(w), lambda<=k_i<=Lambda. It may depend arbitrarily on the
full current configuration; no comparison between sources is used.
Set

\[
 L_i F=\tfrac12\int\big[F(V+e_i(w))+F(V-e_i(w))-2F(V)\big]
                         k_i(w)|w|^{-d-\sigma}dw.
\]

Call index i good if `|V_i|^2<=l^2 S/4`. At most eight indices are
bad, since `sum |V_i|^2=S` and l^2>=1/2. For every good index and
every w,

\[
 S_+S_-=(S+l^2|w|^2)^2-4(V_i\cdot w)^2\ge S^2.
\]

KLR2.2 therefore says that the centered difference of log Q is
nonnegative for every w. On the annulus
`4sqrt(Q)/l<|w|<5sqrt(Q)/l`,

\[
 |V\mathbin{\pm}e_i(w)|\ge l|w|-|V|>3\sqrt Q,
\]

so each receiving squared velocity radius exceeds 9Q, and the new
implicit Q is at least that radius. The centered difference is at
least `2log9`. Therefore

\[
 L_i\log Q\ge c_{d,\sigma}\lambda Q^{-\sigma/2}
                       \quad\hbox{for every good index}.  \tag{KLR3.1}
\]

For every index, including a bad one, there is the uniform lower bound

\[
 L_i\log Q\ge-C_{d,\sigma}\Lambda Q^{-\sigma/2}.
 \tag{KLR3.2}
\]

Here are the uniformity details, including the possible logarithmic
singularity. Rescale the base Q to one and w by sqrt(Q). Then
S<=1, Z=1-S, |V|<=1, and l is between 1/sqrt(2) and 1. In a fixed
small w-ball, the new squared radius differs from S by O(|w|),
`1/(1+sigma)<=Q_S<=1`, and the receiving Q stays bounded away from
zero. Implicit differentiation bounds the second velocity derivatives
of log Q there by C_sigma. Hence the negative centered difference is
at most C_sigma |w|^2 and its stable integral is finite.

On a fixed intermediate annulus, complete the square:

\[
 |V+e_i(w)|^2
 =S-|V_i|^2/l^2+l^2|w+V_i/l^2|^2
 \ge l^2|w+V_i/l^2|^2.
\]

Since the receiving Q dominates this squared radius, its negative
logarithm is bounded by the negative part of the logarithm on the
right. The logarithmic point singularity is integrable uniformly over
its center, which stays in a fixed ball. The stable density is bounded
on this intermediate annulus. Finally for |w|>=3/l the receiving
radius is at least four, so each logarithmic increment is nonnegative.
These three regions prove KLR3.2 with no dependence on n or epsilon.

Combining the good and bad indices gives

\[
 \sum_iL_i\log Q
 \ge[c_{d,\sigma}\lambda(n-8)
                  -8C_{d,\sigma}\Lambda]Q^{-\sigma/2}.
 \tag{KLR3.3}
\]

All far-jump integrals converge, since log Q grows only logarithmically
in a single receiving jump. The proof uses the full stable kernel;
if large jumps are removed, the positive annulus must lie in the
retained jump range. No uniform unrestricted-radius assertion for a
truncated generator is made.

## KLR4. Positive kinetic generator and exact scope

There are structural n_0 and c>0 such that, for n>=n_0,

\[
 \boxed{\quad
 (T+\sum_iL_i)\log Q
       \ge c\lambda n\,Q^{-\sigma/2}.
 \quad}                                             \tag{KLR4.1}
\]

Choose n large enough that the positive linear term in KLR3.3 absorbs
both its finitely many bad indices and the transport bound KLR1.2.
The constants depend only on d,sigma,lambda,Lambda, and the inequality
holds at every configuration and every epsilon>0.

For an actual many-copy process, any application of Dynkin's formula
must still supply its endpoint/localization bounds. Where that is
justified, KLR4.1 gives a positive occupation cost Q^(-sigma/2).
The note's unconditional conclusion is the pointwise generator
inequality, not a separately constructed process or a uniform bound
from coincident initial copies as epsilon decreases to zero.

For fixed particles this avoids the velocity-dominant failure of the
explicit radius `|X|^(2/(1+sigma))+|V|^2`. For particles selected by
current spatial rank, a crossing changes the selected velocity block
and its logarithmic radius can jump downward. That selection term is
not part of the physical generator proved above. Also, the radius
controls joint phase concentration; broad velocities at a common
spatial location are not excluded by its positivity. Neither the
rank-boundary term nor a projected density/Holder conclusion is
claimed.
