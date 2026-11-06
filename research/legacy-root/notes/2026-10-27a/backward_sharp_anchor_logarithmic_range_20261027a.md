# Bounded backward anchors and a sharp logarithmic clipping range

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary refinement, author checked; review requested.
Inputs: WCR in `weighted_extrema_backward_range_20261027a.md`, WCE/STF,
and the clipping calculation in SAC
`sharp_anchor_clipping_first_jump_overlap_20261027a.md`.

WCR gives an O(alpha) power-q exterior allowance on a fixed backward
strip. The SAME-TIME sharp modulus improves that allowance to the
excess of a power alpha. This establishes the logarithmic range debit
used conditionally in PSV. It does not quantify TVA's proposal rate.

## BSL1. Uniform confinement of both phase anchors on a backward strip

Use WCE with zero lag and the STF sharp same-time seminorm one. Fix
`0<alpha<=alpha_0<q<min(1,sigma)`. Let M, h(t), ell(t), psi_+, psi_-
and the maximizing time `t_hat` be exactly those of WCR. Put

\[
 J_T=[\widehat t-T,\widehat t]
\]

for any fixed finite T. All constants below may depend on T and the
structural parameters, but not on the profile or alpha. WCR gives

\[
 |h(t)-\widehat h|+|\ell(t)-\widehat\ell|\le C_T\alpha,
 \qquad D(t):=h(t)-\ell(t)\ge1-C_T\alpha.                    \tag{BSL1.1}
\]

At each t choose attained phase extrema `(x_+(t),v_+(t))` and
`(x_-(t),v_-(t))` from WCR1. No measurable selection in t is needed
for the pointwise bounds. Write

\[
 P_t=\psi_+(t,x_+,v_+)+\psi_-(t,x_-,v_-)\ge0,
 \quad r_t=\rho_0((x_+,v_+),(x_-,v_-)).
\]

Their exact gap identity and sharp same-time comparison give, for
sufficiently small alpha,

\[
 1-C_T\alpha+\alpha P_t
 \le D(t)+\alpha P_t
 ={u(t,x_+,v_+)-u(t,x_-,v_-)\over M}
 \le r_t^\alpha.                                           \tag{BSL1.2}
\]

The last step uses M>=1 and positivity of the displayed gap. On this
bounded time strip, characteristic confinement implies

\[
 |x_\pm|+|v_\pm|\le C_T(1+P_t)^{1/q},\qquad
                  r_t\le C_T(1+P_t)^{1/q}.                 \tag{BSL1.3}
\]

If r_t<1, (BSL1.2) already gives P_t<=C_T. Otherwise the elementary
power-excess inequality gives

\[
 P_t\le C_T+{r_t^\alpha-1\over\alpha}
      \le C_T+C_T(1+P_t)^{\alpha_0/q}\log(2+P_t).            \tag{BSL1.4}
\]

This is a uniform bound, because `theta=alpha_0/q<1`. Explicitly,
`log(2+P)<=C_theta(1+P)^((1-theta)/2)`, so the last term is bounded
by `C(1+P)^((1+theta)/2)`, with exponent strictly below one. Moving
half of P to the left beyond a fixed structural threshold yields

\[
                P_t+|x_+(t)|+|x_-(t)|+|v_+(t)|+|v_-(t)|
                                                    \le C_T.             \tag{BSL1.5}
\]

Thus both high and low phase anchors remain in one structural compact
throughout the backward strip, not merely separately compact for each
profile. The cancellation of the constant one in (BSL1.2) is essential.

## BSL2. The receiving range has power-alpha excess

Use WCR's fixed normalization

\[
 \Gamma=M(\widehat h-\widehat\ell)\in[1,1+C\alpha],\qquad
                  f={u-M\widehat\ell\over\Gamma}.
\]

Equations (BSL1.1) and (BSL1.5), together with the exact defining values
of the extrema, give

\[
 |f(t,x_-(t),v_-(t))|\le C_T\alpha,
 \qquad |f(t,x_+(t),v_+(t))-1|\le C_T\alpha.                 \tag{BSL2.1}
\]

The same-time seminorm of f is at most `1/Gamma<=1`. Comparing an
arbitrary phase point first with the low anchor and then with the
high anchor yields

\[
 1-C_T\alpha-\mathcal R(x,v)^\alpha
        \le f(t,x,v)\le C_T\alpha+\mathcal R(x,v)^\alpha,
                      \qquad t\in J_T,                     \tag{BSL2.2}
\]

where one may take

\[
 \mathcal R(x,v)=C_T(1+|x|^{1/(1+\sigma)}+|v|)\ge1.
\]

Equivalently, the departures from [0,1] are bounded by
`C_T alpha + (mathcal R^alpha-1)`. No sharp modulus in time is used.
The anchors are permitted to move with t, since this comparison uses
only one time slice at a time.

## BSL3. Sharp tail clipping on a fixed spatial patch

Fix a bounded spatial patch X and enlarge C_X so that
`mathcal R(x,a)<=C_X(1+|a|)` for x in a neighborhood of X. For R>=1
put

\[
 B_R=C_T\alpha+(4C_XR)^\alpha,\qquad
                    f_R=\max\{1-B_R,\min(B_R,f)\}.          \tag{BSL3.1}
\]

This clipping is inactive throughout the equation patch and for all
receiving velocities `|a|<=2R`. The pointwise change is bounded by

\[
 |f_R(t,x,a)-f(t,x,a)|
 \le\big[(C_X(1+|a|))^\alpha-(4C_XR)^\alpha\big]_+.          \tag{BSL3.2}
\]

Thus altered receivers have `|a|>3R`. At base velocities `|v|<=R`,
they require increments of size greater than 2R. Use

\[
                    (r^\alpha-1)_+
            \le\alpha r^{\alpha_0}(\log r)_+
\]

and scale the exterior integral by R, exactly as in SAC1. Since
`alpha_0<sigma`,

\[
 \sup_{t\in J_T,\ x\in X,\ |v|\le R}
 \int |f_R(t,x,v+j)-f(t,x,v+j)|\,|j|^{-d-\sigma}\,dj
                           \le C_{T,X}\alpha R^{\alpha-\sigma}.          \tag{BSL3.3}
\]

Both viscosity extremals are Lipschitz in their exterior centered
increments. Clipping is locally inactive at every equation base point,
so the transport and local test are unchanged. The clipped function
therefore satisfies the two-sided sandwich on this patch with source

\[
                         H_R=C_{T,X}\alpha R^{\alpha-\sigma}.             \tag{BSL3.4}
\]

Normalize the common interval to [0,1]:

\[
             g_R={f_R-(1-B_R)\over 2B_R-1}.
\]

When `alpha log(4C_XR)<=c` for one fixed small c, its range debit and
the loss of a bounded-anchor gap one are at most

\[
                    C_{T,X}\alpha[1+\log(4C_XR)].             \tag{BSL3.5}
\]

The source is divided by `2B_R-1>=1` and hence does not increase.
The same estimate applies to the averaged pure fibres used by CSO,
with their existing O(alpha) error added. A single TVA/TRC approximation
of g_R then gives the established bounded classical interface with
this sharper range debit, still without a proposal-rate estimate.

## BSL4. Scope and quantitative consequence

The argument is BACKWARD from the weighted maximizing time. WCR's
forward inequalities give an upper/lower range but not the lower gap
bound (BSL1.1), so uniformly bounded high/low anchors at later times
have not been proved here. For the actual process application, move
the two starting fibres to a common time strictly before t_hat.
More precisely, for each fixed profile, continuity on the two compact
annular receiving fibres lets one choose h_alpha>0 so that moving their
time to t_hat-h_alpha changes each averaged value by at most alpha.
The same bounded spatial pair and receiving law can therefore be
retained with the existing O(alpha) deficits. Choose TVA's future
approximation margin smaller than h_alpha/2. Then the entire needed
backward cylinder and its approximation margin lie in the strip
covered by this result. No uniform lower bound on h_alpha is asserted;
this choice may worsen the already unquantified approximation rate.
No future extension through the ancient cap is used.

For PSV's short ballistic coupling, the spatial patch is fixed and the
required velocity radius is of order 1+N. If a joint approximation with
rate N can be obtained SELF-CONSISTENTLY on that equation region, this
note justifies the logarithmic-debit version of its sufficient criterion:

\[
       \alpha\log(2+N)(1+N)^{d+2\sigma+2}\longrightarrow0.
\]

The source in (BSL3.4) is smaller under that condition. Establishing
the effective-rate premise remains a separate unresolved obligation.
The refinement does not itself choose the approximation scale or prove
the original uniform Holder estimate.
