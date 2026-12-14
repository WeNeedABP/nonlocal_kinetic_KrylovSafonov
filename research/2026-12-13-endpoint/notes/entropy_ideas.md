# A determinant energy bound for adaptive kinetic cells

13 December 2026. This note proves the matrix estimates for a polynomial-width refinement of the adaptive argument in endpoint.tex, blob 31022e78537ffee9169252b6a9b801e0b66b6ebb. It also records the dimension dependence in the kinetic potential test. The matrix estimates are independent of the local PDE.

## Conditional energy

Fix the shifts. Write $A_{-1}=KI$ with $K\ge1$, and suppose $(A_j)_{j=-1}^N$ is an adapted positive-definite matrix supermartingale in Loewner order, bounded below by $\delta I$, $0<\delta\le1$. Put $\alpha=1/(2d)$, $\mathbb E_j=\mathbb E[\cdot\mid\mathcal F_j]$. For an integer $1\le m\le N$ and $0\le j\le N-m$ define

$$
 M_j=A_j^{-1/2} A_{j+m} A_j^{-1/2},\qquad
 e_j=\mathbb E_j\|M_j^{1/2}-I\|_F^2+
        2\operatorname{tr}(I-\mathbb E_j M_j).
$$

Here $F$ denotes Frobenius norm. Both terms are nonnegative. For any $u>0$, outside probability at most $m e^{-uN}$,

$$
 \sum_{j=0}^{N-m}e_j\le 4dm H,\qquad
 H=\tfrac12\log(K/\delta)+uN.                                      \tag{1}
$$

To prove this take the eigenvalues $\lambda_i$ of an arbitrary positive definite $M$, append $\lambda_0=1$, and give weight $b_0=1/2$ and $b_i=1/(2d)$ to the others. The arithmetic-geometric mean inequality for their square roots gives

$$
 \frac12+\frac{\operatorname{tr} M}{2d}-(\det M)^\alpha
 \ge \sum_i b_i\lambda_i-\left(\sum_i b_i\sqrt{\lambda_i}\right)^2
 =\sum_{i<k}b_i b_k(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2
 \ge \frac{\|M^{1/2}-I\|_F^2}{4d}.
$$

The final inequality retains just the pairs involving index zero. Consequently

$$
 \mathbb E_j(\det M_j)^\alpha\le 1-e_j/(4d)\le \exp(-e_j/(4d)).
$$

In each nonempty residue class modulo $m$, with first index $r$ and last $s$, iteration gives

$$
 \mathbb E\left[(\det A_{s+m})^\alpha
           \exp\left(\sum_{j\equiv r}\frac{e_j}{4d}\right)\right]
 \le \mathbb E(\det A_r)^\alpha\le\sqrt K .
$$

Indeed the determinants telescope and the last inequality follows from
$(\det A_r)^\alpha\le(\operatorname{tr} A_r/d)^{1/2}$ and the supermartingale bound. The terminal factor is at least $\sqrt\delta$. Markov's inequality followed by the union bound proves (1). No starting deterministic upper bound beyond level $-1$ is used.

## The full measure including descendants of zero occupation

Use $\widehat S=S+\delta I\mu$ and $A_j=\widehat S(P_j)/\mu(P_j)$ on cells of positive mass, as in the endpoint proof. For descendants $Q$ at depth $m$ write

$$
 p_Q=\frac{\mu(Q)}{\mu(P_j)},\qquad
 T_Q=\frac{A_j^{-1/2}\widehat S(Q)A_j^{-1/2}}{\mu(P_j)}.
$$

Then $\sum_Q T_Q=I$ and $T_Q=p_Q M_j(Q)$ for $p_Q>0$. Hence the matrix carried by all zero-occupation descendants is exactly $I-\mathbb E_j M_j$. Its summed Frobenius norm is bounded by the trace of that defect, by positivity and additivity of trace. Since $M-I=2B+B^2$ for $B=M^{1/2}-I$ and $\|B^2\|_F\le\|B\|_F^2$,

$$
 E_j:=\sum_Q\|T_Q-p_Q I\|_F
 \le 2\sqrt{e_j}+e_j,\qquad
 \frac1N\sum_{j=0}^{N-m} E_j
 \le 2\sqrt{4dm H/N}+4dm H/N.                                    \tag{2}
$$

The last bound uses Cauchy–Schwarz and (1). In particular, for $\delta=b^{-4\Delta N}$, $u=\Delta\log b>0$ and $N\ge\log K/u$ we have $H/N\le 7u/2$. The bound in (2) becomes $2\sqrt{14dm u}+14dm u$. For fixed $m$ and $dm\Delta\log b\le1$ this is $O(\sqrt{d\Delta\log b})$, with exponential tails. It controls the **sum** of discrepancies, so the local test can be charged linearly along a path. Thresholding $E_j$ before summing is unnecessary.

## Tracking only to a bounded factor

Use the capped Thompson geodesic update from endpoint.tex with maximum step one. Write $D_j=d_*(U_j,A_j)$ and $\ell_j=d_*(A_j,A_{j+1})$ for $j=-1,\ldots,N-1$. We have $D_0=\ell_{-1}$ and $D_{j+1}\le(D_j-1)_++\ell_j$. With the same $H$ as above, outside an additional probability $e^{-uN}$,

$$
 \#\{0\le j\le N:D_j\ge1\}\le 2(4d+4)H.                           \tag{3}
$$

Indeed, for $t=1/(4d+4)$ and $L=d_*(I,M)$,

$$
 (\det M)^\alpha e^{t(L-1/2)_+}
 \le \frac12+\operatorname{tr}M/(2d).
$$

When $L\le1/2$ this is plain weighted arithmetic-geometric means. Otherwise shift weight $t$ from index zero to an eigenvalue with $\log\lambda_i=L$, or the other way when $\log\lambda_i=-L$. With shifted weights $a_i$, weighted arithmetic-geometric means on $b_i\lambda_i/a_i$ costs a factor $\exp(\sum a_i\log(a_i/b_i))\le\exp((2d+2)t^2)=\exp(t/2)$. This proves the inequality for either sign. Iterating for successive matrices gives $\sum_{j=-1}^{N-1}(\ell_j-1/2)_+\le H/t$ with the stated tail. Put $Y_j=(D_j-1/2)_+$. The recursion gives

$$
 Y_{j+1}\le(Y_j-1/2)_++(\ell_j-1/2)_+ .
$$

Thus $\sum_{j=0}^N\min(Y_j,1/2)\le\sum_{j=-1}^{N-1}(\ell_j-1/2)_+$, which proves (3). This avoids paying for the many small changes in $A_j$ when only a bounded comparison is needed.

## Retaining the true diffusion in the local test

On a level with $D_j<1$, keep the original $U_j$ tile chart and use the constant operator

$$
 \mathcal L_C=\partial_t+v\cdot\nabla_x+C:D_v^2,\qquad
 C=U_j^{-1/2}A_jU_j^{-1/2},\qquad e^{-1}I\preceq C\preceq eI .
$$

The discrepancy in that chart is obtained by congruence with $U_j^{-1/2}A_j^{1/2}$, whose squared operator norm is at most $e$. For a smooth scalar test $\phi$ in the cell interior, after freezing on descendants, its pairing with the full normalized discrepancy is at most

$$
 e E_j\sup\|D_v^2\phi\|_F
 +2ed\sup_Q\operatorname{osc}_{Q,\mathrm{op}}D_v^2\phi .
$$

The oscillation term uses positivity and the trace bound for each of the two normalized measures. Removing the floor costs at most $\sqrt d\,\delta\|U_j^{-1}\|_{\mathrm{op}}\sup\|D_v^2\phi\|_F$. The endpoint bound for the remaining measure $B$ is unchanged. In particular only the oscillation term needs third derivatives with a small power of the descendant diameter.

## A dimension-free estimate for the Hessian of the potential

For a union of children use one smooth $0\le F\le1$ equal to one on that union, supported in a small enlargement. An indicator of a slightly larger union convolved with a product mollifier at scale $\rho$ suffices. Each partial derivative of order two is bounded by $C_0/\rho^2$ with an absolute constant, since the other one-dimensional factors have unit integral. Let $\Psi$ be the backward potential of $F$ for $\mathcal L_C$ on the unit chart, as in endpoint.tex. There only elapsed times $0<l\le1$ enter. Write $P_l$ for the kinetic Gaussian transport, including time translation by $l$.

For each symmetric $H_0$ of Frobenius norm one the random score of $H_0:D_v^2 P_l$ in the Gaussian integral has the law

$$
 \frac{2}{l}\big[Z^\top C^{-1/2}H_0 C^{-1/2}Z
                 -\operatorname{tr}(C^{-1/2}H_0 C^{-1/2})\big],
 \qquad Z\sim N(0,I_d).
$$

This follows by twice differentiating the Gaussian density with respect to its starting velocity. The derivative of its mean is $(l I,I)^\top$ and the covariance is $G_l\otimes C$, where $(l,1)G_l^{-1}(l,1)^\top=2/l$. The centered quadratic form has variance $2\|C^{-1/2}H_0 C^{-1/2}\|_F^2$. By duality this gives $\|D_v^2 P_l F\|_F\le2\sqrt2 e/l$, without dimension loss. For $0<l\le\rho^2/d$ differentiate $F$ directly, costing at most $4d C_0/\rho^2$. Integration yields

$$
 \sup\|D_v^2\Psi\|_F\le 4 C_0+2\sqrt2 e\log(d/\rho^2).
$$

If the outer cutoff $\chi$ has derivatives supported away from $F$, its Hessian product terms involve only $\Psi,\nabla_v\Psi$ on that transition region. The off-diagonal bound times the volume of the enlarged union controls them. Thus a logarithmic cost multiplies (2). The very large $C^3$ bound of the test is paid only against the exponentially shrinking diameter in the oscillation term.

For example, when $b=D^{100000D}$, $\rho=b^{-2}$ and $m=40$, the linear error from (2) scales as $O((\log b)\sqrt{d\Delta\log b})$ for small $dm\Delta\log b$. To make this $o(1/d)$ it suffices to have $\Delta=o(1/(d^3\log^3 b))$ as $d$ grows. This last estimate describes the matrix and Hessian costs only. A theorem with explicit constants also needs the volume, margins, remainder and path-probability estimates.
