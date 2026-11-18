# Interior Hölder regularity from finite-energy time subintervals

**TEP29 v1, 18 November 2026.** Let \(\sigma=2s\) and \(d\nu=|w|^{-d-\sigma}dw\). Write \(q(t,x,v,w)\in[\lambda,\Lambda]\) for the increment-even multiplier of the supplied classical equation in the exact target. Suppose there are \(0<\eta\le1\) and \(M<\infty\) such that every time interval \(I\subset(0,1)\) of positive length contains a subinterval \(J\) with \(|J|\ge\eta |I|\), and an even measurable deterministic \(m_J(t,w)\in[\lambda,\Lambda]\), for which
\[
 \int_J\operatorname*{ess\,sup}_{(x,v)\in B_1\times B_1}
           \int |q(t,x,v,w)-m_J(t,w)|^2\,d\nu(w)\,dt\le M.           \tag{1}
\]
The integral is taken in marks before the supremum over phase. Both the subinterval and the reference may be chosen afresh for each \(I\). Then the target's Euclidean interior Hölder estimate holds, with its exponent and constant depending only on \(d,\sigma,\lambda,\Lambda,\eta,M\), in the classical convention of CB7b. The proof uses occupation only in part of the interval where the oscillation bridge requests a hitting estimate. It does not require a bound on full-interval occupation for the original rough law.

## One reference and the real classical comparison

Take a fixed probability density on the interior phase base and define \(\bar m(t,w)\) as the phase average of \(q\) against it. At a.e. time of each \(J\), Jensen and the squared triangle inequality give
\[
 \operatorname*{ess\,sup}_{z}\int|q(t,z,w)-\bar m(t,w)|^2d\nu
 \le4\operatorname*{ess\,sup}_{z}\int|q(t,z,w)-m_J(t,w)|^2d\nu.
                                                                         \tag{2}
\]
Thus one jointly measurable, even reference \(\bar m\) works for every invocation. Its definition can be arbitrary within the same bounds at exceptional times. A deterministic majorant in (2) may equivalently be used. The essential supremum of the jointly measurable scalar mark integral is measurable in \(t\), for instance by testing its rational superlevels on bounded Lebesgue phase sets.

For a fixed comparison scale and the fixed compact-velocity test \(G\) of CB7b, use RMO29's construction with this supplied coefficient. Extend \(q\) by \(\bar m\) beyond the available phase region. At fixed time mollify only the phase base with a nonnegative compactly supported probability kernel; the smaller comparison compact has positive margin. Convexity of \(|q-\bar m|^2\) preserves (2) at every phase base for almost every time of each applicable \(J\). Replacing the inner row on \(|w|<\delta\) by \(\bar m\), and extending the constructed row by \(\bar m\) outside the comparison region, decreases the same budget. Call the resulting row \(\tilde q\).

For clarity about the essential source norm, after CB7's original clipping, sign and velocity cutoff, \(TG\ge L_qG\) at almost every original base in the comparison neighborhood. Across nearby phase points, both \(TG\) and the weighted \(L^1(d\nu)\) second-difference input of this fixed \(G\) have a uniform modulus. For the latter use uniform continuity on compact mark annuli, the local classical velocity Hessian bound times \(|w|^2\) at zero, and bounded receiving values on the integrable tail. CB7b permits its stated uniform small-increment substitute. Average the same inequality at nearby bases; Fubini leaves one deterministic null set of times. At every base of the smaller compact we obtain \(TG-L_{\tilde q}G\ge-o(1)\) off that null set as the base mollifier and then \(\delta\) vanish for this fixed classical test. Add the usual deterministic nonnegative time correction in the stopped comparison. This uses all receiving values at the true velocity overshoot. It does not require occupation at arbitrary null sets in full phase.

The resulting law is the actual Markov process obtained by interlacing the additive time-dependent small-jump reference with the finitely many larger proposals; the large acceptance is the current phase row. It has strong restart, the original stable bounds, genuine kinetic transport, and zero symmetric velocity drift. The same construction works with backward physical time and reversed spatial transport. All estimates below are uniform in the two approximation parameters.

At kinetic velocity scale \(\rho\), use \(t=t_*\pm\rho^\sigma s\), \(w_{\rm phys}=\rho w\), and the ordinary Galilean phase transform. Then \(d\nu(w)=\rho^\sigma d\nu(w_{\rm phys})\) and \(ds=|dt|/\rho^\sigma\). Their product preserves (1), including the interval fraction for the time reflection. Spatial averaging at an individual scale uses the transformed global reference, or equivalently the already extended original one. Only intervals inside the physical equation strip are used.

## Conditional projected occupation on a selected half interval

Normalize a comparison box. In any selected interval \(J=[b,b+j]\) in the direction the process runs, write \(D=[b+j/2,b+j]\), \(L=|D|=j/2\). Condition on any starting phase at time \(b\), after whatever original prefix actually occurred. Let \(P_m\) be the deterministic additive kinetic law with row \(\bar m\), and \(P_{\tilde q}\) the comparison law. They agree in the way they treat small marks below \(\delta\). On the remaining finite-rate region the likelihood \(Z\) converting \(P_m\) to \(P_{\tilde q}\) has jump multiplier \(\tilde q/\bar m\) at the genuine predictable state. The finite-count stochastic exponential is a true likelihood, since its multiplier and total proposal rate are bounded for this fixed cutoff. Its law is the interlaced one, by the same finite-jump recursion, or by reversing the bounded likelihood change. Evenness gives zero finite-annulus truncation drift.

Let \(F(t)=\sup_z\int|\tilde q(t,z,w)-\bar m(t,w)|^2d\nu\) on \(J\). The compensated jump formula for \(Z^2\), localized first if necessary, and the deterministic bound on \(F\) at each time yield
\[
 E_m Z_s^2\le 1+\lambda^{-1}\int_b^s F(r) E_m Z_r^2\,dr
                  \le \exp(4M/\lambda),\qquad b\le s\le b+j.          \tag{3}
\]
The bound is uniform in the starting state. One may directly establish the first inequality for stopped likelihoods and then use Fatou on the Gronwall bound.

The spatial projection of the additive reference at age \(h>0\) has a density bounded by \(C h^{-D_x}\), \(D_x=d(1+1/\sigma)\), uniformly in initial phase. Its characteristic function in modulus is bounded by
\[
 \exp\!\left[-\lambda\int_0^h\!\int
        (1-\cos((h-r)\xi\cdot w))\,d\nu(w)\,dr\right]
                  \le e^{-c\lambda|\xi|^\sigma h^{1+\sigma}}.
\]
Fourier inversion and scaling give the assertion. Initial velocity and position produce only a translation, and a sign change of transport leaves this bound intact. By Cauchy–Schwarz at each time under \(P_m\), then again in ordinary time, for every Borel \(A\subset D\times\mathbb R^d\),
\[
 E_{\tilde q}\int_D{\bf1}_{A}(s,X_s)\,ds
      \le C e^{2M/\lambda} L^{1/2}j^{-D_x/2}|A|^{1/2}.               \tag{4}
\]
It holds conditionally for the arbitrary starting phase at \(b\) and hence following an arbitrary real prefix. A stopped occupation integral is bounded by this unrestricted positive one. The initial half of \(J\) supplies the positive age even if the beginning state is singular.

## Nearly full cylinders still lead to hitting

Use CB3's normalized central \(U=B_{1/4}\), \(W=B_{(1/4)^{1+\sigma}}\) and the short backward window of length \(T_0=\theta(1/4)^\sigma\). PH2 chooses \(\theta>0\) so the probability of exiting \(W\times U\) during this **entire** interval is at most \(1/4\) for every central-half start. Select \(J\) within this particular time window by (1). Then \(L=j/2\ge\eta T_0/2\). If a high set in the enclosing unit phase cylinder misses volume at most \(\mu|Q_1|\), its bad projected fibers
\[
 A=\{(s,x)\in D\times W:|\{v\in U:(s,x,v)\text{ belongs to the high set}\}|<|U|/2\}
\]
satisfy \(|A|\le 2\mu |Q_1|/|U|\). By (4) choose a fixed \(\mu>0\), depending on the stated parameters, so expected bad occupation over \(D\) is at most \(L/4\), uniformly since \(j\ge\eta T_0\).

Write \(P_{\rm hit}\) for the probability of first reaching the high set before the end of the whole window and strictly before the genuine exit. Before entry and exit, at every good projected fiber the jump landing intensity inside the high set is at least \(c_0=\lambda(2\,{\rm rad}(U))^{-d-\sigma}|U|/2\). The PH1 compensation up to the first entrance counts at most one such jump and applies to the integral restricted to \(D\). The contribution of paths already exited or already entered is at most \(L(1/4+P_{\rm hit})\), because this subtracts only times in \(D\). Thus
\[
 P_{\rm hit}\ge c_0[L(1-1/4-P_{\rm hit})-L/4],\qquad
 P_{\rm hit}\ge {c_0L\over2(1+c_0L)}.                               \tag{5}
\]
The entrance may also be continuous. Deterministic time endpoints carry no jumps. True exit velocities and the original first-entry convention are precisely those of PH1 and CB3. No control over the complement of \(J\) in (4) has been inserted into (5).

The remaining proof of CB3 now restarts at its fixed central time after the ordinary CB2 open-box entrance from any stack point; (5) supplies the required uniform multiplier. Its density threshold \(\mu\) is independent of stack height. CB4 uses this same hitting estimate and unrestricted CB2 support in its expanding boxes. CB5 then gives the early-to-late oscillation reduction via the audited level-set covering. CB6–CB7b and NB2's full velocity-tail clipping iteration give the claimed interior Euclidean estimate, taking the test-dependent classical approximation errors to zero within each individual comparison. This derives the needed modified one-window hitting statement directly rather than assuming a full-time projected-occupation estimate.

## A coefficient with infinite whole-strip cost

Fix \(t_*\in(0,1)\) and, for \(t\ne t_*\), put
\[
 q(t,x,v,w)=\lambda+
 (\Lambda-\lambda)\,b(t,x,v,w)
               {\bf1}_{|w|\ge |t-t_*|^{1/\sigma}},
 \qquad 0\le b\le1,\quad b(t,x,v,w)=b(t,x,v,-w).
\]
The measurable \(b\) can have full contrast and arbitrary phase dependence. Values at \(t_*\) may be any admissible row. Relative to the constant \(\lambda\), the inner squared discrepancy is at most \(C(d,\sigma)(\Lambda-\lambda)^2/|t-t_*|\). In any time interval \(I\), take the quarter adjacent to its endpoint farthest from \(t_*\); all its times are at least \(|I|/4\) away. Its integrated cost is bounded structurally. If \(b\) takes the two values 0 and 1 on two phase sets of positive measure, independently of the mark on the displayed band, every deterministic reference has essential supremum squared discrepancy at least one quarter of the squared distance between those two rows. The latter is \(c(\Lambda-\lambda)^2/|t-t_*|\). Thus the same class includes coefficients with infinite integrated cost across \(t_*\), even after optimizing the reference. Proper closed time sets with uniformly sized complementary interval holes give analogous examples by replacing \(|t-t_*|\) by distance to that set and taking the middle half of a hole.

Inputs: CB7b (legacy conditional_holder_bridge.md, exact current blob 2cd23572809bca17986841017590f6810fba2d10), independent CB7 audit 459c2645d03de762cdd828034494921b31aad6ec; PH1–PH2 74d190becf40462d9a469b9a74a21972569cb871; NB2 98b0ccf67dd52113fa215e4a5e93707b4d44edf3; phase-mollified supplied coefficient construction RMO29 fe92707ff4c571e4ba625373d5b6eb8bcb0360cd, audit c3db66486f3ed4eab976b843667d85807fd83dce. The exact target does not impose (1).
