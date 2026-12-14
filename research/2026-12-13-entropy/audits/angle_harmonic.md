# Gaussian quadratics and the response projection

VERDICT NO_GAP_FOUND

## Scope and provenance

I checked the dual inequalities, the Gaussian variance lemma, the orthogonal projection argument and its use in the weighted response integral in §§1–3 of `angular.tex`. I read the complete paper and the original question in the packet. This is a local verdict. I have not certified the subsequent scalar interval sweep in `split.py`, the earlier contact and compactness theorems, the full PDE conclusion or an optimal threshold. I used no prior reviews. I saw the original certificate before constructing a different exact proof of the two sign claims.

Git blob IDs from the files checked under `research/2026-12-13-entropy/` are as follows.

| File | Blob |
|---|---|
| `audit_packet.md` | `3898d5dbd0394ff14852074fbca565a139385c20` |
| `proof/angular.tex` | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| `code/rotation.py` | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| `code/rotation.txt` | `6b75107561010c229e7e5eadef245490a511d6ed` |
| `proof/newlower.md` | `3d63269fce39d039c90091dcdf7895098827e1b3` |

For the phase Fourier convention and contact normalization I checked [C] §§1–2 and the start of §3, `covariance.tex` at `ad71c79f6a7d9f51d3033fca6318699820d52a4b`. For context I consulted [O] §1 at `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`, `directional.tex` §§6–7 at `7cd2df06801c74e9c5bf5323f1379fde931e310d`, and [T] §1 at `50b7746bb5cd83f07008a261c2822928fb35a93c`.

## Most fragile step — the two normalizations of the same harmonic

Write \(X=g^TMg\), \(Y=(g')^TMg'\), \(Z=g^TMg'\). Then \(A=a+(X+Y)/2\) and \(B^2=(X-Y)^2/4+Z^2\), so \(\mathbb E B^2=2\operatorname{tr}M^2=\operatorname{Var}Q\). The angle shift \(\pi/2\) gives independent Gaussian inputs and reverses the sign of the oscillating term. Squaring the absolute-value difference and **dividing by two** to obtain the variance gives \(\mathbb E[B^2v(p)]\). The event \(B=0\) contributes zero to all nonconstant terms, including for constant \(Q\).

A common rotation preserves the law of the Gaussian pair. For a fixed pair and \(A\ge0\), the cosine amplitudes of \(|Q(g_\theta)|\) at frequencies \(2j\) are \(B a_j(p)\) up to a common phase shift. Negative \(A\) shifts the cosine argument by another \(\pi\). Autocorrelation cancels all phases and averaging a product of equal-frequency cosines gives \(\cos(2jt)/2\). Thus the coefficient is \(\mathbb E[B^2a_j^2/2]\). In particular, the sum of the odd-indexed \(B_j\) equals \(v/2\) by comparing opposite arguments.

On the Gaussian side the coefficient of the same real cosine is
\[
 \sum_{n\ge j} h_n\,2^{1-2n}\binom{2n}{n-j}.
\]
The extra factor two combines the positive and negative complex frequencies. In the orthonormal multivariate Hermite basis the joint exponential generating function gives the diagonal factor \((\cos t)^{|\alpha|}\). Evenness kills every odd total degree, and the constant term affects no positive frequency. The squared norms sum to \(\operatorname{Var}|Q|\) over positive degrees, so coefficient extraction is legitimate even at perfect correlation. On the rotation side the squared angular norm has finite expectation \(\mathbb E Q^2\), enough for Fubini and Parseval. As a check, summing odd \(j\) in each positive degree gives \(1/2\) by evaluating at \(0\) and \(\pi/2\). The signed harmonic correction has nonpositive expectation. Dropping it therefore gives a lower bound on the variance, with the required direction.

## Two independent arithmetic tests

With CPython 3.9.6, running `python3 -I -B code/rotation.py` in the entropy directory reproduced `code/rotation.txt` exactly. In particular the node bound was \(30073261770626/10^{14}\) at index 755. The supplied interpolation to all angles checks out. For \(p=\sin t\), \(c=\cos t\), \(\theta_0=\pi/2+t\), integration across the sign change gives
\[
 v=2p^2+2((1-2p^2)t-pc)/\pi,\qquad
 a_1=2(t+pc)/\pi,\qquad
 a_j=-\frac{4(p\sin(j\theta_0)/j+c\cos(j\theta_0))}{\pi(j^2-1)}\quad(j\ge2).
\]
In particular \(v'=8pc(\pi/2-t)/\pi\), \(|v''|<8\), \(|a_j|\le\sqrt3\), and \(a'_j=4c\sin(j\theta_0)/(j\pi)\). Hence the curvature bound \(8+170.77425(16/\pi^2+16/\pi)<2000\) suffices. Linear interpolation costs at most \(2000(1.6/2048)^2/8\). I checked the alternating arctangent endpoints, the degree-23 trigonometric remainder, the outward integer rounding and the sine recurrence. At \(p\ge1\) the expression reduces to \(1+b_1/2\).

My independent script `work/rotation_independent.py`, blob `690fe89e9be9579176f99179a5e5f3a14d0ab170`, uses only exact integers and rational numbers. Run `python3 -I -B work/rotation_independent.py` from the workspace root. It does not import the supplied implementation.

1. I evaluated the binomial ratios directly, clearing by the positive factor \(10^5(n+8)!/n!\). The result is a polynomial of degree at most eight by cancellation of factorials. Its maximum through 19 is \(-4233600\) at 2. All nine forward differences of orders 0 through 8 at 18 are negative. The Newton expansion in \(\binom{n-18}{i}\) proves the tail sign at every integer.
2. I proved the stronger bound \(v+\sum b_j B_j>3007/10000\) without angular sampling error. Put \(x=\tan(t/2-\arctan(1/2))\) in \([-1/2,1/3]\). Then \(p=(4+6x-4x^2)/d\), \(c=(3-8x-3x^2)/d\), \(d=5(1+x^2)\). Define
\[
 G=\pi^2(2p^2-3007/10000)+2\pi((1-2p^2)t-pc)
 +2b_1(t+pc)^2+8\sum_{j=2}^8 b_j
 \left(\frac{p\sin(j\theta_0)/j+c\cos(j\theta_0)}{j^2-1}\right)^2.
\]
This is \(\pi^2\) times the desired excess. Use \((-p+ic)^j\) for the trigonometric pairs. Approximate only the explicit \(t=2(\arctan(1/2)+\arctan x)\) and \(\pi=4(\arctan(1/2)+\arctan(1/3))\) by ten terms per arctangent. Each error per arctangent is bounded by \(e=1/(21\cdot2^{21})\). The true and approximate parameters satisfy \(|t|\le2, |\pi|\le4\) by the alternating bounds. Holding \(p,c\) fixed gives \(|G_t|\le20\) and \(|G_\pi|\le22\). The total error is at most \((20\cdot4+22\cdot8)e<10^{-5}\).

After subtracting \(10^{-5}\) from the approximation and multiplying by \(d^{18}\), the result is a polynomial of degree at most \(36+2\cdot19=74\). The largest angular denominator comes from squaring a product of nine factors with denominator \(d\). The script recovers this polynomial exactly from 75 rational values by Newton interpolation and converts to Bernstein coefficients on \([0,1]\) via \(x=(5u-3)/6\). Midpoint subdivision produces four covering intervals of maximum depth three. The floor of the smallest Bernstein coefficient is 163837474. Positivity follows from the partition of unity on each closed interval.

## Projection and the weighted response

For the sign of the real response, let \(M,Q,R'\) be the norms in constants, centered quadratics and the orthogonal complement. For a constant plus a centered quadratic \(f\), the lemma bounds the squared pairing by \((\mathbb E f)^2+c\operatorname{Var}f\), \(c=7/10\). Choosing the mean projection of the sign plus its quadratic projection divided by \(c\) gives \(M^2+Q^2/c\le1\), including the zero case. Combine this with Bessel's bound using weight \(cu/((1-u)(1-c))\in[0,1)\) on the stronger quadratic constraint. The coefficients are \(1,1/(1-u),1/(1+r(u))\), so weighted Cauchy–Schwarz gives exactly the proposed projection inequality.

The Fourier vector is \(v=\sqrt y\,\eta/r_v\), with \(|v|^2=2yU=2z\). Differentiating the Gaussian characteristic function gives the quadratic projection \(-e^{-z}((g\cdot v)^2-|v|^2)/2\). Its squared norm is \(2z^2e^{-2z}\), since a squared centered Gaussian variable of variance \(|v|^2\) has variance \(2|v|^4\). Subtracting from \((1-e^{-2z})^2/2\) gives \(T\). Taylor's theorem and \(e^{-2z}\cosh(2z)\le1\) give \(0\le T\le2z^4/3\). Fixed Gaussian projections extend to complex Fourier amplitudes and commute with phase Plancherel. The nonlinear sign test was applied in physical variables. Squaring the larger Gaussian factor produces precisely \(W_Ce^{-aU}\).

The source factor \(m_-\) in \(2P_a+l\) is independent of \(g\), so averaging \(|D_w|\) before the weighted Cauchy–Schwarz step is valid. Integrating \(Q,T+Q\) against \(sz^{-2-s}/\Gamma(1-s)\) yields \(s2^s,2^{1+s}(2^s-1)/(1+s)\), respectively. Their ratio gives the stated \(d_s+1\). The two choices give \(r(u_1)=1043/10\), \(r(u_2)=7/10\). Both are finite despite the small denominator for \(u_1\). The bounds on \(Q,T\) give the three powers \(y^{-s},y^{1-s},y^{2-s}\) and the stated \(H(D)\) after tilting by \(U/k\). Taking the better of the two estimates permits the positive part before applying the Gamma bound, including when \(H(D)<0\).

## Issues

No gap found in the assigned steps. The proof uses constant plus homogeneous Gaussian quadratics, which suffice for the centered second-degree projection. It makes no assertion for quadratics with an arbitrary linear term. The strengthened angular constant above is a check of the lemma only. I did not propagate it into a new ellipticity range.
