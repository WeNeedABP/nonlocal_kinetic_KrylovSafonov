# A full-class annular emission budget with a measurable center

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary lemma. No uniform projected occupation estimate
or backward Holder theorem is claimed. The purpose is to retain **every small
jump shell** without differentiating a conditional velocity center or restricting
the kinetic equation to a singular projected part.

## AEB0 — Setting

Let `(X,V)` be an actual cadlag velocity semimartingale on `[0,T]`, with
`dX_t=V_t dt`. Its velocity has zero continuous martingale part and zero drift
under symmetric truncation. Its predictable jump compensator is

\[
 k_t(w)|w|^{-d-\sigma}\,dw\,dt,
 \qquad k_t(w)=k_t(-w),\quad \lambda\le k_t(w)\le\Lambda,
 \quad 0<\sigma<2.
\]

Predictable path dependence is allowed. Existence of such an actual process is
an assumption of this lemma; the repository's constructed cutoff laws are
examples whenever their full compensator has the displayed bounds. The lemma
does not create a limiting full-class process. All estimates below only use
finite annular jump counts and square-integrable truncated martingales.

Fix a deterministic Borel center `u:[0,T] x R^d -> R^d`. The process
`u(t,X_t)` is predictable because `(t,X_t)` is continuous and adapted. No
continuity, Burgers equation, or variation bound is imposed on `u`.

Choose `0<eta<=1/32`. There is

\[
 0<\epsilon=\epsilon(d,\sigma,\Lambda,\eta)\le1
\]

such that the post-jump event in AEB1 below has conditional probability at least
`3/4`. Set `r_j=4^{-j} r_0` and `h_j=epsilon r_j^sigma`, for `j=0,...,N-1`,
and suppose `h_0<T`. Only emission times in `I=[0,T-h_0]` are used.

## AEB1 — Uniform post-jump persistence

For a stopping time `s` and a scale `r`, define `G(s,t;r)` for `s<=t<=s+h`,
where `h=epsilon r^sigma`, by the two requirements

1. there is no jump of `V` of size at least `eta r/4` in `(s,t]`;
2. `sup_{s<=q<=t}|V_q-V_s|<=eta r`.

Then

\[
 \mathbb P(G(s,s+h;r)\mid\mathcal F_s)\ge 3/4
 \tag{AEB1.1}
\]

on `{s+h<=T}`. This includes stopping times which are themselves jump times;
the displayed event begins strictly after the anchor jump.

Indeed, the conditional expected number of jumps at least `a=eta r/4` over
length `h` is at most `C Lambda h a^{-sigma}`. The compensated smaller-jump
martingale has conditional terminal second moment at most
`C Lambda h a^{2-sigma}`. Symmetry makes its compensating drift zero. Conditional
Doob and a union bound therefore give

\[
 \mathbb P(G(s,s+h;r)^c\mid\mathcal F_s)
 \le C(d,\sigma)\Lambda\epsilon\eta^{-\sigma}.
 \tag{AEB1.2}
\]

Choose epsilon so the right side is at most `1/4`. This calculation requires
no moment of the large velocity jumps and no independence of future increments.

## AEB2 — Exact emitted occupation and the tracking defect

For each `j`, consider all anchor jumps `s in I` whose mark satisfies

\[
 r_j<|\Delta V_s|<2r_j
\]

and whose pre-jump state satisfies

\[
 H_j(s):=
 \mathbf1_{\{|V_{s-}-u(s,X_s)|\le\eta r_j\}}=1.
\]

Define the emitted occupation mass

\[
 E_j=\mathbb E\sum_{\substack{s\in I:\ r_j<|\Delta V_s|<2r_j}}
 H_j(s)\int_s^{s+h_j}\mathbf1_{G(s,t;r_j)}\,dt,
 \tag{AEB2.1}
\]

and its **center-tracking defect**

\[
 D_j=\mathbb E\sum_{\substack{s\in I:\ r_j<|\Delta V_s|<2r_j}}
 H_j(s)\int_s^{s+h_j}\mathbf1_{G(s,t;r_j)}
 \mathbf1_{\{|u(t,X_t)-u(s,X_s)|>\eta r_j\}}\,dt.
 \tag{AEB2.2}
\]

These are finite nonnegative quantities: the expected annular count is finite
and every anchor contributes at most `h_j`.

Put

\[
 m_j=\mathbb E\int_I
 \mathbf1_{\{|V_t-u(t,X_t)|\le\eta r_j\}}\,dt.
\]

The compensation formula and AEB1 imply

\[
 E_j\ge c_0(d,\sigma)\lambda\epsilon\,m_j,
 \qquad
 c_0={3\over4}\,|S^{d-1}|\,{1-2^{-\sigma}\over\sigma}.
 \tag{AEB2.3}
\]

For clarity about the future-dependent integrand, first enumerate the finitely
many annular jumps. At each such stopping time, conditional on its entire
post-jump sigma-field, the integral of the good indicator has conditional
expectation at least `(3/4)h_j`, since the final good event implies all the
earlier ones. Multiply by the pre-jump indicator and sum. The remaining anchor
count has a predictable integrand, so ordinary compensation applies. This
does not replace the actual future law by free flight or independent noise.

## AEB3 — The all-shell budget

The exact estimate is

\[
 \boxed{\quad
 c_0\lambda\epsilon\sum_{j=0}^{N-1}m_j
 \le T+\sum_{j=0}^{N-1}D_j.
 \quad}
 \tag{AEB3.1}
\]

To prove it, fix a sample path and an observation time `t`. An anchor `s` that
is counted in `E_j-D_j` satisfies, by the triangle inequality,

\[
 (1-3\eta)r_j<|V_t-u(t,X_t)|<(2+3\eta)r_j.
 \tag{AEB3.2}
\]

The three errors are the initial core error, post-jump velocity change, and
center change. These annuli are disjoint for successive scales with ratio
four. Thus at most one scale can contribute at this observation point.

For a fixed scale there is also at most one contributing anchor. If
`s_1<s_2<=t` were two, the second anchor has jump size greater than `r_j`,
contradicting the no-jump condition in `G(s_1,t;r_j)`. Consequently

\[
 \sum_j\sum_{\substack{s\in I:\ r_j<|\Delta V_s|<2r_j}}
 H_j(s)\mathbf1_{\{s\le t\le s+h_j\}}
 \mathbf1_{G(s,t;r_j)}
 \mathbf1_{\{|u(t,X_t)-u(s,X_s)|\le\eta r_j\}}
 \le1
\]

pointwise except for immaterial endpoint times. Integrating over `[0,T]`,
taking expectations, and using AEB2.3 proves AEB3.1.

Because `m_j` decreases with `j`, it follows in particular that

\[
 m_{N-1}\le
 {T+\sum_{j=0}^{N-1}D_j\over c_0\lambda\epsilon N}.
 \tag{AEB3.3}
\]

Thus a sublinear total tracking defect gives a logarithmic bound on occupation
near the measurable velocity graph. Uniformity in a family of laws and centers
requires the corresponding defect control to be uniform. No such control for
the arbitrary conditional mean is being assumed or claimed.

## AEB4 — Interior localization for actual killed laws

The count also has an exact stopped version. Suppose the displayed compensator
bounds and zero-drift convention hold before the exit time `tau` from
`Omega x B_R`. Choose `4r_0<R`, `delta_x>0`, and decrease `r_0` if necessary so

\[
 R h_0<\delta_x/2.
\]

Count only anchors with `s<tau`, `s<=T-h_0`,

\[
 \operatorname{dist}(X_s,\Omega^c)\ge\delta_x,
 \qquad |V_{s-}|\le R-4r_0.
 \tag{AEB4.1}
\]

The anchor mark is less than `2r_j`, hence its post-jump velocity remains in
`B_R`. In AEB1, run both martingale estimates up to the first exit as well as
the end of the proposed window. If neither of the two bad events occurs, then
on the entire proposed segment the velocity norm is at most

\[
 R-4r_0+2r_j+\eta r_j<R,
\]

and the spatial displacement is at most `R h_0<delta_x/2`. Thus exit cannot
occur on the good event. This proves the same conditional `3/4` lower bound
for the event which additionally requires survival through the window.

Repeat AEB2--3 with the interior anchor indicator in every sum and in `m_j`,
and with surviving post-jump segments in `E_j,D_j`. Exactly the same estimate
holds, with `T` on the right (or `E(T wedge tau)`). The proof never uses
coefficients outside the original killed domain and introduces no exit-error
term. The constants are independent of the number of shells and of any cutoff
in the actual construction, provided the compensator lower bound itself is
uniform. Spatial and velocity collars remain explicit in the source occupation.

## AEB5 — A concrete derivative-free positive corollary

Suppose additionally that `|u|<=U`, `r_0<=1`, and the center has a spacetime modulus

\[
 |u(t,x)-u(s,y)|\le L(|t-s|+|x-y|)^\beta,
 \qquad \sigma\beta>1.
 \tag{AEB5.1}
\]

On a segment counted in `E_j`, its initial core condition, anchor mark, and
the event `G` imply `sup_{s<=q<=t}|V_q|<=U+2+2eta<=U+3`. Consequently, for
every sufficiently small `r_j`,

\[
 |u(t,X_t)-u(s,X_s)|
 \le L(U+4)^\beta h_j^\beta
 \le\eta r_j,
 \qquad 0\le t-s\le h_j.
\]

Hence `D_j=0` for those shells and AEB3 gives a logarithmic velocity-graph
occupation modulus, with constants also depending on `U,L,beta,r_0`.
Only the counted segments were velocity-bounded in this argument. No global
bounded-velocity assertion, stopping, or discarded exit term is needed for
this full-space corollary. For an ordinary Holder modulus with `beta<=1`, the
condition `sigma beta>1` makes this a `sigma>1` result; it is an extra
center-regularity hypothesis, not a property established for conditional means.

More generally the same conclusion follows directly from the deterministic
bound `|u(t,X_t)-u(s,X_s)|<=eta r_j` on the counted post-jump segments. This
pathwise condition is the actual hypothesis used; AEB5.1 is one sufficient
regularity condition and is not attributed to the target equation.

## AEB6 — Exact remaining bridge to projected occupation

In dimension one, MI2 in `moment_interaction.md` shows that the high conditional
velocity-variance part of a projected occupation measure has an L2 bound. It
leaves the low-variance part uncontrolled. AEB3 offers a different all-scale
budget for that part: take `u(t,x)` to be its conditional mean and retain the
actual post-jump tracking defect.

The unproved obligation before this becomes useful for the target is:

Turn low conditional variance and small projected receiving volume into a
bound on the actual `D_j`, sublinear in the number of shells (or an absorption
by a strict fraction of the left side). No differentiation of the merely
measurable conditional mean is justified. AEB4 supplies the interior killed-law
localization; using it in CB/TFR still requires checking the exact chosen
source and collar geometry rather than dropping those restrictions.

The center may track a post-jump velocity by changing by order `r_j` over the
short window `epsilon r_j^sigma`. Calling this term small merely because the
window tends to zero is invalid: its comparison threshold also tends to zero.
Likewise, a single finite annulus is insufficient, as the exact example in
`kinetic_trace_obstruction.md` demonstrates. AEB3 deliberately retains the
sum over all shells and every center-change cost.

The prospective positive mechanism is that successful tracking with both jump
signs resembles local expansion of the center field in space; persistent high
projected density should then be costly. That last sentence is an IDEA, not a
proved implication of the moment equations. Arbitrary-sign heat-flux terms in
the existing moment identities remain an obstacle to such a charge.

## Inputs and scope

The exact target in `checkpoint.md` and the complete procedure in
`mathematical_research_goal.md` were read. The relevant prior sources inspected
were `moment_interaction.md`, `moment_bridge.md`, and
`kinetic_trace_obstruction.md`. AEB1--3 are direct semimartingale/counting
arguments, with no external theorem beyond compensated-jump martingale
identities, conditional Doob, and the compensation formula. Independent
whole-lemma review is pending.
