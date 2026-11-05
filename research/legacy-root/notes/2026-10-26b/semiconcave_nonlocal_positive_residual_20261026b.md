# Semiconcave approximation of nonlocal kinetic supersolutions

Status: proved auxiliary approximation lemma, awaiting independent audit. It holds at every fixed \(0<\sigma<2\). It does not supply a nonlocal occupation estimate or a weak Harnack theorem.

Provenance: parent and reviewer independently identified the whole-velocity inf-convolution requirement. The parent proposed the reverse-Fatou residual proof; this note also gives an independent stronger local \(L^1\) convergence proof using the Hessian measure.

## SNR1. Setting and conclusion

Write \(T=\partial_t+v\cdot\nabla_x\) and
\[
 \mathcal M^-_\sigma W
 =\frac{2-\sigma}{2}\int_{\mathbb R^d}
 F(\delta_w^2W)|w|^{-d-\sigma}\,dw,\qquad
 F(a)=\lambda a^+-\Lambda a^-.
\]
Here \(F\) is increasing, concave, and \(\Lambda\)-Lipschitz. Let \(W\) be bounded and continuous on a time/spatial strip with the WHOLE velocity space, and suppose it is locally Euclidean semiconcave. Assume, on an open phase region,
\[
 TW+\mathcal M^-_\sigma W\le H
 \tag{SNR1.1}
\]
in the viscosity lower-test sense, with constant \(H\). The function is retained outside the test velocity ball.

For ordinary nonnegative Euclidean mollifications \(U_\delta=W*\rho_\delta\), and every compact set \(K\) strictly inside that region,
\[
 R_\delta=(TU_\delta+\mathcal M^-_\sigma U_\delta-H)_+
 \longrightarrow0\quad\hbox{in }L^p(K),\quad 1\le p<\infty.
 \tag{SNR1.2}
\]
For sufficiently small \(\delta\), these positive residuals have a common \(L^\infty(K)\) bound. This bound depends on the semiconcavity/Lipschitz bounds and the whole-velocity bound, but can be chosen uniformly for \(\sigma\) in a compact lower-bounded interval \([\sigma_*,2)\). The convergence rate in (SNR1.2) is not asserted to be uniform in \(\sigma\) or in an arbitrary family \(W\).

The hypotheses arise from a valid whole-velocity group inf-convolution, described in SNR5.

## SNR2. Almost-everywhere interpretation and singular cusps

At an Alexandrov point of \(W\),
\[
 \delta_w^2W(z)=w^TD_v^2W(z)w+o(|w|^2).
\]
Consequently the full nonlocal integral is absolutely finite there for every fixed \(\sigma<2\): the local integrand is \(O(|w|^{2-d-\sigma})\), and boundedness handles the tail.

A quadratic expansion reduced by a small positive multiple of the full Euclidean squared distance gives a smooth lower test. Apply (SNR1.1) with this test patched into a velocity ball, then shrink the ball to zero. Both the original and patched inner integrals vanish at the Alexandrov point for fixed \(\sigma<2\). Finally let the quadratic reduction decrease to zero. Thus
\[
 TW+\mathcal M^-_\sigma W\le H
 \quad\hbox{almost everywhere on }K.
 \tag{SNR2.1}
\]

A concave cusp is not excluded. In one velocity coordinate, a bounded smooth extension of \(-|v_1|\) near \(v_1=0\) is semiconcave. At the cusp the local part of its operator equals \(-\infty\) when \(\sigma\ge1\); away from it, the divergence toward the cusp is of order \(-|v_1|^{1-\sigma}\) for \(\sigma>1\), and logarithmic for \(\sigma=1\), up to bounded contributions. These singularities are locally integrable. The cusp hyperplane has zero phase Lebesgue measure and is not an Alexandrov set of positive measure. No finite pointwise operator value at every cusp is required.

## SNR3. Reverse-Fatou proof of the residual conclusion

Fix a compact neighborhood of \(K\) large enough for velocity increments of some fixed radius \(r_0>0\). Semiconcavity gives
\[
 \delta_w^2U_\delta(z)\le C_K|w|^2,
 \qquad z\in K,\ |w|\le r_0,
 \tag{SNR3.1}
\]
uniformly for sufficiently small \(\delta\). The bounded whole-velocity values give \(|\delta_w^2U_\delta|\le4\|W\|_\infty\) for larger increments. Since \(F(a)\le\lambda a^+\), these are integrable UPPER bounds for the extremal integrands. They are not bounds on the absolute values of their negative parts.

At every point \(z\), local uniform convergence yields \(\delta_w^2U_\delta(z)\to\delta_w^2W(z)\) for each fixed increment \(w\). Reverse Fatou, using the just established integrable upper bound, gives
\[
 \limsup_{\delta\downarrow0}\mathcal M^-_\sigma U_\delta(z)
 \le\mathcal M^-_\sigma W(z).
 \tag{SNR3.2}
\]
At almost every point the right side is finite by SNR2, and \(TU_\delta\to TW\), since \(W\) is locally Lipschitz. Together with (SNR2.1), this implies \(R_\delta\to0\) almost everywhere.

The positive residual has a common upper bound: the transport derivative is bounded on \(K\), (SNR3.1) bounds the positive small-jump contribution, and boundedness bounds the positive tail. Explicitly the collision bound is at most a constant times
\[
 C_K r_0^{2-\sigma}
 +(2-\sigma)\|W\|_\infty r_0^{-\sigma}/\sigma.
 \tag{SNR3.3}
\]
This is uniform on \(\sigma\in[\sigma_*,2)\) for fixed \(r_0\). Dominated convergence proves (SNR1.2) for every finite \(p\). The proof deliberately uses only an upper bound on the integral; an absolute pointwise domination of all negative cusp terms would be false.

## SNR4. Stronger local \(L^1\) operator convergence

There is also an independent measure-theoretic proof. Local semiconcavity implies that the distributional Hessian is a finite matrix-valued measure on each compact neighborhood. For any velocity unit vector \(e\), the one-dimensional second-difference identity, interpreted distributionally, gives
\[
 \|\delta_{re}^2W\|_{L^1(K)}
 \le r^2|D^2_{ee}W|(K+[-r,r]e).
 \tag{SNR4.1}
\]
The directional total variations are bounded uniformly in \(e\) by the total variation of the Hessian matrix measure. Mollification gives the same estimate for \(U_\delta\), using one fixed slightly larger compact neighborhood. Therefore, for small \(w\),
\[
 \|\delta_w^2U_\delta-\delta_w^2W\|_{L^1(K)}
 \le C_K|w|^2.
 \tag{SNR4.2}
\]
For each fixed increment the norm on the left tends to zero by local \(L^1\) convergence on the three translated compact sets. For large increments it is bounded by \(C|K|\|W\|_\infty\). The \(\Lambda\)-Lipschitz property of \(F\), Fubini, and dominated convergence in \(w\) now imply
\[
 \mathcal M^-_\sigma U_\delta\longrightarrow
 \mathcal M^-_\sigma W\quad\hbox{in }L^1(K)
 \tag{SNR4.3}
\]
for each fixed \(\sigma<2\). This argument also proves local absolute integrability of the operator and justifies Fubini across the cusp sets. Together with \(TU_\delta\to TW\) in \(L^1(K)\) and the common upper bound, it gives the same residual conclusion. No full Hessian convergence in \(L^p\) is asserted.

## SNR5. A valid global-velocity inf-convolution

Let \(w\) be bounded, Borel and nonnegative on
\[
 (t_-,t_+)\times X\times\mathbb R^d,
\]
and continuous and a viscosity lower supersolution on a smaller open phase region. Exterior velocity continuity and an exterior equation are not assumed. On a strictly smaller time/spatial strip choose a fixed small radius \(r_*>0\) so that every left shift \(\zeta=(a,b,c)\) with \(|\zeta|\le r_*\) remains in the original strip. This choice is possible for ALL velocities because
\[
 \zeta\circ(t,x,v)=(a+t,b+x+tc,c+v)
\]
has time and spatial components independent of the target velocity. Define on the smaller strip with all velocities
\[
 w_\epsilon(z)=\inf_{|\zeta|\le r_*}
 \left[w(\zeta\circ z)+\frac{|\zeta|^2}{2\epsilon}\right].
 \tag{SNR5.1}
\]
Every minimizing sequence can be chosen with shifts of size at most \(\sqrt{2\epsilon(\|w\|_\infty+o(1))}\); these are uniformly interior allowed shifts for small \(\epsilon\). On a compact subset of the continuous equation region, all these endpoints remain in that region. Compactness of the shifts and continuity there give an actual minimizing shift at each such base point. The function is bounded, nonnegative and converges locally uniformly to \(w\) inside the continuous region. No convergence to discontinuous exterior values is claimed.

If \(\zeta_0\) minimizes at \(z_0\), the inequality
\[
 w_\epsilon(t,x,v\pm q)
 \le w(\zeta_0\circ(t,x,v\pm q))
       +|\zeta_0|^2/(2\epsilon)
 \tag{SNR5.2}
\]
holds for EVERY velocity increment \(q\), with equality at the center. A lower test for \(w_\epsilon\) is a lower test for the fixed translated function. Left invariance preserves \(T,D_v\), and monotonicity of the extremal in the exterior values gives the lower supersolution inequality for \(w_\epsilon\), with the same constant source bound. Its base point remains in the original equation region after shrinking that region by a fixed margin.

Semiconcavity holds locally throughout the smaller whole-velocity strip. Rewrite an arbitrarily close minimizing competitor as \(y=\zeta\circ z_0\), and use \(w(y)+|y\circ z^{-1}|^2/(2\epsilon)\) at nearby \(z\). The corresponding shifts remain admissible because the near-minimizers are uniformly interior. The cost has uniformly bounded first derivatives and Euclidean Hessian on compact pairs. Comparing at two nearby points gives local Lipschitz continuity; comparing at \(z_0+h,z_0-h\) and letting the optimization error vanish gives the semiconcavity bound. Thus \(w_\epsilon\) is continuous, even when the original exterior data are merely Borel, and SNR1--SNR4 apply to it. This also avoids a measurability issue for the infimum.

Restricting the minimizing endpoints to a compact VELOCITY set would generally destroy (SNR5.2) at large increments. That local-only construction is insufficient here unless an additional tail error is explicitly proved.

## SNR6. Exact remaining obstruction to a growth lemma

For each smooth \(U_\delta\), the choice
\[
 k_\delta(z,w)=
 \begin{cases}
 \lambda,&\delta_w^2U_\delta(z)\ge0,\\
 \Lambda,&\delta_w^2U_\delta(z)<0
 \end{cases}
\]
is Borel and increment-even, and realizes \(\mathcal M^-_\sigma U_\delta\). Thus the approximation supplies smooth lower supersolutions for admissible nonlocal linear operators with a positive error tending to zero in every finite \(L^p\).

To transfer a critical-density or weak Harnack estimate through this approximation one still needs a coefficient-uniform occupation bound for that \(L^p\) error, or an equivalent one-sided analytic estimate. The classical near-local Hölder theorem for two-sided bounded-source solutions does not provide such a bound. Even at fixed \(\epsilon\), the residual is uniformly bounded but need not tend to zero in \(L^\infty\).

Hence the semiconcave approximation itself is not the obstruction, including for \(\sigma\ge1\). The unresolved step is quantitative one-sided control for the admissible nonlocal processes/operators. No such control is inferred from the local diffusion theorem or from an unproved convergence of arbitrary rough nonlocal laws.

