# Extremal formulation, exact rescaling, and a smooth cancellation probe

These are auxiliary results, not a resolution. Status: CHECKED by the author through the calculations written below. For the pointwise integral formulas we explicitly work with bounded functions that are twice continuously differentiable in velocity locally, and differentiable under transport. This smooth subclass is enough for the probes and counterexample tests. Extending an argument to a weaker meaning of “classical” would require checking the same integral convergence; no weaker definition is assumed here.

## ER1 — Exact pointwise extremal sandwich

Put \(a=2s\), \(\rho(w)=|w|^{-d-a}\), and
\[
\delta_w^2 f(t,x,v)=f(t,x,v+w)+f(t,x,v-w)-2f(t,x,v).
\]
For each fixed interior point, the integral of \(|\delta_w^2f|\rho(w)\) is finite: the integrand is bounded by a local Hessian bound times \(|w|^{2-d-a}\) near zero, and boundedness of \(f\) handles the tail. Write \(k_z(w)=K(t,x,v,v+w)\). Increment evenness and the change of variables \(w\mapsto-w\) in each symmetrically truncated integral give
\[
L_Kf(z)=\frac12\int_{\mathbb R^d}\delta_w^2 f(z)\,k_z(w)\,dw.
\]
Define \(r_+=\max(r,0)\), \(r_-=\max(-r,0)\), and
\[
\mathcal M^+f=\frac12\int[\Lambda(\delta_w^2f)_+-\lambda(\delta_w^2f)_-]\rho(w)\,dw,
\qquad
\mathcal M^-f=\frac12\int[\lambda(\delta_w^2f)_+-\Lambda(\delta_w^2f)_-]\rho(w)\,dw.
\]
Pointwise comparison of positive and negative terms proves
\[
\mathcal M^- f\le L_Kf\le\mathcal M^+f.
\]
Consequently any smooth target solution with \(\|h\|_\infty\le H\) satisfies
\[
\mathcal M^-f-H\le Tf\le\mathcal M^+f+H,
\qquad T=\partial_t+v\cdot\nabla_x.
\tag{ER1}
\]
Where an equation or source bound is imposed only almost everywhere, the corresponding conclusion is also only almost everywhere.

### Converse realization: the sandwich is not an extra generalization

Suppose a smooth bounded \(f\) satisfies (ER1). Set \(m=\mathcal M^-f\), \(M=\mathcal M^+f\), and clamp the transport value into this interval:
\[
q=\min\{M,\max\{m,Tf\}\},\qquad h=Tf-q.
\]
Then \(|h|\le H\). If \(M>m\), define \(\theta=(q-m)/(M-m)\); otherwise let \(\theta=0\). Let
\[
b_-(z,w)=\begin{cases}\lambda,&\delta_w^2f(z)\ge0,\\\Lambda,&\delta_w^2f(z)<0,\end{cases}
\quad
b_+(z,w)=\begin{cases}\Lambda,&\delta_w^2f(z)\ge0,\\\lambda,&\delta_w^2f(z)<0.\end{cases}
\]
Set \(k_z(w)=((1-\theta)b_-+\theta b_+)\rho(w)\). These coefficients are measurable, even in \(w\), and lie between \(\lambda\) and \(\Lambda\). Linearity of the integral gives
\[
L_K f=(1-\theta)m+\theta M=q.
\]
When \(M=m\), the clamp equals this common value and the same formula holds. Thus \(Tf=L_Kf+h\) with exactly the permitted kernel and source bounds. This construction is pointwise and does not add continuity assumptions on the kernel. If necessary define the kernel arbitrarily off \(Q\), since no constraints there are needed by the target.

**Consequence.** A uniform estimate for the smooth target class is equivalent to the same estimate for bounded smooth functions satisfying (ER1). This is a checked reduction, not a proof of that estimate. A counterexample can equivalently be sought among such extremal-inequality functions, without first guessing a linear kernel.

## ER2 — Galilean translation and fractional kinetic scaling

Let \(z_0=(t_0,x_0,v_0)\) and \(r>0\). Define
\[
F(\tau,y,u)=f(t_0+r^a\tau,\ x_0+r^{1+a}y+r^a\tau v_0,\ v_0+ru).
\]
The chain rule yields
\[
(\partial_\tau+u\cdot\nabla_y)F=r^a Tf.
\]
Changing variables \(v'=v_0+ru'\) in the truncated integrals yields the transformed kernel
\[
K_r(\tau,y,u,u')=r^{d+a}K(t,x,v_0+ru,v_0+ru').
\]
It has the same ellipticity constants and increment evenness. The transformed source is \(h_r=r^a h\). Every assertion applies only where the image cylinder lies inside the original equation domain; all velocity values of \(F\) at admissible \((\tau,y)\) are available from \(D\).

If additionally replacing \(f\) by \((f-c)/A\), the source bound becomes \(r^aH/A\). Thus an oscillation iteration with amplitudes \(A=r^\beta\) can absorb the source only when \(\beta<a\), or with a separate treatment at equality.

## ER3 — Smooth kernels can have arbitrarily large transpose cancellation

Assume \(\lambda<\Lambda\), put \(a_0=(\Lambda+\lambda)/2\) and \(\varepsilon=(\Lambda-\lambda)/2\), and take
\[
a_n(v)=a_0+\varepsilon\cos(nv_1),\qquad
K_n(v,v')=a_n(v)|v'-v|^{-d-2s}.
\]
For every positive integer \(n\), this kernel satisfies all target kernel hypotheses, with exactly the same \(d,s,\lambda,\Lambda\); its coefficient is even smooth. At \(v=0\),
\[
\begin{aligned}
\int_{\mathbb R^d}[K_n(0,v')-K_n(v',0)]\,dv'
&=\varepsilon\int_{\mathbb R^d}[1-\cos(nv'_1)]|v'|^{-d-2s}\,dv'\\
&=\varepsilon n^{2s}c_{d,s},
\end{aligned}
\]
where \(c_{d,s}=\int(1-\cos w_1)|w|^{-d-2s}\,dw\) is finite and strictly positive. Near zero, \(1-\cos w_1\le |w|^2/2\); outside the unit ball it is bounded by 2. Positivity holds on a set of positive measure. The integral is absolutely convergent and its value tends to infinity with \(n\).

Therefore even restricting to smooth coefficients does not make the transpose-cancellation constant depend only on the target parameters. This specifically blocks applying a theorem whose constants depend on that cancellation bound. It neither disproves the target estimate nor rules out a different proof.

## Open load-bearing obligation

Establish a scale-invariant oscillation reduction (with controlled velocity tails) for (ER1), or construct a sequence in this exact class that violates every positive Hölder exponent for one fixed admissible parameter tuple. Neither obligation is discharged by ER1–ER3.
