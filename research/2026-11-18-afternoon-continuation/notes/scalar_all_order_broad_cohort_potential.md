# All-order potential control after a genuine broad first mark

**BCP30 v1, 18 November 2026.** This is an auxiliary actual-law theorem,
not a resolution of the unrestricted classical Hölder problem. In every
dimension and at every fixed order `0 < sigma < 2`, a broad genuine first
velocity mark gives a uniformly finite positive spatial Riesz potential
for the **evolved** normalized cohort at every buffered later time. In
dimension one the available exponent is strictly above `d-1=0`, without
the small-order superharmonicity assumption of RPF29. In higher dimensions
the exponent obtained here need not exceed `d-1`.

Status: written proof and self-check; independent audit pending. No numerical
or formal verification is claimed.

## 1. Scope and exact inherited inputs

Fix `d >= 1`, `0 < sigma < 2`, and `0 < lambda <= Lambda`. A genuine kinetic
law has `X'=V`, zero continuous velocity martingale characteristic, zero
velocity drift under symmetric truncation, and predictable mark compensator

\[
 q_s(\omega,w)|w|^{-d-\sigma}\,dw\,ds,
 \qquad q_s(w)=q_s(-w),\qquad \lambda\le q_s\le\Lambda.
 \tag{1}
\]

It is enough that the law exists. No Markov selection, spatial coefficient
regularity, receiver symmetry, or independent additive future noise is
assumed. The compensated-jump formula for bounded smooth tests is used on
this actual law. Conditional continuations after a genuine marked history
retain (1).

The model for the barrier construction is WRC29, subsection “Dispersion
before the reference comparison,” source
`research/2026-11-18-morning-continuation/notes/root_warmed_reference_critical_exceptional_phase_volume.md`,
Git blob `955a7ed343a99226d30e4b59a594b14b0d19e28b`, matching review
`02b1f43b0d77afe69de363ab926a21b437c9b7c9`. The proof below changes its
test to an **integrable vector-valued radial test** and retains the initial
forecast factor. The first-mark normalization is the one in RPF29,
`research/2026-11-18-morning-continuation/notes/native_riesz_forecast_contraction_broad_first_cohorts.md`,
blob `3538f4c504c9e130ae1dccd9a2f1d071589565fd`. Its probability
normalization is reproduced below at arbitrary fixed order; its
small-order superharmonicity theorem is not invoked.

## 2. An integrable universal forecast barrier

Choose

\[
 d<\beta<d+\sigma,\qquad
 P(z)=(1+|z|^2)^{-\beta/2}.
 \tag{2}
\]

There are structural constants `A>0`, `0<kappa<d` such that for every even
multiplier `k` in the bounds of (1), with the physical paired normalization,

\[
 L_kP(z)+\frac A\sigma\{\kappa P(z)+z\cdot\nabla P(z)\}\le0
 \quad(z\in\mathbb R^d).
 \tag{3}
\]

Here

\[
 L_kP(z)=\frac12\int
 [P(z+w)+P(z-w)-2P(z)]k(w)|w|^{-d-\sigma}\,dw.
\]

To verify (3), first `L_kP(0)<=-c<0` uniformly in `k`: the paired
difference is nonpositive everywhere and uniformly negative on any fixed
annulus of nonzero radii. On a sufficiently small fixed ball it remains
`<=-c/2`, uniformly over the rows. Indeed the integral of the difference
of the paired increments tends uniformly to zero as the center tends to
zero; on small marks use uniformly bounded second derivatives, and on
the remaining marks use boundedness and dominated convergence.

Everywhere `L_kP<=C P`. For `R=|z|>=2`, the inner paired Hessian estimate
on `|w|<R/2` gives `C R^{-beta-sigma}`. On `R/2<=|w|<=2R`, each positive
arrival term has integral at most

\[
 C R^{-d-\sigma}\int_{|y|\le3R}P(y)\,dy
 \le C R^{-d-\sigma},
\]

because `beta>d`. The remaining far arrivals and the inner terms are
bounded by the same expression, after increasing the constant. Dividing
by `P(z)` is harmless because `beta<d+sigma`. The compact region is
handled directly by the paired test. Finally

\[
 -\frac{z\cdot\nabla P(z)}{P(z)}
       =\frac{\beta|z|^2}{1+|z|^2}
\]

has a positive lower bound outside the fixed small ball. Choose `A`
large there, provisionally requiring `kappa` to be less than half that
lower bound. Then decrease `kappa>0`, also below `d`, so that
`A kappa P/sigma` is absorbed by the negative bound on the small ball.
This establishes (3) without a restriction on `sigma` or the contrast.

Fix a deterministic terminal time `t` and a prior genuine history at time
`a<t`. Let

\[
 F_s=X_s+(t-s)V_s-y,\qquad
 R_s^\sigma=\rho^\sigma+A\int_s^t(t-l)^\sigma\,dl,
 \quad a\le s\le t,
 \tag{4}
\]

where `rho>0`, and `y` may be fixed or measurable at the initial history.
The transport of `F` cancels exactly. Its physical marks are `(t-s)w`;
after this change of variables the new multiplier remains between
`lambda,Lambda`, is even, and has the common rate factor `(t-s)^sigma`.
The bounded smooth test

\[
 R_s^{-\kappa}P(F_s/R_s)
\]

has drift equal to `(t-s)^sigma R_s^{-kappa-sigma}` times the left side
of (3), with the appropriately rescaled row. It is therefore a
nonnegative supermartingale. At the terminal time it is at least
`P(1) rho^{-kappa}` on `|X_t-y|<=rho`. Consequently

\[
 \mathbb P\{|X_t-y|\le\rho\mid\mathcal F_a\}
 \le C\Big(\frac\rho{R_a}\Big)^\kappa
       P\!\left(\frac{X_a+(t-a)V_a-y}{R_a}\right),
 \qquad
 R_a^\sigma=\rho^\sigma+\frac A{1+\sigma}(t-a)^{1+\sigma}.
 \tag{5}
\]

The same conditional statement holds when `a` is a bounded genuine
stopping time staying a fixed distance below `t`: use the deterministic
time-dependent test (4) and optional sampling. Its positive floor makes
all tests bounded, so there is no singular limiting Itô formula. The
test-center extension follows first for simple `F_a`-measurable centers
and then by continuity. In the application the centers are deterministic.

## 3. A normalized actual first-mark cohort

Take compact deterministic initial phases `|x_i|,|v_i|<=1`, and their
existing actual laws (which may have different rows). Fix a sufficiently
small structural `0<h<=1/16`. The even-row maximal estimate

\[
 \mathbb P\{\sup_{s\le h}|V_s-v_i|>a\}
       \le \min(1,C h a^{-\sigma})
 \tag{6}
\]

follows by splitting marks at `a/2`, paying the outer intensity, and
using the second moment of the compensated inner marks. Its constant
depends on the fixed tuple, including both `1/sigma` and `1/(2-sigma)`.
It holds conditionally after any genuine stopping time. Choose `h` so
the probability in (6) at `a=1` is at most `1/4`.

Let `J=[h/8,h/4]`, let `g` be a fixed bounded smooth probability density
supported on `1<|w|<2`, and let `U>=U_0` be a large scale. On prehistories
that have remained within velocity distance one of their initial value,
and before the first selected tag, thin the actual marks in `J` to the
postvelocity subintensity

\[
 b\lambda U^{-d-\sigma}g(u/U)\,du\,dr.
 \tag{7}
\]

Here `b>0` is chosen, depending on `d,sigma,g`, so (7) is below the
original physical landing density on that gate. The source velocities
are bounded by two and `U_0` can be increased as needed. This tagging
does not change the original process or impose symmetry on the selected
subchannel. In particular no evenness assertion is made for a
future-conditioned or no-tag residual law.

Let `G_i(r)` denote the predictable quiet-prehistory and no-prior-tag
indicator. Then `p_i(r)=E G_i(r)>=3/4` for almost every `r in J`: the
full quiet event from (6) implies both requirements, since a tag in
(7) would leave that velocity range. Independently keep a first tag
observed at time `r` with probability `p_*/p_i(r)`, where `p_*=1/2`.
A rejection terminates this selection experiment; it does not search
for another tag. First-point compensation gives the retained mass

\[
 m_U=p_*b\lambda |J|U^{-\sigma}.
 \tag{8}
\]

After normalization by this mass, `r` is uniform on `J` and `W=u/U`
has density `g`, independently of the joint birth time and pre-tag
history. To see the latter point, keep an arbitrary nonnegative test
of that history in the compensation formula: the entire `u` dependence
in (7) factors as `g(u/U)du`, and the subsequent acceptance factor
depends only on `r`. The post-tag continuation is the original
conditional continuation at that actual receiving phase.

For each `t in [h/2,3h/4]` put

\[
 Y_t=\frac{X_t}{hU},\qquad
 Y_t^*=\frac{X_r+(t-r)u}{hU}.
 \tag{9}
\]

Conditionally on `r` and the prehistory, `Y_t^*` has a uniformly bounded
density: the coefficient `(t-r)/h` of `W` is bounded above and below
by fixed positive constants. This statement concerns the exact birth
forecast, and does not replace the evolved `Y_t` by it.

## 4. Actual two-scale concentration and uniform Riesz energy

Let `mu_{U,t}` be the normalized actual law of `Y_t` under the retained
cohort, and set

\[
 \varepsilon_U=\frac{h^{1/\sigma}}U.
\]

Increasing `U_0` ensures `epsilon_U<=1`. There is a structural constant
such that, uniformly in `U,t,y`,

\[
 \mu_{U,t}(B_r(y))\le
 \begin{cases}
 C\varepsilon_U^{d-\kappa}r^\kappa,&0<r\le\varepsilon_U,\\
 C r^d,&\varepsilon_U\le r\le1.
 \end{cases}
 \tag{10}
\]

Apply (5) after the true first receipt, with physical terminal radius
`rho=hUr`. Its `R_r` is uniformly comparable, over birth times in `J`,
to

\[
 R=(\rho^\sigma+h^{1+\sigma})^{1/\sigma}.
\]

Before averaging the receiving velocity, the right side of (5)
contains the factor `P((X_r+(t-r)u-y_ph)/R)`. Its expectation over `u`,
conditionally on the time and prehistory, is bounded by

\[
 C\min\{1,(R/(hU))^d\},
 \tag{11}
\]

because the forecast density is bounded by `C(hU)^{-d}` and
`P` is integrable by (2). Thus

\[
 \mu_{U,t}(B_r(y))
 \le C\Big(\frac r{q_r}\Big)^\kappa\min(1,q_r^d),
 \qquad q_r=(r^\sigma+\varepsilon_U^\sigma)^{1/\sigma}.
 \tag{12}
\]

Comparing `q_r` to `max(r,epsilon_U)` proves (10). All constants here
may depend on the fixed order. In particular (10) makes no assertion
uniform as `sigma` tends to zero or two.

For every fixed `0<gamma<kappa`, layer cake gives

\[
 \sup_{U,t,y}\int |z-y|^{-\gamma}\,\mu_{U,t}(dz)\le C_\gamma.
 \tag{13}
\]

Indeed the contribution from `0<r<epsilon_U` is at most

\[
 \frac{C\gamma}{\kappa-\gamma}\varepsilon_U^{d-\gamma};
\]

the interval `epsilon_U<r<1` contributes at most
`C gamma/(d-gamma)`, and the part `r>1` is bounded by one. This proves
the assertion at the **actual terminal position**. Every positive
submeasure of `mu_{U,t}`, including one formed by a whole-future quiet
gate, retains (10) and (13) without renormalization. In particular its
Riesz self-energy is at most `C_gamma`.

The actual/ideal coupling in (9) also obeys

\[
 \mathbb P\{\sup_{r\le s\le h}|V_s-u|>\delta U\mid\mathcal F_r\}
       \le C h U^{-\sigma}\delta^{-\sigma}.
 \tag{14}
\]

On its complement `|Y_t-Y_t^*|<=delta`, simultaneously for all relevant
terminal times. Formula (14) is a genuine conditional maximal estimate;
it does not assign the original intensity to a future-gated law.

## 5. What this establishes, and what remains open

For `d=1`, (13) supplies a uniform exponent `gamma>d-1` for a genuinely
prepared broad cohort at **every** fixed order and contrast. It can
replace the small-order Riesz-superharmonic preparation when a later
scalar characteristic-projection argument needs only some positive
spatial energy. In higher dimensions the proof gives `gamma<kappa`,
and does not supply `gamma>d-1` without an additional numerical bound.

Neither (10) nor (13) proves spatial absolute continuity. At scales
below `epsilon_U`, the exponent is still `kappa`; a positive Riesz
energy exponent below one does not exclude singular scalar measures.
No common component at the same physical observation time is obtained.
The cohort mass is the actual `m_U` in (8), and an original unnormalized
native `O(alpha)` budget must not be silently divided by this small mass
without retaining `m_U^{-1}`. Consequently the all-order scalar Hölder
question remains unresolved: its remaining clock/deficit comparison
has not been discharged by (13).

The immediate next test is to combine (10) with genuine transverse
crossing currents or a retained physical-time projection estimate.
Any claim of an ordinary-time density must address the scales below
`epsilon_U` rather than passing from coarse `r^d` control to a density.
