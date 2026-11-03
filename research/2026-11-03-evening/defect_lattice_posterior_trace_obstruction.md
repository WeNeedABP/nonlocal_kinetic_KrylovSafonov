# Perfect common-row posterior purity does not imply a mesoscopic Gaussian trace

Date: 2026-11-03. Author: `/root/defect`.
Status: complete scoped diagnostic; independent audit requested.
Abbreviation: LPT. This concerns the moment-only hypotheses of BMK/CGL.
Its lattice row has no continuous stable lower kernel, and it is not an
admissible counterexample to the repository target.

## LPT1. One actual common kinetic law and an exact profile

Work in one velocity dimension. For `0<R<1`, let `N_+` and `N_-` be
independent Poisson processes, each of rate `R^(-2)`. Let the immutable
initial label I be an independent fair bit and set

\[
 V_t={R\over2}I+R[N_+(t)-N_-(t)],
 \qquad X_t=\int_0^tV_sds,
 \qquad X_0=0.                                        \tag{LPT1}
\]

Both colors use the SAME deterministic state-independent even row

\[
             n_R(dw)=R^{-2}(\delta_R+\delta_{-R})(dw).
                                                               \tag{LPT2}
\]

Its half-covariance is one, its fourth moment is `2R^2`, and every jump
has size R. Thus the actual law satisfies BMK's moment hypotheses with
constants independent of R. It is conservative and its velocity is a
square-integrable pure-jump martingale.

The deterministic smooth bounded profile

\[
                  c_R(v)={1-\cos(2\pi v/R)\over2}    \tag{LPT3}
\]

is unchanged by every physical jump. It has no x or t dependence.
Consequently its kinetic material derivative, its actual generator,
its source, and its actual receiving quadratic energy are all zero,
and along the two initial branches

\[
                       c_R(V_t)=I\quad\hbox{for all }t.
                                                               \tag{LPT4}
\]

The full-phase Bayes posterior is therefore exactly I: velocity modulo
R distinguishes the two cosets. Its conditional entropy is zero at
every time, and there is no loss of full-phase label information under
the common Markov evolution. This is stronger than merely assuming a
small full-phase predictor error.

## LPT2. An independent kinetic Gaussian copy erases this label

Use BMK's outgoing copy at physical time t and age epsilon:

\[
 O_t=(X_t+\epsilon V_t,V_t)+G_\epsilon,
 \quad
 \operatorname{Cov}(G_\epsilon)
 =2a\begin{pmatrix}\epsilon^3/3&\epsilon^2/2\\
                         \epsilon^2/2&\epsilon\end{pmatrix},
                                                               \tag{LPT5}
\]

where `a>0` is fixed and the Gaussian is independent of the whole path.
Conditional on the Poisson noises, changing I from zero to one shifts
the observed mean by

\[
                  d_t=({R\over2}(t+\epsilon),R/2).
                                                               \tag{LPT6}
\]

Let Q_i denote the law of this observation conditional on I=i. Its two
laws are one common noise law convolved with a Gaussian and its translate.
Convolution contracts total variation. For two Gaussians with the same
covariance C, their relative entropy is `d^T C^(-1)d/2`; Pinsker's
inequality therefore gives

\[
 \|Q_1-Q_0\|_{\rm TV}
  \le C_a\sqrt{d_t^T
   \begin{pmatrix}\epsilon^3/3&\epsilon^2/2\\
                    \epsilon^2/2&\epsilon\end{pmatrix}^{-1}d_t}
  \le C_a {R(t+\epsilon)\over\epsilon^{3/2}}.        \tag{LPT7}
\]

This uses the convention `TV(P,Q)=sup_E|P(E)-Q(E)|`. Direct inversion
gives, before the harmless fixed a factor,

\[
 d_t^T\Sigma_\epsilon^{-1}d_t
       =R^2(3t^2\epsilon^{-3}+3t\epsilon^{-2}
                                      +\epsilon^{-1}),
\]

which proves the uniform estimate on every fixed bounded physical time
interval. No local central-limit theorem or terminal density statement
for the lattice process is needed.

Choose

\[
               \epsilon_R=R^b,\qquad 0<b<2/3.        \tag{LPT8}
\]

Then epsilon tends to zero, `epsilon_R/R^2 -> infinity`, and the right
side of LPT7 tends to zero uniformly for `0<=t<=T`. This is well above
BMK's copy floor, so its uniform copied occupation power estimate is
available at the same times and ages.

If `b_R(O)=P(I=1|O_t=O)` is the TRUE posterior of this copied experiment,
its quadratic Bayes risk obeys

\[
 E\operatorname{Var}(I\mid O_t)
   ={1\over2}\int {q_0q_1\over q_0+q_1}
   \ge {1-\|Q_1-Q_0\|_{\rm TV}\over4},
 \qquad E\operatorname{Var}(I\mid O_t)\le1/4.
                                                               \tag{LPT9}
\]

The Gaussian-convolved laws have densities q_i. The lower bound follows
from `q_0q_1/(q_0+q_1)>=min(q_0,q_1)/2`. Therefore

\[
     E\operatorname{Var}(I\mid O_t)\longrightarrow1/4
                 \quad\hbox{uniformly on }[0,T].     \tag{LPT10}
\]

The same conclusion follows for the spatial marginal alone, which is a
less informative observation. Thus replacing an original profile by a
true Bayes posterior does not by itself restore a trace in the general
moment-only class.

## LPT3. Exact obstruction and exact limitations

This one common-row law has zero source, zero original profile energy,
perfect immutable-label fidelity, perfect full-phase posterior purity,
and the uniform mesoscopic Gaussian occupation estimate. Nevertheless
the very same Gaussian observation loses essentially all information
about the label. Hence no alpha-free trace estimate can be inferred
solely from those facts and a parameter tending to zero with `R^2/epsilon`.

The obstruction is the two invariant velocity lattice cosets. The full
continuous stable lower kernel of the repository target eliminates that
particular mechanism and must be used in any proposed trace theorem.
LPT supplies no continuous-kernel analogue. Its anchors are separated
by `R/2`, and the oscillatory profile is not the normalized sharp MRP
family with its exact global alpha modulus and unit anchor separation.
Nothing here refutes a trace theorem that retains those additional
premises, or the unrestricted target itself.

Sources: BMK `comm_bounded_jump_mesoscopic_krylov.md`, frozen
`dc1a06fd59d5ed3061528a43e62c3f088cdf179f`, and the prior CGL/EGR
moment-only theorem identified in
`defect_audit_bounded_jump_mesoscopic_krylov.md`. The lattice profile,
same-row posterior statement, exact Gaussian translation calculation
and loss-of-information conclusion are derived here.
