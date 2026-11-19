# Weighted once-paid brackets and the native two-feature source mass

Date: 2026-11-19. Author: regularisation_challenge.

Status: exact weighted extension of the coherent-target source ledger.
Independent audit requested. The history/coarse comparison remains open.

Inputs: the complete coherent-target theorem
**56f9d01231e3a51fda00c6efa620b396ecaf9e06**, its audit
**6e739f782d1de93f9a72a658926fb3c978a9e197**, and the terminal-face
refinement **4756a47cfd8b93f1f3f12bdfa210636a7d77efc6**.
All source expectations below are on the original honestly marked past.

## W1. Declared native source and coherent windows

Let 0<=g_i<=1, i=0,1, satisfy
\[
 dg_i=-c_0g_i\,dt+dA_i+dM_i,\qquad A_i(0)=0,
\]
with A_i increasing and the honest square-root lower-drift inequality.
Put A=A_0+A_1 and fix H=T+R. For each deterministic target tau,
\[
 h_i^\tau(u)=E[\sqrt{g_i(\tau)}\mid\mathcal F_u^{op},
                                      \hbox{complete clock}]
\]
is its coherent terminal martingale.

Let Q^psi be the sum of the actual squared-root bridge birth densities
over physical current times t in [0,T] and lags epsilon<=r<=R, with
weight
\[
 \psi(t)=e^{-\gamma t},\qquad\gamma>0.
\]
Equivalently it is the weighted diffusive quadratic-variation contribution
of these coherent terminal martingales. Any extra nonnegative bracket
part can be retained in an upper bound. The terminal target is tau=t+r.

For fixed tau, all included t satisfy tau-R<=t<=tau, so
\[
 \psi(t)\le e^{\gamma R}\psi(\tau).                            \tag{W1}
\]
The bracket on the included operational window is at most the bracket
on the full window from physical (tau-R)_+ through tau. Conditional
variance contraction and then averaging over the complete clock bound
that bracket by
\[
 E\sum_i|\sqrt{g_i(\tau)}
                  -\sqrt{g_i((\tau-R)_+)}|^2.
\]
The honest source-window inequality, invoked only after this averaging,
bounds the last expression by
\[
 E[A(\tau)-A((\tau-R)_+)]+2c_0R.                             \tag{W2}
\]
For tau<R one may replace R by tau in the drift term; the displayed
larger bound is convenient.

Changing variables from r to tau=t(u)+r at fixed u has Jacobian one.
W1--W2 therefore give
\[
 Q^\psi\le C e^{\gamma R}
  \int_0^H e^{-\gamma\tau}
       \{E[A(\tau)-A((\tau-R)_+)]+2c_0R\}\,d\tau.            \tag{W3}
\]

## W2. A source atom is counted at most R once

Define
\[
 K_A^\psi=E\int_0^H e^{-\gamma s}\,dA(s).
\]
Nonnegative Fubini gives exactly
\[
 \begin{aligned}
 &\int_0^H e^{-\gamma\tau}
        E[A(\tau)-A((\tau-R)_+)]\,d\tau\\
 &=E\int_0^H
     \left[\int_s^{\min(H,s+R)}e^{-\gamma\tau}\,d\tau\right]dA(s)
 \le R K_A^\psi.
 \end{aligned}                                               \tag{W4}
\]
Hence
\[
 \boxed{\displaystyle
 Q^\psi\le C e^{\gamma R}R
                   [K_A^\psi+2c_0/\gamma].}                 \tag{W5}
\]
This is a weighted once-paid estimate. No source is charged separately
at every logarithmic lag. The physical target horizon is still H=T+R,
and no source inequality is conditioned on the future clock.

## W3. Native sum bound gives a weighted source budget

Assume the actual two-feature resource
\[
 g_0(t)+g_1(t)\le1+\delta_{\rm sep}
 \quad(0\le t\le H),\qquad
 E[g_0(0)+g_1(0)]\ge1-\delta_{\rm birth}.                     \tag{W6}
\]
These are exactly the type of native ZDH sum and own-birth bounds.
No lower bound on the sum at later times is assumed.

Write G=g_0+g_1. Weighted Ito expectation gives
\[
 K_A^\psi
 =e^{-\gamma H}EG(H)-EG(0)
                  +(c_0+\gamma)\int_0^H e^{-\gamma t}EG(t)\,dt.
                                                                    \tag{W7}
\]
All signs are retained: the term gamma comes from differentiating psi.
Apply W6 to the positive terms and the initial lower bound to obtain
\[
 \boxed{\displaystyle
 K_A^\psi\le
 \delta_{\rm birth}+\delta_{\rm sep}
 +\frac{c_0}{\gamma}(1+\delta_{\rm sep})
                         (1-e^{-\gamma H}).}               \tag{W8}
\]
Indeed the endpoint upper term and the gamma part of the integral
sum to 1+delta_sep, which cancels the unit initial mass. This cancellation
is why an unconditional unweighted source estimate C c_0 H is not the
right bound for this weighted rectangle.

The source equation and W6 must hold for the same original feature pair.
If a classical-stage residual or an exit correction is present, its
actual additional source mass must first be inserted in W7; it is not
eliminated by W8.

## W4. The scale gamma=1/(2R)

Let delta=delta_birth+delta_sep, assume delta_sep is bounded structurally,
and choose
\[
 \gamma=1/(2R).
\]
Then W8 implies K_A^psi<=C(delta+c_0R), and W5 gives
\[
 \boxed{\displaystyle
 Q^\psi\le C[R\delta+c_0R^2].}                              \tag{W9}
\]
The terminal-face source error from T10 of the cited refinement satisfies
\[
 \boxed{\displaystyle
 {\cal E}_{trace}\le C R\sqrt{\delta+c_0R}.}                 \tag{W10}
\]
The same weighted rectangle retains half of its coarse face, and its
uncontrolled final age tail is at most
\[
 (M_0R/4)e^{-T/(2R)}.
\]

Consequently the precise favorable-side comparison is now of the form
\[
 \begin{aligned}
 \tfrac12\,{\cal C}^{\psi}
   +{\cal A}_{initial}+c\lambda{\cal F}^{\psi}
 \le{}&{\cal E}_{fine}
       +(M_0R/4)e^{-T/(2R)}
       +C{\cal H}^{\psi}\\
      &+C[R\delta+c_0R^2]
       +C R\sqrt{\delta+c_0R}.                              \tag{W11}
 \end{aligned}
\]
Here H^psi is the literal mirror-carrier risk-log history term.
The initial face and original-diffusion Fisher are favorable.
The native fine trace and delta limits must be taken in their declared
classical-index/native order.

The source and boundary parts in W11 are now explicit and scale-local
despite the target horizon T+R. A proof still has to compare the remaining
history term and these source errors to the same receiver-relative
coarse mass and height. Finite history cost alone does not establish the
strict inequality. No complete resolution is claimed.
