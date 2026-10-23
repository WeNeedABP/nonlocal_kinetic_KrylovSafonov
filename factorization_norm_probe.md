# Fixed ellipticity does not bound the radial factorization norm

**Status: SELF-CHECKED auxiliary lemma.** This is a precise scope test for `radial_factorization.md`, not a counterexample to the requested Holder estimate.

Fix `0<lambda<Lambda`, put `a0=(lambda+Lambda)/2` and `epsilon=(Lambda-lambda)/2`. For every power of two N, let H be the Sylvester Hadamard matrix of size N. Its entries are plus or minus one, `H^T H=N I`, and the sum of all its entries is N.

Choose disjoint positive finite-measure base regions `E_1,...,E_N` inside the equation region and disjoint bounded radial intervals `I_1,...,I_N` away from zero. Define the normalized even coefficient

\[
 k(z,r\theta)=a_0+\varepsilon H_{pq}
 \quad\hbox{if }z\in E_p,\ r\in I_q,
\]

and set k=a0 elsewhere. This is measurable, independent of theta, even in the increment, and obeys exactly `lambda<=k<=Lambda`.

Suppose it admits any representation of RF1's form

\[
 k(z,r\theta)=\sum_jb_j(r,\theta)a_j(z,\theta),
 \qquad \mathfrak L=\sum_j\|b_j\|_\infty\|a_j\|_\infty<\infty.
\]

For almost every fixed theta, average each factor over E_p or I_q using normalized Lebesgue measure. Absolute summability and Fubini give the matrix representation

\[
 a_0+\varepsilon H_{pq}=\sum_j A_{j,p}B_{j,q},
 \quad |A_{j,p}|\leq\|a_j\|_\infty,
 \quad |B_{j,q}|\leq\|b_j\|_\infty.
\]

Pair both sides with H. The left side is `a0 N+epsilon N^2`. By the matrix norm `||H||_(2 to 2)=sqrt(N)`, each term on the right satisfies

\[
 |A_j^T H B_j|
 \leq\|A_j\|_2\sqrt N\|B_j\|_2
 \leq N^{3/2}\|a_j\|_\infty\|b_j\|_\infty.
\]

Consequently every such representation has

\[
 \boxed{\quad\mathfrak L\geq\varepsilon\sqrt N+\frac{a_0}{\sqrt N}.\quad}
\]

Thus the additional norm in the radial-factorization partial theorem is unbounded among kernels with these same fixed ellipticity constants. This conclusion concerns the minimum over all summable representations, not just the displayed shell representation. It prevents treating the extra dependence on that norm as a hidden function of lambda and Lambda. At the endpoint lambda=Lambda the coefficient is constant, so this strict-contrast construction is neither needed nor asserted.
