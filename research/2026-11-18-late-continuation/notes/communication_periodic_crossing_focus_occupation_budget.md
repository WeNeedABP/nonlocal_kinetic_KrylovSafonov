# Periodic crossing foci do not automatically write ordinary time digits

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **PFO31**, version 1.
Status: proved scope diagnostic for the specified TCS31 extension.
No joint occupation-density theorem or general counterexample exclusion.

TCS31 v2, communication_singular_transverse_crossing_times.md, blob
d50046ea64d7bc0a0215c92f3780d1c4554818f6, constructs a singular true
crossing-time law. This note checks an extension that puts one focus
at the right end of each small spatial cell, then tries to read those
digits at ordinary physical times. The absolute forecast-to-time
transfer used by TCS has a summable occupation budget in that extension.
The argument uses actual speed-band coarea, not joint density.

The complete antecedents DBI 86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38,
FSC/GRD 22814aa586e680498c4464ae544d047d995175a9, and WFC v1.1
3428817839d04be8a8943d6017b99b5d591a6299 were read at this use point.
They treat first multifocal interaction, finite focal switches/common-row
gluing, and Wiener-payoff control. No all-order extension is claimed.

## 1. The two scales for the existing crossing mechanism

Work in one spatial coordinate, retaining a fixed positive velocity
band \(m\le V\le M\). In a cell of length \(\ell\) with right endpoint
\(a\), put
\[
 R=a-X,\qquad F=t+R/V,\qquad
          (\partial_t+v\partial_x)F=0.                 \tag{PFO1}
\]
Let \(r\) be a temporal digit scale. On the fixed enlarged velocity
band used in TCS, a fixed bounded smooth periodic test of \(F/r\),
with its fixed velocity cutoff, has full even-row generator bounded by
\[
                       C[1+(R/r)^\sigma].             \tag{PFO2}
\]
For \(R/r\ge1\), its two velocity derivatives are bounded by
\(C(R/r)^2\), and its value is bounded. Split the stable integral at
mark radius \(r/R\), using the paired second derivative below and
bounded values above that radius. If \(R/r<1\), all cutoff derivatives
are bounded. This retains the entire large tail.

A monotone cell traversal takes at most \(\ell/m\). Its available
full-generator change of the test is consequently at most
\[
                    C(\ell+\ell^{1+\sigma}/r^\sigma). \tag{PFO3}
\]
The second term is also TCS's position-clock relaxation exponent.
To use that estimate for a fixed nontrivial contraction from an
arbitrary incoming digit distribution, at small \(\ell\) one needs
\[
 \ell^{1+\sigma}/r^\sigma\ge c_0,\qquad
 \ell\ge c_1r^{\sigma/(1+\sigma)}.                      \tag{PFO4}
\]
Choosing a much larger ratio improves relaxation. This concerns that
writing mechanism with its incoming distribution retained. Arbitrary
phase-dependent thinning can itself bias a submeasure and must be
priced separately; it is not free ordinary occupation.

At an ordinary time the absolute forecast error is exactly
\[
                           |F-t|=R/V.                 \tag{PFO5}
\]
Thus TCS's comparison of a Lipschitz digit test at arguments differing
by \(O(r)\) applies only within a terminal cell strip of width \(Cr\).
Relaxing the forecast earlier does not remove this final comparison.
The available fraction obeys
\[
                         r/\ell\le Cr^{1/(1+\sigma)}.  \tag{PFO6}
\]
At a true crossing \(R=0\), so TCS's crossing theorem has no such loss.

## 2. The strip loss holds for actual ordinary occupation

Use OST, blob c5797a8b33d7d6c8c57eddc1f406e256dc3e7277, read fully
in this run. For every actual original admissible scalar law, arbitrary
initial distribution, finite horizon, and deterministic Borel set \(E\),
\[
 E\int_0^H1_{\{m\le V_t\le M\}}1_{\{X_t\in E\}}dt
                                      \le C_H|E|.      \tag{PFO7}
\]
Actual fixed-amplitude velocity refresh blocks are monotone whenever
they meet this band. Their occupation density is bounded by inverse
speed, and their expected count is finite. This is an erased-time
spatial estimate; no deterministic-time phase density is asserted.

At level \(n\), use cells of length \(\ell_n\), with any deterministic
translation. Let \(E_n\) be their last \(Cr_n\) portions, restricted
to a fixed compact spatial interval \(K\). Then
\[
 |E_n|\le C_K(r_n/\ell_n+r_n),\qquad
 E\int_0^H1_{\{m\le V_t\le M,\ X_t\in K\}}1_{E_n}(X_t)dt
                  \le C_{H,K}(r_n/\ell_n+r_n).          \tag{PFO8}
\]
For lacunary \(r_n=A^{-n}\), \(A>1\), and (PFO4), these right sides
are summable. Tonelli implies that for \(P\) times \(dt\) almost every
retained point, only finitely many of these absolute transfers are
available. The direct periodic extension therefore cannot impose
infinitely many new physical-time digit constraints at ordinary
points by these transfer events. Every original path weight in
\([0,1]\) inherits the conclusion by domination.

If \(L_n\) translated grids are used at level \(n\), the right side is
instead bounded by
\[
                  C_{H,K}L_n(r_n/\ell_n+r_n).           \tag{PFO9}
\]
The conclusion persists whenever this series converges. Unbounded
multiplicity leaves a new common-row activity obligation; no universal
multiplicity bound is asserted here.

## 3. Slow moving foci and the tracking-source debit

The coarea bound also permits an adapted absolutely continuous grid
translation \(a_n(t)\) with \(|a_n'(t)|\le m/4\). Set \(Y=X-a_n\).
Use a velocity refresh amplitude below \(m/8\). Every block meeting
the displayed positive band has \(V\ge3m/4\) throughout that block,
and hence \(Y'\ge m/2\). The same pathwise coarea and actual expected
count prove (PFO7)--(PFO9) for the translated coordinate. On a fixed
bounded \(X\) interval, the translated coordinate lies in a bounded
interval after subtracting the initial grid translation; reduce that
initial translation modulo the cell length. Constants remain uniform
because \(|a_n(t)-a_n(0)|\le mH/4\).
No future conditioning or new compensator is used. A slowly moving
grid therefore does not evade the strip budget by tracking the path.

A focus moving at the particle's speed has a different clock. For a
differentiable endpoint,
\[
 F=t+(a(t)-x)/v,\qquad TF=a'(t)/v,\qquad
 T\phi(F/r)={a'(t)\over vr}\phi'(F/r).                  \tag{PFO10}
\]
In \(|a(t)-x|\le Cr\), the jump term is \(O(1)\) by (PFO2).
If \(a'\) is of order one, the material term is of order \(1/r\)
on phases where \(\phi'\) has fixed nonzero sign. A nonconstant
periodic test has derivative phases of both signs, so one of them
has a positive contribution of this size. The old uniform TCS
Lyapunov supersolution cannot be reused without paying that term.
A discontinuous endpoint reset also changes the digit test and
requires its actual reset debit. This calculation does not rule out
a different adaptive source estimate.

## 4. Limits of the diagnostic

Only **absolute** comparison of \(F\) with physical time was used.
A modular coincidence \(R/V\) near an integer multiple of \(r\) may
occur away from a terminal strip. That event depends on velocity
and is not covered by the absolute-error argument. To create a carrier
in \((t,x)\) after erasing velocity from such events, a new conditional
velocity/phase concentration argument and its same-row budget are
needed. No claim against all modular or overlapping-focus schemes
is made.

Nor do these estimates prove joint ordinary \((t,x)\) absolute
continuity. They show that the audited crossing construction,
periodic cells, and its existing terminal-error estimate do not
already construct a singular ordinary projected law. The explicit
strip fraction, multiplicity, and moving-focus source costs identify
the additional obligations.

