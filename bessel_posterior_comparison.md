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


## BPC5 — Higher potential order supplies higher inverse moments

This extension was proposed by theorem_interface and reconstructed by root. It is appended after the frozen BPC1–BPC4 audit; it has not yet received that independent audit.

Let m,beta>0, put a=m/2 and b=beta/2, and compare J_(m+beta) to J_m through gamma shapes a+b and a. The latent ratio is ell(s)=Gamma(a)s^b/Gamma(a+b). For any r>1 and 0<theta<m/beta,
\[
 \int \ell^r g_a
 =\frac{\Gamma(a+rb)\Gamma(a)^{r-1}}{\Gamma(a+b)^r},
 \qquad
 \int g_a^{1+\theta}g_{a+b}^{-\theta}
 =\frac{\Gamma(a-\theta b)\Gamma(a+b)^\theta}
 {\Gamma(a)^{1+\theta}}.
 \tag{BPC5.1}
\]
The same observation and common-convolution arguments prove these forward and reverse moment bounds for p=S J_m mu and q=S J_(m+beta)mu, with a factor M for the prior mass. If Q=S J_m(A J_beta mu), lambda<=A<=Lambda, use lambda q<=Q<=Lambda q to obtain the corresponding ratio estimates.

For m=kappa beta with kappa>0 fixed, the constants are uniformly finite for 0<beta<1, at each fixed r>1 and theta<kappa. Their limits as beta tends to zero are respectively
\[
 \frac{(\kappa+1)^r}{(\kappa+r)\kappa^{r-1}},
 \qquad
 \frac{\kappa^{1+\theta}}{(\kappa-\theta)(\kappa+1)^\theta}.
 \tag{BPC5.2}
\]
These follow by Gamma(z)~1/z at zero and continuity on the remaining compact parameter interval. Thus one may supply any prescribed finite inverse moment by choosing kappa larger than its order. At the same time the exact Bessel transport coefficient m=kappa beta tends to zero. This is a quantitative comparison, not an absorption theorem.

## BPC6 — An endpoint sublevel bound survives observation

The missing endpoint inverse moment has a useful weak substitute. With a,b,kappa=a/b as above,
\[
 \mathbb P_{g_a}\{\ell<t\}
 \le C_{a,b}t^\kappa,
 \qquad
 C_{a,b}=\frac{[\Gamma(a+b)/\Gamma(a)]^\kappa}{\Gamma(a+1)}.
 \tag{BPC6.1}
\]
Indeed g_a has distribution function at s bounded by s^a/Gamma(a+1), since exp(-s)<=1. Substitute s=[t Gamma(a+b)/Gamma(a)]^(1/b).

If L=E[ell|observation], convexity of (u-z)_+ and Tonelli give
\[
 E(u-L)_+\le E(u-\ell)_+
 \le\frac{C_{a,b}}{\kappa+1}u^{\kappa+1}.
\]
On L<t the first integrand is at least u-t for u>t. Choose u=(1+1/kappa)t. Consequently
\[
 \mathbb P\{L<t\}
 \le C_{a,b}\left(\frac{\kappa+1}{\kappa}\right)^\kappa t^\kappa.
 \tag{BPC6.2}
\]
This applies to the observation defining q/p, even with arbitrary singular mu and a further common probability convolution. With m=kappa beta, its constant remains uniformly bounded for 0<beta<1 and tends to one as beta tends to zero. For Q>=lambda q,
\[
 \int_{\{Q/p<t\}}p
 \le C_\kappa(t/\lambda)^\kappa M.
 \tag{BPC6.3}
\]
In the original case m=beta, kappa=1, one may take C_1=2 uniformly: C_(b,b)=Gamma(2b)/(b Gamma(b)^2)=1/[b B(b,b)]<=1, since b<1 and (1-s)^(b-1)>=1 in the beta integral. This proves the linear sublevel bound 2t M (and 2t M/lambda for Q) without claiming finiteness of the endpoint inverse first moment.

The endpoint bound is about p-mass, not Lebesgue measure. It does not allow unweighted derivative estimates to be inferred without a separate inequality. All physical transport and entropy obligations remain open.
