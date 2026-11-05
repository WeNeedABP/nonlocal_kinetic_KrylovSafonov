# Uniform velocity-slab barriers for the full kernel class

Version VS1, 2026-10-23. Written and self-checked by the `proof_route` worker.
These are auxiliary estimates for the complete increment-even kernel class,
not a solution of the target Hölder problem. Put \(\sigma=2s\in(0,2)\).
No continuity in the base point or jump vector is used.

## VS1 — A one-dimensional positive power barrier

There exist \(p\in[\sigma/2,\sigma)\), \(\varepsilon=\sigma-p>0\),
and \(c>0\), depending only on \(\sigma,\lambda_1,\Lambda_1\), with the
following property. If \(k(w)=k(-w)\) and
\(\lambda_1|w|^{-1-\sigma}\leq k(w)\leq\Lambda_1|w|^{-1-\sigma}\), then,
for every \(r>0\) and \(y\in\mathbb R\),
\[
 \phi_r(y)=(r^2+y^2)^{p/2},\qquad
 \mathcal L_k\phi_r(y)
 =\frac12\int\delta_w^2\phi_r(y)k(w)dw
 \geq c(r+|y|)^{-\varepsilon}. \tag{VS1.1}
\]
The integral is well-defined: the function is smooth near the base point,
and its growth exponent \(p\) is strictly less than \(\sigma\).

Proof. Write \(q=r+|y|\), and initially allow any
\(p\in[p_0,\sigma)\), \(p_0=\sigma/2\). All constants below are uniform
in this interval, except the explicitly displayed factor \(1/(\sigma-p)\).

For \(|w|\leq q/2\), Taylor's formula and
\[
 \phi_r''(u)=p(r^2+u^2)^{p/2-2}[r^2+(p-1)u^2]
\]
give \(|\delta_w^2\phi_r(y)|\leq C_\sigma q^{p-2}|w|^2\), since
\(r+|u|\geq q/2\) on the segment in question. For \(|w|>q/2\), the
negative part is at most \(2\phi_r(y)\leq2q^p\). Consequently
\[
 \frac12\int(\delta_w^2\phi_r(y))_-k(w)dw
 \leq C_\sigma\Lambda_1 q^{p-\sigma}. \tag{VS1.2}
\]
Here \(C_\sigma\) incorporates the finite factors \(1/(2-\sigma)\) and
\(1/\sigma\), and is independent of \(r,y,p\).

Choose a fixed \(L=L_\sigma\geq4\) such that \(L^{-p_0}\leq1/4\).
For \(|w|\geq Lq\),
\[
 \delta_w^2\phi_r(y)
 \geq2(|w|-q)^p-2q^p
 \geq\tfrac12|w|^p.
\]
Indeed \((1-1/L)^p\geq(3/4)^2>1/2\) and \(L^{-p}\leq1/4\).
This tail contributes at least
\[
 \frac{\lambda_1}{2(\sigma-p)}L^{p-\sigma}q^{p-\sigma}. \tag{VS1.3}
\]
Set \(p=\sigma-\varepsilon\), where \(\varepsilon>0\) is small enough
that
\[
 \varepsilon\leq\sigma/2,\qquad
 L^{-\varepsilon}\geq1/2,\qquad
 \frac{\lambda_1}{4\varepsilon}\geq2C_\sigma\Lambda_1.
\]
Combining (VS1.2)–(VS1.3) proves (VS1.1), for example with
\(c=\lambda_1/(8\varepsilon)\). If equality choices cause concern,
decrease \(\varepsilon\) once more. The same estimates, now bounding both
signs, also give
\[
 |\mathcal L_k\phi_r(y)|\leq C(r+|y|)^{-\varepsilon}
 \leq Cr^{-\varepsilon}. \tag{VS1.4}
\]

## VS2 — Projection of the target kernels

Let \(e\in\mathbb S^{d-1}\), let \(a\in\mathbb R\), and consider
\(v\mapsto\phi_r(e\cdot v-a)\). At each admissible base point, integrate
the increment kernel along \(e^\perp\):
\[
 k_e(u)=\int_{e^\perp}K(t,x,v,v+ue+z)\,dz.
\]
For \(u\ne0\), this kernel is even in \(u\), by the change \(z\mapsto-z\)
and increment-evenness of \(K\). It satisfies
\[
 c_{d,\sigma}\lambda |u|^{-1-\sigma}
 \leq k_e(u)\leq
 c_{d,\sigma}\Lambda |u|^{-1-\sigma},
\]
where
\[
 c_{d,\sigma}=\int_{\mathbb R^{d-1}}
 (1+|z|^2)^{-(d+\sigma)/2}dz>0
\]
and \(c_{1,\sigma}=1\). All constants are independent of \(e\).
Fubini applies to the absolutely convergent second-difference representation,
and gives
\[
 \mathcal L_K[\phi_r(e\cdot v-a)]
 \geq c(r+|e\cdot v-a|)^{-\varepsilon}. \tag{VS2.1}
\]
Thus VS1 applies to the full target class, with \(p,\varepsilon,c\) depending
only on \(d,\sigma,\lambda,\Lambda\). In particular, this calculation
does not replace the target kernel by a scalar coefficient kernel.

## VS3 — Stopped velocity-slab occupation, conditional on a process

Suppose \((X_t,V_t)\) is an existing nonexplosive càdlàg kinetic process whose
velocity is a pure-jump semimartingale (its continuous martingale covariance
is zero), and whose jump compensator, up to a stopping time \(\tau\leq T\), has even
predictable density satisfying the target two-sided bounds. Its compensated
velocity drift is zero under the usual symmetric truncation. The bounds
may depend predictably on all past variables; no Markov property is needed.
Assume \(|V_0|\leq R_0\), \(|a|\leq A\), and \(0<r\leq1\). Then
\[
 \mathbb E\int_0^\tau
 \mathbf1_{\{|e\cdot V_t-a|<r\}}dt
 \leq C(d,\sigma,\lambda,\Lambda,R_0,A)
 (1+T)r^{\varepsilon}. \tag{VS3.1}
\]

For completeness, the moment and Dynkin steps are as follows. For every
\(q\in(0,\sigma)\), the smooth Lyapunov function
\(\psi_q(v)=(1+|v|^2)^{q/2}\) satisfies
\[
 |\mathcal L_K\psi_q(v)|\leq C(d,\sigma,q,\Lambda)
\]
at every admissible base point. To check this, split increments at a fixed
multiple of \(1+|v|\). On small increments use the Hessian bound
\(C(1+|v|)^{q-2}\); on large increments use
\(|\delta_w^2\psi_q(v)|\leq C(|w|^q+(1+|v|)^q)\). Both integrals are
bounded by a constant times \((1+|v|)^{q-\sigma}\leq1\).
Localization and Dynkin's formula yield
\[
 \mathbb E\psi_q(V_\tau)\leq\mathbb E\psi_q(V_0)+CT. \tag{VS3.2}
\]
Choose \(q\in(p,\sigma)\) as well. The resulting higher moment provides
uniform integrability for \(\phi_r(e\cdot V_{\tau_n}-a)\) when the process
is localized by exit times from growing velocity balls. Formula (VS1.4)
provides a uniform integrable bound for its generator. Thus the localized
Dynkin identities pass to
\[
 c\,\mathbb E\int_0^\tau
 (r+|e\cdot V_t-a|)^{-\varepsilon}dt
 \leq\mathbb E\phi_r(e\cdot V_\tau-a)
      -\phi_r(e\cdot V_0-a)
 \leq C(1+T).
\]
On the slab the integrand is at least \((2r)^{-\varepsilon}\), proving
(VS3.1). The identical estimate holds when the process is stopped on exiting
the original spatial/velocity cylinder; only the kernel before the stopping
time is used, and overshoots are covered by (VS3.2).

This statement is explicitly conditional on an existing process with the
stated compensator. It is not a construction of the martingale problem for
the full rough kernel class.

## VS4 — A bounded deterministic slab-source barrier

The power can be capped to avoid any probabilistic existence issue. Fix
\(A<\infty\), \(|a|\leq A\), and \(0<r\leq1\), and restrict base velocities
to \(|v|<1\), as in the target. Put \(Q_A=2+A\), so
\(r+|e\cdot v-a|\leq Q_A\).

Choose a sufficiently large fixed \(R\geq4(A+2)\), and let
\[
 M=(1+R^2)^{p/2},\qquad
 F_r(y)=\min\{(r^2+y^2)^{p/2},M\}.
\]
It agrees with \(\phi_r\) for \(|y|\leq R\), is bounded by \(M\), and is
smooth in a neighborhood of every base point under consideration. Any
nonsmoothness of the cap is outside the equation's velocity region and is
irrelevant to its principal value there.

At \(|y|\leq A+1\), the discarded tail obeys
\[
 0\leq\mathcal L_k(\phi_r-F_r)(y)
 \leq \frac{C\Lambda_1}{\varepsilon}R^{-\varepsilon}. \tag{VS4.1}
\]
Indeed \(\phi_r-F_r\) vanishes at the base point and for \(|y'|\leq R\).
For the remaining increments \(|w|\geq R/2\), it is bounded by
\(C|w|^p\), whose stable tail integral is
\(CR^{p-\sigma}/(\sigma-p)\). Projection proves the same estimate for
\(\mathcal L_K\) on the full target kernels.

Choose \(R\), depending only on \(d,\sigma,\lambda,\Lambda,A\), large
enough that the right side of (VS4.1) is at most
\((c/2)Q_A^{-\varepsilon}\). Then (VS2.1) implies
\[
 \mathcal L_K[F_r(e\cdot v-a)]
 \geq\frac c2(r+|e\cdot v-a|)^{-\varepsilon}
 \quad\text{for }|v|<1. \tag{VS4.2}
\]
Define the nonnegative bounded function
\[
 W_r(v)=\frac{2^{1+\varepsilon}}c\,r^{\varepsilon}
 [M-F_r(e\cdot v-a)].
\]
It has no time or spatial dependence, and therefore
\[
 \|W_r\|_\infty\leq C r^{\varepsilon},\qquad
 (\partial_t+v\cdot\nabla_x-\mathcal L_K)W_r
 \geq\mathbf1_{\{|e\cdot v-a|<r\}}
 \quad\text{throughout }Q. \tag{VS4.3}
\]
The second inequality also gives a nonnegative left side outside the slab.

Consequently, the maximum principle gives a deterministic slab-source
estimate. If a bounded classical subsolution \(u\) satisfies
\[
 (\partial_t+v\cdot\nabla_x-\mathcal L_K)u
 \leq\mathbf1_{\{|e\cdot v-a|<r\}}
\]
in a bounded kinetic cylinder contained in \(Q\), and \(u\leq0\) on its
initial and spatial boundary and at exterior velocities, then
\(u\leq W_r\leq Cr^{\varepsilon}\). For rigor one may first compare
\(u-W_r-\delta t\): at a positive interior spacetime maximum the transport
derivative is nonnegative and the jump operator is nonpositive, a contradiction.
Then let \(\delta\downarrow0\). The boundary interpretation is the usual
continuous upper trace or limsup formulation; no estimate is asserted without
the specified boundary control.

## VS5 — Oscillatory forcing in time and space

Here is a deterministic consequence relevant to projected occupation. Fix
\(\chi\in C_c^2(B_1)\), and let \(u\) be a bounded complex-valued classical
solution with zero initial and spatial boundary values and zero exterior
velocity values, in a cylinder of time length at most one contained in \(Q\),
of
\[
 (\partial_t+v\cdot\nabla_x-\mathcal L_K)u
 =e^{i(\omega t+\xi\cdot x)}\chi(v).
\]
Then
\[
 \|u\|_\infty\leq C_\chi
 (1+|\omega|+|\xi|)^{-\eta},\qquad
 \eta=\frac{\varepsilon}{1+\sigma+\varepsilon}>0. \tag{VS5.1}
\]
Here \(C_\chi\) may depend on \(\chi\) and the structural parameters, but
not on the measurable kernel or the frequencies. This is an a priori bound
for a solution with the stated boundary data, not an existence claim.

For the proof, moderate frequencies are covered by the time barrier and the
maximum principle. If \(|\omega|>2|\xi|\), use the corrector
\[
 u_0=e^{i(\omega t+\xi\cdot x)}
 \frac{\chi(v)}{i(\omega+\xi\cdot v)}.
\]
The quotient, extended by zero off the compact support of \(\chi\), has
bounded C2 norm at most \(C_\chi/|\omega|\). Its collision operator is
therefore bounded by \(C_\chi/|\omega|\). Comparing the remainder with a
constant boundary barrier and a linear time barrier gives the stronger
\(C_\chi/|\omega|\) estimate.

Otherwise \(|\omega|\leq2|\xi|\). Put \(e=\xi/|\xi|\),
\(a=-\omega/|\xi|\), so \(|a|\leq2\). Let \(\theta\) be a fixed smooth
function equal to one on \([-1,1]\), supported in \([-2,2]\), and between
zero and one. For \(0<\delta\leq1/2\), define
\[
 g(v)=\frac{\chi(v)[1-\theta((e\cdot v-a)/\delta)]}
 {i(\omega+\xi\cdot v)},\qquad
 u_0=e^{i(\omega t+\xi\cdot x)}g(v).
\]
The quotient is smoothly set to zero on the resonance. Direct differentiation
gives \(\|D_v^jg\|_\infty\leq C_\chi|\xi|^{-1}\delta^{-1-j}\) for
\(j=0,1,2\). Splitting the even-kernel second-difference integral at
\(|w|=\delta\) therefore gives
\[
 \|\mathcal L_Kg\|_\infty
 \leq C_\chi|\xi|^{-1}\delta^{-1-\sigma}. \tag{VS5.2}
\]
This is uniform in the base point: small jumps use the Hessian bound and
\(\int_{|w|\leq\delta}|w|^2\nu(dw)\asymp\delta^{2-\sigma}\), while
large jumps use the supremum bound and their rate \(C\delta^{-\sigma}\).

The remainder \(u-u_0\) has source
\(e^{i(\omega t+\xi\cdot x)}[\chi\theta+\mathcal L_Kg]\) and boundary
magnitude at most \(\|g\|_\infty\). Apply VS4 with slab width \(2\delta\),
and add the constant boundary barrier and a linear time barrier for the
second source term. Apply comparison to both signs of the real and imaginary
parts. It follows that
\[
 \|u\|_\infty\leq C_\chi
 [\delta^\varepsilon+|\xi|^{-1}\delta^{-1-\sigma}].
\]
For large \(|\xi|\), set
\(\delta=|\xi|^{-1/(1+\sigma+\varepsilon)}\), which proves (VS5.1).

Conditionally on an existing stopped kinetic process, the same corrector
calculation and VS3 give decay of the Fourier transform of its time-space
occupation projected against \(\chi(v)\), with the same exponent and with
fixed smooth time cutoffs. This observation is not needed for the
deterministic statement above. A small positive Fourier-decay exponent alone
does not prove absolute continuity, a uniform density bound, or Hölder
regularity of the original solutions.

## Scope, audit needs, and the next bridge

VS1, VS2, and VS4 are pointwise barriers for the exact full kernel class;
VS5 is their oscillatory-source consequence.
VS3 is their stopped-process consequence, conditional only on process
existence. They provide nonconcentration in a single velocity slab, not in
arbitrary small subsets of phase space. They are compatible with complicated
or concentrated adjoint densities.

An unresolved next step is to use these directional estimates together with
kinetic transport to obtain enough control of projected spatial occupation,
or a direct oscillation reduction. A generic measure-valued averaging theorem
cannot be silently substituted: weak Fourier decay or control of all velocity
slabs alone does not imply a uniformly integrable joint spacetime density.
The target Hölder estimate remains unresolved.
