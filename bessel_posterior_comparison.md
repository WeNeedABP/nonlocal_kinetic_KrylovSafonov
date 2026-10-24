# Uniform posterior moment bounds for Bessel potentials

**Status: written and self-checked auxiliary results; independent audit pending.** This calculation belongs to the six-hour window beginning 2026-10-24T16:40:33Z. It proves no full-class entropy absorption or Holder theorem. Write J_beta for the probability convolution with multiplier (1+eta^2)^(-beta/2), where 0<beta<1. Root derived the forward gamma comparison; theorem_interface supplied the reverse-moment extension, independently reconstructed below.

## BPC1 — Gamma comparison and a uniform square bound

Put b=beta/2. A gamma variable S of shape b and rate one has density g_b(s)=s^(b-1)e^(-s)/Gamma(b). A centered Gaussian of conditional variance 2S has characteristic function (1+eta^2)^(-b), hence density j_beta. Replacing shape b by 2b gives j_(2beta)=j_beta*j_beta. The latent likelihood ratio is
\[
 \ell_b(s)=\frac{g_{2b}(s)}{g_b(s)}
 =\frac{\Gamma(b)}{\Gamma(2b)}s^b,
 \qquad
 \int\ell_b^2g_b=
 C_\beta:=\frac{\Gamma(b)\Gamma(3b)}{\Gamma(2b)^2}.
 \tag{BPC1.1}
\]
Conditional expectation under the Gaussian observation identifies j_(2beta)/j_beta as the posterior mean of ell_b. Jensen gives
\[
 \int\frac{j_{2\beta}(y)^2}{j_\beta(y)}dy
 \le C_\beta\le\frac\pi2.
 \tag{BPC1.2}
\]
The last bound is exact. Euler's gamma product gives
\[
 C_\beta=\frac43\prod_{n\ge1}
 \frac{(n+2b)^2}{(n+b)(n+3b)}
 =\frac43\prod_{n\ge1}
 \left(1+\frac{b^2}{(n+b)(n+3b)}\right).
 \tag{BPC1.3}
\]
Every factor increases with b>0: the derivative of the displayed fraction has positive numerator 2b n^2+4b^2 n. The logarithms converge uniformly on bounded b intervals by comparison with b^2/n^2. Thus C_beta increases from 4/3 at beta=0 to Gamma(1/2)Gamma(3/2)/Gamma(1)^2=pi/2 at beta=1. This is the second likelihood-ratio moment, not the divergence itself; it does not tend to one as beta tends to zero.

## BPC2 — Arbitrary priors and a bounded scalar coefficient

Let mu be a finite positive phase-space measure of mass M, possibly singular, and let 0<=A<=Lambda be measurable. Define
\[
 P=J_\beta\mu,\qquad Q=J_\beta(AJ_\beta\mu).
\]
Then Q is absolutely continuous relative to P and
\[
 \int\left|\frac{dQ}{dP}\right|^2dP
 \le\Lambda^2 C_\beta M\le\frac\pi2\Lambda^2 M.
 \tag{BPC2.1}
\]
Indeed apply the latent comparison in BPC1 to an independent original point of law mu/M, observed after adding the Gaussian velocity noise. The observed likelihood ratio is a conditional expectation, so its second moment can only decrease. This compares J_(2beta)mu to J_beta mu without assuming any Lebesgue density for mu. Positivity gives Q<=Lambda J_(2beta)mu, proving the claim. M=0 is trivial.

For any further common probability convolution S on phase space, the same data-processing argument gives
\[
 \int\left|\frac{d(SQ)}{d(SP)}\right|^2d(SP)
 \le\frac\pi2\Lambda^2 M.
 \tag{BPC2.2}
\]
If the two measures have densities q,p, this is integral q^2/p. Quotients are interpreted as Radon--Nikodym derivatives; sets where both vanish make zero contribution. There is no dependence on entropy, radial complexity, spatial regularity, or the smoothing scale.

## BPC3 — Reverse moments and lower bounds outside a set of small mass

Fix 0<theta<1. The reverse latent moment is
\[
 \int g_b^{1+\theta}g_{2b}^{-\theta}ds
 =D_{\beta,\theta}:=
 \frac{\Gamma(b(1-\theta))\Gamma(2b)^\theta}
 {\Gamma(b)^{1+\theta}}.
 \tag{BPC3.1}
\]
Data processing for the convex power likelihood functional (Jensen conditionally under the denominator law) gives, for every finite mu and common probability convolution S,
\[
 p=S J_\beta\mu,\quad q=S J_{2\beta}\mu,
 \qquad
 \int p\,(p/q)^\theta\le D_{\beta,\theta}M.
 \tag{BPC3.2}
\]
This notation denotes the corresponding measure-relative moment when densities are unavailable. The gamma ratio is continuous for 0<beta<=1 and tends to 2^(-theta)/(1-theta) as beta decreases to zero. It is therefore bounded by a finite constant D_theta uniformly over 0<beta<1. No claim is made at theta=1.

If in addition A>=lambda>0 and q_A=S J_beta(A J_beta mu), positivity gives q_A>=lambda q. Hence
\[
 \int p\,(p/q_A)^\theta\le\lambda^{-\theta}D_\theta M,
 \qquad
 \int_{\{q_A/p<\kappa\}}p
 \le D_\theta(\kappa/\lambda)^\theta M.
 \tag{BPC3.3}
\]
This is a genuine quantitative lower bound outside a set of small p-mass. It is not a pointwise ellipticity bound and is not a Lebesgue-measure estimate for that exceptional set.

## BPC4 — A bounded auxiliary variance without a bounded ratio

Let S_h be the triangular probability smoothing from SE4, with partial_h S_h=B_h S_h. At a fixed physical time set p_h=S_hP, q_h=S_hQ, b_h=q_h/p_h, and V_h=integral p_h b_h^2, with P,Q from BPC2. Both measures solve the same auxiliary equation. Then
\[
 0\le V_h\le\tfrac\pi2\Lambda^2M,
 \qquad
 \int_\varepsilon^1F_{B_h}(p_h,b_h)dh
 \le V_\varepsilon-V_1\le\tfrac\pi2\Lambda^2M.
 \tag{BPC4.1}
\]
Here F_B(p,b)=integral p(z)[b(z+ell)-b(z)]^2 nu_B(dell)dz, as in SE12. To justify the inequality for an unbounded ratio, truncate the initial Radon--Nikodym label dQ/dP at height L. The two smoothed measures then have a bounded label and satisfy SE12's regularized variance inequality. Let L increase to infinity. Endpoint square integrals converge monotonically and are finite by BPC2; smoothed ratios converge almost everywhere. Fatou passes the nonnegative difference energy to the limit. This truncates the initial label, not the evolving equation.

A ratio bounded above and away from zero is not supplied. Already for a velocity atom and A=1, the unsmoothed ratio is j_(2beta)/j_beta. Near zero this ratio tends to zero for every beta in (0,1): if 2beta<1 use its power |v|^beta, if 2beta=1 the numerator is logarithmic, and if 2beta>1 it is finite while j_beta diverges. This follows directly by scaling the Gaussian-mixture integral at small v. Thus BPC3's in-measure statement cannot be silently replaced by pointwise coercivity.

In the scalar-potential equation, another J_beta convolution of the positive collision potential produces exactly Q, with the existing factor 1/beta. The new bounds provide forward and reverse posterior moments and a bounded auxiliary variance functional for this double-potential coefficient. They do not control the physical mixed transport term or complete the full-class Holder argument.
