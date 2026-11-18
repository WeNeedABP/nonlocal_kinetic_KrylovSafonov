# Classical regularity from reference-path entropy on a time subinterval

**ARE29 v2, 18 November 2026.** This strengthens the time-subinterval comparison in TEP29. One version measures the physical discrepancy along a deterministic reference process started at the entrance of the selected interval, with no spatial supremum inside the expectation. A second version permits any measurable angularly homogeneous phase-dependent leading coefficient, or a bounded number of arbitrary fixed increment cells with variable phase coefficients. In both versions the original row outside the selected intervals is unrestricted.

Retain the exact target's full increment-even bounds and CB7b's classical convention. Let \(\sigma=2s\), \(d\nu=|w|^{-d-\sigma}dw\). Assume there exist \(0<\eta\le1\), \(M<\infty\) such that every positive-length physical \(I\subset(0,1)\) has \(J\subset I\) with \(j=|J|\ge\eta|I|\) satisfying either of the two conditions below. Within one theorem family the alternatives may be chosen separately for different intervals if their constants are uniformly bounded.

**A.** Choose an even deterministic reference \(m_J(t,w)\in[\lambda,\Lambda]\). Extend the actual row \(q\) by \(m_J\) outside the supplied interior phase bases for this comparison. Parameterize \(J\) in backward physical time, with entrance \(b\) at its later physical endpoint. Let \(Z_s=(X_s,V_s)\) under \(P_m^{b,z}\) be the reflected kinetic additive process with this time/mark row started at any phase \(z\). Require
\[
 \sup_z E_m^{b,z}\int_J\int
 \big[m_J\log(m_J/q(s,Z_s,w))-m_J+q(s,Z_s,w)\big]\,d\nu(w)\,ds
 \le M.                                                             \tag{1}
\]
Here and below \(s\) follows the process clock and the coefficient is evaluated at the corresponding physical time. Values of the integrand outside the physical base region are zero under the declared extension. By ellipticity, the nonnegative integrand is comparable to \(|q-m_J|^2\) with structural constants. Only starts at the entrance \(b\) of this \(J\) are required. There is no assumption on the rate of decay as \(j\downarrow0\).

**B.** The reference \(m_J(t,z,w)\in[\lambda,\Lambda]\) is either \(a_J(t,z,w/|w|)\), increment even, or
\(\sum_{n=1}^{N}a_{J,n}(t,z){\bf1}_{E_{J,n}}(w)\) on a fixed symmetric measurable partition for this interval, with \(N\le N_0\). The phase and time dependence of these bounded fields is arbitrary measurable. Require
\[
 \int_J\operatorname*{ess\,sup}_z
             \int|q(t,z,w)-m_J(t,z,w)|^2d\nu(w)\,dt\le M.            \tag{2}
\]
The phase supremum in this second condition includes only the actual physical interior. The references may differ between intervals, including the actual partition.

The target's interior Euclidean Hölder bound holds with exponent and constant depending only on \(d,\sigma,\lambda,\Lambda,\eta,M\) and, when used, \(N_0\). The phase-dependent leading row in (B) can have full ellipticity contrast in every neighborhood of zero marks.

## Approximation which preserves the reference-path budget

Fix one of the nearly-full cylinders in CB3, its fixed smaller comparison compact, and the particular \(J\) selected within its short central backward interval. Choose Borel representatives of the coefficients. For (A) modify coefficients outside the supplied phase region as in (1). Mollify only the base using Galilean translations aligned to the entrance \(b\). If the process has spatial drift \(eV\), \(e=\pm1\), use
\[
 T_{\Delta,s}(x,v)=(x+\Delta_x+e(s-b)\Delta_v,\ v+\Delta_v),\qquad
 q_\epsilon(s,z,w)=\int q(s,T_{\Delta,s}z,w)\rho_\epsilon(\Delta)d\Delta
\]
with a nonnegative compactly supported phase probability mollifier. The free additive process started at \(z+\Delta\) is precisely \(T_{\Delta,s}Z_s^{b,z}\) on the same noise. For fixed \(m\), \(q\mapsto m\log(m/q)-m+q\) is convex. Jensen, Fubini and (1) therefore show that the smoothed discrepancy still has budget \(M\) for every starting phase at \(b\). The argument uses the coupled position translation \(e(s-b)\Delta_v\); an independent time-constant velocity shift would not give this equality of paths.

For (B), extend \(q\) and \(m_J\) by the same constant outside the permitted phase region and base-mollify both with the same kernel. The reference retains the stated angular or finite-cell form, and Jensen for the squared difference preserves (2) for all bases after mollification. Outside this interval extend the reference by a constant in time if needed. In both constructions replace the small row of \(q_\epsilon\) on \(|w|<\delta\) by the corresponding smooth-base reference and, if an additional exterior splice is desired, interpolate smoothly to that reference by a phase cutoff equal to one throughout the required comparison neighborhood. Convexity makes this splice non-increasing for the discrepancy. This decreases the discrepancy on \(J\). For a fixed smooth input the error from the replacement in the velocity generator tends to zero with \(\delta\).

It suffices to realize the smooth-base reference on the whole finite comparison strip, extended by a constant outside \(J\) in time. The additive case uses its ordinary Poisson integral. In the angular case AH3 applies; in the finite-cell case use FP2's radial-tail map for a Borel mark row globally Lipschitz in the phase base after mollification. These constructions give strong restart and a true physical Poisson compensator with the stated rate. Starting from this reference, define the actual auxiliary law by the finite large-mark likelihood with multiplier \(\tilde q/m_\epsilon\) on \(|w|\ge\delta\), throughout the entire strip. The two laws have identical compensators below \(\delta\). Its uniformly bounded positive ratios and finite large intensity give a true martingale for this fixed cutoff. The resulting law has compensator \(\tilde q\,d\nu ds\), retains kinetic transport, has zero symmetric drift since both rows are even, and is strongly Markov after time augmentation. Indeed its positive likelihood factors at any bounded stopping time into the past factor and the same future Markov likelihood from the actual stopping state. Conditional change of measure and the reference strong Markov property then give the restart directly. This constructs the particular desired genuine comparison without invoking uniqueness of a different martingale realization. A hybrid using the same prefix likelihood followed by multiplier one on \(J\) has precisely the reference continuation required below.

For the classical test \(G\) use CB7b's essential-norm clipping and actual velocity cutoff. Averaging its almost-everywhere supplied-coefficient supersolution inequality in the phase base gives it pointwise in phase outside one deterministic null set of times, with a uniform \(o_\epsilon(1)\) error for this fixed test. The justification is uniform continuity of \(TG\) and of the weighted markwise second-difference input at nearby phase points, by compact-annulus continuity and the integrable inner and outer tails as in RMO29. The moving translations above still have size \(O_H(\epsilon)\); only the coefficient is averaged in the time-slice inequality. The further \(o_\delta(1)\) inner cutoff error and its compensating time offset are independent of the particular choice of bounded reference for this comparison. A bounded Borel reference family selected anew at different CB3 cylinders is therefore permissible: each application uses its own genuine process on the same corrected classical test with uniform constants. This requires no simultaneous measurable choice over all cylinders.

## Transfer the favorable pre-exit event

Normalize CB3's central backward window of length \(T_0\), from a central-half starting phase in \(W\times U\). Write \(D\) for the second half of the selected \(J\) and \(L=j/2\ge\eta T_0/2\). Run the actual finite-cutoff law \(P\) on the prefix and let a hybrid law \(\widehat P\) use exactly that prefix followed by the regularized reference on \(J\). Both laws have the true stable upper bounds on every part of the time interval. In particular PH2 bounds the hybrid exit probability by \(1/4\) up to the end of \(D\), with exactly the central geometric and time constants of CB3.

On paths through the end of \(J\) the directed relative entropy is
\[
 D(\widehat P\Vert P)
 =E_{\widehat P}\int_J\int
 [m_\epsilon\log(m_\epsilon/\tilde q)-m_\epsilon+\tilde q]\,d\nu\,ds
 \le M'.                                                           \tag{3}
\]
The finite physical count likelihood on \(J\) gives this identity by taking the logarithm under the reference compensator, including both intensities' outgoing terms. The prefix density is identical. Conditional on the prefix in (A), the reference continuation has its declared starting-state law, so \(M'=M\) by the Galilean mollification argument. In (B), \(M'\le C_{\lambda,\Lambda}M\) by (2) and the structural bound on the directed integrand. No entropy or moment of the unknown law on the uncontrolled prefix is needed.

Let \(A\subset D\times W\) be the bad high-set projection, where fewer than half the velocities of \(U\) are in the high set. When the enclosing unit cylinder misses at most \(\mu|Q_1|\) the bound \(|A|\le2\mu|Q_1|/|U|\) holds. In (A), after the initial half of \(J\) the additive reference projection has a density bounded by \(Cj^{-d(1+1/\sigma)}\), from the additive characteristic function. In (B), AE5 in the angular case, or AE1 in the finite-cell case, gives the reference joint spacetime density \(\rho\) with a uniform \(\int\rho\log_+\rho\) bound over bounded time horizons for any initial probability. The stated AE bound on \(\int(1+\rho)\log(1+\rho)\) gives this estimate. Thresholding that bound gives, for any \(K>1\),
\[
 E_{\rm ref}\int_D{\bf1}_{A}(s,X_s){\bf1}_{U}(V_s)ds
       \le K|U|\,|A|+C/\log K .
\]
All estimates hold for arbitrary starts at the entrance of \(J\). In the reflected spatial chart use \(x\mapsto-x\) when applying the existing reference laws. Since \(L\ge\eta T_0/2\), choose \(\mu>0\) depending only on the stated constants so that the hybrid expected bad pre-exit occupation in \(D\) is at most \(L/4\).

Adjoin an independent uniform \(S\in D\) to both laws. The event \(E=\{S<\tau_{W\times U},(S,X_S)\notin A\}\) then has \(\widehat P(E)\ge1/2\). Conditional on staying in the box, being outside \(A\) is exactly being on a good fiber. Adjoining the identical independent clock leaves (3) unchanged. Binary entropy gives
\[
                 P(E)\ge c_E:=\exp[-2(M'+\log2)].                    \tag{4}
\]
This event retains the entire prefix and the actual exit through time \(S\). It transfers a positive occupation rather than trying to make the actual bad-set probability small.

Let \(P_{\rm hit}\) be the actual probability in PH1 of reaching the high set before true exit and the deterministic end. Before that entry its true mark intensity into the high set is at least \(c_0=\lambda (2\,{\rm rad}(U))^{-d-\sigma}|U|/2\) on good pre-exit fibers. Their expected duration on \(D\) is at least \(L(c_E-P_{\rm hit})\) after subtracting already-hit paths. Integrating the first-entrance compensator gives
\[
                   P_{\rm hit}\ge c_0 Lc_E/(1+c_0L)>0.               \tag{5}
\]
Uniform open-box entry from stacked configurations is CB2's unrestricted result. At its fixed central-time restart (5) gives CB3 with a density threshold independent of the stack height. The deterministic high-set growth, covering, oscillation reduction and full-tail iteration in CB4–CB7b and NB2 now apply with these uniform constants. Kinetic scaling and backward time change preserve interval fractions and \(ds\,d\nu\); they also carry the additive reference paths and their arbitrary starts in (1) into the scaled ones. Angular homogeneity and the number of partition cells in (2) are invariant under the corresponding mark rescalings. The estimates refer to \(G\) on the real equation domain with its actual exterior velocities. Let the approximation errors tend to zero for each fixed comparison before advancing the iteration.

## A phase singularity at the critical time-dependent scale

Take \(0<\kappa<\min(d,\sigma)\), \(\beta=1-\kappa/\sigma\), and \(t_*\in(0,1)\). For example set
\[
 q(t,x,v,w)=\lambda+(\Lambda-\lambda)
       {\bf1}_{|w|^\sigma\ge |t-t_*|^\beta |v|^\kappa}.              \tag{6}
\]
Values at \(v=0\) or \(t=t_*\) can use any admissible even row, as the additive reference sees these exceptional sets for zero ordinary time. One may insert any measurable factor \(0\le b(t,x,v,w)\le1\), even in \(w\), in the second term. Use \(m=\lambda\); for \(v\ne0\) the squared discrepancy is bounded by \(C|t-t_*|^{-\beta}|v|^{-\kappa}\). An isotropic stable velocity increment at age \(h\) has density at most \(Ch^{-d/\sigma}\). Splitting the integral at \(|v|=h^{1/\sigma}\) therefore gives \(\sup_{v_0}E|v_0+L_h|^{-\kappa}\le Ch^{-\kappa/\sigma}\). In each \(I\) choose its quarter adjacent to the endpoint farthest from \(t_*\). On that \(J\), \(|t-t_*|\ge |I|/4\) and \(j=|I|/4\). Its reference-path budget is bounded by \(Cj^{-\beta}\int_0^j h^{-\kappa/\sigma}dh=C/(1-\kappa/\sigma)\), uniformly in interval size and entry phase.

In (6) with unit factor and \(\Lambda>\lambda\), the essential supremum of the markwise squared discrepancy from every deterministic row is infinite at each \(t\ne t_*\). To see this, compare phase regions with velocity arbitrarily close to zero and in a fixed ball separated from zero. Their two step functions differ on an annulus whose stable mass tends to infinity as the first velocities tend to zero. For any candidate deterministic reference the sum of the two squared discrepancies is at least half the squared distance of those rows. This proves the claim with essential phase sets and distinguishes (1) from a windowed phase supremum.

There is also no uniform whole-interval reference-path energy covering starts at \(t_*\) for (6), even allowing a different deterministic uniformly elliptic reference row. Couple its two additive paths started at velocities \(0\) and \(v_1\) with \(0<|v_1|<1/4\) by the same increments, initially at an interior position. At small physical age \(h\) backward from \(t_*\), with fixed positive probability their common velocity increments stay within \(C h^{1/\sigma}\) up to age \(h\), by the structural maximal estimate. Both paths then remain interior and the difference of their rows occupies the entire mark annulus from \(C' h^{1/\sigma}\) to \(c'h^{\beta/\sigma}\), using \(\beta+\kappa/\sigma=1\). Apart from probability-zero velocity points, its stable mass is at least \(c/h\) for small \(h\). The sum of their discrepancies from the shared deterministic row thus has divergent reference expectation after time integration. The selected-subinterval theorem still applies with its fixed constants.

In (B), for instance an arbitrary nonconstant angular leading row \(a(t,x,v,w/|w|)\) may be perturbed through the permitted amplitude on \(|w|^\sigma\ge |t-t_*|\) with completely arbitrary even phase and mark dependence. The angular reference has a uniformly bounded squared discrepancy on a quarter of every interval. If two phase regions have distinct limiting angular rates on a set of directions of positive measure, no deterministic row can have uniformly finite phasewise squared discrepancy even on a time interval away from \(t_*\). Neither (A) nor (B) is an unrestricted assumption on the target.

Inputs: TEP29 e5f5811c9007dcf64df9c9b8c2f6d8361ccb2077; CB7b 2cd23572809bca17986841017590f6810fba2d10 and audit 459c2645d03de762cdd828034494921b31aad6ec; PH1–PH2 74d190becf40462d9a469b9a74a21972569cb871; NB2 98b0ccf67dd52113fa215e4a5e93707b4d44edf3. The existing-law angular and finite-cell spacetime entropy input is AE1/AE5 afbb41377b07fb255b50a9f6ea2f25b41e82cfcc, with AH4 in 62e895a2a7d0db0982908ac9bca8ee460b641e0c and independent angular closure audit 970d13f7606982d9971a533478f544e09ca39ca6. FP2 and the finite-cell realization are in 53df0f3e5eb3f80d3f826ce9323b18d2f68463dc.
