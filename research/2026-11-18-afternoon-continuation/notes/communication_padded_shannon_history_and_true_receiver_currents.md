# SHC30 — Padded Shannon history currents with genuine receiving prices

**Version 2, 18 November 2026.** This note gives an unweighted native current for a linear height-history augmentation. Its exact conditional-source entropy current pays the full receiving-reserve reoptimization even when the history weights are not pointwise close to one.

**Scope warning.** The resulting height-clock gain does not itself prove the Hölder target. The base observation dilation still has an order-one budget. The native clock and universal Bregman work already have small crude unweighted budgets. The new conclusion is the signed receiving-reserve comparison in Section 8, not a new coercive lower bound forcing original-path communication.

## 1. Sources and original-law inputs

The actual folded law, classical approximation limit, and original true receivers are those of CPB/RHI. Use:

* MHA30, `620e683e610a89420df4ab919f4f9122a00ad652`, for the genuine optional-plus-predictable work clock;
* TSC30 v2, `efe661a8d7eb89386d03aa78879d24ce9ef96ef9`, for the independent randomized gate and exact initial-atom distinction;
* FNH30, `dea844896c405a7027642b6d49dd67c5190eb1f7`, for the complete hinge-power native current;
* GMA30 v2, `8c7ffadac9ff6e1a08f14c2407714b2b68f6969f`;
* RPG30 v2, `7930c902a718342621f1e93d6f68b8336f39acd0`, for the actual auxiliary Markov observation, full original mark bound, good dilation, and explicit accumulated-seed defect.

RPG is an auxiliary observation on the existing original paths. It is never substituted for the original physical row. The present proof uses its stated channel estimates; the unrestricted original native-work versus good-dilation comparison remains open.

Write
\[
 H_t=H_0+M_t-K_t+E_t,\qquad dK\ge0,\qquad
 0\le dE_t\le e_j\,dt,                                      \tag{1}
\]
up to the original stop \(S_0\). The continuous increasing \(K\) is the original folded clock. At fixed \(\alpha\), take the existing classical and true-box limits first; the surviving source bound is \(e_j\le C\alpha^2\). No uniform-in-\(\alpha\) approximation rate is assumed.

Let \(g=\alpha A\), \(A\to\infty\), \(A=o(\log(1/\alpha))\). For every fixed integer \(P\), the actual raw negative overshoot
\(O_*=\sup_{t\le S_0}(-H_t)_+\) obeys
\[
 \mathbb E O_*^P\le C_P\alpha^P,\qquad
 \mathbb E(1+O_*/g)^P\le C_P.                                \tag{2}
\]
The constants may depend on the finitely many powers chosen below.

For each fixed nonnegative integer \(r\), use the universal convex test \(\Psi_{r,g}\) with
\[
 \Psi_{r,g}''(h)=
 g^{-2}(1+(-h)_+/g)^r\,1_{\{h<g\}},                           \tag{3}
\]
normalized by \(\Psi(0)=\Psi'(0)=0\), and continued affinely above \(g\). Its full true receiving Bregman remainder is
\[
 B_r(h,h')=\Psi_{r,g}(h')-\Psi_{r,g}(h)
                   -\Psi_{r,g}'(h)(h'-h)\ge0.
\]
The existing universal-convex native argument gives, for each fixed \(r\),
\[
 \mathbb E\sum_{\text{actual marks}\le S_0}B_r(H_-,H')
 =
 \mathbb E\int_0^{S_0}\!\int B_r(H,H')q_t(w)
                  \frac{dw\,dt}{|w|^{d+\sigma}}
 \le C_r\alpha/g.                                           \tag{4}
\]
The right side includes true unbounded receiving values. This follows directly from (1), the upper sending derivative \(\Psi'\le C/g\), the actual terminal positive-height first moment \(O(\alpha)\), and (2). It is not an estimate of the first absolute native height increment.

## 2. The actual clock, its gate, and its full overshoot

Choose fixed \(0<c<1\), and set
\[
 \kappa=\alpha A^c,\qquad
 J_t^\pm=\min\{g,\sup_{s\le t\wedge S_0}(\pm H_s)_+\}.
\]
Fix one integer \(r\ge0\) for the work clock. Define
\[
 \begin{split}
 B_t^{\rm opt}&=\sum_{s\le t\wedge S_0}B_r(H_{s-},H_s),\\
 B_t^{\rm pred}&=\int_0^{t\wedge S_0}\!\int
                  B_r(H_s,H_s')q_s(w)\frac{dw\,ds}{|w|^{d+\sigma}},\\
 C_t&=K_t+J_t^++J_t^-+g(B_t^{\rm opt}+B_t^{\rm pred}).
 \end{split}                                                \tag{5}
\]
This is a history of the original paths. It is independent of the observation output, terminal horizon, auxiliary target bit, and minimizing decisions. Both work terms are increasing and each is paid by (4).

The original record argument and (2) give
\[
 \mathbb E C_{S_0}\le m_C\le C\alpha(1+\log A).                \tag{6}
\]
Sample \(U\) uniformly on \([\kappa,2\kappa]\), independently at birth, and use
\[
 S=S_0\wedge\inf\{t:C_t\ge U\}.                               \tag{7}
\]
All live senders satisfy
\[
 C\le2\kappa,\qquad |H|\le2\kappa,\qquad
 \mathbb P(\text{extra gate death})\le m_C/\kappa.             \tag{8}
\]
The clock's positive-time jumps are only original marked jumps. This is the precise atomlessness assumption of TSC. Initial gate kills are retained as actual population secants.

Put
\[
 \tau(H)=((g-H)_+/g)^m,
\]
where the fixed integer \(m\) will satisfy the RPG full-mark conditions.

### A weighted true-overshoot estimate

For \(|h|\le2\kappa\le g/4\), the complete receiving values satisfy
\[
 \boxed{\quad
 \tau(h')B_r(h,h')\le C_{r,m}B_{r+m}(h,h')
 \quad\text{for every }h'\in\mathbb R .
 \quad}                                                     \tag{9}
\]
For \(h'\ge g\) the left side is zero. For \(-2g\le h'<g\), the taper is bounded and \(\Psi_{r+m}''\ge\Psi_r''\). If \(h'<-2g\), the integral formula for the Bregman remainder gives
\(B_r(h,h')\le C(|h'|/g)^{r+2}\), while restriction to a fixed middle portion of the segment from \(h'\) to \(h\) gives
\(B_{r+m}(h,h')\ge c(|h'|/g)^{r+m+2}\). This proves (9).

At a genuine stopping mark,
\[
 C'\le2\kappa+\Delta J^++\Delta J^-+g B_r(H_-,H').            \tag{10}
\]
This is an inequality for the true \(C'\), not a truncation. If \(\mathcal D\) denotes the union of the extra gate and nonzero original receiving deaths, and \(p_{\mathcal D}\) is its probability, (2), (4), and (9) imply
\[
 \mathbb E[\tau(H')1_{\mathcal D}]
       \le C\sqrt{p_{\mathcal D}},                           \tag{11}
\]
\[
 \boxed{\quad
 \frac1\kappa\mathbb E[C'\tau(H')1_{\mathcal D}]
 \le C\left[\sqrt{p_{\mathcal D}}
                 +\frac{\alpha(1+\log A)}{\kappa}\right].
 \quad}                                                     \tag{12}
\]
To verify the record term explicitly, \(J^+\le g\) and the record tail give
\[
 \mathbb E[J^+(1+O_*/g)^m]\le C\alpha(1+\log A).
\]
Expand the fixed power: its constant term is the usual record expectation, and every positive-degree term is bounded by
\(g\,\mathbb E(O_*/g)^k\le C_k\alpha A^{1-k}\).
Likewise \(J^-\le O_*\) gives \(O(\alpha)\). For the work term in (10), drop the death restriction after retaining the nonnegative live-sender indicator, use (9), and compensate the actual original marks; (4) gives \(O(\alpha)\).

Continuous gate crossings have \(C'=U\le2\kappa\) and are covered directly by (11). No second moment of the random work clock is used.

A true middle receiver has \(H'\ge g\), hence \(\tau(H')=0\) exactly. For the remaining original deaths, the previously established opposite/phase bounds give a probability \(p_{\rm bad}\to0\) sufficiently fast that all fixed logarithmic factors below are paid. Thus
\[
 p_{\mathcal D}\le C m_C/\kappa+p_{\rm bad},\qquad
 (\log A)\left[
 \sqrt{p_{\mathcal D}}+\frac{\alpha(1+\log A)}{\kappa}
 \right]\longrightarrow0.                                 \tag{13}
\]

## 3. Two harmless label modifications that keep the exact entropy identities

Let \(I\in\{0,1\}\) be the original immutable near-anchor bit. Independently at birth sample a Bernoulli variable of parameter
\[
 \epsilon_I=A^{-b_I},\qquad b_I>0,
\]
and let \(J\) be \(I\) flipped by that variable. The kinetic path, row, height, clock, and stop do not depend on this coin. Every posterior of \(J\), under any of the weights below, lies in
\[
 [\epsilon_I,1-\epsilon_I].                                  \tag{14}
\]
Indeed all those weights are independent of the coin conditional on \(I\), so the posterior is
\(\epsilon_I+(1-2\epsilon_I)\mathbb P(I=1\mid\text{observation})\).
This bounds every true receiving \(J\)-log loss by \(b_I\log A\). At a fine output that determines \(I\), the irreducible \(J\)-entropy is only \(h(\epsilon_I)\to0\).

Choose a second padding
\[
 \epsilon_s=A^{-b_s},\qquad b_s>0,\qquad
 v(C)=\epsilon_s+C/\kappa.                                  \tag{15}
\]
At each physical time define two finite priors on the SAME retained records:
\[
 d\mu=\tau(H)\,d\mathbb P_{\rm live},\qquad
 d\nu=v(C)\tau(H)\,d\mathbb P_{\rm live}.                      \tag{16}
\]
The source flag \(S_{\rm flag}\) labels these two positive measure components. It is a bookkeeping label for weighted copies of the original records, not a new physical process or a joined continuation.

On the live population,
\[
 \epsilon_s\mu_j\le\nu_j\le(\epsilon_s+2)\mu_j
\]
for each \(J=j\), before and after any common observation channel. Consequently the posteriors of \(S_{\rm flag}\), and of \(S_{\rm flag}\) conditional on \(J\), are bounded below by a fixed multiple of \(\epsilon_s\) for the added component and by a fixed positive constant for the base component. All their true receiving log losses are therefore bounded by
\[
 L_A\le C(1+b_I+b_s)\log A.                                  \tag{17}
\]
These are global output bounds, so they apply at arbitrary true receiving phases. They do not rely on a rare-output density floor. When the entire live population is zero, choose bounded reference posteriors; its current is zero.

The padding preserves exact, untrimmed Shannon minimizers. No clipped decision is inserted into a chain rule.

## 4. Exact entropy and native-current chain rules

For two output densities \(f_0,f_1\), write
\[
 {\cal H}(f_0,f_1)=
 \int[(f_0+f_1)\log(f_0+f_1)-f_0\log f_0-f_1\log f_1]\,dy .
\]
Let \(E_J^\mu,E_J^\nu,E_J^{\mu+\nu}\) be the three target-\(J\) risks. Let \(E_S\) be the source-flag risk after summing over \(J\), and let \(E_{S|J}\) be the sum of the two source-flag risks conditional on \(J\). The exact identity is
\[
 E_J^{\mu+\nu}-E_J^\mu
       =E_J^\nu+E_S-E_{S|J}.                                \tag{18}
\]

The corresponding identities hold for EACH linear held-decision current term. In particular, for the complete positive native currents,
\[
 d{\cal N}_J^{\mu+\nu}-d{\cal N}_J^\mu
       =d{\cal N}_J^\nu+d{\cal N}_S-d{\cal N}_{S|J},           \tag{19}
\]
and separately for the fixed-clock full receiving Fenchel reserves,
\[
 {\cal R}_J^{\mu+\nu}-{\cal R}_J^\mu
       ={\cal R}_J^\nu+{\cal R}_S-{\cal R}_{S|J}.             \tag{20}
\]
Every term on the right of (19) individually has a nonnegative native current.

Here is a direct check, including immigration. At each current output, for source component \(s=0,1\) and target value \(j\),
\[
 -\log p_J^{\mu+\nu}(j)+\log p_J^{(s)}(j)
 =
 -\log p_S(s)+\log p_{S|J}(s|j).
                                                               \tag{21}
\]
Multiply this pointwise identity by the appropriate original record weight and by any held-decision native coefficient. The complete power-\(m\) hinge reserve is linear in its log-loss coefficient, so (20) follows with all actual marks and receivers. The continuous immigration coefficient is \(dC/\kappa\) on source component \(1\); its log losses obey the same identity (21). At an actual clock jump, use its true receiving immigration
\[
 \frac{\Delta C}{\kappa}\,G'\tau(H')[-\log p(j|y)]
\]
and again apply (21). This proves (19), including the optional work birth, without differentiating a foreign optimizer. The adverse source and true removal terms obey the same algebra when needed.

## 5. RPG with a growing extra noise factor

Choose the fixed taper power \(m\) so that all RPG conditions for its sole height power are met:
\[
 M/(m-1)<\sigma,\qquad 1/(m-1)<1-\sigma/2 .
\]
Let \(\zeta=e^{-BA}\), \(r_f=e^{-\sigma K_*A}\), with the strict unweighted RPG fine-scale margins. In addition to RPG's compulsory factor \(\zeta^{-c_*}\), take
\[
 L_{\rm obs}=L_0\zeta^{-c_*},\qquad L_0=A^p,\qquad p\sigma>3.
                                                               \tag{22}
\]
The extra polynomial width costs only \(O(\log A)\) in the fine geometry and is absorbed by the fixed strict \(A\)-scale margins.

For every one of the risks in (18), the complete original-row inverse term satisfies
\[
 |{\cal M}|\le \frac{C A^{-p\sigma}}{r}\,E.
                                                               \tag{23}
\]
Every live total mass is bounded, so its integral over the unweighted physical-time/terminal-horizon domain is \(O(A^{1-p\sigma})=o(1)\). This is an inverse-mark estimate only; it is not a pointwise comparison of the original row with the good dilation.

At each fixed physical time, the priors (16) are independent of terminal horizon and observation age. RPG's good-dilation entropy production estimate and exact source-label comparison are therefore applicable to their whole allowed age interval. The accumulated-seed defect is \(O(A^2e^{-BA})\) after integration. These estimates are independent of the large common observation amplitude (22).

## 6. Small entropy controls the COMPLETE rare native currents

Put
\[
 e_A=C\left[\epsilon_s+\frac{\alpha(1+\log A)}{\kappa}\right]
     =O\!\left(A^{-b_s}+A^{-c}(1+\log A)\right)\longrightarrow0,
\]
and write \(\Phi(e)=e(1+|\log e|)\) for small positive \(e\).
On the live law, \(\tau\) is uniformly bounded and (6) gives
\[
 \operatorname{mass}(\nu)\le e_A,\qquad
 \operatorname{mass}(\mu)\le C.
\]
Consequently, uniformly in physical time and observation age,
\[
 E_J^\nu\le e_A\log2,\qquad
 E_S,\ E_{S|J}\le C\Phi(e_A).                                \tag{24}
\]

For any of these three rare risks, the exact native identity is
\[
 dE=d{\cal N}-({\cal M}+{\rm Dil}+{\cal S}_{\rm err})dt-dD,
 \qquad d{\cal N}\ge0.                                      \tag{25}
\]
The positive current includes both the original height clock and every continuous or true receiving \(C\)-immigration. There is no unpriced derivative of the history weight.

Integrate (25) without a singular age weight and then average terminal horizon over a fixed bounded range. Its fine endpoint is bounded by (24); the initial endpoint has a favorable sign. At each fixed physical time, the integrated good dilation is at most \(C\) times the corresponding prior entropy in (24), by RPG's Markov channel estimate. Use (23) for the full inverse term and retain the accumulated-seed defect.

The adverse height source is bounded by
\[
 C L_A e_j/g,
\]
because the live weights are bounded and \(|H|\le2\kappa\ll g\). Its limiting integrated price is \(O(\alpha L_A/A)=o(1)\).

For every positive-time true receiving death, all relevant log losses are bounded by (17), and its actual weight is at most
\((1+\epsilon_s+C'/\kappa)\tau(H')\).
Thus (11)–(13) pay the entire actual removal term:
\[
 D\le
 C L_A\left[
 \sqrt{p_{\mathcal D}}
       +\frac{\alpha(1+\log A)}{\kappa}\right]=o(1).           \tag{26}
\]
A middle gray receiver has zero taper exactly. Original population atoms keep their finite secants. At a positive-time atom there is no original marked jump at its deterministic time, so the removed records are continuous traces of the bounded live states; the posterior bounds hold throughout its removal interpolation. Initial rare-population atoms are bounded directly by their initial entropies (24), without using a post-gate decision for an unrestricted initial prior.

We have proved
\[
 \boxed{\quad
 \int d{\cal N}_J^\nu+
 \int d{\cal N}_S+
 \int d{\cal N}_{S|J}\le \delta_A,\qquad\delta_A\longrightarrow0 .
 \quad}                                                     \tag{27}
\]
One admissible explicit upper bound is
\[
 \delta_A\le C\left[
 \Phi(e_A)+A^{1-p\sigma}+A^2e^{-BA}
 +\frac{\alpha L_A}{A}
 +L_A\left(\sqrt{p_{\mathcal D}}
                  +\frac{\alpha(1+\log A)}{\kappa}\right)
 \right].
                                                               \tag{28}
\]
All integrals are over the same original retained population and the same unweighted physical-time/horizon domain.

## 7. A genuine height-scale clock gain at the two actual posteriors

Let \(\ell_0(j,y)=-\log p_J^\mu(j|y)\) and
\(\ell_1(j,y)=-\log p_J^{\mu+\nu}(j|y)\).
The multiplicative record weight lies between \(1+\epsilon_s\) and \(3+\epsilon_s\). Hence the posterior odds change by at most
\[
 M_*=\frac{3+\epsilon_s}{1+\epsilon_s}\le3.
\]
For \(x\ge0\), concavity of the logarithm gives
\(\log(1+x/M_*)\ge M_*^{-1}\log(1+x)\).
Applied to the odds, this yields the outputwise bounds
\[
 \ell_0\le M_*\ell_1\le3\ell_1.                              \tag{29}
\]
No lower bound on an ordinary rare output is used.

On a live sender, \(w=1+\epsilon_s+C/\kappa\ge1+\epsilon_s\), and
\(-\tau'(H)=m\tau(H)/(g-H)\). The difference between the two original-\(dK\) coefficients, including the new \(dC/\kappa\) contribution and using \(dC^c\ge dK\), is at least
\[
 \tau(H)\ell_1
 \left[\frac1\kappa-\frac{2m}{g-H}\right]
 \ge\frac{\tau(H)\ell_1}{2\kappa}
 \ge\frac{\tau(H)\ell_0}{6\kappa}                             \tag{30}
\]
for small \(\alpha\). This is a pointwise comparison at the two actual posteriors.

All remaining continuous \(C\)-immigration and all actual receiving \(C\)-births are nonnegative. Let \(d{\cal W}\) be
\[
 \begin{split}
 d{\cal W}={}&
 \int G\,\frac{\tau(H)\ell_1}{2\kappa}\,dK\\
 &+\int G\,\frac{\tau(H)\ell_1}{\kappa}\,(dC^c-dK)\\
 &+\sum_{\text{actual marks}}
       \int G'\frac{\tau(H')\ell_1}{\kappa}\,\Delta C .
 \end{split}                                                \tag{31}
\]
Here each receiving decision is the same current augmented posterior as in the original exact envelope; \(\Delta C\), \(H'\), and the stopping removals retain their true values.

Equation (20) gives the exact lower bound
\[
 d{\cal N}_J^{\mu+\nu}-d{\cal N}_J^\mu
       \ge d{\cal W}-{\cal R}_{S|J}\,dt .
\]
Combining this with (19) and the nonnegativity of all rare native currents gives
\[
 \boxed{\qquad
 \int d{\cal W}
 \le\int d{\cal N}_J^\nu+\int d{\cal N}_S
                       +\int d{\cal N}_{S|J}
 \le\delta_A .
 \qquad}                                                     \tag{32}
\]
This is the promised complete receiving-reserve comparison. Its negative term is a genuine conditional-source native current, paid through (27).

The first line of (31) controls the base taper clock with a factor of order \(g/\kappa\to\infty\):
\[
 \int d{\cal C}_J^\mu
 \le \frac{6m\kappa}{g-2\kappa}\,\delta_A .
                                                               \tag{33}
\]
The second and third lines retain the actual sender and receiver work generated by (5); the \(gB^{\rm pred}\) and \(gB^{\rm opt}\) pieces are not silently exchanged.

## 8. Exact gain over the earlier comparison, and exact remaining gate

FNC paid receiving reoptimization using an alpha-power uniform decision displacement and a crude positive-current bound. Here the history multiplier can vary by a fixed factor on the live population, and its added total mass is only an inverse power of \(A\). The new signed device is
\[
 -{\cal R}_{S|J},
\]
whose entire positive native budget is small by the exact padded entropy current. This pays full receiving reoptimization at height scale, without pretending that ordinary-output smallness controls an arbitrary native work measure.

Nevertheless, (32)–(33) are not a target contradiction. With bounded noisy-label losses, the original crude unweighted budgets already allow
\[
 \int d{\cal C}_J^\mu=O((\log A)/A),\qquad
 \mathbb E B_r=O(1/A).
\]
The rate furnished by (28) need not improve those crude estimates. A growing amplification coefficient by itself is not a coercive field-dependent lower bound.

Most importantly, the BASE good observation dilation retains an order-one total budget. Nothing above forces original native positive work to offset that budget. The auxiliary observation's new Poisson production is still a different generator from the original sender-dependent stable row. A universal arbitrary-prior frozen domination is not asserted and would conflict with the known large-noise scaling obstruction.

The remaining executable obligation is therefore an estimate connecting the actual original native receiving work, with its field-dependent height structure, to the base good dilation or to a genuine communication lower bound. SHC supplies a legal history and receiver ledger for such an estimate; it does not supply the missing coercivity.

Version 2 updates the RPG frozen reference to audited v2 `7930c902a718342621f1e93d6f68b8336f39acd0`. The proof and exponential auxiliary-seed schedule are unchanged; v1's full unweighted native audit is `f0ca63b239b2c3061aa81d90b2096041c7694379`.
