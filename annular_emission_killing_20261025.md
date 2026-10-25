# Bounded killing preserves the variance-to-tracking cancellation

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary interface. This note repairs the source-size
loss in `mollified_center_tracking_20261025.md`. It does not control the remaining
multiscale defect or establish projected uniform integrability.

## AEK1 — Actual law killed at its first large jump

Fix `R_*>0`. Start with an actual globally extended cutoff law, or any actual
law with the displayed stable-type compensator. Let `tau_*` be its first jump
with increment larger than `R_*`, and put

\[
 \mu_t(A)=\mathbb P(t<\tau_*,(X_t,V_t)\in A).
\]

Its killed generator is

\[
 v\partial_x+L_{\le R_*}-q(t,x,v),\qquad
 q(t,x,v)=\int_{|w|>R_*}k(t,x,v,w)|w|^{-1-\sigma}dw,
 \quad 0\le q\le Q={2\Lambda\over\sigma}R_*^{-\sigma}.
 \tag{AEK1.1}
\]

This is a subprobability killed law. Conditioning on survival does not leave
the normalized law unchanged. Any global coefficient extension is an actual
construction outside the PDE cylinder, not an assertion extending the PDE.

For bounded initial velocity, the surviving law has finite moments uniformly
in the small-jump cutoff. Symmetry and the nonpositive killing term give

\[
 \int v^2d\mu_t\le |v_0|^2+C_\sigma\Lambda R_*^{2-\sigma}t.
 \tag{AEK1.2}
\]

For fourth moments the small-jump generator gives
`L_(<=R_*)v^4=6v^2 A_2+A_4`, where
`A_ell=int_(|w|<=R_*) w^ell k(t,x,v,w)|w|^(-1-sigma)dw` for `ell=2,4`.
Both coefficients are uniformly bounded; AEK1.2 then gives a uniform fourth
moment on bounded time intervals. These bounds may be proved first with
velocity stopping and bounded tests, then by nonnegative moment localization.
Large overshoot moments are unnecessary: the killed generator uses the
pre-kill value. Also `exp(-Qt)<=||mu_t||<=1`.

## AEK2 — The exact covariance cancellation

Let `m,j,q_2` be the zeroth, first, and second velocity moments. The exact
first two equations are

\[
 \partial_t m+\partial_xj=-a_0,\qquad
 \partial_t j+\partial_xq_2=-a_1,
 \tag{AEK2.1}
\]
\[
 a_0(t,dx)=\int q(t,x,v)\mu_t(dx,dv),\qquad
 a_1(t,dx)=\int q(t,x,v)v\mu_t(dx,dv).
\]

Small-jump symmetry gives `L_(<=R_*)1=L_(<=R_*)v=0`. The moment bounds justify
the first-moment tests by localization.

Use the positive spatial smoothing of MCT1. Let
`u_delta=j_delta/m_delta`, `S_delta=q_(2,delta)/m_delta-u_delta^2`, and let
`E_delta` be posterior expectation for
`phi_delta(x-y) mu_t(dy,dv)/m_delta(t,x)`. Then

\[
 {-a_{1,\delta}+u_\delta a_{0,\delta}\over m_\delta}
 =-E_\delta[q(V-u_\delta)],
 \qquad
 |E_\delta[q(V-u_\delta)]|\le Q\sqrt{S_\delta}.
 \tag{AEK2.2}
\]

This vanishes with conditional velocity spread. Bounding the two sources
separately would lose the cancellation and create an artificial order-one
center acceleration in the `sigma<1` scaling.

The exact equations are

\[
 (\partial_t+u_\delta\partial_x)u_\delta
 =-{\partial_x(m_\delta S_\delta)\over m_\delta}
  -E_\delta[q(V-u_\delta)],
 \tag{AEK2.3}
\]
\[
 (\partial_t+V\partial_x)\log m_\delta
 =-\partial_xu_\delta+(V-u_\delta)\partial_x\log m_\delta
  -\overline q_\delta,
 \quad \overline q_\delta=E_\delta q\in[0,Q].
 \tag{AEK2.4}
\]

These formulas hold for any bounded nonnegative killing rate. Arbitrary
spatial or velocity boundary exit measures are not covered by this form.

## AEK3 — Tracking and expansion costs

The actual-path center derivative is bounded by

\[
 \left|{d\over dt}u_\delta(t,X_t)\right|
 \le {C_\phi\over\delta}
       (S_\delta+|V_t-u_\delta|\sqrt{S_\delta})
       +Q\sqrt{S_\delta}.
 \tag{AEK3.1}
\]

The pretracking-annulus count of MCT2 therefore adds at most

\[
 {C\epsilon Q\over\eta}\mathbb E\int_0^{T\wedge\tau_*}
 \mathbf1_{\{c r_{N-1}\le e_\delta\le C r_0\}}
 e_\delta^{\sigma-1}\sqrt{S_\delta(t,X_t)}dt
 \tag{AEK3.2}
\]

to MCT2.3. Here `e_delta=|V-u_delta|`; all anchors and good windows survive
the kill. The probability of a kill over a window is at most `Qh_j`. One may
absorb it in the fixed good-window probability by choosing `r_0` small. In
fact the AEB good event already forbids the large jumps when its small-jump
threshold is below `R_*`.

For MCT4, fix postjump velocity `b=V_s` and put `E=b-u_delta(t,X_t)`. The exact
extra term in the derivative of `log|E|-log m_delta` is

\[
 {E_\delta[q(V-u_\delta)]\over E}+\overline q_\delta.
 \tag{AEK3.3}
\]

If `a r<=|E|<=A r`, `S_delta<=A_0 r^2`, and the segment lasts at most
`h=epsilon r^sigma`, its absolute integrated cost is at most

\[
 Qh(1+\sqrt{A_0}/a).
 \tag{AEK3.4}
\]

It tends to zero at kinetic scales for every `0<sigma<2`. The fixed-scale
density-expansion sign in MCT4 is therefore preserved with this extra cost;
no order-one source divided by `r` remains after the covariance cancellation.

## AEK4 — Exact finite-rate renewal transfer

Suppose, as an **unproved premise**, that the actual law killed at its first
jump larger than `R_*` satisfies

\[
 \mathbb E_z\int_0^{T\wedge\tau\wedge\tau_*}
       \mathbf1_E(t_0+t,X_t)dt\le\Omega(|E|),
 \qquad\Omega(m)\longrightarrow0,
 \tag{AEK4.1}
\]

uniformly over admissible kernels, small cutoffs, starting times, and starts
`z` in the bounded kinetic receiving domain. Here `tau` is the target domain
exit. Assume the actual laws have the strong Markov restart property; more
generally it suffices that AEK4.1 holds for every conditional future law at
the stopping times used below.

Then the full law satisfies

\[
 \mathbb E_z\int_0^{T\wedge\tau}\mathbf1_E(t_0+t,X_t)dt
 \le(1+QT)\Omega(|E|).
 \tag{AEK4.2}
\]

Indeed, let `S_0=0<S_1<S_2<...` be the successive jumps larger than `R_*`.
Decompose the occupation into intervals `[S_n,S_(n+1))` before exit. On
`{S_n<T wedge tau}`, condition on the post-jump sigma-field at `S_n` and use
AEK4.1 for that start and the remaining horizon. Its receiving set is just
the appropriate time restriction/translation of `E`, of measure at most
`|E|`. Every surviving restart lies in the bounded receiving domain.
Conditional expectation bounds each interval by `Omega(|E|)`. The compensator
bound gives `E N_T<=QT`, so summing the nonnegative intervals proves AEK4.2.

This is a finite-rate renewal argument on actual paths, with no kernel
stability comparison, independence of endpoint components, or change of
measure. It is conditional only because the small-set estimate AEK4.1 is not
proved here. It preserves cutoff uniformity and the original stopping domain.

## AEK5 — Scope

This supplies actual finite-moment full-radial cutoff laws for the center
calculus while retaining their killing source. Small-jump ellipticity is
preserved on every AEB shell below `R_*`. AEK4 proves the precise conditional
renewal transfer, retaining conditional starts, jump counts and stopping
geometry. The underlying killed-law occupation premise remains open.

The material `delta^{-1}` smoothing loss and the all-scale expansion versus
compression charge remain open. This note closes only the bounded-killing
source interface. Independent review is pending.
