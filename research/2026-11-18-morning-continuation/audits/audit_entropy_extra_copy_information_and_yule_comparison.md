# Independent review of the extra-copy information and birth process comparison

Reviewed on 18 November 2026. ECI29 v1 has source blob
**e43ab830f6bf502274678d6bdbdb3d7ce8d38e28**. Verdict
**NO_GAP_FOUND** for (1)–(3) on the genuine conditionally independent
common-bit product, with the stated one-block separation for (2)–(3).
[Frozen note](../notes/native_extra_copy_information_and_yule_comparison.md)

## One original bit and the sign of the current

At fixed time and width, let \(u\) be the posterior after \(j\)
observations. Conditional on these observations the next output has
density \(M_u=(1-u)p_0+up_1\). This uses independence under the
conditional law given the single original bit. For probability total
variation \(d=\frac12\|p_0-p_1\|_1\), the distances from \(M_u\) to
the two colors are \(ud,(1-u)d\), respectively. In natural logarithms,
Pinsker's inequality gives
\[
 (1-u)D(p_0\Vert M_u)+uD(p_1\Vert M_u)\ge 2u(1-u)d^2 .
\]
The left side, averaged under the prior output, is \(S_j-S_{j+1}\)
by the conditional entropy chain rule. This gives (1) with both
the factor two and the unweighted probability-convention \(B_j\).
A common binary classifier with both errors at most \(e\) has
probability difference at least \(1-2e\) on its color-one decision set.
KPF therefore supplies a uniform positive lower bound \(d_*\) on its
declared sufficiently fine strips, with its positive floor and
\(\alpha z\le c_f\) retained.

BRC's inequality is \(D S_j\ge-CjB_j/h\),
\(D=\partial_t-\partial_h\). As
\(B_j\le(S_j-S_{j+1})/(2d_*^2)\), the replacement of the adverse
term gives precisely \(D S_j\ge (a j/h)(S_{j+1}-S_j)\),
\(a=C/(2d_*^2)>0\). On summing with weights \(1/j\) the remaining
difference is \(a(S_{N+1}-S_1)/h\). Integration over a rectangle
retains the contributions of its ending and starting physical times
with opposite signs, as in BRC16.

## Size of the harmonic sum

For \(A=\int\sqrt{p_0p_1}\), the factorization
\(|p_0-p_1|=|\sqrt{p_0}-\sqrt{p_1}|(\sqrt{p_0}+\sqrt{p_1})\) and
Cauchy–Schwarz give \(d\le\sqrt{1-A^2}\). The balanced or unbalanced
Bayes classifier after \(j\) copies has error bounded by
\(\sqrt{\pi_0\pi_1}A^j\le\rho^j/2\), where
\(\rho=\sqrt{1-d_*^2}\). Binary Fano, or conditioning on the chosen
classifier and its error bit, gives
\(S_j\le h_{\rm bin}(\rho^j/2)\le C_\rho(1+j)\rho^j\) for
\(0<d_*<1\). At \(d_*=1\) disjoint conditional laws give \(S_j=0\).
This proves the uniform \(N\) bound on \(\sum_{j\le N}S_j/j\) on
the same separated region. KPF's positive coarse entropy at each
fixed finite \(j\) supplies a different, copy-dependent statement.

## Characteristics and both copy-number endpoints

Take \(h(t)=H-(t-t_0)\) and
\(\tau=a\log(H/h(t))\), so that \(d\tau/dt=a/h(t)>0\).
In this increasing clock the finite hierarchy is a supersolution for
the matrix \(Q_N\) with diagonal \(-j\) and superdiagonal \(j\),
\(1\le j<N\), with diagonal \(-N\) in the last row. The true last
equation has the additional nonnegative input \(N S_{N+1}\), so
putting zero at the cemetery gives a lower comparison. The matrix
exponential is nonnegative, for example by shifting \(Q_N\) by \(NI\)
and expanding its exponential. Variation of constants gives
\(S(\tau)\ge e^{\tau Q_N}S(0)\) componentwise. The argument also
holds for a positive distributional residual, by integrating the
resulting nonnegative measure against this positive matrix.

For \(j\le n\le N\), its \((j,n)\) entry is
\[
 {n-1\choose j-1} e^{-j\tau}(1-e^{-\tau})^{n-j}.
\]
The entry at \(\tau=0\) is \(1_{n=j}\), and its derivative is
\((n-1)P_{j,n-1}-nP_{j,n}\), with zero inflow at \(n=j\).
This verifies the entire finite forward system, including the loss
from \(N\) to the cemetery. Increasing \(N\) enlarges the sum at
fixed \(j\) by positive terms. At \(q=e^{-\tau}=(h_0/H)^a>0\)
the negative-binomial series sums to one and has mean \(j/q\).
Thus (3) samples the **initial coarse** entropies at larger copy
counts to bound the final fine entropy below. When \(q\) becomes
small these counts grow, so a fixed-copy lower face supplies no
uniform lower bound for the whole sum.

At a positive floor each finite product of conditional densities is
continuous in \(L^1\) under the original weakly continuous marginals.
\(B_j\) is continuous by the bounded slopes of its homogeneous
integrand. The Shannon integrand is continuous on the closed positive
cone and bounded by \((\log2)(P_0+P_1)\), which gives continuity of
its integral by tightness and uniform integrability. Therefore the
unseparated BRC inequality with continuous right side \(-CjB_j/h\)
can first be restricted to almost every parallel characteristic and
then to every indicated interior characteristic. Apply the separation
bound along the desired characteristic afterward. At each finite
\(N\) use the prescribed fixed-family classical limiting convention
before passing to the count limit. This justifies the claimed estimate
also when separation is specified on the selected path.

The remaining obligation for a target application is a comparison
with the appropriate native faces for this growing range of copy
numbers. The unconditional PDE target remains open.

| Input | Source blob | Matching review blob |
| --- | --- | --- |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| KPF28 v1 | ce168742b3c4957b4f800b1abd6619c019708412 | 0795c9b3383021289d75097845959613c78fe5ef |
| NPR29 v1 | 9889d57a85e475c02d8b62979a72dc1c8681baa8 | 9b1116c02588340278c500d533a4ed2e3c41c313 |
