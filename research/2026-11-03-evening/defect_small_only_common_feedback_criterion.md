# Small-mark completion gives a direct common-feedback criterion

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary reduction; independent audit requested.
Abbreviation: SOC.

Finite factors and a far-tail replacement are unnecessary for CFB.
Completing only the smallest marks gives an actual approximation with
one finite-rate nonconstant remainder. The exact remaining action is
an ambiguity-weighted contrast of the two conditional rows on that
remainder. This note also obtains a polynomial compact-anchor
communication bound for the resulting common-feedback process.
The current logarithmic trace estimates do not yet pay this criterion.

## SOC1. The actual small-only completion

Let P carry an existing conservative tagged kinetic law `(I,X,V)` on
`[0,T]`, with `X'=V`, no continuous velocity martingale, zero symmetric
truncation drift, and predictable even multiplier

\[
                 \lambda\le k_t(\omega,w)\le\Lambda,
                 \qquad\nu(dw)=|w|^{-d-\sigma}dw.
                                                        \tag{SOC1}
\]

Keep its entire original path. For `0<r<1`, add independent centered
Poisson noise on `|w|<=r` with predictable intensity
`(Lambda-k_t(omega,w))nu(dw)dt`. Its independent driving measure is
read causally and not used by the old row. Denote this added small
martingale by M^r. Define

\[
 V_t^r=V_t+M_t^r,\qquad
 X_t^r=X_t+\int_0^tM_s^rds,\qquad I^r=I.          \tag{SOC2}
\]

This is an actual conservative law Q^r on the enlarged space. Its
exact compensator multiplier is

\[
 k_t^r(\omega,w)=\Lambda1_{\{|w|\le r\}}
                           +k_t(\omega,w)1_{\{|w|>r\}}.
                                                        \tag{SOC3}
\]

The original interval and evenness are unchanged. In particular,
every large original mark is kept, and there is no large-tail error
or far-tail hidden-label mixing introduced by a completion.

Conditioning only for analysis on the entire old history, M^r is a
centered Poisson martingale with deterministic conditional intensity.
This does not change the actual operational filtration or compensator.
Its bounds are

\[
 E[M_t^r\mid\mathcal G_{\rm old}]=0,\qquad
 E\sup_{t\le T}|M_t^r|^2\le C\Lambda T r^{2-\sigma}.
                                                        \tag{SOC4}
\]

Thus the actual paths converge to their old counterparts in probability
uniformly on `[0,T]`. For a common spatial test `0<=F<=1` with bounded
Hessian, binary linearity and conditional Taylor cancellation give

\[
 E_{Q^r}|F(X_T^r)-I|
   \le E_P|F(X_T)-I|+
                  C\Lambda T^3\|D_x^2F\|_\infty r^{2-\sigma}.
                                                        \tag{SOC5}
\]

The analogous full-phase C2 weak error is bounded by
`C Lambda T(1+T^2)||D_z^2F||_infty r^(2-sigma)`. For an independent
spatial Gaussian of width a, conditional expansion of its density and
its Hessian L1 bound give the TAGGED observed-law estimate

\[
 \operatorname{TV}\big(\operatorname{Law}(I,X_t^r+aG),
                         \operatorname{Law}(I,X_t+aG)\big)
                   \le C\Lambda T^3 r^{2-\sigma}a^{-2}
                   \quad(0\le t\le T).                 \tag{SOC6}
\]

Only weak tests and observed laws have this quadratic cost. A pathwise
absolute difference of test values is not assigned a quadratic bound.

## SOC2. CFB applies to an unbounded mark set of finite measure

Take the deterministic additive baseline

\[
 a_0^r(w)=\Lambda1_{\{|w|\le r\}}
                           +\lambda1_{\{|w|>r\}}.
                                                        \tag{SOC7}
\]

Then `k^r=a_0^r+b_t^r`, with

\[
 0\le b_t^r(\omega,w)\le(\Lambda-\lambda)1_{\{|w|>r\}},
 \qquad
 M_r=(\Lambda-\lambda)\nu\{|w|>r\}\le C r^{-\sigma}.
                                                        \tag{SOC8}
\]

The set `S_r={|w|>r}` is unbounded in Euclidean space but has finite
nu measure. Every step of CFB uses this finite measure, not a bounded
Euclidean support: the remainder operator has norm at most 2M_r on
bounded Borel tests, and its literal proposal construction has finitely
many proposals on each finite horizon. Unbounded proposal marks do
not cause explosion with finitely many proposals. No first moment of
their full stable tail is needed. Evenness cancels every finite
truncation drift. Therefore CFB extends verbatim to S_r.

In particular, conditional phase averaging separately within each tag
gives literal Markov mimics with exactly Q^r's one-time tagged
marginals. Their equality follows from CFB's bounded-operator Duhamel
and total-variation Gronwall proof, not an arbitrary infinite-activity
Markovization theorem. Their common-feedback arithmetic-average row
also has this explicit finite-proposal realization.

There is no finite-factor assertion for the arbitrary old mark
dependence above r. None is needed for this construction, the
common-feedback likelihood, or its first-proposal smoothing.

## SOC3. The exact action and close-anchor criterion

Let `mu_i^r(t,dz)=Q^r(I=i,Z_t^r in dz)`, `mu^r=mu_0^r+mu_1^r`,
and `pi_i^r=dmu_i^r/dmu^r`. On `|w|>r`, the tagwise phase rows are

\[
 k_i^r(t,z,w)=E[k_t(\omega,w)\mid I=i,Z_t^r=z],
                                                        \tag{SOC9}
\]

under the constructed joint law, with time/state/mark disintegration
as in CFB. On `|w|<=r` both rows are Lambda. Define

\[
 \mathcal A_r=\int_0^T\int\pi_0^r\pi_1^r
       \int_{|w|>r}|k_1^r-k_0^r|^2\nu(dw)\,\mu^r(t,dz)dt.
                                                        \tag{SOC10}
\]

This is exactly the old-population action in CFB, now on Q^r. It is
not evaluated on P or on the final common-feedback replacement without
a charge. CFB's exact Jensen-entropy formula gives

\[
 \frac{\mathcal A_r}{2\Lambda}
       \le D(Q^{r,m}\Vert Q^{r,c})
       \le\frac{\mathcal A_r}{2\lambda},          \tag{SOC11}
\]

where Q^(r,m) is the tagwise Markov mimic and Q^(r,c) the one common
feedback law from the same tagged initial laws. Their path total
variation is at most `C sqrt(A_r)`.

Assume balanced tags and let m_gamma be the initial coupling moment
from CFB18, for `0<gamma<min(1,sigma)`. Combining SOC5 with CFB19 gives

\[
 \begin{split}
 1-2E_P|F(X_T)-I|
 &\le C\Lambda T^3\|D^2F\|_\infty r^{2-\sigma}
      +C_\gamma m_\gamma[T^{-\gamma/\sigma}+r^{-\gamma}]
      +C\sqrt{\mathcal A_r}.
 \end{split}                                           \tag{SOC12}
\]

This is a direct actual-law criterion with no factor-rank constant
or far-tail parameter. The exponent bound comes from conditioning
on the first independent proposal time of the common-feedback law,
so it does not assume its bounded backward expectation is classical.

## SOC4. An explicit small-time additive common component

For compact initial anchors one can also obtain an explicit polynomial
communication constant, instead of using only the no-proposal event.
The following elementary additive lemma supplies it.

Let S_(0,s) be any deterministic additive kinetic baseline whose row
is even and between the fixed lambda and Lambda. If the initial phase
z lies in a fixed compact ball of radius L, then for all sufficiently
small `0<s<=s_*` there is a COMMON subprobability measure eta_s such
that

\[
 S_{0,s}(z,\cdot)\ge\eta_s\quad\text{for all such }z,
                    \eta_s(\mathbb R^{2d})\ge c s^{2(1+\sigma)}.
                                                        \tag{SOC13}
\]

Constants depend only on the structural parameters and L. Here is
a direct full-tail proof. Fix a large structural A, much larger than
L+1, and peel from the baseline a constant symmetric stable channel
on the annulus
`A_-/s<|w|<A_+/s`, with intensity lambda/2 times nu, where A_- and
A_+ are fixed multiples of A. Its rate is C s^sigma. Require exactly
one selected jump in each of
`[s/8,s/4]` and `[3s/4,7s/8]`, and no other selected jump before s.
The two marks each have size of order 1/s.

The independent remaining additive noise has the same structural
upper bound. Its stable maximal estimate shows, with probability at
least one half, that its velocity displacement is at most a small
fixed multiple of 1/s throughout the interval. Its integrated
position displacement is then at most the corresponding fixed small
constant. Choose s_* sufficiently small to pay this event; its
failure probability is at most `C s^(1+sigma)`.

Use the target rectangle

\[
 \mathcal D_s=
 B(\tfrac12 A e_1,\varepsilon_*)\times
                         s^{-1}B(Ae_1,\varepsilon_*),   \tag{SOC14}
\]

with fixed small epsilon_*. Its volume is `c s^(-d)`. Conditional
on the two jump times and on a remainder in the stated good event,
the endpoint equations for the selected marks are

\[
 x=x_0+s v_0+R_x+(s-t_1)w_1+(s-t_2)w_2,
 \qquad v=v_0+R_v+w_1+w_2.                       \tag{SOC15}
\]

Because the times are separated by a fixed fraction of s, this map
has Jacobian magnitude `|t_2-t_1|^d` comparable to s^d. Taking A
large enough relative to L and the remainder margins ensures that
the inverse marks for every endpoint in D_s have magnitudes between
A_-/s and A_+/s. Both are near positive multiples of e_1/s; the
selected symmetric annulus includes those marks. This uniform
containment is preserved by fixed sufficiently small target and
remainder margins.

Each mark density is at least `c s^(d+sigma)` there. The two time
intervals have product length comparable to s^2, and the no-other-
selected-jump factor is `exp(-C s^(1+sigma))`, bounded below. Dividing
by the Jacobian and averaging the good remainder gives a density
lower bound `c s^(d+2+2sigma)` on D_s, common to every allowed initial
phase. Its mass is `c s^(2+2sigma)`, proving SOC13. This argument
does not suppose a moment of the entire stable tail or delete its
receiving values; it explicitly uses two far stable marks.

## SOC5. Polynomial communication after the first proposal

Consider any common-feedback Markov law obtained from such a baseline
by a nonnegative finite-rate remainder with uniform proposal rate M.
Take a fixed horizon `T in [T_-,T_+]`, with `T_->0`, and initial
phases in the compact ball above. Condition on its first potential
proposal time. Before that time the path is exactly the additive
baseline. If M is sufficiently large, the event that the first
proposal occurs in `[1/(2M),1/M]` has structural positive probability,
and all those times lie below `min(T_-,s_*)`.

At such a time, SOC13 supplies a common phase submeasure of mass
at least `c M^(-2(1+sigma))`. Apply the same accept/reject proposal
kernel and the same future common-feedback transition to that common
measure. Its mass is preserved. Thus the two endpoint laws have
overlap at least that number. If M stays bounded, use a fixed small
baseline time before the first proposal; its no-proposal probability
is then structural and supplies a fixed positive overlap. Combining
the cases proves

\[
 \boxed{\quad
 \operatorname{TV}\big(P^c_{0,T}(z,\cdot),P^c_{0,T}(z',\cdot)\big)
       \le1-c(1+M)^{-2(1+\sigma)}
       \quad\text{for all initial }z,z'\text{ in the compact ball}.
 \quad}                                                 \tag{SOC16}
\]

Equivalently, the first-proposal identity CFB16 sends the common
baseline component at each conditional proposal time through the
same Markov kernel and integrates its positive mass. This argument
retains time as part of that mixture; it does not identify different
proposal-time states or condition a physical row on a success event.

The same bound holds for arbitrary initial probabilities supported in
that ball, since the subcomponent in SOC13 is common to ALL starting
phases. For SOC's rate `M_r<=C r^(-sigma)`, its overlap is at least

\[
                               c r^{2\sigma(1+\sigma)}.
                                                        \tag{SOC17}
\]

The lower exponent is not claimed optimal. It is an explicit
polynomial alternative to `exp(-C r^(-sigma))` from requiring no
proposals on the entire macroscopic horizon.

## SOC6. Compact-anchor closing inequality and the present rate failure

For balanced tags, any common `[0,1]` terminal test under the common
feedback has wrong-label error at least half its endpoint overlap.
Using SOC11, SOC5, and SOC17 gives the entirely actual inequality

\[
 \boxed{\quad
 E_P|F(X_T)-I|
       +C\Lambda T^3\|D^2F\|_\infty r^{2-\sigma}
       +C\sqrt{\mathcal A_r}
                     \ge c r^{2\sigma(1+\sigma)}.
 \quad}                                                 \tag{SOC18}
\]

It is valid for the compact initial laws in a fixed time range, with
all constants structural and depending on that compact set. Close
anchors give the potentially stronger SOC12; SOC18 needs no small
initial separation. Both have the same exact unpaid action A_r.

The crude current trace only gives

\[
 \mathcal A_r\le C r^{-\sigma}\mathcal R_r,\qquad
 \mathcal R_r=\int_0^T E_{Q^r}\operatorname{Var}(I\mid Z_t^r)dt.
                                                        \tag{SOC19}
\]

For a spatial Gaussian width a, data processing, SOC6 and the OWN
original GRB/UCT input give

\[
 \mathcal R_r\le C\left[\omega(\log(1/a))
                                  +r^{2-\sigma}a^{-2}\right]
                                                        \tag{SOC20}
\]

in the admitted alpha logarithmic range and on the same time interval.
This does not make A_r small. Requiring the approximation term merely
to remain bounded restricts `log(1/a)` to at most a constant multiple
of `log(1/r)`. The inherited omega then has only logarithmic decay,
which is defeated by the factor r^(-sigma), even before comparing
to the smaller positive right side of SOC18. This is a failure of
the displayed guaranteed estimate, not a lower bound for actual A_r.

AFC's divergent-action completion calibration explicitly changes the
far tail. SOC makes no such change, so that calibration does not
refute a better estimate for the small-only action. A profile-aware
bound for SOC10, or another argument avoiding its full likelihood
price, remains a concrete mathematical opportunity. Neither the
polynomial communication constant nor weak approximation alone pays it.

## Provenance and exact novelty boundary

CFB: `defect_finite_annulus_common_feedback_bridge.md`, frozen
`1117cb9c7606cb67a7e2d1c282634a66c776588b`, supplies the exact
finite-remainder Markov mimic, optimal common-row likelihood cost,
and first-proposal smoothing. MRA/BMA supply the conditional-centering
construction; SOC removes their unnecessary far completion and factor
restriction for this particular route. The two-selected-jump lower
channel is the standard finite-jump controllability mechanism, with
its small-time mass computed explicitly here for the first-proposal
application. It is not claimed as a new general heat-kernel theorem.

The unrestricted Holder target and the normalized signed-defect
obligation remain unresolved. The next action in this route is to
estimate the exact same-population action SOC10 under the full
normalized common-profile hypotheses, not to assume a uniform factor
constant or to replace A_r by an unpaid original occupation quantity.
