# FPC30 — A fixed-power conditional closure with every non-native interface specified

**18 November 2026. Status: CONDITIONAL reduction, not a solution of TARGET.** This note fixes one loss, one original stopped law, one observation family, and one parameter order. It proves that the remaining integrated native coercivity statement below would close the existing CPB contradiction. The statement is deliberately about the actual CPB law and its full native current. No instantaneous estimate for arbitrary height profiles is asserted.

## 1. Inputs and exact scope

The authoritative problem remains \`docs/research/TARGET.md\`, identical to \`launch_message.txt\`. Its unrestricted intermediate-order case is OPEN.

Use the classical-first CPB v2 reduction (blob \`9c264371414cff9e6206dfe9c9abb6c36147c00d\`), with its original increment-even row in \([\lambda_0,\Lambda_0]=[\lambda/2,\Lambda+\lambda/2]\), immutable bit, folded height, full receivers, and a single selected law on a fixed strip. Use the actual compact initial populations of LHC/COV, not an evolved flattened population. Relevant checked inputs are:

* EXF30: positive-polynomial frozen finite-reserve/Fisher estimate, blob \`6fe0555e0dee5c89d2d8d5bba56a63417317ba65\`.
* TPG30 v2: globally positive decision polynomial with exact pure-color and gray zero, blob \`4de55ba963b0333d122f9bd733ddb7a8ed5baca5\`.
* CRF30: convex root and full receiving Fenchel identity, blob \`6155d58c3a40212084c9c2c6780911535a878a0e\`.
* BGS30: coercive free-flight barrier, actual source-free height, all box receivers, and full even-row killing ledger, initially blob \`369a3c46b42ddc85e98ae77b4f5f76f4c3ac5392\`; use the corrected version with envelope weights \(\alpha_j=(1-2p,p,p)\), not heat weights \(\beta_j\), in its Eq. (31).
* RSD30: same-noise rare subdensity controls signed seed transport and full new-Poisson input, blob \`b97930a089b458deb5f6abd4ed54e82bea59f1c8\`.
* REF30: rare-flag first-variation/increment exponent, blob \`09397388638cc0cdd63ca0f29c4f4d51d2287a1e\`.
* COV30: actual initial coarse supply, blob \`38ceb7b2788b0348e88bba839ddf20e18cf11c2b\`, with root audit \`fd64df05478ac386fe48de599332c806c7aef99e\`.
* RPG30 v2: actual Gaussian plus rare polynomial seed observation, blob \`7930c902a718342621f1e93d6f68b8336f39acd0\`.

The earlier seed-moment requirement of order \(1/p\) is superseded by RSD/REF. CRF supersedes the low-order-component warning for the WHOLE TPG loss, but does not prove native Fisher coercivity.

## 2. Fixed structural parameters

Write \(\sigma=2s\), \(n=2d\), and \(Q_{\rm hom}=d(1+2/\sigma)\). First choose a finite structural Student exponent
\[
 M>\max\{n+2,\ \sigma(Q_{\rm hom}+1)\}.
 \tag{1}
\]
Then choose a FIXED integer
\[
 m>2+M/\sigma,\qquad \ell=m-1,\qquad q_{\rm root}=m-1.
 \tag{2}
\]
Thus the whole-loss inverse exponent is \(1/(m-2)\), and
\[
 M/(m-2)<\sigma.                                      \tag{3}
\]
This is the full original-mark tail condition, not a truncation rule.

Let \(\theta_m=\theta_0m^{-2/\sigma}\) be EXF's sufficiently small covariance factor, using the actual CPB ellipticity interval. Let \(\Gamma_*\) be its fixed clock constant. Choose a FIXED
\[
 0<p\le1/3,\qquad \gamma=\Gamma_*pm^2<1/2,
 \qquad
 \vartheta=\frac{p}{m(1-p)+p}>0.                        \tag{4}
\]
All \(M,m,\ell,p,\theta_m,\gamma,\vartheta\) remain fixed as the contradiction parameter \(\alpha\downarrow0\).

For this fixed covariance, choose a sufficiently large but fixed \(T_0\) so that COV's initial positive output core and bounded initial kernel-ratio comparison hold uniformly for \(T\in[T_0,2T_0]\). For a compact initial support, the smallest eigenvalue of the kinetic covariance at time zero tends to infinity with \(T\), so such a finite \(T_0\) exists. Work with ONE original law on \([0,T_*]\), where \(T_*=2T_0+1\). No horizon-dependent selection of the physical law is allowed.

Fix \(0<\beta<\min(1,\sigma)\) and \(P>1\) for BGS's barrier.

## 3. Small parameters and the actual stopped population

Put
\[
 L=\log(1/\alpha),\qquad A=L^{1/2},\qquad g=\alpha A.
 \tag{5}
\]
More generally, any sufficiently slow \(A\to\infty\), \(A=o(L)\), works in this fixed-parameter argument. Define the actual barrier and source subtraction
\[
 B_\alpha(t,x,v)=\alpha^P
       (1+|x-tv|^2+|v|^2)^{\beta/2},
\]
\[
 E_{\alpha,j}(t)=h_jt+\int_0^t\eta_\alpha(s)\,ds
              +C_B\alpha^P\int_0^t(1+s)^\sigma ds,
 \quad \int_0^{T_*}\eta_\alpha\le C\alpha^2,
\]
\[
 \widetilde H_j=H_j+B_\alpha-E_{\alpha,j}.
 \tag{6}
\]
The symbol \(\eta_\alpha(s)\) here is CPB's source defect, not the separate all-receiver lower-bound constant in BGS. Its source-free semimartingale decomposition is
\(d\widetilde H_j=d\widetilde M_j-d\widetilde K_j\), with
\(d\widetilde K_j\ge dK_j\).

For each fixed \(\alpha\), choose the classical index large enough that \(T_*h_j/g=o_j(1)\) and all approximation errors needed below are negligible, and take the complete prescribed classical-first limit. Then
\[
 E_{\alpha,j}(T_*)/g\longrightarrow
 O(\alpha/A+\alpha^{P-1}/A)=o(1).
 \tag{7}
\]
Keep the honest stop
\[
 S_j=\tau_j\wedge\inf\{t\ge0:
             Y_I(t,Z_t)+B_\alpha(t,Z_t)-E_{\alpha,j}(t)\ge g\}.
 \tag{8}
\]
The initial convention is part of this selection. On every live original sender, \(Y_I=H_j\). BGS gives a deterministic all-receiver lower bound
\[
 \widetilde H_j\ge-\bar\eta_{\alpha,j},
 \qquad
 \limsup_j\bar\eta_{\alpha,j}=O(\alpha[1+L])\to0.
 \tag{9}
\]
Thus \(g+\bar\eta_{\alpha,j}\to0\). The nonzero opposite-kill receipt is absorbed in, for example, one quarter of the ORIGINAL fold reserve. This is a pointwise absorption uniform in the decision; it has no weighted error to amplify later.

Every true sufficiently distant box receiver has \(\widetilde H_j\ge g\), at fixed \(\alpha\) and all sufficiently large \(j\). Every continuous own-gray death also has zero loss. All physical marks and true overshoots remain in the calculation. The stop is independent of the observation horizon and output.

Use
\[
 {\cal L}_b(h)=(1-h)_+^\ell
                  [(b+h_-)^m-h_-^m],\quad h=\widetilde H_j/g.
 \tag{10}
\]
The actual risk is the three-slot envelope with weights \((1-2p,p,p)\) and product constraint \(\prod b_i^{\alpha_i}=1\). The star slot is the actual total prior. This risk is nonnegative, concave and degree one in the priors, vanishes for a pure color, and has zero per-particle loss whenever \(h\ge1\). It is a positive decision polynomial of degrees \(1,\ldots,m\), for every frozen height.

## 4. Uniform moments for the flag estimates

BGS's barrier improves the random negative tail:
\[
 (-\widetilde H_j)_+\le O_{j,*}+E_{\alpha,j}(T_*).
 \tag{11}
\]
For each of the finitely many orders \(k\le m+\ell\), the inherited AHB/CPB true-overshoot estimate gives, after the classical-first passage,
\[
 {\mathbb E}O_*^k\le(C_{T_*}\alpha k)^k
\]
for sufficiently small \(\alpha\). These are fixed-order moments, not an assertion of uniform exponential integrability.

Since
\[
 (1-h)_+^\ell(1+h_-^m)\le(1+h_-)^{m+\ell},
\]
the binomial estimate of REF yields
\[
 {\cal W}_m(t)
 :=\sum_{\text{original color populations}}\int
       (1-h)_+^\ell(1+h_-^m)\,d\mu_t
 \le C
 \tag{12}
\]
uniformly on the fixed strip, with the normalization of the initial populations absorbed in \(C\). Indeed \((m+\ell)/A\to0\), and (7) handles the deterministic shift. Stopping only removes nonnegative contributions. All statements are about the actual latent height distribution.

## 5. The exact observation and rare clocks

For age \(r=T-t\), use RPG's Gaussian plus actual independent rare-Poisson seed, with the Gaussian part of covariance
\[
 \Omega(t,T)=2\theta_m\int_t^T
         (T-u)^{2/\sigma-1}L_uL_u^{\mathsf T}\,du .
 \tag{13}
\]
The corresponding positive optimized Fisher form is denoted \({\cal V}(t,T)\), with the exact SGH/EXF definition for the positive decision-polynomial profiles. Gaussian differentiation contributes exactly
\[
 -\theta_m r^{2/\sigma-1}{\cal V}(t,T)\,dt .
 \tag{14}
\]
Treating the independent accumulated seed as a latent variable preserves the Gaussian profile identities. Its signed transport and its new-Poisson generator are separate terms.

Fix constants \(D>0\) and \(K>D+4\), enlarging the latter finite margin if required by the harmless kinetic gauge constants. Set
\[
 r_f=e^{-\sigma K A},\qquad R_A=e^{DA},\qquad
 \zeta=e^{-BA},                                         \tag{15}
\]
where \(B\) is chosen last so that
\[
 B\vartheta>\gamma\sigma K+2.                           \tag{16}
\]
All these constants are structural after (1)--(4).

RSD/REF, with the same actual rare-event subkernel and first variations, give
\[
 |\mathsf T_{\rm seed}(t,T)|
       +\mathsf P_{\rm CP}(t,T)
 \le C\,\zeta^\vartheta/r .                            \tag{17}
\]
Here \(C\) includes \(m2^m\), (12), and the polynomial dependence on the FIXED \(\theta_m^{-1}\). No \(1/p\) Student moment is needed. The actual full inverse from CRF is integrable at each fixed \(\alpha\) because of (3). Its possibly large constants in \(\zeta^{-1}\) do not become a claimed small error; they are only used for legitimate fixed-parameter localization of the exact current.

With weight \(w(r)=r^{-\gamma}\), (16) gives
\[
 \int_{T_0}^{2T_0}\int_0^{T-r_f}
      w(T-t)\bigl(|\mathsf T_{\rm seed}|+
                         \mathsf P_{\rm CP}\bigr)\,dt\,dT
 \le C\zeta^\vartheta r_f^{-\gamma}\longrightarrow0 .
 \tag{18}
\]

## 6. The fine face vanishes at this same observation scale

At age \(r_f\), write the normalized independent observation error as \(N_\zeta\). The Gaussian and centered Poisson second-moment bounds give
\[
 {\mathbb P}(|N_\zeta|>R_A)
 \le C e^{-cR_A^2}+C\zeta R_A^{-2}
 =:\delta_A .                                         \tag{19}
\]
The polynomial mark law has the needed second moment by (1). This is an independent noise flag and therefore has latent moment \(\delta_A{\cal W}_m\), not merely a small total mass with uncontrolled height.

For two good inputs at one output, inverse free-flight coordinates and the kinetic scaling give a same-time gauge distance at most
\[
 \rho(z_0,z_1)\le C r_f^{1/\sigma}(1+R_A)
             \le C e^{-(K-D)A}.
\]
The sharp CPB modulus and classical-first approximation imply
\[
 |W_j(z_1)-W_j(z_0)|
 \le \rho(z_0,z_1)^\alpha+o_j(1)
 \le 1-(K-D-o(1))\alpha A+o_j(1).                     \tag{20}
\]
Every live opposite-color pair instead satisfies, by BGS,
\[
 W_j(z_1)-W_j(z_0)>1-2[g+E_{\alpha,j}(T_*)].
 \tag{21}
\]
Equations (7), (20), (21) contradict one another for the chosen \(K-D\). Thus the good subpopulation at each output has one color only. Its risk is exactly zero, including all negative heights.

REF's finite-increment bound at the actual full prior gives
\[
 E(T-r_f,T)\le C\delta_A^\vartheta .
\]
Consequently
\[
 \int_{T_0}^{2T_0}r_f^{-\gamma}E(T-r_f,T)\,dT
 \le C e^{\gamma\sigma K A}
       \bigl(e^{-c e^{2DA}}+e^{-(B+2D)A}\bigr)^\vartheta
 \longrightarrow0 .                                  \tag{22}
\]
This uses the very same small covariance and rare seed as the current calculation. No broad comparison kernel or delayed reset has been substituted.

## 7. A positive actual initial coarse face

At \(t=0\), the fixed compact initial priors have \(B_\alpha=O(\alpha^P)\) and the prescribed conditional positive own-height mean \(O(\alpha)\) on COV's output core. BGS includes the real initial filter, including its \(O(\alpha)\) nonzero opposite exclusions. Therefore
\[
 {\mathbb E}\bigl[(1-\widetilde H_j/g)_+^\ell
                         1_{\{S_j>0\}}\mid y,i\bigr]
 \ge1-C\ell/A-C\ell\alpha^{P-1}/A-C\alpha-o_j(1).
 \tag{23}
\]
Since \({\cal L}_b(h)\ge(1-h)_+^\ell b^m\), COV's raw envelope formula and fixed positive output core give
\[
 E(0,T)\ge c_0>0,\qquad T\in[T_0,2T_0],               \tag{24}
\]
for all sufficiently small \(\alpha\), with \(c_0\) independent of \(\alpha\). The rare seed tends to zero, so its mass on a bounded normalized set is uniformly positive; the core comparison remains valid. In particular
\[
 \int_{T_0}^{2T_0}T^{-\gamma}E(0,T)\,dT\ge c_1>0 .
 \tag{25}
\]
This is an initial compact-source argument. No forward full-phase density, entropy, or flattening assertion is used.

## 8. The one unproved native coercivity statement

Let \(d{\cal N}_{\rm native}(t,T)\) be the exact original physical-mark/height/stopping block in the risk derivative, with the source-free modified height (6), honest stop (8), complete receiving values, true removal at death, and the retained original fold clock. It is precisely the native block for which BGS gives a lower ledger of nonnegative clock and receiving remainders MINUS the complete signed inverse current.

Here is the remaining hypothesis:

**NC.** For the actual CPB sequence, the displayed choices, and the original same-law horizon average, there is \(\epsilon_\alpha\to0\), after all prescribed classical-first/localization limits, such that
\[
 \begin{split}
 &\int_{T_0}^{2T_0}\int_0^{T-r_f}
       r^{-\gamma}\biggl[
       d{\cal N}_{\rm native}(t,T)
       -2\theta_m r^{2/\sigma-1}{\cal V}(t,T)\,dt
       +\frac{\gamma}{r}E(t,T)\,dt
       \biggr]\\
 &\hspace{50mm}\ge-\epsilon_\alpha .
 \end{split}                                          \tag{26}
\]
The expression must be defined by the SAME common regularized native current before passing to the full limit; no difference of two independently infinite currents is permitted. If the positive native measure or Fisher integral is initially extended-valued, (26) is an inequality of those common regularized measures with controlled limiting defects, not an undefined infinity-minus-infinity.

A slightly weaker bound with any positive retained copy margin suffices. A direct stronger pointwise estimate would also suffice, but is not expected from arbitrary local height data; SCF30 and ODP30 show why such a claim needs proof. In particular NC is not licensed by whole-loss convexity, Gaussian semiconvexity of frozen profiles, or the separate nonnegativity of BGS's reserves.

The exact actual original row, all original marks, native height-gradient correlations, and the same physical field for every \(T\) are part of NC. One cannot pay (26) by deleting selected jumps, replacing the field by an unrelated profile, choosing a new law at each horizon, or asserting frozen incoming Fisher after killing without a comparison proof.

## 9. Conditional contradiction

The exact risk derivative has the native block, the negative copy term (14), and the declared auxiliary seed/Poisson terms. Since \(dr/dt=-1\),
\[
 d(r^{-\gamma}E)
 =r^{-\gamma}dE+\gamma r^{-\gamma-1}E\,dt .
\]
Integrate in time and in the fixed horizon band. Under NC, the sum of the native block, the weight derivative, and the copy term is bounded below by
\[
 \int\!\!\int r^{-\gamma}
          \theta_m r^{2/\sigma-1}{\cal V}\,dt\,dT
          -\epsilon_\alpha\ge-\epsilon_\alpha .
\]
The remaining signed error tends to zero by (18). Hence
\[
 \int_{T_0}^{2T_0}r_f^{-\gamma}E(T-r_f,T)\,dT
 \ge \int_{T_0}^{2T_0}T^{-\gamma}E(0,T)\,dT-o(1).
 \tag{27}
\]
This contradicts (22) and (25). The existing CPB blow-up reduction would therefore imply the authoritative uniform Hölder conclusion.

There is no need here to let \(m\) grow, to force a negative pure-color baseline to zero, or to assume high seed moments tied to \(1/p\). Exact pure-color zero of TPG removes that old baseline issue. Fixed \(m\) also makes the coarse horizon and all finite overshoot-moment requirements compatible.

## 10. What has and has not been established

The parameter schedule and all non-native interfaces in Sections 2--7 are explicit and compatible, using the cited checked inputs. Equation (26) remains unproved. The target has not been resolved.

The next mathematical action is a finite original-mark comparison that retains the actual height Bregman reserves while extracting enough optimized decision Fisher after horizon averaging. A prospective argument may exploit that the same field and height increments occur for every observation horizon. An instantaneous arbitrary-profile estimate is neither assumed nor claimed.

An alternative would be an absolute integrated native error \(o(1)\) under a slowly varying \(p=p(A)\), but that requires a separately proved estimate and a revised uniform parameter audit. It is not part of this fixed-\(p\) conditional theorem.
