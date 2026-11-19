# A monotone frozen-current comparison for the adverse terminal age face

Date: 2026-11-19. Author: regularisation_challenge.

Status: exact auxiliary comparison and weighted-rectangle refinement.
Independent audit requested. This reduces the crude terminal O(R) debit
to a source trace error and an exponentially weighted final tail. It does
not prove the remaining coarse/history/source strict comparison.

## T1. Physical trace, one complete clock, and unrevealed Gaussian noise

Use the same physical traces, coherent square-root features, full-phase
observer, and notation as
notes/challenge_signed_positive_brier_clock_rectangle.md,
current blob **c3019458040517ac386910ddc28939904d3f36c8**.

At physical time t the current mark has completed. For a future lag r,
undo the invertible forecast shear M_r. The actual current phase point
becomes Z_t, and the future Gaussian heat covariance becomes
\[
 b\Sigma_{t,r},\qquad
 \Sigma_{t,r}=\int_{(0,r]}E_sE_s^T\,dS_{t+s},\quad
 E_s=(-sI_d,I_d)^T.                                         \tag{T1}
\]
There is no unspent-current covariance at this physical trace.

Condition on one and the same complete clock for every r. The Gaussian
sample is unrevealed except through the noisy output. Let E_c(t,r) be
the coherent Brier risk, and let E_f(t,r) be the risk after replacing the
coherent weights
\[
 [E(\sqrt{g_i(t+r)}\mid\mathcal F_{U(t)},\hbox{clock})]^2
\]
by the literal current weights g_i(t). The underlying current measure,
including its complete-clock conditional law, is then fixed as r varies.

For 0<r<=R, the matrix difference Sigma_(t,R)-Sigma_(t,r) is positive
semidefinite pathwise. Hence the frozen output at R is a further common
Gaussian convolution of the frozen output at r. Brier risk increases
under a common observation channel, so
\[
 E_f(t,r)\le E_f(t,R).                                      \tag{T2}
\]
This is risk monotonicity, not the false Gaussian Brier Fisher
monotonicity. Invertible shear invariance is essential: the corresponding
spatial-only projection would retain a velocity current.

## T2. Honest-source trace replacement

Assume the original bounded-feature source and root-lower-drift premises
of the coherent-feature theorem:
\[
 dg_i=-c_0g_i\,dt+dA_i+dM_i,\quad0\le g_i\le1,
\]
with A=A_0+A_1 increasing, and the honest conditional lower drift for
sqrt(g_i). Define
\[
 a_R(t)=E[A(t+R)-A(t)]+2c_0R.
\]
The exact root-increment calculation gives
\[
 E\sum_i|\sqrt{g_i(t+r)}-\sqrt{g_i(t)}|^2
 \le E[A(t+r)-A(t)]+2c_0r.                                \tag{T3}
\]
First use conditional Jensen with the complete clock to compare the
coherent root to the current root, then average the clock, and only then
apply T3. Since |h^2-k^2|<=2|h-k| on [0,1], common observation contraction
and the bounded Brier first variations give
\[
 E|E_c(t,r)-E_f(t,r)|
 \le C\sqrt{E[A(t+r)-A(t)]+2c_0r}
 \le C\sqrt{a_R(t)},\qquad r\le R.                         \tag{T4}
\]
The expectation on the left includes the clock. More explicitly it is
the expected absolute difference of the two clock-conditional risks.
No source inequality conditioned on future clock information is used.

Write
\[
 C_R(t)=E E_c(t,R),\qquad
 {\cal A}_{\epsilon,R}(t)=\int_\epsilon^R E E_c(t,r)\,dr.
\]
Combining T2 and T4 twice yields
\[
 \boxed{\displaystyle
 {\cal A}_{\epsilon,R}(t)
 \le R C_R(t)+C R\sqrt{a_R(t)}.}                            \tag{T5}
\]
Thus the adverse terminal age potential is controlled by R times the
same coarse risk, plus a genuine source-window trace error. This bound is
valid at every deterministic physical t in the declared horizon.

## T3. Exact weighted rectangle

Choose a fixed rate gamma>0 and set
\[
 \psi(t)=e^{-\gamma t},\qquad 0\le t\le T.
\]
The coherent terminal target remains t+r; it is not capped or changed.
Multiplying the local positive action by psi and integrating the exact
completed-clock rectangle gives
\[
 \begin{aligned}
 &\int_0^T\psi(t)C_R(t)\,dt
   +{\cal A}_{\epsilon,R}(0)+c\lambda{\cal F}^{\psi}\\
 &\quad\le
 \int_0^T\psi(t)E E_c(t,\epsilon)\,dt
 +\psi(T){\cal A}_{\epsilon,R}(T)
 +\gamma\int_0^T\psi(t){\cal A}_{\epsilon,R}(t)\,dt\\
 &\qquad+C{\cal H}^{\psi}+C{\cal Q}^{\psi}.                  \tag{T6}
 \end{aligned}
\]
The Fisher, history and birth quantities are exactly those of the signed
rectangle with an additional weight psi(t_j) on each actual current mark.

For a direct sign check, D psi=b_0 psi' on the completed graph.
Integration by parts in u gives the extra term
-\int psi'(t){\cal A}(t)dt on the adverse side, which is the positive
gamma integral in T6. The physical clock identity is b_0du=dt.
No operational noise measure is replaced by dt.

Insert T5 in the gamma integral, retain the favorable initial face,
and assume gamma R<1. Then
\[
 \boxed{\begin{aligned}
 &(1-\gamma R)\int_0^T\psi(t)C_R(t)\,dt
    +{\cal A}_{\epsilon,R}(0)+c\lambda{\cal F}^{\psi}\\
 &\quad\le
 \int_0^T\psi(t)E E_c(t,\epsilon)\,dt
 +\frac{M_0R}{4}e^{-\gamma T}
 +C{\cal H}^{\psi}+C{\cal Q}^{\psi}
 +{\cal E}_{\rm trace},
 \end{aligned}}                                               \tag{T7}
\]
where
\[
 {\cal E}_{\rm trace}
 \le C\gamma R\int_0^T e^{-\gamma t}\sqrt{a_R(t)}\,dt.        \tag{T8}
\]
The coarse face is the same Gaussian observer and the same coherent
features as before. This is not a replacement by a new conditioned law.

## T4. Quantitative source payment of the trace error

Define the weighted actual increasing-source mass
\[
 K_A^\psi=E\int_0^{T+R}e^{-\gamma s}\,dA(s).
\]
Pathwise nonnegative Fubini gives
\[
 \begin{aligned}
 &\int_0^T e^{-\gamma t}E[A(t+R)-A(t)]\,dt\\
 &=E\int_0^{T+R}
    \left[\int_{\max(0,s-R)}^{\min(s,T)}
                   e^{-\gamma t}\,dt\right]dA(s)\\
 &\le R e^{\gamma R}K_A^\psi.                              \tag{T9}
 \end{aligned}
\]
The inner interval is interpreted as empty if its endpoints are reversed.
The drift contribution is at most 2c_0R/gamma.
Cauchy--Schwarz in T8, using int_0^T psi<=1/gamma, therefore yields
\[
 \boxed{\displaystyle
 {\cal E}_{\rm trace}
 \le C R^{3/2}
       \sqrt{\gamma e^{\gamma R}K_A^\psi+c_0}.}              \tag{T10}
\]
For example gamma=1/(2R) leaves one half of the weighted coarse face
on the favorable side and gives
\[
 {\cal E}_{\rm trace}
 \le C R\sqrt{K_A^\psi+c_0R}.                               \tag{T11}
\]
These estimates retain the true future source horizon T+R.
A pointwise-in-clock source estimate is neither used nor inferred.

The birth quantity Q^psi in T7 still requires its actual once-paid
bracket bound. It can always be bounded by the unweighted bracket theorem
because psi<=1. A sharper weighted bracket estimate, if used, must retain
its own target-window accounting. T10 does not pay that bracket twice
or silently erase it.

## T5. What improved and what remains

The crude adverse M_0R/4 face of the unweighted rectangle has been replaced
by an exponentially suppressed final tail, absorption of gamma R of the
same weighted coarse face, and the explicit source trace error T10.
This may help when the common coarse output component is rare, because
one no longer subtracts an unconditional O(R) at every prospective
coarse comparison.

It does not automatically make the right side of T7 smaller than the
receiver-height lower bound. The history risk, actual bracket, trace
source mass, and the choice of T/R must still be compared to the SAME
coarse component. Taking T large may change native source and fidelity
constants; taking gamma large is restricted by gamma R<1. Taking the
feature parameter small changes both source costs and history decay.

The exact target remains unresolved. T7 is a source-compatible terminal
face refinement, not a complete positive-face theorem.
