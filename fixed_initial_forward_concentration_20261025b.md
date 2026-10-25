# Fixed smooth initial data can develop nonuniformly integrable receiving laws

**Status:** proved auxiliary consequence of the audited invariant-measure construction; independent audit requested. This is not a counterexample to the exact backward kinetic Hölder target, and it proves no concentration of the projected position law.

**Provenance, 2026-10-25:** this note uses IM2 and the reset construction in Section 2 of `invariant_measure_probe.md`, read at Git blob `bd1463920a21a6f245ddf3c9b167cb5a94b6b4b1`. The existing `invariant_audit.md`, read at blob `831350201df8020520eabdd56eb2f9544b69dccb`, audited the mathematical source at earlier blob `7dac3e18f5acef5de28ac13b1845843d4e3a95c0`; the current source records that its proof is unchanged. The strengthened fixed-initial-data conclusion below was expressly outside that earlier audit's scope.

Write \(\sigma=2s\in(0,2)\), and fix a strict scalar ellipticity pair \(0<\lambda<\Lambda\). All parameters stay fixed as the index \(N\) varies. Fix any \(0<\tau<T<\infty\). Fix once and for all nonnegative probability densities
\[
 g,\varphi\in C_c^\infty((-1,1)),\qquad
 \int g=\int\varphi=1.
\]
They will be the initial velocity and position densities for every \(N\), every frequency scale below, and every time window.

## FIC1. Uniform reset mixing, including arbitrary initial laws

IM2 provides finite-shell coefficients
\[
 b_N(y,z)=a_0+\varepsilon\sum_{j=1}^N
 1_{\{1/n_j\leq |z|<2/n_j\}}\cos(n_j y),\quad
 a_0=(\lambda+\Lambda)/2,\quad \varepsilon=(\Lambda-\lambda)/2,
\]
where the list \((n_1,\ldots,n_N)\) may depend on \(N\). Let \(P_t^N\) be the corresponding circle semigroup and \(\mu_N\) its unique invariant probability. There are Borel sets \(E_N\subset\mathbb T=\mathbb R/(2\pi\mathbb Z)\) and a fixed \(m>0\) such that
\[
 H(E_N)\leq\frac{2}{m^2N},\qquad
 \mu_N(E_N)\geq1-\frac{36}{m^2N},\qquad H=dy/(2\pi).
 \tag{1}
\]

Section 2's reset component has rate
\[
 \gamma=2\pi a_0(4\pi)^{-1-\sigma}>0,
 \tag{2}
\]
independent of \(N\). In detail, all selected increment shells lie below size \(2\). On the real increment interval \([2\pi,4\pi)\), the jump density is at least the constant \(a_0(4\pi)^{-1-\sigma}\). On the circle, the associated operator is \(\gamma(H-I)\): at its event the **destination** is a fresh Haar point. The remaining kernel is nonnegative. Construct two copies with a common reset clock and common reset destination, then use the same subsequent noise and accepted proposals. After the first reset they coincide. Therefore, with the convention \(\|\nu-\eta\|_{\mathrm{TV}}=\sup_B|\nu(B)-\eta(B)|\),
\[
 \|\nu P_t^N-\eta P_t^N\|_{\mathrm{TV}}\leq e^{-\gamma t}
 \quad\hbox{for every two initial probability laws }\nu,\eta.
\]
Choosing \(\eta=\mu_N\) gives
\[
 \|\nu P_t^N-\mu_N\|_{\mathrm{TV}}\leq e^{-\gamma t}.
 \tag{3}
\]
No regularity, entropy, or Haar property of \(\nu\) is needed. A finite fixed time gives a fixed mixing error, not convergence of that error to zero with \(N\).

## FIC2. Fixed-time acceleration preserves the exact ellipticity tuple

Choose one positive integer \(M\), independent of \(N\), such that
\[
 e^{-\gamma M^\sigma\tau}\leq\tfrac18.
 \tag{4}
\]
On real velocities use the increment-even kernel
\[
 K_N^{(M)}(v,v+w)=b_N(Mv,Mw)|w|^{-1-\sigma}.
 \tag{5}
\]
It satisfies the original bounds with the same \(\lambda,\Lambda,\sigma\). Its shells are those with frequencies \(Mn_j\), still disjoint. Every finite \(N\) has the explicit small additive Lévy process plus finite Poisson interlacing construction from the source. Start this real process \(V^N\) from the **same** density \(g\).

For a smooth periodic test \(f\), substitute \(z=Mw\) in the symmetric integral to obtain
\[
 \mathscr L_N^{(M)}[f(M\cdot)](v)
 =M^\sigma(\mathscr L_N f)(Mv).
 \tag{6}
\]
Thus \(U_t^N=M V_t^N\pmod{2\pi}\) has semigroup \(P_{M^\sigma t}^N\). Its initial law is simply the projection of \(g\), possibly nonuniform. Equations (1), (3), and (4) imply, for all \(t\in[\tau,T]\),
\[
 \mathbb P(U_t^N\in E_N)
 \geq1-\frac{36}{m^2N}-\frac18.
 \tag{7}
\]
Only the auxiliary scale \(M\) depends on the chosen positive lower time \(\tau\); it remains fixed throughout the \(N\)-sequence. This proves a separate sequence for each prescribed window \([\tau,T]\), not one sequence asserted to work uniformly down to time zero.

## FIC3. Compact real-velocity concentration from the fixed smooth seed

There is a constant \(C_\sigma\), independent of \(N,M\), for which
\[
 \mathbb P\!\left(\sup_{0\leq t\leq T}|V_t^N|>R\right)
 \leq C_\sigma\Lambda T R^{-\sigma},\qquad R>4.
 \tag{8}
\]
Indeed, the probability of a jump larger than \(R/2\) is at most \(C_\sigma\Lambda T R^{-\sigma}\). The compensated sum of the jumps of size at most \(R/2\) is a square-integrable martingale with expected quadratic variation at most \(C_\sigma\Lambda T R^{2-\sigma}\). The truncated drift is zero by increment evenness. On the event of no larger jump, the process is its initial point in \((-1,1)\) plus this martingale. Doob's inequality proves (8), after enlarging the constant. This uses only the fixed upper kernel bound.

Fix \(R>4\) so large that the right side of (8) is at most \(1/8\). Define
\[
 A_N=\{v\in[-R,R]:Mv\pmod{2\pi}\in E_N\}.
 \tag{9}
\]
The spatial period here is \(\ell=2\pi/M\). At most \(2R/\ell+2\) cells intersect \([-R,R]\), so
\[
 |A_N|\leq(2R+2\ell)H(E_N)\longrightarrow0.
 \tag{10}
\]
Let \(G_N=\{\sup_{0\leq t\leq T}|V_t^N|\leq R\}\). Equations (7) and (8) give
\[
 \mathbb P(V_t^N\in A_N,\ G_N)
 \geq\frac34-\frac{36}{m^2N}\geq\frac12
 \quad(t\in[\tau,T],\ N\hbox{ sufficiently large}).
 \tag{11}
\]

Each law \(\nu_{N,t}=\mathcal L(V_t^N)\) has a Lebesgue density. This follows already from the fixed smooth initial density and the finite interlacing construction: convolution preserves absolute continuity, and every accepted/rejected proposal splits an existing density into bounded multiples and translates the accepted part. Integrating over the proposal histories preserves absolute continuity. The number of proposals is finite for each fixed \(N\), without a claim uniform in \(N\).

Equations (10)–(11) prove failure of uniform integrability on the **fixed compact interval** \([-R,R]\), uniformly at all times of \([\tau,T]\), even though the initial probability density is the single fixed smooth function \(g\). In particular, for every fixed \(p>1\), the receiving \(L^p\) norms are unbounded along the sequence. Local positive entropy is also unbounded: if \(f_{N,t}\) is the velocity density and \(a_{N,t}=\int_{A_N}f_{N,t}\geq1/2\), Jensen gives
\[
 \int_{[-R,R]} f_{N,t}\log_+f_{N,t}\,dv
 \geq a_{N,t}\log(a_{N,t}/|A_N|)\longrightarrow+\infty
 \tag{12}
\]
uniformly in \(t\in[\tau,T]\). The inequality is used for sufficiently small \(|A_N|\), when its right side is positive. Consequently initial density bounds, smoothness, and finite initial entropy alone cannot yield a structural uniform bound of this kind at later times for this kernel class.

## FIC4. Literal Euclidean kinetic transport and killed occupation

Take \(X_0\) with the single fixed density \(\varphi\), independent of the velocity process, and set on the real line
\[
 X_t^N=X_0+\int_0^tV_r^N\,dr.
 \tag{13}
\]
The initial phase density is exactly \(\varphi(x)g(v)\in C_c^\infty(\mathbb R^2)\), independent of \(N\). The generator is \(v\partial_x+\mathscr L_N^{(M)}\), with the target's literal real-velocity transport. No velocity torus is used in (13).

On \(G_N\), \(|X_t^N|\leq1+TR\) for every \(t\leq T\). Put
\[
 D=(-2-TR,2+TR)\times(-2R,2R),\qquad
 \zeta_N=\inf\{t\geq0:(X_t^N,V_t^N)\notin D\},
\]
and
\[
 B_N=[-1-TR,1+TR]\times A_N.
\]
Then \(|B_N|=(2+2TR)|A_N|\to0\), while (11) implies
\[
 \mathbb P\big((X_t^N,V_t^N)\in B_N,\ t<\zeta_N\big)\geq\tfrac12,
 \qquad \tau\leq t\leq T,
 \tag{14}
\]
and hence
\[
 \mathbb E\int_\tau^T
 1_{\{t<\zeta_N\}}1_{B_N}(X_t^N,V_t^N)\,dt
 \geq\frac{T-\tau}{2}.
 \tag{15}
\]
The spacetime sets \([\tau,T]\times B_N\) have Lebesgue measure tending to zero inside the fixed bounded cylinder \([\tau,T]\times D\). Thus a structural uniform-integrability estimate for these full phase receiving occupation measures fails even for this fixed smooth phase initial density and after killing at the fixed domain boundary.

For completeness, the full phase laws are also absolutely continuous. Between proposed large jumps, conditional on the additive small-jump path, the map from starting phase to ending phase is an affine shear and translation with determinant one. At each proposed jump the acceptance/rejection operation multiplies the phase density by bounded functions and translates the velocity. These operations preserve absolute continuity. Killing only restricts the corresponding path measure, so the killed receiving and occupation measures are absolutely continuous as well. No uniform density bound follows.

## Scope of the obstruction

The repository already proves the broad fixed-bounded-initial-data obstruction in `finite_time_nonconcentration.md`, FT1–FT2 (read at frozen baseline file blob `1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`). That argument gives time-averaged concentration from a fixed box-uniform seed, including windows starting at zero, through a forward two-scale limit. The present proof is a shorter alternative based only on stationary IM2 plus its uniform reset. Its additional conclusions are a single **smooth** compactly supported initial seed, concentration at **every** time of any fixed window with positive lower endpoint, and the explicit killed-law formulation. It does not claim novelty for the general fixed-initial-data spacetime obstruction.

In particular it strengthens the original IM3 statement by removing its dependence on initially concentrated data. It rigorously blocks a proposed proof step asserting uniform velocity or full phase receiving entropy/uniform integrability from a fixed smooth initial seed, under only the target's increment-even stable comparability assumptions.

It does **not** establish a counterexample to bounded backward-solution Hölder regularity. The set of receiving velocities can be highly concentrated without producing irregular dependence on the starting phase. It also gives no concentration of the projected \(X_t\)-law: projection discards the small velocity factor in \(B_N\). In particular, it does not settle the separate position-marginal occupation estimate sought by the clock arguments. Any bridge to the exact target needs an additional theorem or a separate explicit bounded classical counterexample.
