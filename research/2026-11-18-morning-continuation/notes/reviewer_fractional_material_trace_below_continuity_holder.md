# Classical Hölder control from fractional material work below the temporal continuity threshold

**FMT29 v1, 18 November 2026.** Use the original \(d=1\) classical domain, \(\sigma=2s\in(0,2)\), arbitrary measurable increment-even row in the original ellipticity interval, and the CB7b classical testing convention. Let \(\kappa\in(0,1)\) be a uniform positive-age scalar position concentration exponent for the original and survival rows with bounds \([\lambda/2,\Lambda]\). Let \(0<\delta<\sigma\) be the excess in the scalar SFB29 compact path ball exponent \(1+\delta\) for those bounds. Set
\[
          \theta_c=\tfrac12\left(1-\frac{\kappa}{1+2\delta}\right)
                            <\tfrac12.
\]
For every \(\theta_c<\theta<1/2\), bounded relative fractional \(\dot H^\theta\) work along exact physical characteristics in all sufficiently small interior boxes implies the desired interior Euclidean Hölder bound, with the extra constant dependencies below. This is strictly below the one-dimensional Sobolev continuity threshold. A supercritical weak-\(L^p\) assumption on an explicit fractional material square function also suffices. The exact target has neither extra assumption.

## The two precise hypotheses

Use the unit chart of SPR29, \(t=t_c+r^\sigma s,\ x=x_c+(t-t_c)v_c+r^{1+\sigma}y,\ v=v_c+rz\), and \(C_r\) for the corresponding backward kinetic box. Put \(a=-s\) for observation age. Fix \(B=(0.061,0.064)\), \(J=(-0.005,0.005)\), \(P=B\times J\), and \(I_*=(0.55,0.60)\). In a unit chart set \(U_{b,z}(a)=U(-a,b-az,z)\). Define
\[
 {\cal W}_\theta(U)=\int_P\int_{I_*^2}
       {|U_{b,z}(a)-U_{b,z}(a')|^2\over |a-a'|^{1+2\theta}}\,
                    da\,da'\,db\,dz.                                \tag{1}
\]
The local relative assumption is that this work for the chart pullback of \(f\) is at most \(K(\operatorname{osc}_{C_r}f)^2\), uniformly on these boxes. The output Hölder constants depend on the structural tuple, \(\theta,K\), and the fixed initial chart margin. All input points in (1) lie strictly inside the comparison half box. In physical variables its lines are \(x(t)=b_{\rm ph}+(t-t_c)v\) with \(b_{\rm ph}=x_c+r^{1+\sigma}b\), \(v=v_c+rz\). The unnormalized physical double-time integral of (1) acquires the factor \(r^{D-2\sigma\theta}\), \(D=2+2\sigma\).

Alternatively on the physical interior define
\[
 g_\theta(t,x,v)^2=\int_{\substack{0<t'<1\\(t',\,x+(t'-t)v,\,v)\in Q}}
 {|f(t,x,v)-f(t',x+(t'-t)v,v)|^2\over |t-t'|^{1+2\theta}}\,dt'.
 \tag{2}
\]
If \(p>D/(\sigma\theta)\) and \(g_\theta\in L^{p,\infty}(Q)\), the interior Euclidean Hölder norm is at most \(C(\|f\|_\infty+\|h_{\rm src}\|_\infty+\|g_\theta\|_{p,\infty})\), with additional dependence on \(\theta,p\). The norms of the solution and source are those of the authoritative target. Larger fractional orders also bound the lower-order local form on fixed unit windows.

## Two estimates for the same genuine first mark

In the backward chart start at any point in a fixed small \(C_\rho\) about the top. For any actual even row in the allowed interval, retain the first independently labeled jump from the finite symmetric increment measure \(j_0{\bf1}_{|w|<2}\,dw\), with \(j_0\) fixed small. Stop also at true exit from the spatial/velocity half box. On useful records the receiving velocity lies in \(J\), so the mark itself is interior. Write its gate-restricted time/phase law on \(I_*\times P\) as \(K_p(da)\,dp\), \(p=(b,z')=(y_a+a z',z')\). For every \(I\subset I_*\) of sufficiently small length \(h>0\), up to null label sets,
\[
 K_p(I)\ge c h^{1+\delta}\quad(p\in P),\qquad
 \int_P I_\gamma(K_p|_I)\,dp\le C_\gamma h^{1+\kappa-\gamma}
                \quad(0<\gamma<\kappa),                              \tag{3}
\]
where \(I_\gamma(\mu)=\iint|a-a'|^{-\gamma}d\mu(a)d\mu(a')\). The constants do not depend on the start, mesh or actual small-increment approximation used in a classical test. A single first tag works across all cells.

For clarity, here is a compact in-domain realization of the polynomial lower estimate of QFS29. Its conditional no-tag law retains bounds \([\lambda/2,\Lambda]\); its first-tag compensation gives flat postvelocity density \(j_0e^{-\rho_0(a-a_{\rm start})}dz'\) times ordinary gated survival-law time, since every sending velocity in the half box and every \(z'\in J\) has \(|z'-V_{a-}|<2\). Fix the cell midpoint \(m\), desired output center \(b_*\in B\), and \(z'\in J\). Set \(y_*=b_*-m z'\) and \(z_f=-1/4\). Let \(B_0\) be the SFB29 velocity cap for its unit-time, bounded normalized initial data, zero-position target. Fix \(l>0\) so small that \(l<1/100\) and \(B_0l^{1/\sigma}<1/100\). At \(s_0=m-l\) steer to within \(l^{1+1/\sigma}/2\) of \(y_*+l z_f\) and \(l^{1/\sigma}/2\) of \(z_f\). Indeed prescribe two separated jumps at ages \(1/8\) and \(s_0-1/16\), with the cruise velocity between them chosen by the affine endpoint identity and final velocity \(z_f\). The target position \(y_*\) is between \(0.058\) and \(0.068\). With a sufficiently small fixed initial box the cruise velocity stays strictly between \(-0.19\) and \(-0.07\), separated from the starting and final velocities. The chosen flights stay strictly in both half balls. Fixed time/mark tolerances and PKE29's genuine finite-mark change give a uniform positive probability of these endpoint neighborhoods while staying compact. The tolerances may depend on the fixed \(l\).

From this actual successful state centered at velocity \(z_f\), scale the remaining time \(l\) to one. SFB29 with reversed flight gives probability at least \(c h^{1+\delta}\) of \(|y_m-y_*|<h/100\) and velocity within \(B_0 l^{1/\sigma}\) of \(z_f\) throughout that leg, for \(h\) sufficiently small. Over the following half cell the actual conditional maximal inequality keeps velocity within another \(1/100\) with probability at least \(1/2\). With \(h/2<l\), the map \(a\mapsto y_a+a z'\) across the whole cell is increasing with derivative above \(0.20\) and uniformly bounded. Its image contains \((b_*-c' h,b_*+c'h)\), with positive \(c'\) fixed. The time occupation dominates a constant times Lebesgue measure on that interval. At each fixed \(z'\) partition \(B\) into pieces of length at most \(2c'h\), apply this estimate about each piece's midpoint, then sum the lower integrals on the disjoint output pieces. Integrate \(z'\) in the true compensator. All crossings and prior paths used for the bound are interior. This proves the first part of (3).

For the upper bound, a compact-gated first landing measure is dominated by an unrestricted flat bounded channel with smooth receiving profile equal to one on \(J\), times an ordinary sender measure dominated by \(C\,\mathrm{Law}(X_a)\). The cutoff of this bounded profile may extend a little outside \(J\). WRC29 gives \(\sup_y P(|X_a-y|\le u)\le C u^\kappa\) for the relevant positive ages from any prescribed inner start. In the mollified intercept product of CRS29, integration over \(z'\) at lag \(h'>0\) bounds the kernel by \(C \max(h',\epsilon)^{-1}{\bf1}_{|x-y|\le C\max(h',\epsilon)}\). Integration against the two sender laws costs at most \(C(h')^{\kappa-1}\), uniformly in the mollification. Integrating on \(I^2\) with \(|a-a'|^{-\gamma}\) gives \(C_\gamma h^{1+\kappa-\gamma}\). The disintegration and lower-semicontinuity proof of CRS29 passes this bound to the genuine unnormalized slices. The spatial and age sign reversals preserve the argument. In particular any positive restriction of the original receipt measure obeys the same upper bound.

## Near-full oscillation forces fractional characteristic work

Suppose that a normalized classical sandwich is bounded in absolute value by one on its complete receiving strip, its source error on the half box is at most \(\varepsilon\), and \(\operatorname{osc}_{C_\rho}U\ge2-e\). Use starts within \(2e\) of the corresponding two extremes. With a smooth velocity cutoff equal to one on the half box, use the actual minimizing even row for the nonnegative tests \(\chi_0(1-U)\), \(\chi_0(1+U)\), respectively. Replace their innermost increments by \(\lambda\) to construct true interlaced processes. The resulting fixed-test error \(\eta_0\to0\) as that cutoff is removed. Dynkin up to the first tag, true exit or deterministic endpoint bounds, by \(C(e+\varepsilon+\eta_0)\), the total mass of each color's records in \(I_*\times P\) on which its intended value fails to be at least \(3/4\) in its own sign. This stops once across the entire mesh. It includes all exterior velocities in the test and uses only nonnegativity at other stopped outcomes. The two true laws may be different.

Partition \(I_*\) in \(N\) equal cells \(I_n\) of length \(h=|I_*|/N\). For color \(i\) let \(K^i_{p,n}\) be its unnormalized slice on \(I_n\), and restrict it further to its near-color values. By the lower estimate in (3), the restricted mass is at least \(c h^{1+\delta}/2\) except on a set of label/cell pairs of total counting-times-Lebesgue measure at most \(C(e+\varepsilon+\eta_0)h^{-1-\delta}\). For each fixed \(h\), take \(e+\varepsilon+\eta_0\) sufficiently small compared with \(h^\delta\). Integrating the second part of (3) over the cells and using Markov's inequality also leaves, for both raw colors, \(h^\gamma I_\gamma(K^i_{p,n})\le C' h^{1+\kappa}\) outside any preassigned small fraction of these pairs, by taking \(C'\) sufficiently large. Hence at least \(c_P/h\) pairs \((p,n)\) in this product measure meet both mass and energy requirements for both colors. Endpoints of the mesh have zero joint time mass.

Normalize each restricted near-color slice on such a pair to a probability and map its time cell affinely to \([0,1]\). For these two probabilities \(\mu_\pm\), the rescaled time energy satisfies
\[
 I_\gamma(\mu_\pm)\le C h^{-A},\qquad
              A=1+2\delta-\kappa>0.                                 \tag{4}
\]
Put \(\tau=1-2\theta>0\). The assumption on \(\theta\) allows \(\tau<\gamma<\kappa\) so close to \(\kappa\) that
\[
                     d_\theta=2\theta-A\tau/\gamma>0.               \tag{5}
\]
As these are probabilities, Jensen gives \(I_\tau(\mu_\pm)\le I_\gamma(\mu_\pm)^{\tau/\gamma}\). The two probability averages of the rescaled characteristic function \(u\) differ by at least \(3/2\) in their values of \(U\).

For use here the scalar dual trace inequality for a continuous \(u\) on \([0,1]\) reads
\[
 \left|\int u\,d(\mu_+-\mu_-)\right|^2
 \le C_\theta [u]_{\dot H^\theta(0,1)}^2
                 \big(I_\tau(\mu_+)+I_\tau(\mu_-)\big).              \tag{6}
\]
Subtract the interval mean, reflect the function across both ends, and multiply by a fixed smooth compact cutoff equal to one on \([0,1]\). Reflection controls each cross-end seminorm by its original seminorm since the reflected distance is at least the own interval distance. Cutoff errors and the \(L^2\) norm are controlled by the mean-zero interval Poincaré inequality, directly by its double integral. This gives an extension with full \(\dot H^\theta(\mathbb R)\) seminorm bounded by the right local seminorm. Fourier Cauchy–Schwarz yields (6): Plancherel and \(\int(1-\cos(\xi x))|x|^{-1-2\theta}dx=C_\theta|\xi|^{2\theta}\) identify the function factor. The identity \(I_\tau(\mu)=c_\tau\int|\widehat\mu(\xi)|^2|\xi|^{\tau-1}d\xi\) follows by representing \(|x|^{-\tau}\) as a positive integral of Gaussians and Fourier-inverting each Gaussian. Regularize the continuous compact extension before pairing and then take limits. Both probabilities retain their own physical time distributions in (6).

Equations (4)–(6) force rescaled seminorm squared at least \(c h^{A\tau/\gamma}\) on every retained pair. Scaling back to a length \(h\) interval gives the factor \(h^{1-2\theta}\). Summing over the retained pairs and using positivity of the full time double integral proves
\[
                    {\cal W}_\theta(U)\ge c h^{-d_\theta}.          \tag{7}
\]
For any finite work budget choose \(h\) sufficiently small first, then choose the oscillation loss and source tolerance sufficiently small against \(h^\delta\), and send the fixed-test cutoff error to zero. Thus a bound \({\cal W}_\theta(U)\le K'\) gives a one-scale contraction \(\operatorname{osc}_{C_\rho}U\le2-e_{K'}\) under a sufficiently small normalized source. This proof uses large enough time-energy sets inside the genuinely marked records. Single witnesses of opposite colors would not suffice for (6) below the continuity threshold.

## Return to the original box

For an enclosing affine amplitude interval with half-width \(A_r\), its normalized field in the true sampling tube has work \(A_r^{-2}{\cal W}_\theta(f\text{ in chart})\). The relative hypothesis makes this at most \(4K\). Clipping the receiving strip to \([-1,1]\) leaves every endpoint in (1) unchanged. In the usual nested interval iteration choose a shrinkage \(\eta\le\rho\) and an amplitude exponent \(b_0>0\) small enough that \(b_0<\min(1,\sigma)\), \(2\eta^{b_0}\ge2-e_{4K}\), and the full velocity-tail error \(C\Lambda[\eta^{-b_0}/(\sigma-b_0)-1/\sigma]\) is below half the one-step source tolerance. Initial normalization handles the physical source; its later contribution decreases by \(\eta^{k(\sigma-b_0)}\). As in SPR29 this gives a kinetic oscillation power and then Euclidean exponent \(b_0/(1+\sigma)\) by the fixed backward interior margins.

For the square-function condition, the physical pair integral of a scale-\(r\) tube is at most the integral of \(g_\theta^2\) over its single-time tube, of volume \(C r^D\). Its normalized work is consequently bounded by
\[
 C A_r^{-2}r^{-(D-2\sigma\theta)}
             \int_{S_r}g_\theta^2
 \le C A_r^{-2}r^{2(\sigma\theta-D/p)}\|g_\theta\|_{p,\infty}^2 .
\]
Here \(p>D/(\sigma\theta)>2\), so the weak-\(L^p\) measure estimate follows by integrating its distribution function. Use the preceding iteration with \(K'=1\), choosing also \(b_0<\sigma\theta-D/p\) and initial amplitude a sufficiently large multiple of the stated right-hand side. The normalized work is at most one on every step. This proves the second assertion.

Inputs: SFB29 `f59f3ef98ad76cebb2c74072f73eb5d89923dd6e`; QFS29 `a522a2a85312dba59349b899a6bde9d53052db0c`, audit `b939eed4de5726c60762c9193bd02c28bdfd8a4a`; CRS29 `a56c88127a535d4d32b707e2debaf25eb0fe9466`; WRC29 `955a7ed343a99226d30e4b59a594b14b0d19e28b`; TPR29 `c1ac9c91a7304ccbcf8e3ff98a5e70454419296c`; CFM29 `300da3dc9fe8ce72a4d2d010201172e3b0152c86`, audit `0d95bfaa4097271a90fed9591af817f998b733cc`; SPR29 `d3ef98d97765cac48e427a99d92536b113805b64`; PKE29 `f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525`. The unrestricted classical conclusion remains open.
