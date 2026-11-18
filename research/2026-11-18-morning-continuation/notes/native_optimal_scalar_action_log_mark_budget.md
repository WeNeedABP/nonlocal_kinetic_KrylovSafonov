# Optimal scalar action with a finite logarithmic mark budget

**SAP29 v1, 18 November 2026.** The following criterion acts on the actual classical function and the value of its equation at each sender. It permits completely arbitrary coefficients in directions that the equation for that function does not distinguish. It gives a necessary two-sided radial nonconcentration of the velocity second differences of any family violating the unrestricted assertion. A uniform control of that nonconcentration for arbitrary solutions remains open.

## Statement and exact projection

Keep the complete target in root `launch_message.txt` with \(\sigma=2s\) and the established classical convention. Write \(z=(x,v)\), \(q(t,z,w)=|w|^{d+\sigma}K(t,x,v,v+w)\), \(\nu(dw)=|w|^{-d-\sigma}dw\), \(U=\{0<|w|<1\}\) and \(d\ell=|w|^{-d}dw\). At a sender in the equation domain put
\[
 D(w)=f(t,x,v+w)+f(t,x,v-w)-2f(t,x,v),\qquad G(w)=|w|^{-\sigma}D(w).
\]
The function \(G\) on \(U\) belongs to \(L^1(d\ell)\cap L^2(d\ell)\) at every classical interior sender: use the local velocity Hessian on a ball about that sender, then boundedness on the remaining finite annulus. All mark integrals are Borel functions of the sender, up to the usual measurable representative for the data. The paired formula includes the factor \(1/2\).

Fix \(A\ge0\) and write \(\ell_0=\lambda/4,\ U_0=4\Lambda\). For a scalar \(a\in[\lambda/2,2\Lambda]\) define the small-mark action still to be matched by
\[
 T_a=\int_U(q-a)G\,d\ell.
\]
Equivalently, this is twice the actual kinetic derivative minus twice the source, minus the original full outer-mark action and the inner constant-\(a\) action. Set \(s=\operatorname{sign}T_a\). If \(T_a=0\), the residual is zero. Otherwise put
\[
 u(w)=(U_0-a){\bf1}_{sG(w)>0}+(a-\ell_0){\bf1}_{sG(w)<0},\qquad
 H_A(a,s)=\sup_{\substack{0\le b\le u\\\int_U b^2d\ell\le A^2}}
                       \int_U b|G|\,d\ell .
\]
The quantities \(u,b\) are zero on \(G=0\). Define the actual scalar residual
\[
 {\cal E}_A(t,z)=\tfrac12\min_{\lambda/2\le a\le2\Lambda}
                          (|T_a|-H_A(a,\operatorname{sign}T_a))_+ . \tag{1}
\]
For all original kernels and functions the following estimate holds, with finite right side whenever the displayed residual is essentially bounded:
\[
 \|f\|_{C^{\alpha_A}((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C_A\big(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}
                                     +\|{\cal E}_A\|_{L^\infty(Q)}\big). \tag{2}
\]
The exponent and constant depend only on \(d,\sigma,\lambda,\Lambda,A\). Thus a bound for \({\cal E}_A\) by a fixed multiple of the norms of the data gives the original estimate for that solution class, regardless of the original kernel's roughness.

For a direct computation, if \(A=0\) take \(b=0\). If \(\int u^2d\ell\le A^2\), take \(b=u\). In the remaining case select \(c>0\) with
\[
 b(w)=\min(u(w),c|G(w)|),\qquad \int b^2d\ell=A^2.                 \tag{3}
\]
The last integral is continuous in \(c\) on bounded ranges by \(G\in L^2\), starts at zero and tends to \(\int u^2d\ell>A^2\). The optimizer follows by maximizing \(b|G|-b^2/(2c)\) pointwise and integrating. In each case it is measurable in \((t,z,a,s,w)\), using the first \(c\) attaining the required value in (3), or equivalently a rational threshold construction. For a fixed sign the optimum value is continuous in \(a\): truncating a previous trial \(b\) to the next cap loses at most \(|a-a'|\int|G|d\ell\) and preserves feasibility. The positive residual is continuous even through \(T_a=0\), where it is bounded by \(|T_a|\). Thus the compact minimum exists and has a measurable minimizer. For example, the smallest minimizer is measurable by taking the infimum over \(a\) in each rational closed subinterval, where continuity gives this infimum from countably many tests.

Choose such an \(a=a(t,z)\). If \(H_A=0\), take no perturbation. Otherwise multiply its optimizer by \(\min(1,|T_a|/H_A)\) and give it the sign \(\operatorname{sign}(sG)\). Add it to \(a\) on \(U\) and keep the actual original \(q\) on all outer marks. The resulting total row \(q^\dagger\) is even, lies in \([\ell_0,U_0]\), and has an actual rank-one constant-in-mark baseline \(a(t,z)\), with
\[
 \operatorname*{ess\,sup}_{t,z}\int_U|q^\dagger-a(t,z)|^2 d\ell\le A^2.
\]
Its remaining paired action difference is exactly \(h^\dagger-h=\frac12 s(|T_a|-H_A)_+\), where \(h^\dagger=h+(L_q-L_{q^\dagger})f\). In particular the *same* \(f\), with all the same exterior velocities, now solves its displayed equation with \(q^\dagger,h^\dagger\). Applying the established EDH1.3 to this actual new equation proves (2). The exponent uses the fixed bounds \(\ell_0,U_0\). The optimizer is exact among all small-mark perturbations of a scalar with the given budget and range: a perturbation that has the wrong direction on a mark only reduces the desired signed action while spending squared norm, and can be set to zero there. Scaling an optimizer realizes every smaller value. No stochastic estimate for the original row is transferred to the surrogate. The same fixed-baseline calculation works for a prescribed positive bounded Hilbert-factor profile \(\bar q(t,z,w)\) in place of \(a\), using its own pointwise distance to the two range endpoints in \(u\); EDH then also depends on that profile's Hilbert norm bound.

## A criterion involving only the velocity profile

Let \(P=\int_U G_+\,d\ell,\ N=\int_U G_-\,d\ell\). For \(L\ge0\) set
\[
 {\cal T}_L(f;t,z)=\min_{\pm}\inf_{\substack{E\subset U\ {\rm even}\\\ell(E)\le L}}
                                \int_{U\setminus E}G_\pm\,d\ell .      \tag{4}
\]
This is measurable, e.g. by the decreasing rearrangement of each even \(G_\pm\) on the nonatomic logarithmic mark space (ties can be cut by radius). If \(\lambda<\Lambda\), one has pointwise
\[
 2{\cal E}_{(\Lambda-\lambda)\sqrt L}\le(\Lambda-\lambda){\cal T}_L(f;t,z).
                                                                        \tag{5}
\]
Indeed, to approximate from the positive sign, choose \(a\) to be the true \(q\)-mean weighted by \(G_-\) if \(N>0\), and any original-range scalar if \(N=0\). Set \(q^\dagger=q\) on \(E\cap\{G>0\}\) and on the outer marks and \(q^\dagger=a\) elsewhere. Its squared inner budget is at most \((\Lambda-\lambda)^2 L\). Its entire negative-sign action error cancels and its positive error is bounded by the right side of (5) for that \(E\) and sign. Interchange the signs and take infima. For \(\lambda=\Lambda\), the exact scalar residual vanishes already at \(A=0\).

Independently, if
\[
 \min(P,N)\le{\lambda\over 2\Lambda-\lambda}\max(P,N),             \tag{6}
\]
then \({\cal E}_0=0\). When \(P>N\), use the scalar \(a=(\int qG\,d\ell)/(P-N)\). The bounds \(\lambda P-\Lambda N\le\int qG\,d\ell\le\Lambda P-\lambda N\) place it between \(\lambda/2\) and \(2\Lambda\) by (6). Reverse the roles when \(N>P\). If \(P=N=0\), or if the range is constant, choose the original constant as appropriate.

Consequently any genuine failure of the unrestricted theorem, for every fixed \(L\), forces arbitrarily large values of (4) relative to \(\|f\|_\infty+\|h\|_\infty\) at senders where (6) fails. Precisely, otherwise (5) bounds the residual at the unbalanced senders also by (6), yielding (2) uniformly and contradicting failure. The positive and negative paired responses must each have a large \(\nu\)-integral *outside every* logarithmic mark set of volume \(L\) at the same sender. The exponent in the resulting obstruction is the one in (2), fixed before testing a putative failure family. This condition includes all angular structure and allows the exceptional sets and the favorable sign to vary freely with the sender.

## Calibration on smooth tests

Take a nonzero smooth \(2\pi\)-periodic function \(g\) of mean zero having both signs. In a fixed velocity dimension let \(f_n(v)=|v|^\sigma g(\log|v|)\) on the annulus \(e^{-2\pi n}<|v|<e^{-1}\), inserting smooth log-radius cutoffs of bounded width at both ends; define it to be zero near zero and at large radius. The \(f_n\) are smooth, uniformly bounded, and have \(f_n(0)=0\). At \(v=0\), \(G=2g(\log|w|)\) on the principal annulus. Its signed integral is \(O(1)\), its \(L^2(d\ell)\) norm is \(O(\sqrt n)\), and both \(P,N\) are of order \(n\). Choose \(q=\Lambda\) where \(g(\log|w|)>0\) and \(\lambda\) on its complement, with \(\lambda<\Lambda\). Every above scalar then has \(T_a\ge c n-O(1)\) whereas \(H_A\le A\|G\|_2\le C A\sqrt n\). This lower bound also persists near \(v=0\) for each fixed \(n\): the corresponding inner \(G(v,\cdot)\) is continuous in \(L^1(d\ell)\cap L^2(d\ell)\) by a fixed Hessian bound for that smooth test. The calibration concerns the scalar-baseline projection. The row in this illustration is itself deterministic in the mark and has a direct rank-one description using a different mark profile. No assertion about a uniformly bounded source for these stationary tests is used. The open issue for the full problem is a bound on actual equation responses, or another mechanism that survives the two-sided spread in (4).

Sources: EDH1--4, `research/2026-10-28-window/entropy_approximation_square_dini_holder.md`, with its independent closure reconstruction; SBR28's different one-sided common auxiliary-law selector, `research/2026-11-17-evening-continuation/notes/root_shifted_barrier_inside_wide_row_selector.md`; SRO's smooth fully rough *extremal mark selector* calibration, `research/2026-10-28-window/reset_trace_smooth_selector_radial_obstruction.md`. The scalar optimization here preserves the action of one classical field itself and does not preserve a prescribed physical path law.