# Independent audit of the all-order semiconcave residual lemma

Source: `semiconcave_nonlocal_positive_residual_20261026b.md` (SNR), frozen Git `594a4db14327feba93ed9ff74de82388c22f8c84`.

Reviewer: assignment_coupling, who did not author SNR. I reconstructed the whole-velocity inf-convolution, patched-test comparison, reverse-Fatou proof, and the separate Hessian-measure proof. **Verdict: no gap found in the positive approximation lemma, with a subsequent correction to SNR6's negative scope sentence.** The new `nonlocal_jensen_uniform_residual_20261026b.md` proves that the residual actually tends to zero locally in \(L^\infty\) at each fixed order. The original claim that it need not do so is false under the stated assumptions. This correction was identified after the initial review and independently confirmed by SNR's author. Neither note supplies the missing nonlocal hitting or growth estimate.

## ASNR1. The whole-velocity envelope

The left action

\[
 (a,b,c)\circ(t,x,v)=(a+t,b+x+tc,c+v)
\]

keeps its time and spatial shifts independent of the receiving velocity. Thus one compact set of sufficiently small allowed left shifts works on a smaller time/spatial strip for every velocity. For bounded nonnegative (w), the zero shift has cost at most (|w|_infty). Any sufficiently close minimizing competitor has squared shift at most (2\epsilon(|w|_infty+o(1))). For small (epsilon), these shifts lie uniformly inside the admissible shift ball.

At a base point in the continuous equation region, the near-minimizers have endpoints in that region. Compactness and continuity yield a minimizing shift there. At arbitrary exterior velocities the original data need only be Borel: an approximate minimizer suffices for all envelope regularity arguments.

To compare nearby base points, keep the physical endpoint (y) of an approximate minimizer fixed and replace the shift by (y\circ z^{-1}). Uniform interior admissibility makes this competitor valid in a common small neighborhood. The penalty has bounded first derivatives and bounded upper Euclidean Hessian on compact sets. The two-point comparison proves local Lipschitz continuity; the symmetric three-point comparison, followed by sending the optimization error to zero, proves local semiconcavity. This argument does not presuppose continuity or measurability of an infimum over uncountably many Borel functions. It establishes continuity of that infimum directly.

For a minimizing shift at an interior base point, the envelope is at most the same translated original function plus the fixed penalty at every velocity receiver, with equality at the center. A lower test transfers to the fixed translate. Left invariance preserves the transport derivative and velocity derivatives, while monotonicity in the retained exterior values gives the lower extremal inequality in the required direction. The comparison uses all velocities. Restricting the original minimization to a compact velocity set would not justify it.

## ASNR2. Almost-everywhere operator and positive residual

At an Alexandrov point, the velocity second difference is (w^TD_v^2Ww+o(|w|^2)). Thus the operator is finite there for every fixed (0<\sigma<2); boundedness handles the far tail. A lower quadratic test from the full Euclidean expansion, with an arbitrarily small negative quadratic correction, may be patched into a shrinking velocity ball. Both the true and test inner contributions tend to zero at that fixed Alexandrov point. This proves the almost-everywhere inequality, with the correct classical transport derivative.

Semiconcavity of the mollifications gives

\[
 \delta_w^2U_\delta(z)\le C|w|^2
\]

for sufficiently small increments, uniformly on a fixed compact set. The bounded whole-velocity values bound all larger second differences. For the concave increasing extremal integrand (F(a)=\lambda a^+-\Lambda a^-), these bounds give an integrable **upper** bound on (F(\delta_w^2U_\delta)). They do not dominate its absolute value near concave cusps.

For each fixed increment, local uniform convergence gives convergence of the second differences. Applying ordinary Fatou to the nonnegative difference between the integrable upper envelope and the integrand proves

\[
 \limsup_{\delta\downarrow0}\mathcal M^-_\sigma U_\delta(z)
 \le\mathcal M^-_\sigma W(z).
\]

At almost every point the right side is finite, and the transport derivative converges by local Lipschitz regularity. The positive residual therefore tends to zero almost everywhere. Its common upper bound follows from the bounded first derivatives, semiconcavity, and bounded tail. The normalized radial integrals are exactly of order

\[
 C r_0^{2-\sigma}
 +(2-\sigma)\|W\|_\infty r_0^{-\sigma}/\sigma.
\]

These remain bounded for (sigma\in[\sigma_*,2)), with (r_0,sigma_*>0) fixed. Dominated convergence gives every finite local (L^p) convergence for each fixed (sigma). No uniform convergence rate in the order or the function is obtained.

The example of a concave velocity cusp is consistent with the proof: its operator may be (-\infty) on the cusp hyperplane when (sigma\ge1), but this set is negligible and the negative singularity is locally integrable. Finiteness at every point was neither used nor proved.

## ASNR3. Independent (L^1) check

The distributional Hessian of a locally semiconcave function is a finite matrix-valued measure on compact neighborhoods. The distributional identity

\[
 \delta_{re}^2W
 =\int_{-r}^{r}(r-|s|)\,D^2_{ee}W(\,cdot+se\,),ds
\]

implies

\[
 \|\delta_{re}^2W\|_{L^1(K)}
 \le r^2|D^2_{ee}W|(K+[-r,r]e).
\]

The directional variations are uniformly bounded by a fixed matrix-measure variation. The same estimate holds for mollifications with a slightly enlarged compact set. For every fixed increment the difference of the two second differences tends to zero in (L^1(K)); for small increments it is bounded by (C|w|^2), and for large increments by the global boundedness times (|K|). The (Lambda)-Lipschitz property of (F) and dominated integration in (w) prove local (L^1) convergence of the operators for fixed order. This independently confirms the reverse-Fatou conclusion and handles the negative cusp contribution without a false pointwise absolute bound.

## ASNR4. Exact limitation

The Borel even kernel selected according to the sign of \(\delta_w^2U_\delta\) realizes the lower extremal exactly. The resulting smooth functions are one-sided supersolutions with a positive error tending to zero in finite \(L^p\). The original argument establishes this convergence and uniform boundedness; the sign-sensitive Jensen correction establishes the stronger local \(L^\infty\) convergence.

A uniform classical Hölder theorem for two-sided equations with bounded source does not by itself give the missing nonlocal hitting or one-sided growth theorem. The stronger uniform residual convergence removes the need for a separate occupation bound solely to pay this smoothing error. It still does not prove a two-sided viscosity approximation theorem or continue the near-local estimate to all orders.
