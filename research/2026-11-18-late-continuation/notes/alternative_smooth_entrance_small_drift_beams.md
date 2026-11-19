# Smooth entrance and small moment sources do not retain spatial covariance

**SEB31 v1, 18 November 2026.** Exact auxiliary calibration by
`/root/alternative`; author checked, independent review pending. This
strengthens DSB31 at the entrance interface. It is **not** an original-law
counterexample: its velocity has a small ordinary drift and no stable jumps.

## 1. Statement

Fix a smooth compactly supported probability density for `(X_0,V_0)` in
one spatial dimension, with a genuine diffuse velocity marginal. There
are continuous kinetic processes on `[0,2]`, with `X'=V`, such that:

- the initial law is exactly this fixed smooth law for every `epsilon>0`;
- `sup_t |V_t-V_0|+sup_t|X_t-X_0-tV_0| <= C epsilon` pathwise;
- the velocity drift satisfies `|dV_t/dt|<=C epsilon`;
- for every bounded smooth velocity test, its complete moment-current
  source has total variation at most `C epsilon ||psi'||_infinity`;
- on `(1,2)`, the spatial-time occupation is singular and its conditional
  velocity is a Dirac mass at occupation-almost every point;
- the phase laws converge uniformly in path distance to the free law
  from the same smooth entrance, whose conditional velocity covariance
  can be strictly positive on an open spacetime region.

Therefore the full source-sensitive stable mechanism cannot be replaced
by a small absolute bound on smooth moment sources, even when combined
with exact diffuse entrance and pathwise near-ballistic control.

## 2. Explicit snapping interpolation

Let `Q_epsilon(z)=epsilon floor(z/epsilon+1/2)`. Its tie convention is
irrelevant, and `|Q_epsilon(z)-z|<=epsilon/2`. Define the bounded
initial-record variables

\[
 A=Q_\varepsilon(X_0+V_0)-(X_0+V_0),\qquad
 B=Q_\varepsilon(V_0)-V_0.
 \tag{SEB1}
\]

For `0<=t<=1` put

\[
 a(t)=3t^2-2t^3,\qquad b(t)=t^3-t^2,
\]

\[
 X_t=X_0+tV_0+a(t)A+b(t)B,\qquad
 V_t=V_0+a'(t)A+b'(t)B.
 \tag{SEB2}
\]

The endpoint identities are

\[
 a(0)=a'(0)=b(0)=b'(0)=0,
\]

\[
 a(1)=1,\quad a'(1)=0,\quad b(1)=0,\quad b'(1)=1.
\]

Consequently

\[
 X_1=Q_\varepsilon(X_0+V_0),\qquad
 V_1=Q_\varepsilon(V_0).
 \tag{SEB3}
\]

For `1<=t<=2` continue by `V_t=V_1` and
`X_t=X_1+(t-1)V_1`. Both processes are continuous at one, and `X'=V`
throughout. On `(0,1)` the acceleration is

\[
 F_t=a''(t)A+b''(t)B,
 \tag{SEB4}
\]

and it is zero after one. Since `A,B` are bounded by `epsilon/2`,
`|F_t|<=C epsilon`. All the stated pathwise closeness bounds follow
immediately from the bounded polynomials on `[0,1]` and the final
linear continuation.

This is an adapted process for the filtration containing the initial
record `(X_0,V_0)`. No future conditioning is used. It is nevertheless
not a centered jump martingale: the nonzero drift in (SEB4) is the precise
forbidden characteristic.

## 3. Singular late occupation and full-rank free limit

The compact initial support implies that `(X_1,V_1)` takes values in a
finite subset of `epsilon Z x epsilon Z`. After time one, every path
therefore follows one of finitely many deterministic straight lines

\[
 x=k\varepsilon+(t-1)l\varepsilon,
 \qquad v=l\varepsilon.
 \tag{SEB5}
\]

Distinct lines with distinct velocities intersect in at most one point;
equal-velocity lines are either identical or disjoint. Finite sets of
intersection times have zero ordinary-time occupation. Thus at almost
every point of the late occupation there is a unique velocity, and the
conditional variance is zero. The union of the lines has zero spacetime
Lebesgue measure.

The pathwise bounds in section 2 imply convergence to
`(X_0+tV_0,V_0)`, under the same initial coupling. For example, choose
the initial density strictly positive on a product of two intervals.
Then the free phase density is

\[
 f_t(x,v)=f_0(x-tv,v).
 \tag{SEB6}
\]

On a suitable open spacetime region its conditional velocity law has a
nontrivial interval of positive density, hence strictly positive
variance. The limit can therefore be fully nondegenerate although all
the late prelimit conditional variances vanish.

## 4. Every smooth moment source is small

For any bounded `C^1` velocity test `psi`, define its spacetime current

\[
 J_{\varepsilon,\psi}(dt,dx)
 =dt\,\mathbb E[
       \psi(V_t)(1,V_t)\,\delta_{X_t}(dx)].
 \tag{SEB7}
\]

For compactly supported smooth `phi(t,x)`, the ordinary chain rule along
each path gives

\[
 \int \nabla_{t,x}\phi\cdot dJ_{\varepsilon,\psi}
 =-\int_0^2\mathbb E[
       \phi(t,X_t)\psi'(V_t)F_t]dt.
 \tag{SEB8}
\]

Therefore

\[
 \operatorname{Div}J_{\varepsilon,\psi}
 =dt\,\mathbb E[
       \psi'(V_t)F_t\delta_{X_t}(dx)],
\qquad
 \|\operatorname{Div}J_{\varepsilon,\psi}\|
 \le C\varepsilon\|\psi'\|_\infty.
 \tag{SEB9}
\]

The identity holds for all such tests simultaneously. For the positive
weighted moment matrix formed with `psi_0(v)=chi(v)` and
`psi_1(v)=v chi(v)`, the row divergences are consequently `O(epsilon)`.
The initial boundary is the original smooth entrance; the actual
terminal boundary is retained if the current is extended by zero beyond
the time slab. No estimate asserts that this terminal boundary is smooth.

## 5. Exact remaining role of the original law

DSB31 rules out covariance retention from positivity, small interior
divergence and a nondegenerate weak limit. SEB31 adds exact smooth entrance
and arbitrarily strong pathwise ballistic closeness to the list of
insufficient premises. It does not say that the native centered stable
laws can perform the snapping interpolation.

To recover a positive theorem, use a feature that SEB31 violates: zero
predictable velocity drift under symmetric truncation, the full lower
stable jump source, its signed carré-du-champ production, or an exact
same-law receiving identity. Bounding those sources only in absolute
smooth-test norms discards the decisive structure.

The target remains unresolved. This is a method diagnostic that narrows
the entrance/covariance route; no unrestricted Hölder failure follows.
