# Scoped reconstruction of the full-energy, original-renewal, and nonkinetic results

Date: 28 October 2026.

## Status and scope

This note records the mathematical checks for Sections 12–15 of *A compactness route to all-order kinetic regularity*, whose source file is `all_order_kinetic_compactness.tex`. It consolidates the separate energy and renewal reviews and reconstructs the nonkinetic construction. The findings are internal LLM reviews, not formal verification or external peer review. No priority claim is made.

**Verdict within the stated inputs:** no substantive gap was found in the stopped full-energy identities, the localized original-renewal moment and convergence theorems, the directional-carrier statement, or the circle counterexample to generic common-generator martingale mixing. None of these results closes the unrestricted kinetic Hölder problem.

The mathematical input from the canonical failure reduction is one bounded classical function and one realizing kernel for both populations. The equation is pointwise on the stopped region, with bounded receiving values at every velocity overshoot. This pointwise input is supplied by the classical realizing-kernel approximation; it must not be inferred merely by evaluating a Lebesgue-almost-everywhere equation along a potentially singular occupation law.

Throughout the energy calculations,

$$

T=\partial_t+v\cdot\nabla_x,\qquad
L_k f=\frac12\int\delta_w^2 f\,k(z,w)|w|^{-d-\sigma}\,dw,
\qquad 0<\sigma<2,

$$

and

$$

k(z,w)=k(z,-w),\qquad \lambda\le k(z,w)\le\Lambda.

$$

No source–receiver symmetry, state regularity, small contrast, or bound on the number of radial scales is assumed. Constants need not remain uniform as $\sigma$ approaches either endpoint of $(0,2)$.

## 1. Full stopped energy and color preservation

### 1.1 Exact input

Let $0\le U\le1$ satisfy

$$

TU=L_kU+H,\qquad |H|\le\varepsilon

$$

pointwise on a neighborhood of a bounded stopped phase cylinder. Its range bound holds on the entire time-position receiving strip, with every velocity allowed. Individual compact classical derivative bounds suffice; no structural derivative estimate is used.

Use the actual backward law

$$

Z_r=(t_0-r,X_r,V_r),\qquad dX_r=-V_r\,dr,

$$

and let $\tau$ be its actual first exit capped at $T_*$. At $\tau$, retain the actual terminal or exit value, including velocity overshoots. A cemetery value must not be substituted before applying the identities.

For $c\in\{0,1\}$, put $G=|U-c|$, so $G=U$ or $1-U$, and write

$$

TG=L_kG+\widetilde H,\qquad |\widetilde H|\le\varepsilon,
\qquad \delta=E G(Z_0).

$$

The full carré du champ is

$$

\Gamma_kU(z)=\int|U(t,x,v+w)-U(t,x,v)|^2
                  k(z,w)|w|^{-d-\sigma}\,dw.

$$

There is **no factor $1/2$** here:

$$

L_k(U^2)-2UL_kU=\Gamma_kU.

$$

### 1.2 Reconstructed calculation

Localized Itô formula gives

$$

G(Z_{r\wedge\tau})=G(Z_0)+M_r
   -\int_0^{r\wedge\tau}\widetilde H(Z_a)\,da,
\qquad
\langle M\rangle_r=\int_0^{r\wedge\tau}\Gamma_kU(Z_a)\,da.

$$

The small-jump square integral is finite by the individual velocity-gradient bound; the large-jump part is finite by bounded receiving values. The displayed martingale is bounded on the stopped time interval, so localization can be removed.

For every stopping time $\theta\le\tau$ in the original filtration,

$$

E G(Z_\theta)\le\delta+\varepsilon T_*.

$$

Applying Itô to $V(g)=g(1-g)$ gives the exact identity

$$

E\int_0^\theta\Gamma_kU(Z_r)\,dr
=E V(G(Z_0))-E V(G(Z_\theta))
  +E\int_0^\theta(2G-1)\widetilde H(Z_r)\,dr.

$$

Hence

$$

\boxed{E\int_0^\tau\Gamma_kU(Z_r)\,dr
       \le E[G(Z_0)(1-G(Z_0))]+\varepsilon T_*
       \le\delta+\varepsilon T_*.}

$$

This retains every jump radius. In particular, the same right-hand side bounds
$\lambda E\int_0^\tau\int |\Delta_wU|^2|w|^{-d-\sigma}\,dw\,dr$.
The earlier source coefficient $3$ was safe but unnecessary: combining the first- and second-moment source terms before taking absolute values yields the correct sharper coefficient $1$.

The nonnegative supermartingale
$G(Z_{r\wedge\tau})+\varepsilon(T_*-r\wedge\tau)$ yields

$$

P\!\left(\sup_{r\le\tau}G(Z_r)>a\right)
\le\min\{1,(\delta+\varepsilon T_*)/a\}.

$$

Writing $d_0=\delta+\varepsilon T_*\le1$, integration gives

$$

E\sup_{r\le\tau}G(Z_r)\le d_0(1+\log(1/d_0)).

$$

An arbitrary coupling of complete path laws preserves this marginal maximum bound. The sharper $O(d_0)$ stopping-time expectation at a time defined from both paths requires preservation of the marginal martingale properties in the joint filtration. An arbitrary path coupling does not supply that property.

## 2. The residual law retains the full original energy

Reserve a finite even channel $J(w)\,dw$ with

$$

0\le J(w)\le(\lambda/2)|w|^{-d-\sigma},\qquad q=\int J<\infty.

$$

In this section the process has residual density
$k(z,w)|w|^{-d-\sigma}-J(w)$, and $\theta$ is bounded by its own actual exit and $T_*$. The discounted residual generator applied to $G$ and $G^2$ is respectively

$$

-\widetilde H-\int J(w)G(z+w)\,dw

$$

and

$$

-2G\widetilde H+\Gamma_kU-\int J(w)G(z+w)^2\,dw.

$$

Here $z+w$ changes only velocity. The second formula contains the full original $\Gamma_k$, not just the residual energy. Combining the two discounted Dynkin formulas yields

$$

\begin{aligned}
E_{\rm res}\int_0^\theta e^{-qr}\Gamma_kU(Z_r)\,dr
={}&E V(G(Z_0))-E_{\rm res}[e^{-q\theta}V(G(Z_\theta))]\\
&-E_{\rm res}\int_0^\theta e^{-qr}\int J(w)V(G(Z_r+w))\,dw\,dr\\
&+E_{\rm res}\int_0^\theta e^{-qr}(2G-1)\widetilde H(Z_r)\,dr.
\end{aligned}

$$

Both subtracted variance terms are nonnegative. Therefore

$$

\boxed{E_{\rm res}\int_0^{\tau^{\rm res}}e^{-qr}\Gamma_kU(Z_r)\,dr
\le\delta+\varepsilon T_*.}

$$

For the receiving source, assume $J(a-v)=j_0$ on the live velocities and a fixed absolute receiving annulus $A$. If $\nu(dt,dx)$ is discounted projected occupation in **elapsed** time, the correct formula is

$$

j_0\int\!\int_A G(t_0-t,x,a)\,da\,\nu(dt,dx)
\le\delta+\varepsilon T_*.

$$

The pullback $t_0-t$ is essential. A formula with $G(t,x,a)$ under this elapsed-time convention has a time-variable mismatch.

This estimate controls receiving values. To restart a branch there and use its equation afterward, the equation cylinder must first be enlarged to contain those receiving velocities and the subsequent stopped path. The canonical receiving annulus lies outside the first killed velocity ball. Values in that annulus alone do not provide an equation there.

## 3. Product commutators and finite coefficient costs

For a bounded smooth velocity test $\psi$, set

$$

\mathcal B_k(U,\psi)=\int\Delta_wU\,\Delta_w\psi\,
                          k(z,w)|w|^{-d-\sigma}\,dw.

$$

The exact product identity is

$$

(T-L_k)(\psi U)=\psi H-UL_k\psi-\mathcal B_k(U,\psi).

$$

Splitting at $|w|=1$ gives

$$

\Gamma_k\psi\le C_\psi,
\qquad C_\psi=\Lambda|\mathbb S^{d-1}|
\left(\frac{\|\nabla\psi\|_\infty^2}{2-\sigma}
       +\frac{4\|\psi\|_\infty^2}{\sigma}\right).

$$

Two applications of Cauchy–Schwarz give

$$

E\int_0^\tau|\mathcal B_k(U,\psi)(Z_r)|\,dr
\le\sqrt{T_*C_\psi(\delta+\varepsilon T_*)}.

$$

The same estimate holds in discounted residual occupation. Removing the discount from the residual estimate costs $e^{qT_*/2}$, not $e^{qT_*}$, in this square-root bound. Bounded cutoffs agreeing with velocity polynomials on the live ball are allowed, provided their actual bounded overshoot values are retained.

More generally, for an even relative coefficient change $\widetilde k=(1+b)k$, $1+b\ge0$, finite cost

$$

\mathcal A_b=E\int_0^\tau\!\int b(Z_r,w)^2
                  k(Z_r,w)|w|^{-d-\sigma}\,dw\,dr

$$

implies

$$

E\int_0^\tau|(L_{\widetilde k}-L_k)U(Z_r)|\,dr
\le\sqrt{\mathcal A_b(\delta+\varepsilon T_*)}.

$$

This is under the original law. A changed generator needs a separate change-of-occupation argument. An arbitrary small-jump coefficient replacement can have infinite $\mathcal A_b$; a cutoff at radius $r_n$ supplies only an error $C\sqrt{\alpha_n r_n^{-\sigma}}$, without a relation making it vanish.

The product estimate controls multiplication by a fixed velocity test. It does not justify differentiating or translating the velocity variable to use $[\partial_{v_i},T]=\partial_{x_i}$. Translation introduces shifted coefficients and shifted occupation; differentiation can introduce a derivative of a merely measurable coefficient. A spatial transport chain rule is still unpaid.

## 4. Sharp localized moments for original-jump renewals

### 4.1 Definition and stopping convention

Let one fixed kinetic martingale law satisfy $dX_t=-V_tdt$, with predictable even jump density

$$

K_t(w)=k_t(w)|w|^{-d-\sigma},\qquad \lambda_0\le k_t(w)\le\Lambda.

$$

History dependence is allowed. Stop at the actual first exit from a bounded phase domain or at a fixed terminal time, and call this time $\tau$. Let

$$

\mu(f)=E\int_0^\tau e^{-q_0t}f(t,X_t,V_t)\,dt,
\qquad q_0\ge0.

$$

Mark a finite fixed increment density $J\le K_t$, of total rate $q$, by independent thinning of actual original jumps. This marks the path without changing its continuation. The channel need not be even because it is not subtracted from the generator.

The stopped jump measure includes an original jump that causes exit. If tagged, it has a zero-length child. This convention gives compensator $q\mathbf1_{t\le\tau}dt$, which equals $q\mathbf1_{t<\tau}dt$ as a time measure. Omitting exit-causing tags would require revising the exact compensator.

For a Borel set $B$ contained in a compact interior time/phase region, births use the pre-jump state $(s,X_s,V_{s-})$. Define

$$

\eta_{q,\ell,B}(f)=\frac1{q\ell}E\sum_{s\in N}\mathbf1_B(s,X_s,V_{s-})
 \int_s^{(s+\ell)\wedge\tau}e^{-q_0t}f(t,X_t,V_t)\,dt.

$$

Fubini identifies the density $w=d\eta/d\mu$ as the conditional expectation of $W_{\ell,B}(t)/(q\ell)$ given the observed state, where $W$ counts births in $(t-\ell,t]$. Hence $\eta\ll\mu$.

### 4.2 Exact factorial calculation

Conditional Jensen gives

$$

\int w^p\,d\mu\le(q\ell)^{-p}E\int_0^\tau e^{-q_0t}W(t)^p\,dt.

$$

For the falling factorial $(W)_j$, anchor the earliest of the $j$ births at $s$. At receiving age $a\le\ell$, iterated compensation bounds the expected number of increasing future $(j-1)$-tuples by $(qa)^{j-1}/(j-1)!$. Later birth restrictions can be dropped in an upper bound. Exact integration in age gives

$$

\begin{aligned}
E\int_0^\tau e^{-q_0t}(W(t))_j\,dt
&\le j!\int_0^\ell\frac{(qa)^{j-1}}{(j-1)!}\,da\;q\mu(B)\\
&=(q\ell)^j\mu(B).
\end{aligned}

$$

Expanding $W^p=\sum_{j=1}^pS(p,j)(W)_j$ proves

$$

\boxed{\int w^p\,d\mu\le C_p(q\ell)\mu(B),
\qquad C_p(z)=\sum_{j=1}^pS(p,j)z^{j-p}.}

$$

In particular,

$$

\boxed{\int w^2\,d\mu\le\bigl(1+(q\ell)^{-1}\bigr)\mu(B).}

$$

The leading constant is $1$. The earlier bound with leading constant $2$ was safe but loses the exact age integral. No conditional Poisson law, Markov assumption, or independent replacement of the future is used. Another conditional Jensen inequality proves the same bound after projection onto $(t,x)$.

The localization factor $\mu(B)$ remains after normalizing both parent and child by birth mass. Such normalization does not by itself make a sequence of normalized parents locally tight.

For a nonnegative age weight $h\in L^1\cap L^2$, $H=\int h>0$, the same proof gives

$$

\int w_{q,h,B}^2\,d\mu\le
\left(1+\frac{\int h^2}{qH^2}\right)\mu(B).

$$

The cross-term identity is
$2\int_0^\infty h(a)\int_0^a h(a-r)dr\,da=H^2$.
For weights supported in $[0,\ell]$, $\int h^2/H^2\ge1/\ell$, with equality for a flat weight. This optimizes this upper bound only; it is not a lower bound for every actual conditional density.

## 5. Fixed-parent Borel convergence and directional children

Take a positive-measure sector $C\subset\{1<|z|<2\}$ and mark

$$

J_\epsilon(w)=\frac{\lambda_0}{2}|w|^{-d-\sigma}
                   \mathbf1_{w/\epsilon\in C},
\qquad q_\epsilon=c_C\epsilon^{-\sigma}.

$$

Let $\ell_\epsilon\to0$. The conditional even-kernel maximal bound after an actual tag is

$$

P\!\left(\sup_{a\le\ell_\epsilon}
 |V_{(s+a)\wedge\tau}-V_s|>r\mid\mathcal F_s\right)
\le C\Lambda\ell_\epsilon r^{-\sigma}.

$$

Separating large jumps and the compensated small-jump martingale proves it directly from the characteristics. Fixed interior birth margins control early exit. Thus continuous receiving tests approach their birth values; compensation identifies the weak measure limit as $\mu|_B$.

If $\liminf q_\epsilon\ell_\epsilon>0$, the moment theorem gives uniform relative $L^p$ bounds. For the **fixed finite parent $\mu$**, density of continuous functions in $L^{p'}(\mu)$ then proves

$$

w_\epsilon\rightharpoonup\mathbf1_B\text{ in }L^p(\mu),
\qquad \eta_\epsilon(E)\to\mu(B\cap E)

$$

for every fixed Borel $E$ and $1<p<\infty$. No closedness or boundary-null assumption on the carrier is needed.

If $q_\epsilon\ell_\epsilon\to\infty$, then $C_p(q_\epsilon\ell_\epsilon)\to1$. Weak lower semicontinuity and the matching upper norm bound give convergence of norms; uniform convexity yields strong $L^p$ convergence, with interpolation supplying every finite $p>1$.

These conclusions do not automatically persist under varying parents, normalized shrinking birth sets, or moving carriers. No convergence rate is asserted. Children from different sectors of one parent approach that parent's birth restriction; this is not cross-color overlap.

For directional children, instead take $\ell_\epsilon=\theta\epsilon^\sigma$ with fixed small $\theta$, and retain

$$

G_s^\epsilon=\{\sup_{r\le\ell_\epsilon}|V_{s+r}-V_s|
                    \le\delta\epsilon,\ s+\ell_\epsilon<\tau\}.

$$

Choose $\theta$ so that the conditional probability is at least $\kappa=3/4$, and observe only ages $a\in[\ell_\epsilon/2,\ell_\epsilon]$. The good-child measure is dominated by the full child measure. Every weak relative-density limit $h$ satisfies

$$

(\kappa/2)\mathbf1_B\le h\le(1/2)\mathbf1_B.

$$

Goodness depends on the future; it is not a predictable thinning. The proof correctly takes conditional expectations at the tag before compensating the remaining predictable birth weight.

For a tagged increment $\epsilon z$, with $v=V_{s-}$, the pathwise bounds are

$$

\left|\frac{V_{s+a}-v}{\epsilon}-z\right|\le\delta,
\qquad
\left|\frac{X_{s+a}-X_s+av}{a\epsilon}+z\right|\le\delta.

$$

For a fixed monokinetic component $v=u(t,x)$, compensation transfers the graph identity to almost every birth. Borel-carrier convergence makes the good-child mass outside that component tend to zero; on the receivers remaining in the component, occupation domination gives the graph identity almost everywhere. The resulting normalized relations permit order-$\epsilon$ changes in $u$. Lusin approximation gives only unscaled $o(1)$, not $o(\epsilon)$. A Borel graph is not known to remain monokinetic under kinetic blowup. Birth and receiver times also differ, so these pairs cannot simply be inserted into a same-time logarithmic coupling budget.

Finally, full-age persistence forbids every subsequent jump larger than $2\delta\epsilon$. Its live rate is bounded below by $c\lambda_0(\delta\epsilon)^{-\sigma}$. The stopped survival exponential therefore gives

$$

P(G_s^\epsilon\mid\mathcal F_s)
\le\exp[-c\lambda_0\ell_\epsilon(\delta\epsilon)^{-\sigma}].

$$

Consequently this specified good-child mass vanishes in the strong-averaging regime $q_\epsilon\ell_\epsilon\to\infty$. This is a limitation of the specified full-age event, not a theorem excluding other endpoint controls or mixing constructions. Similarly, the defect $(q_\epsilon\ell_\epsilon)^{-1}\asymp\epsilon^\sigma/\ell_\epsilon$ in the established bound cannot be $o(\epsilon^2)$ when $\sigma<2$ and $\ell_\epsilon\to0$; this is not a lower bound on the actual conditional variance.

## 6. Nonkinetic same-source segregation: the reconstructed proof chain

### 6.1 Exact statement

For every $0<\sigma<2$ and $0<\lambda<\Lambda$, there exists a Borel increment-even kernel $\widehat k(v,w)$ on the circle $\mathbb T=\mathbb R/(2\pi\mathbb Z)$, satisfying the original bounds $\lambda\le\widehat k\le\Lambda$, and two actual càdlàg martingale laws $Q_0,Q_1$ for its circle generator. Both start from Haar probability $H$. There are disjoint Borel Haar-null sets $A_0,A_1$ such that

$$

E_{Q_i}\int_0^T\mathbf1_{A_i^c}(V_t)\,dt=0
\quad\text{for every }T<\infty.

$$

Real increments are used in the generator and periodic tests are evaluated modulo $2\pi$. The claim concerns velocity-time occupation. It has no spatial transport variable.

### 6.2 Finite shells and the microscopic limit

Set $a_*=(\lambda+\Lambda)/2$, $e_*=(\Lambda-\lambda)/2$, and choose integers $n_{j+1}>2n_j$. Define

$$

k_N(v,w)=a_*+e_*\sum_{j\le N}
\mathbf1_{1/n_j\le|w|<2/n_j}\cos(n_jv).

$$

Disjoint shells preserve ellipticity. Below the smallest shell the process has a constant stable small-jump kernel; the remaining finite-rate proposals construct a Feller process. A fixed Haar-reset channel gives uniqueness of its invariant probability $\mu_N$.

Let

$$

c_\sigma=\int(1-\cos w)|w|^{-1-\sigma}dw,\quad
Q(\xi)=\int_{1\le|w|<2}(1-\cos(\xi w))|w|^{-1-\sigma}dw.

$$

The shell multiplier is $Q_n(k)=n^\sigma Q(k/n)$. For fixed $k$, it is $O(k^2n^{\sigma-2})$; for fixed $n$, it is bounded in $k$. Fourier stationarity is

$$

a_*c_\sigma|k|^\sigma m_N(k)
+\frac{e_*}{2}\sum_{j\le N}Q_{n_j}(k)
[m_N(k+n_j)+m_N(k-n_j)]=0.

$$

Iterating this identity gives arbitrary polynomial Fourier decay, hence smooth finite-shell invariant densities. Trigonometric tests are a core by Fejér approximation for the constant generator and bounded perturbation for the finite shells. Annihilating those tests therefore characterizes invariance.

The one-shell microscopic invariant probability $\pi$ has a positive bias

$$

m=\pi(-\cos v)=\frac{e_*Q(1)}{2a_*c_\sigma}
[1+\pi(\cos2v)]>0.

$$

The last inequality follows because a smooth probability cannot be carried by the finite zero set of $1+\cos2v$.

For a fixed old shell list and a new frequency $n\to\infty$, testing at fixed Fourier frequencies identifies the old marginal. Testing at $k+\ell n$, then dividing by $n^\sigma$, identifies each conditional microscopic law with $\pi$, using uniqueness and the trigonometric core. Thus

$$

(v,nv)_\#\mu_{{\rm new},n}\rightharpoonup\mu_{\rm old}\otimes\pi.

$$

### 6.3 A singular invariant measure for one fixed infinite kernel

A diagonal choice preserves old first and off-diagonal second moments with summable errors. If $\psi_j=-\cos(n_jv)$, the limiting probability satisfies, for suitable $\delta_j$ with $\sum j\delta_j<\infty$,

$$

|\mu(\psi_j)-m|\le\delta_j,
\qquad
|\mu(\psi_i\psi_j)-\mu(\psi_i)\mu(\psi_j)|\le3\delta_j\quad(i<j).

$$

For $S_N=N^{-1}\sum_{j\le N}\psi_j$, these bounds give

$$

\mu((S_N-m)^2)\le C/N,\qquad H(S_N^2)=1/(2N).

$$

Chebyshev and Borel–Cantelli along dyadic $N$ give a Borel set $A$ with $\mu(A)=1$ and $H(A)=0$. The entire invariant measure is singular.

The infinite generator satisfies, for smooth periodic $\phi$,

$$

\|(L_\infty-L_N)\phi\|_\infty
\le C\|\phi''\|_\infty\sum_{j>N}n_j^{\sigma-2}\to0.

$$

Hence $L_\infty\phi$ is continuous and $\mu L_\infty=0$. Choose a translate $\mu_\theta$ with $\mu_\theta(A)=0$, and glue $k_\infty$ on $A$ to its translate on $A^c$. This yields one Borel kernel and disjoint Haar-null occupation carriers.

### 6.4 Actual laws and the common initial source

Let $P=2\pi$, and reserve

$$

J(w)=j_0\mathbf1_{P<|w|<2P},\qquad
0<j_0\le\lambda/[2(2P)^{1+\sigma}],\qquad q=2Pj_0.

$$

Modulo the circle its operator is exactly $q(H-I)$; subtracting it retains residual lower ellipticity $\lambda/2$. Add a fair flag that flips at these resets. The finite-shell tagged laws started from $\mu_N$ times a fair flag have constant marginals.

Embedding the circle and flag into $\mathbb R^3$ gives uniformly bounded coordinate drift and jump second-moment rate. Therefore

$$

E|Y_{\tau+h}-Y_\tau|^2\le C(h+h^2)

$$

for bounded stopping times. Compact containment and these bounds give càdlàg tightness. Uniform convergence of the smooth test generators to continuous generators passes the martingale identities to a constant-marginal path law. The translated law is constructed in the same way.

**The order of operations matters:** first take the path limit with continuous test generators; then glue the coefficient on exact occupation carriers. Fubini makes the generator integrals unchanged on each law. There is no unjustified weak passage through the glued Borel coefficient.

The flag makes the finite reset channel identifiable, with marked compensator $q\,dt\,H(dv')$. If $S$ is its first flip, then

$$

P(S>t)=e^{-qt},\qquad ES=1/q,\qquad \mathcal L(V_S)=H.

$$

The last assertion follows by compensating the first reset. Shift each path by $S$ and forget the flag. Bounded smooth tests, bounded test generators, and $ES<\infty$ justify optional sampling, so the shifted laws solve the same circle martingale problem and start from $H$. No Markov property is required. Almost-sure zero occupation outside each carrier holds on the entire time line and hence on intervals beginning at the random $S$.

This completes the actual-law construction directly. It does not need a superposition theorem, Palm theory, or a Markov-selection theorem.

### 6.5 Exact limitations

The construction refutes a generic mixing assertion for arbitrary martingale solutions of a common Borel generator. It does **not** refute the original kinetic regularity estimate. In particular:

- There is no literal spatial transport or assertion about projected $(t,x)$ occupation.
- The two laws are not asserted to belong to one common Markov selection or the same prescribed approximation of the glued kernel.
- No canonical logarithmic cross-coupling budget is asserted.
- Velocity segregation cannot be substituted for kinetic spatial segregation.
- The real-line lift discussed in exploratory notes is not part of the manuscript theorem or this audit verdict.

## 7. Correction ledger and prohibited inferences

| Item | Final statement to preserve |
|---|---|
| Full-energy source cost | $\delta+\varepsilon T_*$; combine the two source terms before taking absolute values. |
| Residual energy | The integrand is the full original $\Gamma_k$, with the observation discount retained. |
| Jump exit | Retain the actual overshoot value; marked exit-causing jumps have zero-length children. |
| Receiving source time | Use $G(t_0-t,x,a)$ when occupation time is elapsed time. |
| Restarted branches | Enlarge the equation region before approximation; receiving values alone are insufficient. |
| Quadratic renewal constant | $1+(q\ell)^{-1}$, from the exact receiving-age integral. |
| Renewal stochastic input | Predictable rate and iterated compensation; no conditional Poisson or Markov assumption. |
| Borel-carrier convergence | A fixed parent and fixed interior birth set; no uniform rate for changing carriers. |
| Strong relative convergence | Children converge to their own parent restriction, not to a common cross-color measure. |
| Directional retention | A separate natural-age regime; full-age persistence vanishes in the strong-averaging regime. |
| Rough graph field | An $o(1)$ conclusion is not $o(\epsilon)$; no tangent graph compactness is supplied. |
| Coupled stopping | Original-filtration bounds require coadaptedness to apply at a joint stopping time. |
| Product versus bracket | Multiplication is controlled; velocity translation/differentiation remains uncontrolled. |
| Circle counterexample | Nonkinetic, arbitrary martingale-law scope; no kinetic classical counterexample. |
| Review status | Scoped internal reconstruction, not formal verification or a certificate for the full theorem. |

## 8. Remaining dynamical obligation

The earlier compactness argument gives solution-selected limiting projected occupations $\nu^0\perp\nu^1$, together with a universal logarithmic bound on same-time subcouplings. Its actual-law reconstruction and information estimates are separate prior arguments; this note does not silently enlarge their audit scope.

A sufficient final construction would produce

$$

\eta_n^i=f_n^i\nu_n^i,\qquad
\sup_n\int|f_n^i|^p\,d\nu_n^i<\infty\quad(p>1),
\qquad \eta_n^0,\eta_n^1\rightharpoonup\eta\ne0.

$$

Passing Hölder's inequality to the weak limit would imply $\eta\ll\nu^0$ and $\eta\ll\nu^1$, contradicting singularity. The renewal theorem supplies a relative integrability mechanism, but does not construct this common limit.

Alternatively, a justified transport chain rule for the limiting Borel color could force spatial rigidity. The formal observation that a spatial label has zero velocity jump operator does not provide that chain rule. The canonical initial distribution, time horizon, domain margins, equation region, and classical selection information must remain part of the problem.

**The unrestricted all-order target remains unresolved.** No result in this note supplies the missing common spatial occupation or transport chain rule.

## 9. Repository exposition and provenance

The complete [compactness manuscript](manuscripts/all_order_kinetic_compactness.pdf) is the primary exposition; its [standalone TeX source](manuscripts/all_order_kinetic_compactness.tex) contains the exact statements and proofs. The three groups reconstructed above are located as follows:

1. **Stopped full jump energy and tested commutators:** Section 12, including the original and residual variance identities, receiving source, and finite-cost perturbation estimate.
2. **Original renewals with a localized relative moment budget:** Section 13, including factorial moments, random ages, fixed-parent Borel convergence, strong convergence, directional children, and persistence limitation.
3. **Same-source nonkinetic segregation:** Section 14, including finite shells, the two-scale invariant law, singular limit, actual tagged paths, and first-reset shift.

Section 15 supplies the manuscript status and remaining implication. The [review archive](audits/README.md) preserves the earlier scoped reconstructions. [FRONTIER.md](FRONTIER.md) reconciles this source snapshot with the later repository results. Exploratory notes do not override the final statements or enlarge the audit scope.

The canonical source used when these additions were developed was repository commit `055480d0f65a62d408e1dc4648bffb9277e7092a`. Relevant immutable inputs include:

| Input file | Content blob |
|---|---|
| `canonical_same_clock_overlap_reduction_20261027a.md` | `04968ccba7b34aa3f147df2648ad9d970a3085e4` |
| `logarithmic_near_meeting_budget_20261027a.md` | `984b9a4fe173fcb33546a62e9c9fc709963c1ac1` |
| `original_renewal_cone_emission_20261026b.md` | `b1e1c4cd5325ec86abbfb53a0bdc2786cd674757` |
| `relative_variance.md` | `854be8fe588980b148089e34f8250469fbaabb62` |
| `invariant_measure_probe.md` | `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676` |

Repository integration must preserve later work already present on the destination branch. These additions do not reopen approximation gaps already closed by the two-sided classical approximation and related receiving-compact results, and they do not supersede the repository's additional restricted-kernel theorems or reset-based research routes.
