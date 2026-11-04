# A finite-core sign law reduces common-feedback fidelity to its positive core response

Date: 2026-11-04. Author: `/root/defect`.
Status: complete conditional construction and exact source gate;
independent audit requested. Abbreviation: FCS.

This combines the finite-rate common-feedback realization with the
two-sided sign control. Unlike the full TSC limit, the constructed row
has a deterministic constant small-jump core. Its new-law source is
paid except for an explicitly identified POSITIVE core response. The
common-profile Jensen bridge then rebuilds fidelity without likelihood
action or a square-root energy loss. The positive core response is not
bounded for the general normalized sharp family.

## FCS1. The actual classical-profile interface

Let `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and suppose a common
classical profile U and a common original row k obey the exact
all-source identity

\[
 TU+L_kU=h,\qquad \lambda\le k(t,z,w)\le\Lambda,
 \qquad k(t,z,w)=k(t,z,-w),                         \tag{FCS1}
\]

with actual forward transport `T=partial_t+v.grad_x`. A version of
FCS1 in an extended generator domain is sufficient only if its stated
full receiving jump formulas and the small-core response below have
been independently justified. A merely continuous limiting MRP field
does not automatically supply that interface.

Fix a finite horizon T and the common initial joint law `(I,Z_0)`, with
I binary. Assume the normalized two-anchor range estimate is available
under EVERY actual upper-stable law used below, in the form

\[
 e_0=E|U(0,Z_0)-I|\le b_\alpha,
 \qquad E\sup_{t\le T}\operatorname{dist}(U(t,Z_t),[0,1])
                         \le b_\alpha.             \tag{FCS2}
\]

The corresponding uniformly integrable envelope is retained, for
example AHB's maximal L2 overshoot estimate. On a fixed normalized
horizon AHB gives `b_alpha=C_T alpha`; its explicit ancient-horizon
version may also be used. The constants can include the fixed enlarged
stable interval below. Full receiving tails are assumed integrable in
the jump formulas, as follows from the inherited alpha-growth envelope
when `alpha<sigma`.

These assumptions are stated explicitly because the exact ancient
sharp field in MRP is continuous, whereas classical fields are
available before the compactness limit. FCS does not silently interchange
those stages or discard a true exit/source term. When only a stopped
all-source identity is known, every conclusion must retain its actual
source and stopping ledger; the conservative common-feedback comparison
below uses the displayed global finite-horizon hypotheses.

## FCS2. A literal finite-proposal sign-controlled law

Set

\[
 l=\lambda/2,\qquad u=\Lambda+\lambda/2,\qquad e_I=1-2I,
 \qquad Y=I+e_IU.
\]

For `0<r<=1`, define

\[
 a^r_I(t,z,w)=
 \begin{cases}
 l,& |w|\le r,\\
 l,& |w|>r\ \hbox{and }e_I\delta_w^2U(t,z)\ge0,\\
 u,& |w|>r\ \hbox{and }e_I\delta_w^2U(t,z)<0.
 \end{cases}                                         \tag{FCS3}
\]

This is a Borel even row in `[l,u]`. It is the deterministic additive
row l plus a nonnegative perturbation bounded by `u-l=Lambda` on
`S_r={|w|>r}`, whose nu mass is finite. Thus the additive baseline plus
a finite potential Poisson proposal clock constructs a genuine
tagwise Markov law Q^r from the prescribed initial joint law. The
proposal rate can be chosen

\[
                M_r=(u-l)\nu(S_r)=C_{d,\sigma}\Lambda r^{-\sigma}.
                                                        \tag{FCS4}
\]

The infinite first absolute moment of the finite tail measure for
some orders causes no construction problem: every proposal is one
finite mark, and only finitely many occur on a finite horizon.
Evenness cancels every changed finite-truncation first moment. All
upper-stable moment estimates apply to this literal law.

This construction needs no change-of-measure bound from the original
law, and no general theorem about Markovizing a rough infinite-activity
row. It is already a finite perturbation of an additive row.

## FCS3. Exact drift and the one adverse core term

At each source define

\[
 \begin{split}
 R_r^I(t,z)&=\frac12\int_{|w|\le r}
               (l-k(t,z,w))e_I\delta_w^2U(t,z)\nu(dw),\\
 a_r^I(t,z)&=\frac12\int_{|w|>r}
               (k(t,z,w)-a_I^r(t,z,w))e_I\delta_w^2U(t,z)\nu(dw).
 \end{split}                                           \tag{FCS5}
\]

The extreme sign choice implies

\[
         a_r^I\ge\frac\lambda4\int_{|w|>r}|\delta_w^2U|\nu(dw)
                    \ge0.                             \tag{FCS6}
\]

The exact tagged drift under Q^r is

\[
             TY+L_{a_I^r}Y=e_Ih+R_r^I-a_r^I.            \tag{FCS7}
\]

Let `b_r^I=e_Ih+R_r^I` and retain only its POSITIVE expected work:

\[
              H_r=E_{Q^r}\int_0^T(b_r^I(t,Z_t))_+dt.
                                                        \tag{FCS8}
\]

All quantities in H_r belong to Q^r, the actual newly constructed
law. There is no occupation transfer from the original law. In the
homogeneous case h=0 the response is precisely the positive part of
the small-core coefficient defect. In particular

\[
 (R_r^I)_+\le\frac{\Lambda-l}{2}
                  \int_{|w|\le r}(e_I\delta_w^2U)_-\nu(dw).
                                                        \tag{FCS9}
\]

The coefficient on the core is the same low baseline for both tags;
its adverse response is the negative tagged paired curvature there.
Neither a small quadratic jump energy nor a small wrong-color source
mean alone bounds this full singular linear core integral.

## FCS4. Bootstrap the source without presupposing its finiteness

Assume `H_r<infinity`. Localize the actual jump formula in compact
phase sets and in its two increasing drift clocks. It reads

\[
 \begin{split}
 Y_t&=Y_0+N_t+B_t-C_t,\\
 B_t&=\int_0^t(b_r^I)_+ds,\\
 C_t&=\int_0^t\{a_r^I+(b_r^I)_-\}ds.
 \end{split}                                           \tag{FCS10}
\]

At a bounded localization `tau`, martingale expectation and
`Y_tau>=-O_*`, where `O_*=sup dist(U,[0,1])`, give

\[
             E C_\tau\le E Y_0+E B_\tau+E O_*
                                    \le2b_\alpha+H_r.
                                                        \tag{FCS11}
\]

Increasing the localizations and using Fatou first proves the total
decreasing clock integrable. It also rules out explosion of that
clock before T; a compact phase localization is removed by the actual
stable maximal bound and the retained UI range envelope. Thus the
unlocalized compensated process is a true UI martingale, since its
profile is class D and both total drift clocks are integrable.

In particular the total expected absolute classical source of U on
Q^r obeys

\[
 \boxed{\quad
 D_U^r:=E_{Q^r}\int_0^T|TU+L_{a_I^r}U|(t,Z_t)dt
                \le E(B_T+C_T)\le2b_\alpha+2H_r.
 \quad}                                                 \tag{FCS12}
\]

The same argument pays the actual coarse absolute curvature:

\[
 E_{Q^r}\int_0^T\int_{|w|>r}|\delta_w^2U|\nu(dw)dt
                       \le C(b_\alpha+H_r).             \tag{FCS13}
\]

No L2 bound on H_r is used for these first-moment conclusions. The
negative part of the core defect was included in C rather than
charged as an independent absolute-error premise. This is stronger
than requiring the expected full absolute core response small.

## FCS5. Raw-profile Jensen transfer avoids a clipping-energy loss

Define the common current-phase row

\[
            \bar a_r(t,z,w)=E_{Q^r}[a_I^r(t,Z_t,w)\mid Z_t=z].
                                                        \tag{FCS14}
\]

JMT/CFB finite-perturbation uniqueness gives a literal common-feedback
law P^r with the SAME uncolored one-time marginals as Q^r and the SAME
initial joint law `(I,Z_0)`. Its row is again l plus a nonnegative
perturbation on S_r. The raw U is the same deterministic classical
profile. Therefore conditional expectation and Jensen give

\[
 E_{P^r}\int_0^T|TU+L_{\bar a_r}U|(t,Z_t)dt\le D_U^r.
                                                        \tag{FCS15}
\]

This is the raw-profile extension of JMT2. Its use is legitimate here
because FCS2 supplies a class-D range envelope under BOTH actual
upper-stable laws. A boundedness hypothesis on U itself is unnecessary:
the local martingale becomes UI after adding its integrable total
drift, and the stopped linear identity follows.

For binary I, `clip(Y)=|clip(U)-I|` and `clip(Y)<=Y+dist(U,[0,1])`.
At every bounded stopping time rho<=T under P^r, linearity consequently
gives

\[
 \begin{split}
 E_{P^r}|\operatorname{clip}U(\rho,Z_\rho)-I|
 &\le E Y_0+D_U^r+E_{P^r}O_*\\
 &\le C(b_\alpha+H_r).                              \tag{FCS16}
 \end{split}
\]

Thus neither the CFB likelihood action nor a square root of the jump
energy is needed ONCE the new-law raw source has been paid. We do
not transfer a singular clipping clock; we use the raw classical
formula and the deterministic range envelope on the new law.

## FCS6. The precise core-response criterion

Assume balanced tags, initial phases in a fixed compact set, and a
terminal time in a fixed positive interval. SOC's explicit common
component for any finite-proposal common feedback gives, with
`q=1+sigma`,

\[
 E_{P^r}|\operatorname{clip}U(T,Z_T)-I|
               \ge c(1+M_r)^{-2q}\ge c r^{2\sigma(1+\sigma)}.
                                                        \tag{FCS17}
\]

Combining the actual raw source and the actual common-feedback
communication therefore yields

\[
 \boxed{\qquad
             b_\alpha+H_r\ge c r^{2\sigma(1+\sigma)}.
 \qquad}                                                 \tag{FCS18}
\]

In particular a normalized sharp classical family would be excluded
if one could choose r=r_alpha with

\[
 \alpha+E_{Q^{r_\alpha}}\int_0^T
       (e_Ih+R_{r_\alpha}^I)_+dt
                         =o(r_\alpha^{2\sigma(1+\sigma)}).
                                                        \tag{FCS19}
\]

This is a precise alternative gate to SOC's ambiguity-weighted
likelihood action. All terms refer to one constructed law for each
r, one common profile, and its original two normalized initial tags.

For orientation only, a genuine uniform expected Hessian bound G_alpha
on all these laws would imply the elementary estimate

\[
 H_r\le E_{Q^r}\int_0^T|h|dt+C r^{2-\sigma}G_\alpha,
 \quad
 G_\alpha\ge\sup_{0<r\le1}E_{Q^r}\int_0^T
   \sup_{|\xi|\le1}\|D_v^2U(t,X_t,V_t+\xi)\|dt.       \tag{FCS20}
\]

No such uniform derivative estimate is supplied by the small-alpha
sharp modulus. In particular, taking r to zero at each fixed alpha
does not by itself pay FCS19: the communication lower bound also
vanishes with r, and the alpha term must remain smaller than it.

## Scope and frozen inputs

- JMT `defect_common_profile_jensen_markov_transfer.md`,
  `553d843f0da9aafcdd8c0a2389284d19cfec899f`.
- SOC `defect_small_only_common_feedback_criterion.md`,
  `c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`; root independent audit
  `7f21edc3a846b1b11a4a3427b11f7de0691fcae9`.
- TSC `../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
  and AHB `../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  the latter frozen `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- EBN `counter_extremal_baseline_negative_curvature.md`,
  `0874f4d23bef6391f1e64b4200b2ca564a5a7ff8`, supplies the inherited
  extreme-row algebra and its original full-core law scope.

The full TSC law pays absolute curvature on its OWN law but retains a
possibly rough state/history-dependent row at arbitrarily small marks.
FCS pays the finite-remainder Markov interface by inserting a constant
core, and displays exactly the resulting positive core debt. It does
not insert the full TSC budget into Q^r, assume classicality of the
continuous MRP limit, or establish FCS19. The unrestricted target
remains unresolved.
