# Counterexample probes and exact scaling restrictions

Status: no counterexample to the requested existence of some positive Hölder exponent has been obtained. The results below are elementary written calculations, self-checked by the counterexample-probe worker. They neither establish nor refute the full target.

## CP1 — A necessary upper bound on any possible Euclidean exponent

**CHECKED (written calculation).** For every fixed admissible \(d,s,\lambda,\Lambda\), an estimate of the target form is impossible with any \(\alpha>2s/(1+2s)\). This only excludes large exponents; the target allows smaller exponents.

Choose \(\phi,\psi\in C_c^\infty(\mathbb R^d)\), with \(\phi(0)=0\), \(\phi(e_1)=1\), \(\psi(0)=1\), and \(\operatorname{supp}\psi\subset B_2\). For \(0<\varepsilon<1/4\), write
\[
\delta=\varepsilon^{1/(1+2s)},\qquad A=\delta^{2s},
\qquad f_\varepsilon(t,x,v)=A\phi(x/\varepsilon)\psi(v/\delta).
\]
Use the fixed kernel
\[
K(t,x,v,v')=\lambda |v'-v|^{-d-2s}.
\]
It satisfies every target kernel assumption, for every permitted \(\Lambda\geq\lambda\). The functions \(f_\varepsilon\) are smooth and bounded on \(D\), including all velocities, and independent of time. Define \(h_\varepsilon=v\cdot\nabla_x f_\varepsilon-Lf_\varepsilon\); then they are classical solutions with this forcing.

Let
\[
L_0\psi(y)=\operatorname{P.V.}\int_{\mathbb R^d}
[\psi(y+w)-\psi(y)]|w|^{-d-2s}\,dw.
\]
Its uniform boundedness follows directly from evenness: on \(|w|<1\), the centered second difference is bounded by \(\|D^2\psi\|_\infty |w|^2\), and on \(|w|\geq1\), it is bounded by \(4\|\psi\|_\infty\). Both radial integrals are finite because \(0<s<1\).

Changing variables in the absolutely convergent second-difference representation gives
\[
Lf_\varepsilon(t,x,v)=\lambda A\delta^{-2s}
\phi(x/\varepsilon)L_0\psi(v/\delta)
=\lambda\phi(x/\varepsilon)L_0\psi(v/\delta).
\]
Also
\[
v\cdot\nabla_x f_\varepsilon
=\frac{A\delta}{\varepsilon}\,
(v/\delta)\cdot\nabla\phi(x/\varepsilon)\psi(v/\delta).
\]
Here \(A\delta/\varepsilon=1\), and \(y\psi(y)\) is bounded. Consequently
\[
\|f_\varepsilon\|_{L^\infty(D)}\leq \|\phi\|_\infty\|\psi\|_\infty,\qquad
\|h_\varepsilon\|_{L^\infty(Q)}\leq
\|\nabla\phi\|_\infty\sup_y|y\psi(y)|
+\lambda\|\phi\|_\infty\|L_0\psi\|_\infty,
\]
uniformly in \(\varepsilon\).

At \(t=3/4\), \(v=0\), and \(x=0,\varepsilon e_1\), both points lie in the target interior and their function-value difference equals \(A\). Therefore
\[
[f_\varepsilon]_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
\geq \frac{A}{\varepsilon^\alpha}
=\varepsilon^{2s/(1+2s)-\alpha}.
\]
This tends to infinity exactly when \(\alpha>2s/(1+2s)\), proving the claim.

**Meaning for further work.** A proposed Euclidean exponent larger than this is falsified even for a constant isotropic kernel. A proof with smaller exponent survives this test.

## CP2 — Why freely transported spatial plane waves fail as counterexamples

**CHECKED (written calculation).** For the same constant kernel, define the positive finite constant
\[
c_{d,s,\lambda}=\lambda\int_{\mathbb R^d}(1-\cos w_1)|w|^{-d-2s}\,dw.
\]
Rotations and scaling give \(L(e^{i\eta\cdot v})=-c_{d,s,\lambda}|\eta|^{2s}e^{i\eta\cdot v}\). For \(k\in\mathbb R^d\),
\[
f_k(t,x,v)=
\exp\left[-\frac{c_{d,s,\lambda}}{1+2s}|k|^{2s}t^{1+2s}\right]
\cos(k\cdot x-tk\cdot v)
\]
is a bounded smooth homogeneous solution of \(Tf=Lf\). Indeed \(T(k\cdot x-tk\cdot v)=0\), and differentiation of the amplitude supplies precisely the velocity Fourier multiplier. On \(t\geq1/2\), its amplitude decays exponentially in \(|k|^{2s}\). This obstructs the naive idea that arbitrarily rapid initial spatial oscillations survive with order-one amplitude in the requested interior.

The formula is a calculation for one family, not a general regularity result.

## CP3 — Increment evenness does not supply divergence-form cancellation

**CHECKED (written calculation).** In \(d=1\), assume \(\lambda<\Lambda\), let
\[
a(v)=\begin{cases}\lambda,&v\leq0,\\\Lambda,&v>0,\end{cases}
\qquad K(v,v')=a(v)|v'-v|^{-1-2s}.
\]
The target evenness and ellipticity hold. For every \(v>0\),
\[
\int_{\mathbb R}[K(v,v')-K(v',v)]\,dv'
=(\Lambda-\lambda)\int_{-\infty}^{0}(v-v')^{-1-2s}\,dv'
=\frac{\Lambda-\lambda}{2s}v^{-2s}.
\]
For fixed \(v>0\), the integral is absolutely convergent since the coefficient difference vanishes near \(v'=v\); it is unbounded as \(v\downarrow0\). Thus the target assumptions alone do not imply a uniform zeroth-order cancellation bound for the transpose difference. Any use of a divergence-form theorem that assumes such a bound needs a separate argument or a restriction absent from the target.

This is an obstruction to one proof interface, not a counterexample to the target.

## Additional diagnostic and next concrete task

For a separated profile \(f=A\phi(x/\varepsilon)\psi(v/\delta)\), keeping transport and collision forcing bounded imposes the competing scales \(A\delta/\varepsilon\lesssim1\) and \(A\delta^{-2s}\lesssim1\). Balancing them gives CP1. This dimensional observation alone does not exclude cancellation between the two terms, but the exact CP1 construction does not rely on their noncancellation.

A more serious coefficient-designed counterexample would have to keep order-one oscillation across shrinking kinetic scales while maintaining the extremal inequalities. Pure sinusoidal phase functions cannot do this by simple sign-changing coefficient selection: for \(f=\sin(kx+\eta v)\), every increment-even nonnegative kernel gives \(Lf=-q(t,x,v,\eta)f\) with \(q\geq c\lambda|\eta|^{2s}\), so its action cannot arbitrarily match the transport term \(kv\cos(kx+\eta v)\). Producing a nonseparable family satisfying the required sign inequalities remains open in this probe.

## CP4 — Exact no-go result for homogeneous single-phase families with arbitrary admissible kernels

**CHECKED (written calculation).** Consider the restricted family
\[
f(t,x,v)=a(t)\sin(k\cdot x+\eta(t)\cdot v),
\quad a(t)>0,\quad k\ne0,
\]
with \(a,\eta\) continuously differentiable. Suppose it solves \(Tf=Lf\) on the target \(Q\) for any admissible increment-even kernel, and \(|k|>\pi\). Then its amplitude at \(t\geq1/2\) is exponentially small in \(|k|^{2s}\), relative to its initial amplitude, uniformly over the kernel.

Write \(\theta=k\cdot x+\eta(t)\cdot v\). Evenness gives the exact identity
\[
Lf=-a(t)\sin\theta\,q(t,x,v,\eta(t)),\qquad
q=\int_{\mathbb R^d}[1-\cos(\eta\cdot w)]K(t,x,v,v+w)\,dw .
\]
The integral is absolutely convergent, and
\[
c_{d,s}\lambda|\eta|^{2s}\leq q\leq c_{d,s}\Lambda|\eta|^{2s},
\quad
c_{d,s}=\int_{\mathbb R^d}(1-\cos w_1)|w|^{-d-2s}\,dw>0.
\]
At each fixed \(t,v\in B_1\), varying \(x\in B_1\) ranges \(k\cdot x\) over an interval of length \(2|k|>2\pi\). Thus there are interior \(x\) with \(\sin\theta=0\), \(\cos\theta=\pm1\). Evaluating the PDE there yields
\[
a(t)(k+\eta'(t))\cdot v=0.
\]
Since this holds for every \(v\in B_1\), \(\eta'(t)=-k\), so \(\eta(t)=\eta_0-tk\).

Likewise choose an interior \(x\) with \(\sin\theta=1\), \(\cos\theta=0\). The equation then yields
\[
a'(t)=-a(t)q(t,x,v,\eta_0-tk)
\leq-c_{d,s}\lambda|\eta_0-tk|^{2s}a(t).
\]
Integrating gives
\[
a(t)\leq a(0)\exp\left[-c_{d,s}\lambda
\int_0^t|\eta_0-rk|^{2s}\,dr\right].
\]
This is valid for \(a(0)>0\); otherwise integration can start at any positive time where \(a\) is positive and use the corresponding bound.

For \(t\geq1/2\), put \(b=\eta_0\cdot k/|k|^2\). Orthogonal projection shows
\[
\int_0^{1/2}|\eta_0-rk|^{2s}\,dr
\geq |k|^{2s}\int_0^{1/2}|b-r|^{2s}\,dr.
\]
The last integral is minimized at \(b=1/4\): for \(b\in(0,1/2)\), its derivative is \(b^{2s}-(1/2-b)^{2s}\), while outside the interval it is monotone toward it. Its minimum equals
\[
\frac{2(1/4)^{1+2s}}{1+2s}.
\]
Therefore
\[
a(t)\leq a(0)\exp\left[-\frac{2c_{d,s}\lambda}{1+2s}
(1/4)^{1+2s}|k|^{2s}\right],\qquad t\geq1/2.
\]

This eliminates coefficient tailoring for homogeneous single affine Fourier phases. The kernel may depend arbitrarily on \(t,x,v,w\); its evenness is what prevents a phase-quadrature term in \(Lf\). Multiple or nonlinear phases are not covered.

## CP5 — Why a uniformly available tiny velocity saddle cannot be assumed

**IDEA / rejected implementation, with checked obstruction.** One tempting construction is to add a tiny high-frequency velocity saddle to a large spatial oscillation, then choose \(K\) so its positive and negative second differences balance any desired transport. A bounded periodic velocity perturbation always attains a velocity maximum. At such a point all centered second differences are nonpositive, and the upper extremal operator is strictly negative unless the velocity slice is constant. Hence the proposed saddle property cannot hold everywhere for a nonconstant periodic perturbation.

A concrete nonperiodic-looking attempt in \(d=3\) is
\[
p_\delta(v)=a\,[v_2\sin(v_1/\delta)+v_3\cos(v_1/\delta)].
\]
Its local Hessian in the first coordinate and transverse plane has entries
\[
D^2p_\delta=
\begin{pmatrix}
-a\delta^{-2}(v_2\sin(v_1/\delta)+v_3\cos(v_1/\delta))
&a\delta^{-1}\cos(v_1/\delta)&-a\delta^{-1}\sin(v_1/\delta)\\
a\delta^{-1}\cos(v_1/\delta)&0&0\\
-a\delta^{-1}\sin(v_1/\delta)&0&0
\end{pmatrix}.
\]
Although the two nonzero eigenvalues have opposite signs, their magnitudes have ratio tending to zero like \(\delta^2\) whenever the transverse linear factor remains bounded away from zero. Thus even the local second-order analogue fails to provide a saddle with a fixed ellipticity ratio. This Hessian calculation is diagnostic only: it does not establish a nonlocal extremal bound.

**Remaining counterexample obligation.** Find a genuinely nonseparable bounded family satisfying the full kinetic extremal sandwich at every point, with a modulus worse than every fixed positive power and fixed ellipticity constants. No such family has been produced. The single-phase and uniformly-available-periodic-saddle mechanisms have the explicit obstructions above.

## CP6 — Stationary nonlinear phases also cannot retain amplitude at high spatial frequency

**CHECKED (written proof, subject to ordinary smoothness needed for the displayed PV operators).** There are constants \(C,k_0\), depending only on \(d,s,\lambda,\Lambda\), with the following restricted-family property. Let
\[
f(x,v)=a\sin(k\cdot x+G(v)),\qquad a>0,\quad |k|\geq k_0,
\]
be a stationary classical solution in \(B_1\times B_1\) for an admissible target kernel and \(\|h\|_\infty=H\). Assume \(G\) is smooth, so all expressions below can be evaluated classically. Then
\[
a\leq C H/|k|.
\]
This rules out another class of coefficient-designed counterexamples; it does not control general superpositions or velocity-dependent amplitudes.

Let \(U(v)=e^{iG(v)}\), and put
\[
E(v)=\int_{\mathbb R^d}[1-\cos(G(v+w)-G(v))]|w|^{-d-2s}\,dw.
\]
At each fixed \(v\in B_1\), choose \(x\in B_1\) such that \(k\cdot x+G(v)=\pi/2\) modulo \(2\pi\); this is possible for \(|k|>\pi\). At this point \(Tf=0\), and \(f(x,v+w)-f(x,v)=-a[1-\cos(G(v+w)-G(v))]\). Ellipticity and the equation therefore imply
\[
E(v)\leq H/(a\lambda).                                      \tag{6.1}
\]
If \(h\) is specified only by an essential bound, this argument can be performed through the extremal inequalities, which extend from almost every point to every point for these smooth profiles. At a phase maximum the upper extremal operator equals \(-a\lambda E(v)\). Equivalently, first use neighboring phase points and then the smooth-profile integral bounds and Fatou's lemma. Thus no exceptional values of a representative of \(h\) are used.

The identity \(|U(v+w)-U(v)|^2=2[1-\cos(G(v+w)-G(v))]\) gives a pointwise fractional energy bound. For \(v,z\in B_1\), \(r=|v-z|>0\), integrate the elementary inequality
\[
|U(v)-U(z)|^2\leq2|U(v)-U(y)|^2+2|U(z)-U(y)|^2
\]
over \(y\in B_r(v)\). Each distance to \(v,z\) is at most \(2r\), so (6.1) implies
\[
|U(v)-U(z)|\leq C_d\,\sqrt{H/(a\lambda)}\,r^s.             \tag{6.2}
\]
Only \(v,z\) need lie in \(B_1\); the integration variable \(y\) may range outside because the energy integrals use all velocities.

Write \(e=k/|k|\), choose \(v_0=e/4\), and choose \(x_0\in B_1\) so \(k\cdot x_0+G(v_0)=0\) modulo \(2\pi\). Let
\[
R=c\min\{1,(a\lambda/H)^{1/(2s)}\},
\]
where \(c>0\) is small enough that \(R<1/16\) and (6.2) gives
\(\operatorname{Re}(e^{ik\cdot x_0}U(v))\geq1/2\) throughout \(B_R(v_0)\).
When \(H=0\), (6.1) makes \(U\) constant, and the transport equation immediately contradicts \(a>0,k\ne0\); hence suppose \(H>0\).

At the fixed position \(x_0\), let \(u(v)=f(x_0,v)\). In \(B_R(v_0)\),
\[
v\cdot\nabla_x f
=a|k|(v\cdot e)\operatorname{Re}(e^{ik\cdot x_0}U(v))
\geq a|k|/16.
\]
Hence \(Lu\geq a|k|/16-H\) there (or the corresponding lower requirement on the upper extremal operator if handling the essential bound). Globally \(|u|\leq a\).

Choose a nonnegative smooth bump \(\chi\), supported in \(B_R(v_0)\), with \(\chi(v_0)=1\) and a fixed rescaled profile. Then \(u+4a\chi\) attains a global maximum at an interior point of \(B_R(v_0)\): its value at \(v_0\) is at least \(3a\), while it is at most \(a\) outside that ball. At this maximum,
\[
L(u+4a\chi)\leq0,\qquad L\chi\geq-C(d,s)\Lambda R^{-2s}.
\]
Combining gives
\[
a|k|/16-H\leq C(d,s)\Lambda aR^{-2s}
\leq C(d,s,\lambda,\Lambda)(a+H).
\]
For \(|k|\) larger than a fixed threshold, absorb the \(Ca\) term to obtain \(a\leq CH/|k|\).

**Scope warning.** The unit-modulus structure of \(U\) is essential in (6.1). Replacing \(a\) by a velocity-dependent amplitude introduces an additional radial term, so this calculation is not a proof for general spatial Fourier modes.

## CP7 — A convex-geometric reduction for a general single spatial Fourier mode

**CHECKED (pointwise statement only).** Let \(F:\mathbb R^d\to\mathbb R^2\) be bounded and smooth, with the centered increments integrable against \(|w|^{-d-2s}dw\) at the base velocity \(v\). Interpret \(F\) as a complex amplitude, and consider
\[
f(x,v)=\operatorname{Re}(e^{ik\cdot x}F(v)).
\]
Assume \(|k|>\pi\). At each fixed \(v\), define the compact convex set
\[
Z_F(v)=\left\{\frac12\int_{\mathbb R^d}\delta_w^2F(v)\,a(w)|w|^{-d-2s}\,dw:
a(w)=a(-w),\ \lambda\leq a\leq\Lambda\right\}\subset\mathbb R^2.
\]
The set is compact because the coefficient interval is weak-* compact for the finite measure
\(|\delta_w^2F(v)||w|^{-d-2s}dw\), and the displayed integral is weak-* continuous. Convexity is immediate.

The target extremal inequalities for a homogeneous stationary equation at all spatial phases are equivalent, at this fixed \(v\), to
\[
i(k\cdot v)F(v)\in Z_F(v).
\]
Indeed, the available \(x\in B_1\) cover every phase. For any unit vector \(e\in\mathbb R^2\), the extremal lower and upper values of \(e\cdot z\), \(z\in Z_F(v)\), are precisely the two nonlocal extremal operators applied to \(e\cdot F\). Requiring \(e\cdot i(k\cdot v)F(v)\) to lie between these two values for every \(e\) is exactly membership in \(Z_F(v)\), by finite-dimensional convex separation.

With a forcing bound \(H\), the same reasoning gives
\[
\operatorname{dist}(i(k\cdot v)F(v),Z_F(v))\leq H.
\]
Thus allowing the kernel to depend on spatial phase does not enlarge the pointwise feasible complex diffusion vector for one Fourier mode. A mode-by-mode counterexample search may seek a common complex vector in this set rather than solve a separate scalar coefficient-design problem at every phase.

**Unresolved interface.** This statement is pointwise in \(v\). Assembling the selected coefficients into one jointly measurable kernel would require a measurable-selection argument; that argument has not been invoked or supplied here. This reduction also does not apply to general superpositions, since different spatial modes interact through a shared phase-dependent kernel.





## CP8 — No stationary degree-zero homogeneous puncture profile in dimension one

**Status: CHECKED written maximum-principle argument by the author.** This is a limited obstruction to a direct self-similar counterexample, not a Liouville theorem for all bounded stationary solutions.

Let `sigma=2s` and suppose `u(x,v)` is bounded, continuous on `R²\{(0,0)}`, classical there, and invariant under kinetic dilations:
\[
u(r^{1+\sigma}x,rv)=u(x,v),\qquad r>0.
\]
Assume that throughout the punctured plane it satisfies the homogeneous extremal sandwich
\[
\mathcal M^-u(x,v)\le v\partial_xu(x,v)\le\mathcal M^+u(x,v),
\]
with the strictly positive lower ellipticity bound from the target, and that the defining second-difference integrals exist. Then `u` is constant on the punctured plane. The value assigned to `u(0,0)` has no bearing on these integrals.

To prove this, the kinetic unit curve
\(\{|x|^{2/(1+\sigma)}+v^2=1\}\) is compact, so `u` attains its global maximum and minimum away from the origin. Homogeneity makes `u(0,v)` a constant `A+` for positive `v` and a constant `A−` for negative `v`.

At any global maximum with `x0 != 0`, transport is zero, every velocity increment is nonpositive, and strict lower ellipticity makes `M+u(x0,v0)<0` unless the entire velocity fiber `u(x0,.)` is constant. The sandwich therefore forces that fiber to be constant. Homogeneity then makes the entire half-plane with the sign of `x0` constant. Continuity at `(0,v)` for `v != 0` shows `A+=A−` and both equal the global maximum. The same argument at a global minimum uses `M−` and yields the analogous conclusion.

If `A+ != A−`, no global extremum can occur with nonzero `x`, by the preceding paragraph. The larger axis value is thus a global maximum. At its point `(0,v0)`, the classical spatial derivative is zero because this is a global maximum, but the velocity integral is strictly negative: the opposite velocity half-line has the smaller axis value and positive kernel measure. This contradicts the upper sandwich. Hence `A+=A−=:A`.

If `u` were nonconstant, either its global maximum would exceed `A` or its global minimum would be below `A`. That extremum occurs with nonzero `x`, where the fiber argument forces both axis values to equal the extremum, again a contradiction. Therefore `u` is constant.

This excludes a bounded, exactly degree-zero, stationary puncture profile as the source of a rescaled discontinuity in dimension one. It does not exclude profiles without exact homogeneity, temporal self-similarity, higher-dimensional angular variation, or sequences with logarithmically slow continuity. In particular it does not establish any positive Hölder exponent.

## CP9 — Alternating equilibration and multifocus information inheritance

**Status: CHECKED written calculations by the author; independent review requested.** These tests address persistent projected spacetime concentration. None constructs such concentration or proves a full-class occupation estimate. They sharpen the exact restrictions on the proposed mechanism rather than infer the target from its failure.

### CP9a — A full joint multifocus product still has a uniformly integrable spatial occupation

Take a probability density `chi(v)` on the real line with `chi in L²`, and spatial circle Haar measure `H(dx)=dx/(2pi)`. Let positive integer frequencies satisfy
\[
n_{j+1}\ge4n_j.
\]
For arbitrary measurable amplitudes `|a_j(t)|<=1`, phases `theta_j(t)`, and fixed focal times `T_j`, consider the exact joint density
\[
R_N(t,x,v)=\chi(v)\prod_{j=1}^N
 \left[1+a_j(t)\cos\bigl(n_j[x+(T_j-t)v]+\theta_j(t)\bigr)\right].
\tag{CP9.1}
\]
It is nonnegative and integrates to one for each time: the lacunarity makes the only zero spatial Fourier frequency the constant term. Let `r_N(t,x)=int R_N(t,x,v)dv`. Then
\[
\int_0^T\!\int r_N(t,x)^2\,H(dx)dt
\le T+\frac{12\pi}{5n_1}\|\chi\|_{L^2(\mathbb R)}^2,
\tag{CP9.2}
\]
uniformly in `N`, all focal times, amplitudes and phases. Thus this product mechanism cannot produce projected spacetime concentration on sets of vanishing area, even though the joint density can contain a nonvanishing factor at every scale.

Here is the exact Fourier calculation. For a signed index `epsilon in {-1,0,1}^N`, put
\[
B_\epsilon=\sum_j\epsilon_jn_j,
\qquad A_\epsilon=\sum_j\epsilon_jn_jT_j.
\]
The coefficient at `B_epsilon` is
\[
c_\epsilon(t)\widehat\chi(A_\epsilon-tB_\epsilon),
\qquad
|c_\epsilon(t)|^2\le4^{-\#\{j:\epsilon_j\ne0\}}.
\]
Distinct signed indices give distinct spatial frequencies: their difference has coefficients in `{-2,-1,0,1,2}`, and the largest nonzero frequency exceeds twice the sum of the preceding ones. If the largest occupied index is `j`, then `|B_epsilon|>=2n_j/3`. Plancherel on the real velocity line gives
\[
\int_0^T|\widehat\chi(A_\epsilon-tB_\epsilon)|^2dt
\le\frac{2\pi}{|B_\epsilon|}\|\chi\|_2^2.
\]
The sum of the coefficient-square upper bounds over indices whose largest occupied index is `j` is exactly
\[
\frac12\left(\frac32\right)^{j-1}.
\]
Spatial Parseval and the geometric sum therefore give (CP9.2). This uses the exact product structure; it is not an inference from arbitrary Fourier decay.

### CP9b — Piecewise retiming, including the fresh-equilibration rate

The same calculation permits `T_j(t)` to be piecewise constant, with at most `M_j` changes on `[0,T]`. Put
\[
S_j=1+\sum_{i\le j}M_i.
\]
On at most `S_j` intervals, every intercept involved in a signed index with largest index `j` is constant. Hence
\[
\int_0^T\!\int r_N^2\,dHdt
\le T+\frac{3\pi}{2}\|\chi\|_2^2
\sum_{j=1}^N\left(\frac32\right)^{j-1}\frac{S_j}{n_j}.
\tag{CP9.3}
\]
In particular the right side is uniform in `N` if
\[
M_j\le C_0 n_j^{\sigma/(1+\sigma)},\qquad0<\sigma<2.
\tag{CP9.4}
\]
Indeed `S_j<=C_{sigma,C0} n_j^{sigma/(1+sigma)}`, because previous frequencies decrease geometrically. The remaining series is dominated by a constant times
\[
\sum_{j\ge1}
 \left[\frac{3/2}{4^{1/(1+\sigma)}}\right]^{j-1},
\]
which converges for every `sigma<2`.

Condition CP9.4 is an explicit hypothesis here. It follows in a fresh-equilibration schedule of the type SF4 when each retiming at scale `n_j` requires a separate block of length at least `c n_j^{-sigma/(1+sigma)}`. It is not asserted for a hierarchy that preserves old information through many faster retimings. Such information inheritance is exactly the remaining possible escape from this calculation.

### CP9c — Rapidly retimed phases with bounded velocity frequency fall into the finite-rate class

For the usual shell mechanism, a factor at spatial frequency `n_j` and focal coefficient `a_j(t)` is implemented on velocity increments satisfying
\[
1<|n_j a_j(t)w|<2.
\]
If every active factor has `|n_j a_j(t)|<=C_*`, all nonconstant shell modulation lies in `|w|>1/C_*`. The **entire** actual jump measure above that fixed radius has proposal rate at most
\[
\frac{2\Lambda}{\sigma}C_*^\sigma.
\]
This bounds the total rate independently of the number of factors and switches; summing their separate nominal rates would incorrectly ignore the single upper ellipticity constraint. If the kernel below that radius is additive as in the shell construction, the N15 finite-rate perturbation argument applies and gives a uniform projected spacetime modulus from the prescribed independent box-uniform initial law. Thus keeping every focus within `O(1/n_j)` of the current time cannot defeat that modulus within this shell design, however often the focus is retimed.

This conclusion concerns the stated implementation. It does not say that all coefficients with complicated spatial dependence have bounded proposal rate.

### CP9d — Actual frozen velocity equilibrium cannot be conditionally monokinetic

Fix an increment-even velocity kernel `K(v,v+w)` between `lambda |w|^{-1-sigma}` and `Lambda |w|^{-1-sigma}`. For a real frequency `k!=0` and center `b`, evenness gives the exact identity
\[
L_K\cos(k(v-b))=-A_k(v)\cos(k(v-b)),
\quad
A_k(v)=\int(1-\cos(kw))K(v,v+w)dw,
\]
where, with `c_sigma=int(1-cos w)|w|^{-1-sigma}dw`,
\[
c_\sigma\lambda|k|^\sigma\le A_k(v)
\le c_\sigma\Lambda|k|^\sigma.
\tag{CP9.5}
\]
Let `pi` be any probability for which this cosine is stationary, or more generally let
\[
D_{k,b}=\left|\int L_K\cos(k(v-b))\,\pi(dv)\right|.
\]
Then
\[
\int[1-\cos(k(v-b))]\,\pi(dv)
\ge\frac\lambda\Lambda-
 \frac{D_{k,b}}{c_\sigma\Lambda|k|^\sigma}.
\tag{CP9.6}
\]
Indeed `int A_k <= int A_k(1-cos)+D_{k,b}`, and the ellipticity bounds give the claim. The integrals are bounded, so no moment assumptions are needed. On a velocity circle the same statement applies to its integer Fourier frequencies.

In exact local equilibrium the defect is zero. Therefore every such conditional velocity law has a fixed positive spread in any one chosen cosine test. Since `1-cos(k(v-b)) <= k²(v-b)²/2`, it also has the corresponding positive second-moment lower bound whenever that moment is used. This is compatible with the earlier invariant-density concentration: those invariant laws can concentrate on dense microscopic sets while retaining macroscopic velocity spread.

Consequently a purported persistent-concentration construction that also asserts genuine frozen local velocity equilibrium cannot make its conditional velocity law collapse to a graph. Applying the positive-variance interaction estimate MI2 would require all of that lemma's existing-law, localization and moment hypotheses; no automatic application is asserted here. A successful escape would have to use transport-driven conditional concentration far from local equilibrium, not merely alternate independent equilibrated velocity factors and focal phases.
