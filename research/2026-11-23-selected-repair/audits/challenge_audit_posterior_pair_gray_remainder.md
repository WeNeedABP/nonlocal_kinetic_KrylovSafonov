# Independent audit of the posterior-pair gray remainder

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: [potential_posterior_pair_identity_and_gray_remainder.md](../notes/potential_posterior_pair_identity_and_gray_remainder.md), **PGR37**, exact Git blob **5b6f177a6aacbc25d9f28339603cce2fc4207b2b** (12547 bytes).
Verdict: **NO_GAP_FOUND in the exact posterior identity, determinant split, and full-stable gray-remainder bound.** The hard-label decision current remains unestimated. This is not an audit of a complete propagation inequality.

## 1. Scope and source reconstruction

I read the entire candidate and reconstructed P2--P22. I checked its actual-law and source-budget use against the complete RTO35 source/audit `b892602da21bb595d11a16dc13a3cc885e57455c` / `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`, PGC35 source/audit `d51f6af0382a6a33828fdc439d07c9addbe04fd8` / `80b91d9b118cb35215c0cd1029a93376a3f517d7`, and the complete CFC35 source `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`. The completed decision-current interface is the stated NFR interface; no new use of its already allocated floor reserve is made here.

The one-sided joint-height/decision expansion has linear decision coefficient `g_0 exp(theta)-g_1 exp(-theta)` at the old sending state and old output. Pairing opposite marks against the same even source coefficient gives exactly P2. The formula concerns that linear term only. Its Bregman, source and covariance companions remain part of the complete derivative.

## 2. Pair identity and exact gray split

At fixed output, expand

\[
 \mathbb E[(r-r')(g_0g_1'-g_1g_0')]
 =2\{m_1\mathbb E(rg_0)-m_0\mathbb E(rg_1)\}.
\]

Multiplication by `p/(2 sqrt(m_0m_1))` proves P3, including its factor two. The old decision uses the actual m_i; no coefficient or decision is refitted after observation.

For equal active labels, the feature determinant is `+/- ell(t-t')`. For opposite labels, it is `+/- (tt'-ell^2)`. Subtracting the declared hard determinant therefore leaves an error bounded by `delta+delta'`, with the same conclusion at the common plateau under either arbitrary label choice. The decomposition is exact before taking any absolute value.

The hard coefficient is the covariance in P5 because `E[(r-r')(chi-chi')]=2 Cov(r,chi)`. For the other coefficient, `|r-r'|<=Q`, the two posterior gray marginals each equal rho, and `sqrt(m_0m_1)>=ell`. These give P6 precisely. The denominator and theta remain the actual feature quantities; the hard determinant has not become a new passive law.

## 3. Posterior Gaussian noise and the shifted Radon--Nikodym sign

For a finite arbitrary prior, every Gaussian-weighted polynomial moment exists at each output, since the Gaussian times that polynomial is bounded as a function of the source. The convolution is smooth and strictly positive even for singular priors.

Conditional Jensen followed by Fubini identifies the unconditional whitened noise as a standard n-dimensional Gaussian, proving

\[
 \int p\exp(cQ_G)\le(1-2c)^{-n/2}.
\]

For an output shift e, direct subtraction of the Gaussian exponents gives

\[
 \frac{K(y-e-z)}{K(y-z)}
 =\exp(u\cdot N_y-|u|^2/2),\qquad u=\Gamma^{-1/2}e.
\]

Thus the sign of the linear term in P9 is correct. Conditional Jensen for its square, then the Gaussian exponential formula, gives `int p R_e^2<=exp(|u|^2)`.

After changing variables to `y'=y+e`, the weight is `p(y'-e)=p(y')R_e(y')`. Cauchy--Schwarz therefore gives P10 with the displayed factor `exp(|u|^2/2)(1-4c)^(-n/4)`. No unproved pointwise comparison of shifted and unshifted output densities is used.

For `epsilon>0`, Jensen under the probability `rho p/epsilon` gives explicitly

\[
 \int p\rho Q_G(\cdot+e)
 \le\frac\epsilon c\log\left(\frac{C_{n,c}}\epsilon\right),
 \qquad |\Gamma^{-1/2}e|\le1.
\]

This proves P11. It permits arbitrary dependence between the gray weight and the posterior noise. The epsilon=0 case is zero by nonnegativity.

## 4. True receiving shifts and the full stable integral

For the feature-tilted posterior, its second moment is at most `ell^(-1)Q_G`. Gaussian differentiation in direction e gives

\[
 D_e^2\log a_i=\operatorname{Var}_{\pi_{i,y}}(u\cdot N_y)-|u|^2.
\]

The common negative term cancels in the half-difference defining theta. Bounding the two variances by their second moments gives P12. The second-difference identity P13 has weight `1-|s|` of total mass one; it is not an unpaired first-order estimate.

For `|u|<=1`, applying P11 at every true output receiver `y+s e` proves P14 with its quadratic factor. For arbitrary e, `theta in [-B/2,B/2]` gives the exact upper bound `2B` on the absolute paired difference. These are the two bounds needed for full stable integration.

Splitting at `|w|=1/kappa`, the small-mark integral costs

\[
 C\kappa^2\int_0^{1/\kappa}r^{1-\sigma}dr
 =C_\sigma\kappa^\sigma,
\]

and the entire far tail costs `C_sigma kappa^sigma`. The gray factor in the far estimate is no larger than `epsilon[1+log(1/epsilon)]`. This proves P16 for every fixed `0<sigma<2`. In particular an arbitrary source/mark-dependent even r cannot defeat the estimate, since P6 was uniform in that coefficient. Absolute domination justifies removing the finite annulus; no tail or first-order drift is dropped.

Combining with P6 yields P17, with constants depending on the fixed feature band, dimension and stable order, but not R or source derivatives. Taking rho=1 also provides absolute integrability of a bounded hard coefficient; it supplies no smallness for that coefficient.

## 5. Directional inverse covariance and same-law averaging

CFC's estimate is for the physical boundary direction `L_t`, not merely the full matrix inverse: its C6--C7 give `E kappa_t^sigma<=C_A/(T-t)`. The two separated future intervals retain truncated stable masses of scale `(T-t)^(2/sigma)`, and their inverse `sigma/2` moment has exactly the age factor `(T-t)^(-1)`.

For RTO, the observer intensity lies in the fixed interval `[a/2,a]`. Coupling by additional positive covariance marks shows that the inverse directional bound is uniform over this interval. Thus P18 has the claimed R-independent constant for fixed A and the fixed construction parameters. A generic full-inverse estimate with a worse kinetic position power is not being substituted.

The original prior and original gray mass epsilon do not depend on the independent covariance realization. P17 may therefore be averaged directly. The actual feedback row has already been selected for the averaged functional, and is not reoptimized under this expectation.

The common buffer multiplies both features by s, leaves theta unchanged, and multiplies the entire linear decision current by s. This can also be checked in the pair formula: the determinant gains `s^2` and the denominator gains s. Hence using the original, smaller gray feature in P19 is valid.

PGC supplies `epsilon<=BM(t)/H` on that same actual law. The increasing function `x[1+log(1/x)]` on `(0,1]` then gives the stated `C log H/[H(T-t)]` gray-remainder bound for bounded unscaled M, with its zero-budget value understood by continuity. The positive-part multiplier stays outside the covariance expectation as required by RTO.

## 6. Posterior pair is not the actual independent pair

Both marginals of P22 are exactly mu, by integrating one posterior variable and then using `int K(y-z)dy=1`. For the separated two-atom example,

\[
 \Pi(\{z\}\times\{z\})
 =\epsilon-\int p\,u(1-u).
\]

The latter integral is bounded by the stated Gaussian-affinity term (indeed a factor 1/2 can also be retained). It tends to zero with the whitened separation. The ratio to the independent-pair mass `epsilon^2` is therefore unbounded as epsilon decreases. Marginal gray control does not give uniform pair-law domination.

This verifies the source's warning against applying BRC/GTC directly to repeated posterior resampling. No actual kinetic evolution or bounded-even-row representation for that resampling is established here.

## 7. Remaining current

PGR37 proves a new acceptable gray-determinant remainder with no R loss and one inverse-age power. The hard-label covariance remains exact and may be of order one. Pointwise source feasibility, the raw optimizer, the linear height credit and any unspent positive terms must still be used to estimate that hard part. The candidate retains these obligations and does not infer a complete current bound or target regularity theorem.
