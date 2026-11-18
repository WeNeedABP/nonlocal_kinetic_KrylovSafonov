# Independent audit of GMA30 v2

Date: 2026-11-18. Auditor: /root/forecast_energy.
Exact source: 8c7ffadac9ff6e1a08f14c2407714b2b68f6969f.
Verdict: NO_GAP_FOUND in the stated unweighted Gaussian auxiliary conclusions.

The source's native full-mark comparison and age-weighted transfer remain explicitly open. This audit does not strengthen those conclusions.

## 1. Matrix calculation

Writing p=2/sigma>1, the compatible Gramian has entries

\[
 \Gamma_{xx}=r^{p+2}/(p+2),\quad
 \Gamma_{xv}=r^{p+1}/(p+1),\quad
 \Gamma_{vv}=r^p/p.
\]

With N having upper-right block I, N Gamma+Gamma N^T has entries
2 Gamma_xv, Gamma_vv, Gamma_vv, 0. Subtraction from Gamma' gives exactly the displayed Q.

Its normalized two-dimensional matrix is

\[
 A=\begin{pmatrix}(p-1)/(p+1)&(p-1)/p\\(p-1)/p&1\end{pmatrix},
 \qquad \det A={p-1\over p^2(p+1)}>0.
\]

The numerator in (1,1)A^{-1}(1,1)^T is

\[
 1+{p-1\over p+1}-{2(p-1)\over p}={2\over p(p+1)}.
\]

Thus the rank-one comparison constant is exactly 2p/(p-1)=4/(2-sigma). Tensoring with I_d and the two coordinate dilations preserves the Loewner inequality. Multiplying the entire covariance by a positive scalar also preserves it.

The covariance ODE of dY=NY dr+sqrt(a Q_r)dB has the unique covariance a Gamma_r starting from zero, and its mean is M_r Z. Q is locally integrable at zero. Consequently the asserted Markov coupling is genuine for every sigma<2.

## 2. The optimized-risk matrix and covariance dilation

For a smooth strictly convex regularization of the decision problem, differentiating F_u=0 gives

\[
 D_y^2B=D_y^2F-F_{yu}F_{uu}^{-1}F_{uy}.
\]

The correction is positive semidefinite. In a fixed-endpoint region the decision is locally constant and the correction vanishes. The constrained limit can carry a nonnegative correction measure on decision-switch sets; this does not invalidate the integrated inequality.

The forward equation contains the common output drift -div(NyF), which integrates to zero. Replacing D_y^2F by D_y^2B plus the correction gives the asserted positive Q contraction in the derivative of the integrated risk. Holding the means fixed and differentiating only the covariance gives the same formula with Gamma'. The source does not confuse these two derivatives.

No first phase moment is required for this argument. Compact phase truncation justifies the calculation initially. For the output transport, a radial output cutoff has |Ny dot grad cutoff| bounded uniformly on its annulus, so its error tends to zero using only integrability of the optimized loss density. The source's maximal-loss truncation supplies uniform convergence of the risks. Positive matrix corrections then pass by the regularized integrated identity.

The resulting inequality is exactly unweighted in r. It gives no bound for an arbitrary singular age weight.

## 3. Shannon chain rule and the absolute difference

At a point, expand each binary entropy as total log total minus the two component log components. This verifies

\[
 H_I(\mu+\nu)-H_I(\mu)
 =H_I(\nu)+H_S(\mu+\nu)-H_{S\mid I}(\mu+\nu)
\]

without any missing normalization. Applying any positive Gaussian covariance direction gives the same identity for the Fisher correction matrices.

Each of the three right-hand matrices before its displayed sign is positive semidefinite. Therefore contraction by Gamma', the triangle inequality, and Gamma'<=C_sigma Q bound the integrated absolute dilation difference by the sum of their three Markov-channel entropy increases. Their endpoint upper bounds are respectively

\[
 \varepsilon\log2,\qquad
 (M+\varepsilon)h(\varepsilon/(M+\varepsilon)),\qquad
 (M+\varepsilon)h(\varepsilon/(M+\varepsilon)).
\]

The last one follows by entropy concavity over the two fixed values of I. This reproduces the source's formula (15) with the stated factor two, including zero-mass limits.

## 4. Technical bridge for untrimmed logarithmic loss

Section 2 assumes integrability of the maximal decision loss, whereas the supremum of untrimmed log loss is infinite. The following direct bridge validates the Shannon use without adding a phase-tail assumption.

For each epsilon>0, restrict decisions to [epsilon,1-epsilon]. The maximal loss is finite. Its correction matrix is the Shannon matrix J on the interior posterior band and zero outside. As epsilon decreases to zero, these matrices increase pointwise to J. The trimmed risks converge uniformly to the untrimmed risks, with error at most -log(1-epsilon) times the total mass. The finite-trim identities and monotone convergence therefore give the integrated untrimmed Q and Gamma' identities.

One can also verify directly that the covariance derivative defining Dil is absolutely integrable at every positive age. Normalize the finite prior to a probability, let Z_noise be the independent standard Gaussian observation noise, and let w(Z_noise)>=0 have finite Gaussian mean and finite integral of w log_+ w. Reweight the joint input/noise law by w/Ew. Relative-entropy data processing gives

\[
 E[w(-\log P(I\mid Y))]
 \le E w\,\log2+E[w\log(w/Ew)].
\]

Indeed the cross entropy under the reweighted law is its conditional entropy plus a conditional relative entropy, and that relative entropy is bounded by the relative entropy of the full reweighted joint law. This uses only that the source label is binary; it is uniform in the phase prior.

For the Gaussian covariance score, r times its absolute value is bounded by C(1+|Z_noise|^2), so the displayed bound is finite. Trimmed log losses are bounded by the untrimmed loss plus -log(1-epsilon). Dominated convergence therefore identifies the untrimmed matrix limit with the actual-minimizer covariance derivative in the source's definition (9).

This bridge also explains why an infinite first velocity moment is irrelevant to the auxiliary entropy calculation.

## 5. Trimmed edge budget

The clipped posterior entropy is the tangent affine continuation of h outside [epsilon,1-epsilon]. Its excess over h is nonnegative and convex, vanishes on the interior band, and is bounded by -log(1-epsilon). Therefore it decreases under Markov garbling.

Its positive correction is absent on the outer band. The untrimmed-minus-trimmed dilation is nonnegative, and the Loewner comparison pays its integral by the decrease of the excess risk. This proves formula (16) with its stated sign and O(epsilon times mass) bound. No crude log(1/epsilon) loss bound is required for this particular comparison.

## 6. Scope retained

At fixed physical time, the actual law must remain one fixed prior as the prospective horizon varies. The correct forecast mean is M_r(X,V), exactly as in the source. A horizon-independent history weight can be absorbed into an added population and the entropy chain rule applies. A factor r^{-nu} changes the prior with r and needs its own explicit derivative.

The result is Gaussian-only and unweighted in age. It does not pay a native receiving current, a physical coefficient error, or a true stopping secant. The Gaussian frozen-clock obstruction and the FQS transverse-tail obstruction remain unaffected.
