# Candidate: invariant densities with arbitrarily large entropy

**Post-audit status:** IM1–IM3 received NO_GAP_FOUND in `invariant_audit.md` at frozen source blob `7dac3e18f5acef5de28ac13b1845843d4e3a95c0`. The proof below is unchanged; its original pre-audit status line is retained as provenance. This is an auxiliary result, not a resolution of the target.

**Status: CANDIDATE AUXILIARY RESULT — pending independent audit.**
This is not a counterexample to the target Hölder estimate. It concerns actual stationary adjoint measures for an admissible periodic velocity operator. It would rule out a uniform Lebesgue-relative entropy bound for all such invariant measures, and therefore a proof route requiring that bound.

## IM1 — Exact claim

Fix \(\sigma\in(0,2)\) and \(0<\lambda<\Lambda\). Set
\[
a_0=\frac{\lambda+\Lambda}{2},\qquad
\varepsilon=\frac{\Lambda-\lambda}{2}.
\]
There is a sequence of strictly increasing positive integers \(n_j\), with \(n_{j+1}>2n_j\), such that the kernels
\[
b_N(v,w)=a_0+\varepsilon\sum_{j=1}^N
 \mathbf 1_{\{1/n_j\leq |w|<2/n_j\}}\cos(n_jv),
\qquad K_N(v,v+w)=b_N(v,w)|w|^{-1-\sigma},
\tag{1}
\]
have stationary probability densities \(\rho_N\in C^\infty(\mathbb T)\), for \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), satisfying
\[
\int_{\mathbb T}\rho_N\log\rho_N\,dH\geq cN,\qquad c>0,
\tag{2}
\]
where \(H=dv/(2\pi)\) is normalized Haar measure and \(c\) depends only on \(\sigma,\lambda,\Lambda\).

All jump integrals are over real increments \(w\in\mathbb R\). A periodic test function is evaluated at \(v+w\) modulo \(2\pi\). Thus (1) also defines an admissible kernel on real velocities by periodic extension in the base variable. The shells are disjoint, so \(\lambda\leq b_N\leq\Lambda\), and \(b_N(v,w)=b_N(v,-w)\).

The integers are selected inductively by a limiting argument. No claim is made that the simple choice \(n_j=2^j\) has property (2).

## 1. Operators and Fourier identities

Let
\[
L_0\phi(v)=\operatorname{P.V.}\int_{\mathbb R}
[\phi(v+w)-\phi(v)]|w|^{-1-\sigma}\,dw,
\]
and, for an integer \(n\geq1\), let
\[
L_n\phi(v)=\int_{1/n\leq |w|<2/n}
[\phi(v+w)-\phi(v)]|w|^{-1-\sigma}\,dw .
\]
The finite-shell generator is
\[
\mathscr L_N=a_0L_0+\varepsilon\sum_{j=1}^N\cos(n_jv)L_{n_j}.
\tag{3}
\]
Write
\[
c_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}\,dw>0,
\qquad
q(\xi)=\int_{1\leq |w|<2}(1-\cos(\xi w))|w|^{-1-\sigma}\,dw .
\]
Then
\[
L_0e^{ikv}=-c_\sigma|k|^\sigma e^{ikv},\qquad
L_ne^{ikv}=-q_n(k)e^{ikv},\qquad
q_n(k)=n^\sigma q(k/n).
\tag{4}
\]
For each fixed \(n\), \(q_n(k)\leq2\int_{1/n\leq|w|<2/n}|w|^{-1-\sigma}dw<\infty\), uniformly in \(k\). For fixed \(k\),
\[
q_n(k)\leq C_\sigma k^2 n^{\sigma-2}\longrightarrow0
\quad(n\longrightarrow\infty),
\tag{5}
\]
because \(1-\cos z\leq z^2/2\).

For a stationary probability measure \(\mu_N\), put
\(m_N(k)=\int e^{ikv}\,d\mu_N(v)\). Testing stationarity against \(e^{ikv}\) yields
\[
a_0c_\sigma|k|^\sigma m_N(k)+
\frac{\varepsilon}{2}\sum_{j=1}^N q_{n_j}(k)
[m_N(k+n_j)+m_N(k-n_j)]=0,\qquad k\in\mathbb Z.
\tag{6}
\]

## 2. Existence, uniqueness, and smoothness of each invariant density

The following standard process facts can also be obtained by bounded perturbations of convolution semigroups; a construction is described to make the assumptions explicit.

For a fixed finite list of shell frequencies, set \(r=\min_j(1/n_j)>0\) (with the empty-shell case equal to the constant stable generator). For \(|w|<r\), the coefficient is exactly \(a_0\). Use the additive symmetric Lévy process with Lévy density
\(a_0\mathbf 1_{\{|w|<r\}}|w|^{-1-\sigma}\)
for the small jumps. Its existence follows from the Lévy characteristic exponent; symmetry makes the compensated integral meaningful for every \(0<\sigma<2\).

For \(|w|\geq r\), the total dominating rate
\(\Lambda\int_{|w|\geq r}|w|^{-1-\sigma}dw\)
is finite. Insert proposed jumps from that finite-rate Poisson measure, accepting each proposal at state \(v\) with probability \(b_N(v,w)/\Lambda\). This interlacing construction is defined for all time. The coefficient is continuous in \(v\) in the relevant integrated norm (a finite sum of cosine coefficients), so its transition semigroup is Feller on the compact circle. Its generator on smooth functions is precisely (3).

A compact-state Feller process has an invariant probability measure: average its laws over \(0\leq t\leq T\), take a weakly convergent subsequence as \(T\to\infty\), and use the semigroup identity to show that the limit is invariant.

There is a fixed positive-rate uniform reset component. All selected shells lie in \(|w|<2\). For \(y\in[0,2\pi)\), the real increment \(w=y+2\pi\in[2\pi,4\pi)\) lies outside every selected shell and has density at least \(a_0(4\pi)^{-1-\sigma}\). Its periodization therefore contains the constant destination density corresponding to
\[
\gamma\left(\int_{\mathbb T}\phi\,dH-\phi(v)\right),
\qquad
\gamma=2\pi a_0(4\pi)^{-1-\sigma}>0.
\tag{7}
\]
Subtract this component from the finite-rate large-jump kernel; the remainder is nonnegative. Couple any two processes by using the same reset time and reset value, and the same subsequent small-jump paths and accepted large-jump proposals. After the first reset they coincide. The probability of no reset by time \(t\) is \(e^{-\gamma t}\), so the invariant probability measure is unique.

For later use, a probability measure that annihilates the generator on all trigonometric polynomials is invariant. Here trigonometric polynomials form a core: for a function in the small-jump convolution generator's domain, convolution with the Fejér kernels approximates both the function and its generator uniformly, and each approximation is a trigonometric polynomial. The remaining large-jump operator is bounded on \(C(\mathbb T)\), so bounded perturbations preserve the domain and core. Annihilation extends to the generator domain. For a domain element \(\phi\), the semigroup preserves the domain, and differentiating \(\int P_t\phi\,d\mu\) gives zero; density then proves invariance on all continuous tests. Thus the Fourier identities characterize the invariant probability measure.

Finally (6) proves smoothness without a density theorem. Initially \(|m_N(k)|\leq1\). Since every shell multiplier \(q_{n_j}(k)\) is bounded, (6) gives
\[
|m_N(k)|\leq C_N(1+|k|)^{-\sigma}.
\]
If \(|m_N(k)|\leq C_{N,r}(1+|k|)^{-r}\), the finitely many shifts \(k\pm n_j\) in (6) are comparable in size to \(k\) once \(|k|>2\max_j n_j\). Equation (6) then gives decay of order \(r+\sigma\), after increasing the constant to cover finitely many smaller \(k\). Induction gives faster-than-any-power Fourier decay. Hence the measure has a nonnegative \(C^\infty\) density \(\rho_N\) with respect to \(H\). In particular its relative entropy is finite. Strict positivity is not needed below.

## 3. The fixed microscopic invariant measure is not Haar

Define
\[
\mathscr M=a_0L_0+\varepsilon\cos(v)L_1.
\tag{8}
\]
It has a unique smooth invariant probability measure \(\pi\), by the preceding argument. Haar measure is not invariant, since
\[
\int_{\mathbb T}\mathscr M(\cos v)\,dH
=-\varepsilon q(1)\int_{\mathbb T}\cos^2v\,dH
=-\frac{\varepsilon q(1)}2\ne0.
\tag{9}
\]
Thus
\[
\delta:=\operatorname{Ent}(\pi\mid H)>0.
\tag{10}
\]
The entropy is finite by smoothness, and strict positivity follows from the strict equality case of Jensen's inequality for probability densities.

## 4. Adding one much finer shell: exact two-scale limit

Fix an old finite frequency list \(n_1,\ldots,n_J\), its generator \(\mathscr L_{\mathrm{old}}\), and its unique invariant measure \(\mu_{\mathrm{old}}\). For integers \(n>2\max_jn_j\), add the term
\(\varepsilon\cos(nv)L_n\), and let \(\mu_n\) denote the unique invariant probability measure of this enlarged generator. Lift it to the two-dimensional torus by
\[
\widetilde\mu_n=(v\mapsto(v,nv\bmod2\pi))_\#\mu_n .
\tag{11}
\]
The claim is
\[
\widetilde\mu_n\rightharpoonup\mu_{\mathrm{old}}\otimes\pi .
\tag{12}
\]

Take any weakly convergent subsequence, with limit \(\widetilde\mu\). Testing the new stationary equation at a fixed Fourier frequency \(k\) and using (5), the new-shell term tends to zero. The first marginal of \(\widetilde\mu\) therefore annihilates \(\mathscr L_{\mathrm{old}}\) on trigonometric polynomials. By Section 2 it equals \(\mu_{\mathrm{old}}\).

Next test at frequency \(k+\ell n\), for fixed integers \(k,\ell\), and divide the stationary equation by \(n^\sigma\). Every old-shell term vanishes because its multiplier \(q_{n_j}(k+\ell n)\) is bounded independently of \(n\). Meanwhile
\[
\frac{|k+\ell n|^\sigma}{n^\sigma}\to|\ell|^\sigma,\qquad
\frac{q_n(k+\ell n)}{n^\sigma}=q(\ell+k/n)\to q(\ell).
\]
The Fourier coefficients of the lifted measures converge by weak convergence. Thus
\[
a_0c_\sigma|\ell|^\sigma
\int e^{ikv+i\ell y}\,d\widetilde\mu
+\frac{\varepsilon q(\ell)}2
\int e^{ikv}[e^{i(\ell+1)y}+e^{i(\ell-1)y}]\,d\widetilde\mu=0.
\tag{13}
\]
Disintegrate \(\widetilde\mu(dv,dy)=\mu_{\mathrm{old}}(dv)\,\nu_v(dy)\). By varying \(k\), using density of trigonometric polynomials in continuous functions, and then using countably many \(\ell\), equation (13) says that \(\nu_v\) annihilates \(\mathscr M\) on every trigonometric polynomial for \(\mu_{\mathrm{old}}\)-almost every \(v\). Uniqueness from Section 2 gives \(\nu_v=\pi\) almost everywhere. This proves (12), since every convergent subsequence has the same limit.

No interchange of an infinite Fourier series or a simultaneous limit in the old frequencies is used: the old list is held fixed while \(n\to\infty\).

## 5. Entropy increases by a fixed amount

For any continuous real \(\Phi\) on \(\mathbb T^2\), the entropy variational inequality gives
\[
\operatorname{Ent}(\mu_n\mid H)
\geq \int \Phi(v,nv)\,d\mu_n(v)
-\log\int e^{\Phi(v,nv)}\,dH(v).
\tag{14}
\]
The first integral converges by (12). For any continuous \(g\) on \(\mathbb T^2\),
\[
\int g(v,nv)\,dH(v)\longrightarrow\int g\,d(H\otimes H).
\tag{15}
\]
To see this, first take \(g=e^{ikv+i\ell y}\). The left side is zero unless \(k+\ell n=0\), which for fixed \(k,\ell\) and large \(n\) happens only for \(k=\ell=0\). Then use uniform approximation by trigonometric polynomials.

Taking the lower limit in (14), and then the supremum over continuous \(\Phi\), yields
\[
\liminf_{n\to\infty}\operatorname{Ent}(\mu_n\mid H)
\geq\operatorname{Ent}(\mu_{\mathrm{old}}\otimes\pi\mid H\otimes H)
=\operatorname{Ent}(\mu_{\mathrm{old}}\mid H)+\delta.
\tag{16}
\]
The entropy variational formula can be checked here directly from Jensen's inequality and approximation of the log density; all the invariant measures involved have smooth densities and finite entropy. Zeros of a density are handled by replacing it with \(\rho+\eta\) and sending \(\eta\downarrow0\).

Choose each new integer frequency sufficiently large that
\[
\operatorname{Ent}(\mu_{\mathrm{new}}\mid H)
\geq\operatorname{Ent}(\mu_{\mathrm{old}}\mid H)+\delta/2.
\]
The empty-shell generator has invariant measure \(H\), with entropy zero. Induction proves (2) with \(c=\delta/2\), while all ellipticity constants stay fixed.

## 6. Exact implication for a kinetic adjoint entropy route

The velocity operator descends to the circle, but the ordinary transport coefficient \(v\) does not canonically descend to a velocity circle. Thus one must not silently call \(H_x\otimes\mu_N\) a probability solution of the usual kinetic equation on \(\mathbb T_x\times\mathbb T_v\).

There are two precise interpretations. On \(\mathbb T_x\times\mathbb R_v\), the periodically extended density \(\rho_N(v)\), constant in \(x\), is a stationary **locally finite, infinite-total-mass** adjoint measure for the actual transport \(v\partial_x\); entropy (2) is computed per velocity period. Alternatively, on two tori, after explicitly replacing \(v\) by any chosen measurable representative or periodic velocity field \(\beta(v)\), the product probability \(H_x\otimes\mu_N\) is stationary because \(\beta(v)\partial_x\) annihilates the constant spatial density. This latter convention is not the target's literal transport.

Consequently a finite-mass Euclidean or kinetic entropy estimate is not contradicted merely by citing periodic stationarity. Its boundary, initial-data, and normalization hypotheses must be checked. The real-velocity finite-mass construction in IM3 below supplies a separate, literal-transport consequence, with its initial-data dependence stated.

**Not a solution of the target.** Entropy concentration in the receiving variable of a Markov kernel does not by itself defeat Hölder regularity of bounded backward solutions in their starting variables. Non-kinetic uniformly elliptic stable-like equations already illustrate that these are different properties. An additional argument would be needed to turn (2) into a violation of the requested kinetic Hölder estimate; none is supplied here.

## Suggested audit focus

1. Core characterization and uniqueness of invariant measures in Section 2.
2. The two-scale conditional-invariance argument (13).
3. The entropy lower-limit step (16), with the reference Haar graph measures varying with \(n\).
4. Whether any proposed adjoint entropy estimate actually includes the periodic stationary measures described in Section 6.

## IM2 — Strengthening: failure of uniform integrability of the invariant densities

**Status: CANDIDATE AUXILIARY RESULT — pending audit.** For every sufficiently large integer \(N\), one can choose an admissible \(N\)-shell kernel of the same form (1), its invariant probability \(\mu_N\), and a Borel set \(E_N\subset\mathbb T\) such that
\[
H(E_N)\leq\frac{2}{m^2N},\qquad
\mu_N(E_N)\geq1-\frac{36}{m^2N},
\tag{17}
\]
where \(m>0\) depends only on \(\sigma,\lambda,\Lambda\). The selected frequency list may depend on \(N\). Consequently the family of all such invariant densities is not uniformly integrable relative to Haar measure. This is stronger than entropy unboundedness and contradicts any parameter-only bound on a fixed superlinear density functional for this family.

### Positive microscopic bias

Let \(\pi\) be the microscopic invariant measure from (8), and let
\[
\psi(y)=-\cos y,\qquad m=\int_{\mathbb T}\psi\,d\pi.
\]
Taking real parts of the microscopic stationarity equation (6) at frequency \(k=1\) gives
\[
m=\frac{\varepsilon q(1)}{2a_0c_\sigma}
\left(1+\int_{\mathbb T}\cos(2y)\,d\pi(y)\right)>0.
\tag{18}
\]
The bracket is nonnegative, and equality would force \(\pi\) to be supported on the finite zero set of \(1+\cos2y\), impossible for a probability with a smooth density. Also \(m\leq1\).

### Frequency choices and moment errors

Fix the final desired number \(N\), set \(\eta=N^{-2}\), and choose the frequencies sequentially. At stage \(j\), keep the previous frequencies fixed, write \(\mu_{j-1}\) for the old invariant probability (with \(\mu_0=H\)), and set
\(\psi_i(v)=\psi(n_iv)\) for already selected \(i<j\).

By the two-scale convergence (12), an integer \(n_j>2\max_{i<j}n_i\) can be selected large enough to ensure all of the following finite list of inequalities for the new invariant measure \(\mu_j\):
\[
\left|\int\psi_j\,d\mu_j-m\right|\leq\eta,
\tag{19}
\]
\[
\left|\int\psi_i\psi_j\,d\mu_j
-m\int\psi_i\,d\mu_{j-1}\right|\leq\eta,\qquad i<j,
\tag{20}
\]
and preservation of all old first and off-diagonal second moments,
\[
\left|\int\psi_i\,d\mu_j-\int\psi_i\,d\mu_{j-1}\right|\leq\eta,\qquad i<j,
\tag{21}
\]
\[
\left|\int\psi_i\psi_\ell\,d\mu_j
-\int\psi_i\psi_\ell\,d\mu_{j-1}\right|\leq\eta,\qquad i<\ell<j.
\tag{22}
\]
For \(j=1\), only (19) is needed. Each condition is a convergence consequence for a fixed continuous test function or product of such a function with the new microscopic observable. Thus all can be met simultaneously, without assuming a convergence rate.

Iterating (19) and (21) gives, at the final stage,
\[
\left|\int\psi_i\,d\mu_N-m\right|\leq N\eta.
\tag{23}
\]
For \(i<j\), first use (20), then the old mean bound, then preservation (22) at later stages. This gives
\[
\left|\int\psi_i\psi_j\,d\mu_N-m^2\right|
\leq(2N+1)\eta.
\tag{24}
\]
(The estimate is deliberately loose: the old mean contributes at most \(N\eta\), creation contributes \(\eta\), and later stages contribute at most \(N\eta\).)
Since \(0<m\leq1\), equations (23)–(24) imply
\[
\left|\int(\psi_i-m)(\psi_j-m)\,d\mu_N\right|
\leq5N\eta,\qquad i\ne j.
\tag{25}
\]
Also \(|\psi_i-m|\leq2\), so diagonal second moments are at most \(4\).

Let \(S_N(v)=N^{-1}\sum_{i=1}^N\psi_i(v)\). Expanding the square and using (25),
\[
\int(S_N-m)^2\,d\mu_N
\leq\frac4N+5N\eta
=\frac9N.
\tag{26}
\]
Define \(E_N=\{S_N>m/2\}\). By Chebyshev's inequality,
\[
\mu_N(E_N^c)\leq\frac{4}{m^2}\int(S_N-m)^2\,d\mu_N
\leq\frac{36}{m^2N}.
\]
Under Haar measure the different integer cosine frequencies have zero means and zero pairwise correlations, with second moment \(1/2\). Therefore
\[
\int S_N^2\,dH=\frac1{2N},\qquad
H(E_N)\leq\frac4{m^2}\int S_N^2\,dH=\frac2{m^2N}.
\]
This proves (17).

### Exact logical consequence

For any fixed \(p>1\), (17) also forces the \(L^p(H)\) norms of these invariant densities to diverge, by
\[
\mu_N(E_N)\leq\|\rho_N\|_{L^p(H)}\,H(E_N)^{1-1/p}.
\]
More generally, any uniform bound \(\int\Phi(\rho_N)\,dH\leq C\) for a fixed increasing superlinear \(\Phi\) would imply uniform integrability and is therefore impossible.

This is still not a counterexample to regularity of bounded solutions of the target backward kinetic equation. Turning concentration of stationary receiving distributions into irregularity in starting variables requires a separate argument that is not supplied.

## IM3 — Real-velocity finite-mass lift, with concentrated initial data

**Status: CANDIDATE AUXILIARY CONSEQUENCE — pending audit.** Fix \(T>0\). Use the frequency lists and sets from IM2, extend the coefficients (1) periodically to real base velocities, and start the real-velocity jump process from the probability measure obtained by placing \(\mu_N\) in the single interval \([0,2\pi)\). Let its law at time \(t\) be \(\nu_{N,t}\). Then there is a radius \(R\), depending only on \(T,\sigma,\Lambda\), and Borel sets \(A_N\subset[-R,R]\), such that
\[
|A_N|\longrightarrow0,\qquad
\inf_{0\leq t\leq T}\nu_{N,t}(A_N)\geq\frac12
\quad\text{for all sufficiently large }N.
\tag{27}
\]
Each \(\nu_{N,t}\) is a probability with a density. Thus uniform integrability, and in particular any parameter-only superlinear density bound at a fixed positive time, fails even for real-velocity probability laws if arbitrary initial probabilities are allowed.

**The initial densities depend on \(N\) and already have concentration.** This result does not refute an estimate that depends on the initial density norm or initial entropy.

### Construction and modulo law

For each finite \(N\), the real process exists by the same small-Lévy-process/finite-Poisson-interlacing construction as in Section 2. Its projection modulo \(2\pi\) has generator (3). Since the projected initial law is invariant,
\[
(V_t\bmod2\pi)_\#\nu_{N,t}=\mu_N
\quad\text{for every }t\geq0.
\tag{28}
\]
The initial law is absolutely continuous. Between the finitely many proposed large jumps on each bounded time interval, additive convolution preserves absolute continuity; rejection multiplies the current density by a bounded acceptance function, and acceptance translates it for each proposed increment. Conditioning on the finite proposal history and then integrating therefore preserves absolute continuity at every time. No uniform density bound is asserted.

### Uniform real-velocity tail estimate

There is a constant \(C_\sigma\) such that for every \(R>8\pi\),
\[
\sup_N\mathbb P\left(\sup_{0\leq t\leq T}|V_t|>R\right)
\leq C_\sigma\Lambda T R^{-\sigma}.
\tag{29}
\]
To verify this, split at jump size \(R/2\). The expected number of larger jumps by time \(T\) is at most
\[
T\Lambda\int_{|w|>R/2}|w|^{-1-\sigma}dw
\leq C_\sigma\Lambda T R^{-\sigma}.
\]
The compensated sum of jumps of size at most \(R/2\) is a square-integrable martingale \(M\), with
\[
\mathbb E[M]_T
\leq T\Lambda\int_{|w|\leq R/2}w^2|w|^{-1-\sigma}dw
\leq C_\sigma\Lambda T R^{2-\sigma}.
\]
Increment evenness makes the finite-annulus compensator drift exactly zero. On the event of no larger jump, the real velocity equals \(V_0+M_t\), with \(|V_0|<2\pi\). Doob's \(L^2\) inequality gives (29), after changing the constant. All bounds are independent of the number and frequencies of the shells.

Choose a fixed \(R>8\pi\) so that the right side of (29) is at most \(1/4\). Set
\[
A_N=\{v\in[-R,R]:v\bmod2\pi\in E_N\}.
\]
This intersects only finitely many periods, so \(|A_N|\leq C_R H(E_N)\to0\). By (17), (28), and (29),
\[
\nu_{N,t}(A_N)
\geq\mu_N(E_N)-\mathbb P(|V_t|>R)
\geq1-\frac{36}{m^2N}-\frac14\geq\frac12
\]
for all sufficiently large \(N\), uniformly in \(0\leq t\leq T\). This proves (27).

### Literal kinetic transport

Take \(X_0\) uniform on a spatial circle and independent of the real-velocity process, and let \(X_t=X_0+\int_0^tV_r\,dr\) modulo that spatial period. Conditional on the entire velocity path, \(X_t\) is uniform. Hence its joint law with \(V_t\) is \(H_x\otimes\nu_{N,t}\), a finite-mass adjoint kinetic law with the actual transport coefficient \(v\). It has the same failure of velocity uniform integrability. This uses \(\mathbb T_x\times\mathbb R_v\), not a velocity torus.

Again, (27) concerns receiving distributions and arbitrary initial probabilities. It does not establish irregularity of the target's bounded classical backward solutions.



