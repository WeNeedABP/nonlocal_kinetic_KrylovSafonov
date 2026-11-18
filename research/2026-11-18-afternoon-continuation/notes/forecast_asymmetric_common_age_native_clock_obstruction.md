# AOC30 — A common-age asymmetric native-current obstruction with every stable mark retained

**18 November 2026, version 1.** Proved auxiliary counter-calibration. It rules out a proposed arbitrary-prior, instantaneous asymmetric current estimate with a vanishing \(Cp\theta^{-\sigma/2}\) defect. The SAME minority height and original row are used at every age in a fixed band. It does not supply an actual full-future sharp kinetic solution, an attainable CPB/OHE evolved population, or a counterexample to the repository's target.

The calculation includes the true minority receiving exponential, its actual tangent, and the minimal favorable own-selector curvature clock. No Gaussian growing tail is discarded. A finite Euclidean velocity-prior realization is given below. The missing full physical-time hypothesis is stated explicitly.

Sources and motivation: TSCF30 dd10608b49a555db23ca074d8d8cd01980cc0523; HVP30 v2 13ea526615e62a32e0ded1a95a449a7b86fa2fc0; RHC30 5542ec3c38c7dcca88b003870e9fe1609bdf55b1; the own-tag selector interface OHE30 22396f724ac817ea087d852d3bdc975b38d33e93. The proof below is independent of any unproved native Fisher comparison.

## 1. A periodic calibration with actual original probability measures

Work first on the velocity circle \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), with probability Lebesgue measure \(dm=dv/(2\pi)\). Every periodic function below is evaluated on the whole real velocity-mark line. Define
\[
 {\cal L}_\sigma h(v)
 ={1\over2}\int_{\mathbb R}
       [h(v+w)+h(v-w)-2h(v)]\,{|dw|\over |w|^{1+\sigma}},
 \qquad0<\sigma<2 .
\]
Thus
\[
 {\cal L}_\sigma\cos v=-c_\sigma\cos v,\qquad
 c_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}dw>0.
 \tag{1}
\]
There is no large-mark truncation in this convention.

Fix \(0<\lambda<\Lambda\), \(m=(\Lambda+\lambda)/2\), and
\(\Delta=\Lambda-\lambda\). Fix a compact age-variance interval
\[
 0<\tau_-\le\tau\le\tau_+<\infty.
\]
Choose \(f(v)=a\cos v\), where \(a>0\) will be small depending on this interval and on the contrast. Require \(\tau_+a<1/4\).

The ORIGINAL two probability measures are simply
\[
 \mu_0=\mu_1=dm.
\]
Only the minority is height-weighted:
\[
 H_1(v)=c\alpha[a-f(v)]\ge0,\qquad
 \delta_1=cp\alpha,\qquad
 g_1(v)=e^{-H_1/\delta_1}=e^{[f(v)-a]/p},
 \tag{2}
\]
\[
 \nu_0=\mu_0,\qquad \nu_1=g_1\mu_1.
\]
Here \(c>0\) is fixed, and \(p\downarrow0\). In particular
\[
 0\le H_1\le2ca\alpha,\qquad E_{\mu_1}H_1=ca\alpha .
 \tag{3}
\]
There is no large original mean-height population hidden in this construction.

Let \(P_t\) denote convolution with the periodic Gaussian of variance \(t\). The observation covariance at age \(\tau\) is \(p\tau\). Put
\[
 Q_{0,\tau}=1,\quad
 Q_{1,\tau}=P_{p\tau}g_1,\quad
 F_{p,\tau}=Q_{1,\tau}^{\,p},
 \quad E_{p,\tau}=\int F_{p,\tau}\,dm.
\]
The exact active coefficients and their backprojections are
\[
 b_{0,\tau}=Q_{1,\tau}^{\,p},\qquad
 b_{1,\tau}=Q_{1,\tau}^{\,p-1},\qquad
 C_{i,\tau}=P_{p\tau}b_{i,\tau}.
\]
Define the ACTUAL first-variation sender weight
\[
 B_{p,\tau}(v)=g_1(v)C_{1,\tau}(v).
 \tag{4}
\]
Fubini gives \(\int B_{p,\tau}dm=E_{p,\tau}\).

Every ratio and coefficient is bounded at fixed \(p>0\):
\(e^{-2a/p}\le Q_{1,\tau}\le1\).
Their bound may depend on \(p\); the full stable receiving currents nevertheless exist as ordinary paired integrals because the functions are smooth and periodic.

## 2. Exact same-height receiving identity

The true minority receiving increment is
\[
 u_1(v,w)=\log{g_1(v+w)\over g_1(v)}
         ={f(v+w)-f(v)\over p}.
 \tag{5}
\]
It is independent of the observation age. It comes from one actual function and obeys the receiver cocycle.

The key receiving identity is EXACT:
\[
 g_1(v)e^{u_1(v,w)}C_{1,\tau}(v+w)
             =B_{p,\tau}(v+w).
 \tag{6}
\]
Thus the actual minority current, including its true height tangent, equals
\[
\begin{split}
 N_{1,p,\tau}
 &=p\int dm(v)\int q_1(v,w)\,
       g_1(v)\bigl[e^{u_1}C_{1,\tau}(v+w)
                      -C_{1,\tau}(v)-u_1C_{1,\tau}(v)\bigr]
                      {|dw|\over |w|^{1+\sigma}}\\
 &=p\int {\cal L}_{q_1}B_{p,\tau}\,dm
   -{1\over2}\int dm(v)\int
            B_{p,\tau}(v)q_1(v,w)\delta_w^2f(v)
                       {|dw|\over |w|^{1+\sigma}} .
\end{split}                                                    \tag{7}
\]
Both lines are first read on one paired finite annulus and then passed to the full stable integral. Formula (7) is not a subtraction of infinite receiving terms.

The majority row may be any positive constant \(q_0\). Since its original law is uniform and it has no field-height weight,
\[
 N_{0,p,\tau}
 =(1-p)q_0\int{\cal L}_\sigma C_{0,\tau}\,dm=0.
 \tag{8}
\]
The output-conditional reserves and the compressed reserve are already included in (7). No assertion that every original outputwise \(\psi\) vanishes is used.

## 3. The own selector and the compatible favorable clock

For the moment use the exact sign selector
\[
 q_1(v,w)=m+{\Lambda\over2}
                   \operatorname{sgn}(\delta_w^2f(v)),\qquad
 k_1(v,w)=m+{\Delta\over2}
                   \operatorname{sgn}(\delta_w^2f(v)).
 \tag{9}
\]
They are increment-even; \(q_1\in[\lambda/2,\Lambda+\lambda/2]\) and
\(k_1\in[\lambda,\Lambda]\). Because
\(\delta_w^2H_1=-c\alpha\delta_w^2f\), this is precisely the favorable own-height orientation.

At this single physical time prescribe the original-row source jet
\[
 T H_1=-{\cal L}_{k_1}H_1.
\]
Then the selected generator satisfies
\[
 (T+{\cal L}_{q_1})H_1=-K_1,\qquad
 K_1={\lambda c\alpha\over4}
        \int|\delta_w^2f|\,{|dw|\over|w|^{1+\sigma}} .
 \tag{10}
\]
The corresponding positive exponential clock contribution is
\[
 {p\over\delta_1}\int B_{p,\tau}K_1\,dm
 ={\lambda\over4}\int dm(v)\int
      B_{p,\tau}(v)|\delta_w^2f(v)|
                      {|dw|\over|w|^{1+\sigma}} .
\]

Consequently the COMPLETE native jump-plus-clock current is
\[
\boxed{\begin{split}
 {\cal N}_{p,\tau}
 &=p\int{\cal L}_{q_1}B_{p,\tau}\,dm\\
 &\quad-{m\over2}\int dm(v)\int
             B_{p,\tau}(v)\delta_w^2f(v)\,{|dw|\over|w|^{1+\sigma}}\\
 &\quad-{\Delta\over4}\int dm(v)\int
             B_{p,\tau}(v)|\delta_w^2f(v)|
                                      \,{|dw|\over|w|^{1+\sigma}} .
\end{split}}                                                    \tag{11}
\]
In particular, the actual favorable clock has not been omitted.

For a smooth classical selector replace \(\operatorname{sgn}(D)\) by
\[
 \psi\!\left({cD\over\alpha\min(|w|^2,1)}\right),
 \qquad \psi(s)=s/\sqrt{1+s^2},
\]
in BOTH rows (9). Prescribe \(T H_1=-{\cal L}_{k_1}H_1\) with that smooth row. The exact clock is then
\[
 K_1={\lambda c\alpha\over4}
       \int\delta_w^2f\,
          \psi\!\left({c\delta_w^2f\over
                        \alpha\min(|w|^2,1)}\right)\nu(dw)\ge0.
\]
The last term in (11) has the same smooth replacement for
\(|\delta_w^2f|\). Dominated convergence gives (11) as
\(\alpha\downarrow0\), uniformly along the small-\(p\) limits below. The domination is a constant times
\(\min(|w|^2,1)|w|^{-1-\sigma}\).
Thus this is not an artifact of a discontinuous sender row.

This supplies an admissible instantaneous original-row source jet. It does not extend that jet to a whole future strip with the repository's sharp-field bounds.

## 4. Uniform two-stage Gaussian asymptotics

For each \(\tau\), the map
\[
 y=v-\tau f'(v)
\]
is a smooth periodic diffeomorphism. Write its inverse as \(v=v_\tau(y)\), and define
\[
 A_\tau(v)=1-\tau f''(v)>0,\qquad
 S_\tau(y)=f(v_\tau(y))
                 -{\tau\over2}f'(v_\tau(y))^2.
 \tag{12}
\]
A direct Gaussian Laplace calculation gives
\[
 Q_{1,\tau}(y)
 =A_\tau(v_\tau(y))^{-1/2}
      \exp[(S_\tau(y)-a)/p]\,[1+O(p)].
 \tag{13}
\]
The relative remainder and a prescribed finite number of its derivatives are uniformly \(O(p)\) on the circle and on the whole fixed tau interval.

For completeness, the phase in the first Gaussian integral is
\(f(v)-(y-v)^2/(2\tau)\). Its second derivative is at most
\(-3/(4\tau_+)\), so it has exactly one maximizing lift. Its stationary equation is the map in (12). Taylor expansion in a \(\sqrt p\) neighborhood gives (13); outside that neighborhood uniform strict concavity gives a Gaussian majorant. The same argument after parameter differentiation proves the stated uniform derivative remainders.

The second integral defining \(C_{1,\tau}\) has phase
\[
 S_\tau(y)+{(y-v)^2\over2\tau}.
\]
Its unique minimizer is \(y=v-\tau f'(v)\); its minimum is \(f(v)\), and its Hessian there is
\[
 {1\over\tau A_\tau(v)}.
\]
Combining this Hessian factor with the amplitude in (13) gives
\[
 C_{1,\tau}(v)
 =e^{-[f(v)-a]/p}\,
       A_\tau(v)\exp\!\left[f(v)
                     -{\tau\over2}f'(v)^2-a\right]\,[1+O(p)].
\]
Therefore
\[
\boxed{\quad
 B_{p,\tau}\longrightarrow
 B_\tau:=(1-\tau f'')
             \exp[f-\tau(f')^2/2-a]
 \quad\hbox{in }C^2(\mathbb T),
 \quad}                                                       \tag{14}
\]
uniformly over the age band.

In particular \(B_{p,\tau}\) and its first two derivatives are uniformly bounded, and \(E_{p,\tau}\) stays bounded above and below by positive constants. These facts are about the actual weighted sender profile, not an independently chosen replacement prior.

## 5. Strictly adverse full stable current, uniformly in the age band

Uniform \(C^2\) convergence in (14) pays every mark by the integrable
\(\min(|w|^2,1)\) majorant. The first term in (11) tends to zero. Thus
\[
 {\cal N}_{p,\tau}\longrightarrow
 -m\int B_\tau{\cal L}_\sigma f\,dm
       -{\Delta\over4}\int B_\tau
              \int|\delta_w^2f|\,\nu(dw)\,dm .
 \tag{15}
\]
For \(f=a\cos v\),
\[
 \int|\delta_w^2f(v)|\,\nu(dw)
                 =2a c_\sigma|\cos v|.
\]
The limit is consequently
\[
 c_\sigma\left[
    m a\int B_\tau\cos v\,dm
       -{\Delta a\over2}\int B_\tau|\cos v|\,dm\right].
 \tag{16}
\]
Uniformly over the fixed tau interval,
\[
 B_\tau(v)
 =1-a+(1+\tau)a\cos v+O(a^2).
\]
Hence the first term in the bracket is \(O(m(1+\tau_+)a^2)\), while the second is
\[
 -{\Delta a\over\pi}+O(\Delta a^2).
\]
Choose one fixed
\(a=a(\lambda,\Lambda,\tau_-,\tau_+)>0\) sufficiently small. There is then a fixed \(\eta_*>0\) such that
\[
 \boxed{\qquad
 {\cal N}_{p,\tau}\le-\eta_*
 \quad\hbox{for all sufficiently small }p
 \hbox{ and every }\tau\in[\tau_-,\tau_+].
 \qquad}                                                   \tag{17}
\]
The smoothed own selectors obey the same strict bound once alpha is small.

This is a SAME-height and SAME-row age-band construction. It does not refit the minority field to a separate age. Integrating (17) against any fixed nonzero nonnegative age weight preserves a strict negative limit.

At covariance amplitude \(\theta\asymp p\), a proposed defect
\(Cp\theta^{-\sigma/2}E\) tends to zero like
\(p^{1-\sigma/2}\) for EVERY \(0<\sigma<2\). It therefore cannot bound (17), even if no positive Fisher or copy term is requested on the right. A theorem requiring a positive fraction of the copy is stronger and fails on this same arbitrary-prior calibration.

## 6. Finite Euclidean velocity priors and complete tails

The torus is only a convenient exact calculation; bounded ratios allow a finite Euclidean approximation without a Gaussian receiving divergence.

Fix \(p>0\) and the strict negative margin obtained above. On \(\mathbb R\), replace both original uniform priors by the same broad probability Gaussian \(G_{R^2}\), and retain the same periodic height \(H_1\), the same rows, and the same Gaussian observation variance \(p\tau\). Then
\[
 Q_{0,R}=G_{R^2+p\tau},\qquad
 {Q_{1,R}(y)\over Q_{0,R}(y)}
   =E\!\left[e^{[f(Z)-a]/p}\mid Z+N_{p\tau}=y\right].
 \tag{18}
\]
The conditional Gaussian mean is
\(R^2y/(R^2+p\tau)\) and its variance is
\(R^2p\tau/(R^2+p\tau)\). Thus the ratio in (18), and its fixed finite number of derivatives, approach the periodic counterpart on
\(|y|\le R^{3/2}\). The same is true for the compressed coefficients and for
\(B_{p,\tau,R}=g_1C_{1,\tau,R}\). Their global boundedness and derivative bounds at fixed \(p\) are uniform in \(R\).

All paired current terms are therefore dominated by a fixed-\(p\) multiple of
\(\min(|w|^2,1)\nu(dw)\). The sending mass outside
\(|v|\le R^{3/2}/2\) vanishes. Integrating the remaining periodic limit against \(G_{R^2}\) gives its period average, by its Fourier series (or elementary periodic averaging). Hence the minority current and clock converge to (11), uniformly over the compact age band.

The majority current is no longer exactly zero, but it tends to zero:
\[
 |N_{0,p,\tau,R}|
 \le C\|{\cal L}_\sigma G_{R^2}\|_{L^1}
 =C R^{-\sigma}\|{\cal L}_\sigma G_1\|_{L^1}.
\]
Here \(b_{0,R}=(Q_{1,R}/Q_{0,R})^p\in[e^{-2a},1]\), so its bound is uniform. The finite \(L^1\) norm of \({\cal L}_\sigma G_1\) follows directly by pairing small marks and using the Gaussian Hessian, then using the \(L^1\) mass bound for large marks.

Consequently, for every sufficiently small \(p\), some finite \(R(p)\) gives genuine finite Euclidean velocity priors with the same strict adverse current. Every original stable mark remains in the limit. In particular, the example does not rely on removing the exponentially growing incoming tail of a Gaussian-ratio test: its ratios are globally bounded.

## 7. Scope: what this does and does not rule out

The theorem rules out the following proof shortcut: take arbitrary original colored priors, weight only the minority by
\(e^{-H_1/(cp\alpha)}\), retain the true minority receivers and only the generic own-selector clock, and infer an instantaneous or fixed-snapshot age-averaged current with a uniformly vanishing \(Cp\theta^{-\sigma/2}\) defect.

The periodic core assigns the minority field directly; it does not identify the two overlapping original velocity populations with opposite near-bits of ONE classical scalar field. Smooth spatial-stripe separation can remove their overlap and approximate the observed profiles at each fixed parameter, as in PUR30, but that construction introduces its own spatial modulus and future-transport obligations. No such embedding is asserted to be an attained population of the saved sharp investigation.

Even where an admissible instantaneous original-row source jet is prescribed, the actual evolution during a full physical-time strip is missing. The velocity law and the field cannot be held fixed while that source jet is imposed. A legitimate integrated theorem can still use the paid original transport derivative, the original starting law, future sharpness, and the common scalar field.

The next live route must use those actual physical-time hypotheses. The current calculation does not refute the EHC/OHE conditional theorem with its stated integrated native premise, and it does not alter the unresolved status of the exact repository target.

## 8. Numerical calibration, not used as proof

A direct log-sum-exp periodic Gaussian quadrature with 2048 equally spaced points, \(a=0.05\), and \(\tau=1\) gave the following check of (14). Here the centered quantity is \(p\log C+f\), and the density comparison is with
\(\rho_f\propto(1-f'')e^{f-(f')^2/2}\).

| p | maximum centered log error | minority first-variation mean of cos | maximum relative density error |
|---:|---:|---:|---:|
| 0.02 | 0.00197112 | 0.0492115 | 0.00157174 |
| 0.01 | 0.000992951 | 0.0495807 | 0.000789341 |
| 0.005 | 0.000498336 | 0.0497665 | 0.000395543 |
| 0.002 | 0.000199784 | 0.0498784 | 0.000158427 |
| 0.001 | 0.0000999672 | 0.0499158 | 0.0000792488 |

For \(\lambda=1,\Lambda=2\), the normalized limiting current divided by \(c_\sigma\) was \(-0.0121822404\). The proof is the exact identities and uniform asymptotics above; this table only checks their signs and normalization.
