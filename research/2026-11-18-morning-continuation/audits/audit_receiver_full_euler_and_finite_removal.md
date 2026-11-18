# Independent audit of the full Euler and finite-removal receiver weights

**Reviewed source.** Independent mathematical reconstruction by /root/audit_receivers, 18 November 2026, of RER29 v1, Git blob ef81129838a0b29cd5a9febff71efe26c29e0761. [Full Euler and finite-removal receivers](../notes/receiver_full_euler_and_finite_removal.md)

**Verdict.** No gap found in (1)–(5) for the original probability experiment, positive full output populations and \(0<p\leq1/2\). The example attains the coefficient \(p\) under arbitrarily small actual downward hazard and nearly complete power-risk loss after removal. Its mark space is the declared three-state model. The unrestricted kinetic estimate remains open.

## Event weighting on the original output

At an output \(y\), the densities \(P_i\) include the prior. Let \(P=P_0+P_1,\ u_i=P_i/P\) and \(R=(P_0P_1)^pP^{1-2p}\). Direct differentiation gives

\[
\frac{P_i\partial_i R}{R}=p+(1-2p)u_i .
\]

Put \(m=\sum u_i a_i\) with \(a_i=\Pr(A\mid I=i,Y=y)\). Summing the two Euler fractions times \(a_i\) gives \(m+p(1-2u_s)(a_s-a_c)\), where \(s\) denotes a less likely color. At a tie the second term vanishes. Since \(R/P\leq4^{-p}\) and \(\int Pm=\Pr(A)\), the integral is at most \(4^{-p}\Pr(A)+pE\). At any bounded stopping time \(\tau\) with \(A\in{\cal F}_\tau\), the Doob projection of the full \(\beta_I(Y)\) onto the phase/history filtration has exactly the same marked expectation. Conditional projection also covers terminal Gaussian noise observed only after the phase history.

WMT9 counts the actual large trigger, including the causing mark. At sender deficit \(d\) its size is at least \(\max(2d,a-d)\geq2a/3\). Compensation with the WMT8 rate bound and \(E K_F\leq\epsilon_F\) yields \(\Pr(A)\leq3r_j\epsilon_F/(2a)\), proving (3). Initially crossed points have a separate indicator. If a threshold is sampled independently on a common full law, the integrated right side uses \(E[1/a]\). If the full output experiment depends on the threshold, its risk must be computed branchwise when the threshold is observed. Pooling thresholds uses the conditional fractions of the pooled experiment. The fixed terminal Euler projection keeps its true law and any deterministic PKC discount.

## Exact finite deletion

Write \(Q_i=P_i(1-a_i)\) and \(L=(R(P_0,P_1)-R(Q_0,Q_1))/R(P_0,P_1)\). When \(a_s\leq a_c\), homogeneity and coordinate monotonicity give \(0\leq L\leq a_c\leq 2m\) since \(u_c\geq1/2\), and \(D_A=0\). This includes \(a_c=1\) under the stated convention.

When \(a_s>a_c\), let \(t=(a_s-a_c)/(1-a_c)\). Extract \(1-a_c\) from both densities. This leaves the rarer color scaled by \(1-t\) and the total scaled by \(1-u_s t\). Thus

\[
L-D_A=a_c+(1-a_c)(1-t)^p
                 [1-(1-u_s t)^{1-2p}] .
\]

For \(0\leq x\leq1\) and \(0\leq1-2p\leq1\) the bracket \(1-(1-x)^{1-2p}\) belongs to \([0,x]\) at the arguments used here. Consequently \(0\leq L-D_A\leq a_c+(1-a_c)u_s t=m\). At \(p=1/2\) the bracket is zero, also for complete rare-color deletion. At the origin set \(R(0,0)=0\) by degree-one continuity. Integrating both cases gives (4), including the extra \(4^{-p}\) factor when converting from \(R m\) to probability. The logarithmic sufficient condition follows from \(1-e^{-p x}\leq \min(1,px)\) for \(x\geq0\). Independent uniform thinning realizes a fractional deletion on the same output.

## The small-hazard experiment and Gaussian limit

At \(R\), the original generator of \(W\) is \(b(1-b)+(1-b)(-b)=0\). Its two paired curvatures are \(2(1-b)\) and \(-2b\). For the actual rates, the adverse size intensity for \(u_0\) is \(\rho\delta\epsilon(1-\epsilon)\), while its compensator density is

\[
\epsilon\,[Q(1-b)-\rho\delta(1-\epsilon)]\geq \epsilon/2
\]

under the stated parameter bounds. The claimed ratio \(2\rho\delta\) follows. The other feature only increases from \(R\). Each block jump scales exactly by its nonnegative pivotal derivative and there are no simultaneous block jumps. Summation preserves the adverse ratio for the true majority. The drift of \(1-G_0^2-G_1^2\) contains \(-\sum_i[2G_i\,LG_i+\Gamma(G_i)]\). Its initial mean is at most twice the correct-color initial deficit, which is \(O_k(\epsilon^q)\) by the binomial tail under the original conditional product law.

Under color zero the terminal coordinates independently equal \(F\) with probability \(b_*=(1-e^{-\kappa})\rho b/\kappa\), where \(\kappa=\rho b+Q(1-b)\). Until \(q\) failures, the same \(q\) surviving coordinates at any given time give a majority success probability at least \((1-\epsilon)^q\). At the \(q\)-th failure it becomes zero. For fixed \(k\) and small \(\epsilon\) the sender value exceeds \(7/8\), so this is a true first large-relative drop. Color one stays at \(F^k\) with correct confidence one. Consequently the true event has probability \(O_k(b_*^q)\), and the all-\(F\) zero-color cohort lies inside it.

Set \(\rho=\epsilon\), so \(b_*\sim\delta(1-e^{-Q})\epsilon^2/Q\), and \(m_*=b_*^k\). If \(g\) is the density of the Gaussian centered at \(F^k\), the collocated risk density is exactly \(m_*^p(1+m_*)^{1-2p}g/2\). The additive error from all other centers is exponentially small. In detail, \(x\mapsto R(x,y)\) is concave with \(R(0,y)=0\), hence subadditive for each fixed \(y>0\). Concavity follows from the perspective of the concave function \([u(1-u)]^p\). This bounds the excess over the exact collocated risk by the sum of the separate-center risks. For each of the at most \(3^k-1\) terms use \(R(x,y)\leq x^p y^{1-p}+x^{1-p}y^p\) and

\[
\int g_z^{\,p}g_{F^k}^{\,1-p}
=\exp[-p(1-p)|z-F^k|^2/(2\epsilon)].
\]

The squared distance is at least one. These bounds yield \(E\sim m_*^p/2\), including \(p=1/2\), where \(R(x,y)=\sqrt{xy}\) directly. Thus \(\Pr(A)/E=O(b_*^{q-kp})\to0\) because \(q-kp\geq1/2\).

On \(\max_j|y_j-1|\leq B\sqrt{\epsilon}\) the separated component densities divided by \(g\) are \(O_{k,B}(\exp[-1/(2\epsilon)+C_{k,B}/\sqrt{\epsilon}])=o(m_*)\) for fixed \(B\). Color zero is therefore rarer and \(u_s/m_*\to1\) uniformly there. Its actual marked subdensity contains \(m_*g/2\), which gives \(a_s\to1\), while color one has \(a_c=0\). Hence \(D_A\to1\) and the marked Euler fraction tends to \(p\) uniformly on the box. The box's risk fraction tends to its standard Gaussian mass. First send \(\epsilon\) to zero, then \(B\) to infinity. The bounds \(D_A\leq1\) and (2) give both matching upper limits, and (4) gives the finite-loss limit. This verifies all three sharpness claims for fixed \(k,p,\delta,Q\). A uniform joint limit as \(p\) decreases would require additional control.

**Sources checked at base 80892999d77bab892ae27066df7dc2370a22041e.** EGE28, 32b8f595131a6c3a2f670c681406d44cdedff045, audit b840e9f83c4fddcf05a64f7ef42d9e94d8b4c471. WMT28, d53fb1fad0f5fce5ca4c6171c3bc80e47e921df7, audit bb996fc12a2693d11c46e8b5879490d685a61e4a. WRD28 v2, ae05db6c8808e79b242e127732bca2763afa2188, audit 465a503e456e76ba98f1fdfcd69b1327b2c29f91. SER28, 45f9b6d416c4bb2c961f6db35cb2b7f3188280c6, audit 88ba20eacb1a0a2d1a719a4e9e4e72b01f225517. PTH28, a29407bba13edccfcf4476e4ba6581af1ea6058b, audit f39254f764fe25299d33189f4534c9b9ae87a176, gives the full-law convention. MNR28, 71b58c27f4076ae74b2902c806ad1fcbab9bed86, audit 57993d91b92aa6ba99604e94977cf4b47bf64b67, gives the earlier Gaussian context.
