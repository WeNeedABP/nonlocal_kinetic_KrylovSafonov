# Divergence-free singular beams defeat a covariance-stability shortcut

**DSB31 v1, 18 November 2026.** Auxiliary exact calibration, not a
counterexample to the kinetic Hölder target. Root suggested the cofactor
stress-test; `/root/alternative` reconstructed the bounded-velocity and
continuous-velocity-limit forms below. Author checked; independent review
not yet recorded.

## 1. The proposed inference and its failure

The genuine broad-tag laws in BCP30 have, after rescaling, a small bounded
source in their velocity-moment current. Their ballistic weak limit can
have strictly positive conditional velocity covariance. One must not infer
that most of the actual current retains nondegenerate conditional covariance
from those two facts alone.

Even in one spatial dimension there are positive symmetric moment currents
with **zero interior divergence**, uniformly bounded velocities, singular
spatial-time occupation, and a weak limit with uniformly positive
conditional covariance. Every bounded velocity-moment transport identity
can hold exactly, rather than only the first two moment equations.

This calibration has singular entrance data and no positive stable jump
source. It therefore does not meet the genuine broad-tag or original-law
hypotheses. It isolates why both of those inputs are indispensable.

## 2. Two explicit beam families

Fix a bounded open spacetime rectangle `O` in `R_t x R_x`. For `n>=1`,
define the locally finite spatial comb

\[
 c_n=\frac1n\sum_{k\in\mathbb Z}\delta_{k/n}.
\]

Let `rho_n^+` and `rho_n^-` be the spacetime Radon measures specified by

\[
 \int\phi\,d\rho_n^\pm
 =\frac1n\sum_k\int\phi(t,k/n\pm t)\,dt.
 \tag{DSB1}
\]

All statements below are restricted to `O`, so the relevant measures are
finite. The corresponding phase occupation is

\[
 \mu_n(dt,dx,dv)
 =\tfrac12\rho_n^+(dt,dx)\delta_1(dv)
  +\tfrac12\rho_n^-(dt,dx)\delta_{-1}(dv).
 \tag{DSB2}
\]

Write `a(v)=(1,v)` and

\[
 M_n=\int a(v)\otimes a(v)\,d\mu_n.
 \tag{DSB3}
\]

Each beam satisfies `(partial_t +- partial_x)rho_n^+-=0`
distributionally in the interior. Consequently `Div M_n=0`. This can be
checked without multiplying distributions: for each row of `M_n` and
each compactly supported smooth `phi`, the integral is a constant
multiple of

\[
 \frac1n\sum_k\int\frac d{dt}\phi(t,k/n\pm t)\,dt=0.
\]

The two beam families meet only in a countable locally finite set of
points, which has zero mass for either family. Thus the conditional
velocity at occupation-almost every point is a Dirac mass, and `M_n`
has rank one there. The projected occupation is singular to spacetime
Lebesgue measure. Velocities are bounded by one.

Riemann sums give `rho_n^+- -> dt dx` vaguely. Therefore

\[
 \mu_n\rightharpoonup
 dt\,dx\,\tfrac12(\delta_1+\delta_{-1})(dv),\qquad
 M_n\rightharpoonup I_2\,dt\,dx.
 \tag{DSB4}
\]

The limiting conditional velocity variance is one. This is the claimed
failure of covariance retention despite exact interior divergence control.

## 3. A smooth, nondegenerate limiting velocity distribution

The atomic limiting velocity distribution is not essential. Let `g` be a
smooth probability density supported in a compact interval, with positive
variance. Choose finite probability measures

\[
 \pi_n=\sum_{j=1}^{N_n}p_{nj}\delta_{v_{nj}}
 \rightharpoonup g(v)\,dv,
\]

with all `v_nj` in that same compact interval. At each `n`, use distinct
velocities and define

\[
 \int\phi\,d\mu_n
 =\sum_jp_{nj}\frac1n\sum_k
   \int\phi(t,k/n+v_{nj}t,v_{nj})\,dt.
 \tag{DSB5}
\]

Within a fixed compact rectangle there are finitely many lines for each
velocity and finitely many velocities. Distinct line families intersect
only in finitely many points there. Hence the projected occupation is
singular and its conditional velocity is a Dirac mass almost everywhere.

For **every** bounded test `psi(v)`, the spacetime current

\[
 J_{n,\psi}=\int\psi(v)(1,v)\,d\mu_n
\]

has zero interior divergence. In particular all the Gaussian-weighted
moment currents used in PSH/PWI have zero divergence. These assertions
follow directly along each line, without differentiating `psi`.

For a fixed smooth compactly supported phase test, the spatial Riemann-sum
error is uniform in `v` in the common compact velocity interval. Thus

\[
 \mu_n\rightharpoonup dt\,dx\,g(v)\,dv.
 \tag{DSB6}
\]

The limiting weighted conditional moment matrix is positive definite for
every strictly positive velocity weight, while every prelimit conditional
matrix has rank one almost everywhere. Localizing to `O` introduces real
boundary divergences with uniformly bounded mass; it does not alter the
interior identity or the failure.

## 4. Relation to genuine laws and next test

These are actual free-transport path occupations from singular initial
position grids and discretized initial velocities. They are not laws in
the original stable-comparable class: their velocity jump compensator is
zero, and their fresh entrance distribution is not the smooth receiving
product furnished by a genuine broad tag.

The example refutes only a proposed deduction from positivity, small
moment-current divergence, bounded velocities and a full-rank weak limit.
It does not refute PWI's weighted determinant estimate: every prelimit
determinant density vanishes, so that estimate is satisfied exactly.
Nor does it refute an estimate retaining the full fresh-birth source,
actual positive stable jump source, or a sufficiently strong entrance norm.

The next positive task is source-sensitive rigidity: establish a quantitative
bound on singular/low-covariance occupation from a **genuine diffuse-velocity
birth**, with the original continuing jump compensator retained. A weak
limit of the birth distribution or a bound on the divergence alone cannot
replace that source identity.

## Sources and scope

This calibration is elementary and self-contained. The target and why this
test matters are recorded in the current checkpoint. The inherited theorem
being stress-tested as a possible input is PWI,
`research/legacy-root/notes/2026-10-27a/projected_weighted_compensated_integrability_20261027a.md`,
blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`. No claim of a flaw in PWI,
PSH, BCP30, or a target theorem is made.
