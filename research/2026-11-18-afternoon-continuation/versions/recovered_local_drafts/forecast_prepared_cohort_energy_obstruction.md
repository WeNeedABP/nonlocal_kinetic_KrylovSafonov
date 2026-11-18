# Broad genuine first marks do not give unrestricted Riesz energy

**PFE30 v1, 18 November 2026.** Auxiliary method obstruction, with a written
self-check; independent review requested. This does not refute the exact
classical Hölder target. The structural tuple below is chosen after a desired
energy exponent, then held fixed through all concentrating scales.

## 1. Exact statement

Fix $d\ge2$, $0<\sigma<2$, and $d-1<\gamma<d$. There is a positive
fixed lower ellipticity ratio $\theta$, a deterministic measurable even
kinetic Markov row in $[\theta,1]$, and a genuine broad-first-tag experiment
of the kind used in RPF29/ASH29 for which the following stronger replacement
for their small-order Riesz premise is false:

> On the actual normalized first cohort, after retaining only the full-future
> quiet event $G=\{\sup_{r\le l\le H}|V_l-V_r|\le\varepsilon U\}$, the
> spatial measures have finite time-integrated $\gamma$-energy throughout
> the second-tag observation strip, with a constant depending on the fixed
> tuple and the chosen preparation parameters.

Indeed one can arrange a deterministic time $T$ in that strip such that

\[
 \int_{T-\eta}^{T} I_\gamma(\mu_t)\,dt=\infty
 \quad\text{for every }\eta>0,\qquad
 I_\gamma(\mu_T)=\infty.                                      \tag{1}
\]

Here $\mu_t(A)=P(A\ni X_t/(HU),G\mid\text{retained first shell})$
is the **unrenormalized** quiet submeasure in the actual normalized first
cohort. The first-shell postvelocity still has its specified smooth density
after normalization, and its time still has the common uniform law. The
countertest changes the true continuation after the tag. It does not replace
that continuation with a conditioned law.

The example can be made arbitrarily close to the ballistic comparison in
the weak metric used in ASH29 (7): take $U$ sufficiently large. Divergent
energy on a small positive submass is compatible with that weak closeness.

## 2. Inspected inputs and their exact scope

All following paths are in `research/2026-11-18-morning-continuation/`.

* `notes/geometry_high_contrast_full_phase_focus.md`, HFP29 v1, Git blob
  `2dc370a92b11b428d032105262af5e03e1411552`; matching review
  `audits/audit_high_contrast_full_phase_focus.md`, blob
  `62bf1e88c345a2e473750cdf2c2c4a60c18257fb`.
* `notes/geometry_high_contrast_spacetime_focal_obstruction.md`, HFL29 v1,
  blob `3a2b98e3a872ad0347223c5d0ca1443ca5ed1035`; matching review
  `audits/audit_high_contrast_spacetime_focal_obstruction.md`, blob
  `e91c7138745469fbc7406182ec46a37b2ce3e5cd`.
* `notes/native_riesz_forecast_contraction_broad_first_cohorts.md`, RPF29 v1,
  blob `3538f4c504c9e130ae1dccd9a2f1d071589565fd`, for the actual first-tag
  disintegration and the interpretation of its quiet lower submeasure.

The first two proofs and reviews were read in full. Their reusable fact is
stronger than their headline deterministic-start statement. For every
$\beta>0$, one fixed row in $[\theta,1]$ has a nested sequence of stages,
uniform over all starts in a unit phase box, with a terminal time $T_*$
and $r_n=2^{-n}$, such that on $I_n=[t_n,T_*]$,

\[
 |I_n|=c_*r_n^\sigma,\qquad
 P\{ |X_t|\le C_*r_n^{1+\sigma},\ |V_t|\le C_*r_n
       \text{ for all }t\in I_n;\ \mathcal K\}
       \ge c_*r_n^\beta .                                    \tag{2}
\]

The event $\mathcal K$ keeps the complete prefix in one fixed compact.
It comes from finite-prefix stage successes and the true maximal inequality
over the whole remaining interval, not from positive probability of
infinitely many successful stages. Every stage is uniform over its entire
input box. Kinetic dilation and a fixed Galilean translation preserve the
same row bounds, increment evenness and original marks. After the endpoint
one may use the constant $\theta$ row. These are precisely the points of
HFP29 §§2–4 and HFL29's first section used below.

## 3. Inserting the focus in one genuine prepared subcohort

Take the first-tag interval $J\subset[H/8,H/4]$ and later observation strip

\[
            [H/2,3H/4].
\]

Fix $t_0$ strictly between the end of $J$ and $H/2$, and choose a
deterministic focus time $T\in(H/2,3H/4)$. Before $t_0$ use the constant
$\theta$-stable row. Thin its true original marks on the usual compact
prehistory gate to a broad first postvelocity density

\[
       c_d\theta U^{-\sigma}\psi(u)\,du,\qquad V_r=Uu,
\]

where $\psi$ is smooth, positive on some open ball and supported in the
fixed annulus. First-record retention by $p_*/p(r)$, exactly as in RPF29,
makes $r$ uniform on $J$ and $u$ independent of the whole prehistory.
This assertion depends only on the pre-$t_0$ law. Future coefficient choices
cannot change it. Select any $u_*$ where $\psi(u_*)>0$ and put $c=Uu_*$.

Choose the HFP29 normalized stage sequence with exponent $\beta>0$ to be
specified. Its normalized total duration is $T_*>0$. Set

\[
             a=((T-t_0)/T_*)^{1/\sigma}>0.
\]

On $[t_0,T)$ place its deterministic row in coordinates

\[
 \widehat t=(t-t_0)/a^\sigma,\quad
 \widehat x=(x-x_*-(t-t_0)c)/a^{1+\sigma},\quad
 \widehat v=(v-c)/a,\quad \widehat w=w/a .                         \tag{3}
\]

The spatial center $x_*$ is chosen next. This remains one deterministic
Markov coefficient in the original variables; no retained first label or
unseen initial datum is used by that coefficient. After $T$ use the
constant $\theta$ row again.

There is a positive first-cohort submass reaching the strict input box in
(3) at $t_0$, with a quiet prehistory from its own first tag. To verify this
without assuming a density of the preposition, cover its bounded range on
the first gate by finitely many balls of radius $a^{1+\sigma}/100$, and
partition $J$ into finitely many intervals of length at most

\[
       \frac{a^{1+\sigma}}{100(1+|c|)}.
\]

At least one position/time rectangle has positive first-record mass.
Restrict the smooth independent postvelocity to a sufficiently small ball
about $c$, with radius at most

\[
       \min\{a/100, a^{1+\sigma}/(100H)\}.
\]

Its conditional mass is positive. The center $x_*$ is the corresponding
position center transported from the midpoint of the chosen time interval
to $t_0$ with velocity $c$. From the tag to $t_0$, demand that the
constant stable increment remains within

\[
       b=\min\{a/100, a^{1+\sigma}/(100H)\}.
\]

That event has positive probability uniformly over durations bounded by
$H$. For completeness, split the stable driver at a sufficiently small
fixed mark radius $\zeta$. The probability of no marks above $\zeta$
over $[0,H]$ is strictly positive. Independently, the inner compensated
martingale has second moment at most $C\theta H\zeta^{2-\sigma}$;
choose $\zeta$ so the squared-supremum bound is less than $b^2/2$.
The inner event has probability at least $1/2$. Evenness removes the
truncated drift. Consequently their intersection gives the claimed positive
small-ball probability. All choices here are fixed before $n$.

The input margins above imply

\[
       |X_{t_0}-x_*|<a^{1+\sigma},\qquad |V_{t_0}-c|<a.
\]

Let $m>0$ be the resulting mass in the **normalized** original first
cohort. It may be very small and may depend on $U$, but it is independent
of every concentrating depth $n$. The proof requires no lower uniformity
in $m$.

The compact-prefix event in (2), after (3), has

\[
             \sup_{t_0\le l\le T}|V_l-c|\le C_*a.
\]

Choose $U$ so large that $C_*a+b\le\varepsilon U/4$. The true post-tag
velocity differs from $c$ by at most $b$; the initial constant-row
small-ball event and all these compact prefixes are therefore quiet relative
to that actual postvelocity. After $T$, conditional maximal control for
the constant stable continuation gives probability at least $3/4$ of
remaining within a further $\varepsilon U/4$, uniformly over the focus
endpoint states. Increasing $U$ once suffices. Thus the full-future quiet
event $G$ retains, on each focus layer, at least a fixed fraction of the
mass furnished by (2). No future event is used to alter an original generator.

## 4. Divergence in the identical actual observation

Set $\ell_n=a r_n$, $z(t)=x_*+(t-t_0)c$. The construction gives one event,
on the same first cohort and within $G$, with probability at least
$c m r_n^\beta$, on which simultaneously for every $t\in I_n^{a}$,

\[
 |X_t-z(t)|\le C\ell_n^{1+\sigma},\quad
 |V_t-c|\le C\ell_n,
 \qquad |I_n^{a}|=c a^\sigma r_n^\sigma.                         \tag{4}
\]

The fixed spatial normalization $HU$ changes only constants in the radius.
Consequently at each such $t$, the quiet spatial measure has mass at least
$cmr_n^\beta$ in a ball of radius $C_{a,H,U}r_n^{1+\sigma}$. By taking
both factors of its Riesz energy in that ball,

\[
 I_\gamma(\mu_t)\ge
      c_{a,H,U}m^2r_n^{2\beta-\gamma(1+\sigma)}.                 \tag{5}
\]

Tonelli and (4) imply

\[
 \int_{I_n^{a}}I_\gamma(\mu_t)\,dt\ge
      c_{a,H,U}m^2r_n^{\sigma+2\beta-\gamma(1+\sigma)}.           \tag{6}
\]

Because $d\ge2$ and $\gamma>d-1\ge1$, the number
$\gamma(1+\sigma)-\sigma$ is positive. Choose

\[
             0<\beta<\frac{\gamma(1+\sigma)-\sigma}{2}.
\]

HFP29 then fixes one $\theta>0$, and the exponent in (6) is negative.
The right-hand side tends to infinity. The nested intervals eventually lie
in every left neighborhood of $T$, proving the time-integrated assertion
in (1). Equation (5) at $T$ proves the terminal assertion as well.

## 5. What this does and does not close

This excludes replacing the small-order Riesz supermartingale by an
unrestricted finite-$\gamma$-energy assertion for the **whole** broad
prepared quiet submeasure. Both deterministic terminal time and ordinary
time integration fail. The defect is not a loss from forgetting the birth
time, replacing the true receiving velocity, or renormalizing a discarded
population: all these objects were retained in (3)–(6).

The construction has no common sharp classical martingale field. Its
very small selected mass could be discarded by a robust overlap argument.
Thus it leaves open a quantitatively large submeasure with controlled
energy; an estimate tied to native field cost; or a projection argument
whose singular part has small mass. It also says nothing against the
already established small-order range, because the required high contrast
depends on $\sigma,\gamma,\beta$.

**Next test.** Seek a spatial energy decomposition

\[
  \mu_t=\mu_t^{\rm good}+\mu_t^{\rm bad},\qquad
  \int_I\mu_t^{\rm bad}(\mathbb R^d)dt\le\eta,
\]

with a finite quantitative $\gamma>d-1$ energy for the good component,
where $\eta$ is small relative to the paid first-and-second-tag mass.
A mere absolute continuity theorem without a uniform modulus does not
supply this decomposition with useful parameters. The example above
shows why an estimate on the entire measure is unnecessarily strong.
