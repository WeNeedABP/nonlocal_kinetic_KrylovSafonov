# Uniform Hölder regularity in one dimension at sufficiently small orders

**LSH29 v1, 18 November 2026.** For \(d=1\) and each fixed \(0<\lambda\le\Lambda<\infty\) there is \(\sigma_*(\lambda,\Lambda)>0\) such that the exact problem in root `launch_message.txt` has an affirmative answer at every \(0<\sigma=2s<\sigma_*\). Every original measurable increment-even row in the prescribed ellipticity interval is allowed. Constants and exponent in the target may depend on the given tuple. This theorem leaves intermediate orders in one dimension and the general higher-dimensional problem open.

The gain is from a continuum of first genuine marks with very large landing velocity. The two physical receivers have the same free characteristic and slightly different time. The logarithm of their time discrepancy contributes an additional \(1/\sigma\) beyond the two powers already paid by the stable tail of the exact-anchor barrier. All constants below denoted by \(C,C_1,\ldots\) are universal numerical constants on \(0<\sigma\le1/2\), unless a parameter dependence is displayed.

## 1. Native sharp failure and uniform costs

Suppose the target fails at the fixed tuple. By STF2--6, for every sufficiently small fixed \(0<\alpha<\sigma/16\) there is an ancient exact sharp profile \(U\). Reflect time and position together so that physical evolution has \(X'=V\). At \(t=0\) there are anchors \(z_i=(x_i,v_i)\) with \(U(0,z_i)=i\) and
\[
 d_0(z_0,z_1)=1,\qquad
 d_0((x,v),(y,w))=(|v-w|^8+|x-y|^{8/(1+\sigma)})^{1/8}.
\]
At every same time the modulus is at most \(d_0^\alpha\), with coefficient exactly one. Translate and use a common Galilean shear to take \(x_0=v_0=0\), and reflect the one-dimensional space and velocity if needed so that \(0\le x_1\le1\). Then \(|v_1|\le1\). MRP1 supplies original conservative kinetic semimartingale laws \(P_i\) starting at these exact anchors such that \(U(t,Z^i_t)\) is a true martingale. They have original even predictable rows between \(\lambda,\Lambda\), zero continuous velocity martingale characteristic and symmetric zero velocity drift. These laws can be different. Every occurrence below of the original stable measure means \(|w|^{-1-\sigma}dw\), with no compensating factor of \(\sigma\).

For \(0<H\le1\), MAP29's separate nonnegative slacks are
\[
\begin{split}
 R_1(t,z)&=B_\alpha(z-\bar z_0(t))-U(t,z)+D_\sigma\alpha t,\\
 R_0(t,z)&=B_\alpha(z-\bar z_1(t))-1+U(t,z)+D_\sigma\alpha t,\qquad
 \bar z_i(t)=(x_i+t v_i,v_i).
\end{split}                                                         \tag{1}
\]
Here \(B_\alpha=\exp(\alpha\ell(d_0(\,\cdot\,,0)))\), where \(\ell\) is zero for radii at most \(1/4\), equals log for radii at least \(1/2\), and majorizes log. In particular \(B_\alpha\ge d_0^\alpha\) and its value at the initial unit separation is one. In dimension one and throughout the above range of orders, the constant and the resulting mean can be chosen so that
\[
  0\le R_i(t,z),\qquad
  \mathbb E_i R_i(\tau,Z^i_\tau)
          \le C(1+\Lambda)\alpha H/\sigma^2
       \quad\hbox{for every own stopping time }\tau\le H.             \tag{2}
\]
The estimate also holds under an independent marking extension preserving the original martingales.

Here are uniformity details. For \(p=1+\sigma\in[1,3/2]\), derivatives through order two of the unit-annulus gauge are uniformly bounded, since \(8/p\ge16/3>2\). Its smooth cutoff is constant near the origin. Thus \(\sup|D^2 B_\alpha|\le C\alpha\) and \(\sup|vD_xB_\alpha|\le C\alpha\): at \(d_0\ge1\) the latter has the bound \(C\alpha d_0^{\alpha-\sigma}\). For marks \((a w,w)\) with \(|a|\le1\), the quadratic paired difference on \(|w|\le1\) has bound \(C\alpha |w|^2\). The outer absolute difference is bounded by \(C\alpha(1+\log |w|)|w|^\alpha\). Indeed for centers of gauge at most a large multiple of \(1+|w|\), apply the mean value formula for the exponential power to each value minus one. At larger centers integrate the uniform derivative \(C\alpha d_0^{\alpha-1}\) along the segment, on which the gauge stays comparable to its initial value. All such constants are uniform in \(p\). Integrating gives at most
\[
 C\Lambda\alpha\,[1+(\sigma-\alpha)^{-1}+(\sigma-\alpha)^{-2}]
                 \le C\Lambda\alpha/\sigma^2.
\]
For a deterministic time \(t\le H\), apply the test on the opposite law's future phase \((X_s+(t-s)V_s,V_s)\), \(0\le s\le t\). Its transport cancels and its marks are \(((t-s)w,w)\). Comparing \(U(t,z)\) to the opposite martingale at the *same* time by the sharp modulus proves global nonnegativity in (1) with \(D_\sigma=C(1+\Lambda)/\sigma^2\). On its own law, \(B_\alpha(z-\bar z_{1-i}(t))\) has physical transport \((v-v_{1-i})D_xB_\alpha\) and the above mark generator. Increasing the same \(D_\sigma\) if necessary makes (1) a true submartingale with initial zero and its mean bounded by (2). Optional sampling proves (2). The polynomial growth cutoff used for Dynkin and uniform integrability is legitimate for each fixed \(\sigma,\alpha\) by the structural moment estimate of any order strictly between \(\alpha\) and \(\sigma\). It does not add any constant to the displayed drift or mean.

## 2. A sharp temporal comparison on one free line

For a genuine original path from any deterministic phase and \(a\le1\), splitting at marks of size \(y/2\) and applying the maximal inequality to the compensated smaller jumps gives
\[
 {\mathbb P}\{\sup_{r\le a}|V_r-V_0|>y\}
       \le \min(1,C\Lambda a\,y^{-\sigma}/\sigma).                    \tag{3}
\]
Indeed the large jumps cost \(2^{1+\sigma}\Lambda a\,y^{-\sigma}/\sigma\); the smaller-jump second moment costs \(C\Lambda a(y/2)^{2-\sigma}/(2-\sigma)\) before division by \(y^2\). There is no residual drift because each physical marginal row is increment-even. Set \(K_\sigma=\max(1,C\Lambda/\sigma)\). The endpoint discrepancy from its starting free flight obeys the following uniform estimate:
\[
 {\mathbb E}\, d_0(Z_a,\bar z(a))^\alpha
    \le 2^{\alpha/8}\frac{K_\sigma^{\alpha/\sigma}}
                               {1-\alpha/\sigma}a^{\alpha/\sigma}.
                                                                        \tag{4}
\]
Indeed \(Y=a^{-1/\sigma}\sup_{r\le a}|V_r-V_0|\) has tail bounded by \(\min(1,K_\sigma y^{-\sigma})\). The normalized gauge is at most \(2^{1/8}\max(Y,Y^{1/p})\le2^{1/8}\max(1,Y)\), using \(|X_a-\bar X(a)|\le a\sup|V-V_0|\). Layer-cake from \(K_\sigma^{1/\sigma}\) gives (4). Thus if two spacetime points occupy the same free characteristic with common velocity \(c\) and time difference \(a\le1\), then
\[
               |U(s+a,x+ac,c)-U(s,x,c)|
                   \le \big(e^3 K_\sigma a\big)^{\alpha/\sigma}.     \tag{5}
\]
For clarity at arbitrary deterministic \((s,x,c)\), use the construction of MRP2--6, or NCI's original classical approximants on a fixed physical strip containing both points. Start each literal, even, finite-perturbation row at that phase. Retain its true exterior value at exit. The original bounded prelimit source and compact small-mark cutoff error tend to zero, choosing the cutoff after the fixed classical test. The uniform higher moment on the strip and the polynomial envelope in NCI2--5 control the exit contribution \(O(R^{\alpha-\beta})\) with \(\alpha<\beta<\sigma\). Therefore the expectation of \(U\) at the later endpoint tends to \(U(s,x,c)\) by uniform convergence on compact sets and uniform integrability. Constants of this compactness passage can depend on the fixed starting phase. Applying the exact same-time modulus to each endpoint and (4), whose constant is independent of the start, gives the claimed *uniform* numerical bound. Equivalently use a true martingale law extracted by that construction at this one deterministic start. No common Markov selection over the continuum of receivers occurs in (5). Finally, \(2^{\alpha/8}(1-\alpha/\sigma)^{-1}\le e^{3\alpha/\sigma}\) in the stated range. In particular no fixed multiplicative prefactor larger than one remains as \(\alpha\) decreases.

## 3. A common continuum of genuine first receipts

Choose a universal \(A\) so large that
\[
 H=\frac{\sigma}{A(1+\Lambda)}\le1/16,\qquad C\Lambda H/\sigma\le1/4
\]
in (3). Under each true law \(P_i\), the event \(E_i=\{\sup_{t\le H}|V_t^i-v_i|\le1\}\) has probability at least \(3/4\). On that event \(|V_t^i|\le2\). Fix \(c_0=16/H\). Among true marks with postvelocity \(c\ge c_0\), and only while the prehistory has stayed within one of its initial velocity, reserve by independent thinning the subintensity
\[
                      \frac{\lambda}{4}c^{-1-\sigma}dc\,dt.           \tag{6}
\]
Here 'within one' means distance at most one from that law's own \(v_i\). Actual postvelocity density \(q_t(c-V_{t-})|c-V_{t-}|^{-1-\sigma}\) dominates (6), since \(|V_{t-}|\le2,\ c\ge4,\ \sigma\le1/2\). The compact prehistory gate, taken before each mark, is predictable, and (6) has finite mass. Record the first selected mark up to \(H\); on no receipt use the stopping time \(H\) without a record. The marked probability sublaw is dominated by the distribution of this genuine own stopping time and postphase, and its nonnegative (1) integral is bounded by (2).

At a mark time \(t\), the actual position has no jump. Label the receipt by \(b=X_t^i-ct\). Its actual law on \((t,b,c)\), by first-point compensation, equals (6) integrated against the predictable expectation of the alive/gated sender's \(\delta_{X_t^i-ct}(db)\). This law therefore *dominates* the positive submeasure
\[
  \frac{\lambda}{4}{\bf1}_{c\ge c_0}c^{-1-\sigma}\,dt\,dc\,
                   {\mathbb E}_i[{\bf1}_{E_i}\delta_{X_t^i-ct}(db)] . \tag{7}
\]
The event \(E_i\) is used only on the already computed nonnegative compensator side as a smaller integrand. On that event the predictable gate is satisfied almost everywhere and a previous selected mark could not have occurred (its postvelocity would exceed \(c_0\)). No assertion that \(E_i\) preserves a future-conditioned intensity is made.

For fixed \(c\), on \(E_i\) the map \(t\mapsto X_t^i-ct\) is absolutely continuous and strictly decreasing with speed between \(c-2\) and \(c+2\). Its image contains
\[
                          I_c=[-3cH/4,-cH/2].
\]
Indeed it starts at \(x_i\ge0\) and ends at most at \(x_i-(c-2)H\le-3cH/4\) because \(x_i\le1\) and \(cH\ge16\). For every Borel \(J\subset I_c\), the time spent there by this map is at least \(|J|/(c+2)\), by the scalar change-of-variables formula. Integrating (7) gives, for *both* colors, the common \((b,c)\) lower measure
\[
                  m(db,dc)=\frac{\lambda}{16}c^{-2-\sigma}
                           {\bf1}_{c\ge c_0,\,b\in I_c}\,db\,dc .     \tag{8}
\]
Indeed \((3/4)(1/4)c/(c+2)\ge1/16\). Disintegrate (7) over \((b,c)\), restrict its marginal to (8), and couple the two conditional time laws using their product. This is a subcoupling of the two *true first-receipt* laws. The use of (7) retains the support condition \(|X_t^i-x_i|\le2H\) on each such record. Its true postposition is \(b+ct_i\), its postvelocity is \(c\), and hence
\[
                        |t_1-t_0|
               =|X^1_{t_1}-X^0_{t_0}|/c\le(1+4H)/c\le2/c .         \tag{9}
\]
There is no simultaneous-jump or common-filtration conditioning premise. These records use all landing velocities in a half-line, not one fixed annulus.

## 4. The order comparison

At every coupled record both \(B_\alpha\) terms in (1) are at least one, because their velocity separations from the opposite free anchors are at least \(c-1>1\). The two nonnegative slacks and (5),(9) therefore give
\[
 R_0(t_0,Z^0_{t_0})+R_1(t_1,Z^1_{t_1})
                      \ge [1-(2e^3 K_\sigma/c)^{\alpha/\sigma}]_+ .
\]
Set \(M=\max(c_0,2e^3K_\sigma)\le C_1(1+\Lambda)/\sigma\). Since the length of \(I_c\) is \(cH/4\), the marginal of (8) over \(c\) is \((\lambda H/64)c^{-1-\sigma}dc\). The two stopping-time upper bounds in (2) apply by submeasure domination. Consequently
\[
 \frac{\lambda H}{64}\, M^{-\sigma}
       \frac{\alpha}{\sigma(\sigma^2+\alpha)}
 =\frac{\lambda H}{64}\int_M^\infty
                 [1-(M/c)^{\alpha/\sigma}]c^{-1-\sigma}\,dc
       \ \le\ C_2(1+\Lambda)\frac{\alpha H}{\sigma^2}.               \tag{10}
\]
The equality is the exact difference of the two stable tail powers. Under the fixed-tuple failure hypothesis choose \(0<\alpha\le\sigma^2\) also satisfying the already specified STF/MRP ceilings. Canceling \(\alpha H\) in (10) forces
\[
       \frac{\lambda}{128\,\sigma}
             \big[C_1(1+\Lambda)/\sigma\big]^{-\sigma}
                          \le C_2(1+\Lambda).                         \tag{11}
\]
For each fixed \(0<\lambda\le\Lambda<\infty\) the bracketed factor on the left tends to one as \(\sigma\downarrow0\). Choose \(\sigma_*(\lambda,\Lambda)\le1/2\) so small that (11) fails for every \(0<\sigma<\sigma_*\). This contradicts the existence of the exact sharp failure profile at those tuples. STF's same-time blowup and temporal bridge for the original bounded-source classical problem therefore give the claimed Euclidean interior Hölder estimate in precisely the original domain, with constants depending only on the fixed tuple. No perturbation, Hilbert-factor, stationarity, kernel regularity, angular smoothness, or law-dependent budget is imposed. The order choice is made for fixed \(\lambda,\Lambda\), then the small profile exponent is chosen for the fixed tuple. No varying-order compactness or geometric limits of the coupled histories are needed.

In dimensions \(d>1\), the pushforward on the intercept \(X_t-ct\) is carried by a one-parameter curve for each fixed velocity vector. The scalar interval lower measure (8) has no higher-dimensional counterpart from this argument. A shared directional projection leaves an uncontrolled transverse displacement in the characteristic comparison. This proof by itself does not settle the remaining orders or dimensions.

Sources: the exact target in root `launch_message.txt`; STF substantive version 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43, MRP at `research/legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`, NCI at `research/2026-11-04-window/root_native_classical_failure_sequence.md` (also indexed under NCI), MAP29 e9f02d2a93d73c5b5c2eb4af031deccbac603d63 and audit a58028c2d0efe333b45b133ed3beffce84c4996d. The actual first-tag free-characteristic geometry was also developed by `/root/receivers` in this window.