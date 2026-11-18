# Physical cone bounds for powers of the one-dimensional stable density

**PCK29 v1, 18 November 2026.** This is a test of a full-phase barrier against the original increment-even row in one space dimension. It computes the fine tail, proves a positive large-power gain on compact subsets, and proves a sharp necessary clock on the interior of the one-large-jump cone. It does not give a subcritical clock for arbitrary ellipticity contrast.

## 1. Exact normalized generator

Write \(\sigma=2s\in(0,2)\), \(Q=1+2/\sigma\), \(D=2+\sigma\), and let \(m>0\) be a fixed constant Lévy multiplier. For a fixed target at horizon \(T\), write \(h=T-t\); in the target free chart scale the spatial discrepancy by \(h^{-1-1/\sigma}\) and the velocity discrepancy by \(h^{-1/\sigma}\), obtaining \((\xi,\eta)\). With consistent signs in both discrepancies set
\[
                         b=\xi,\qquad a=\xi-\eta .
\]
The actual dimensionless jump is a translation of \(b\) only, up to the irrelevant common sign of the mark, and the derivative of the dilating chart at fixed free-phase discrepancy is \(h^{-1}E\) with
\[
           E=(b+a/\sigma)\partial_a+(1+1/\sigma)b\partial_b .
\]
Write \(K(a,b)\) for the time-one autonomous kinetic stable density in this chart. It is the density of the future increments with marks \((u w,w)\), \(0\le u\le1\), in \((\xi,\eta)\), with independent disjoint time increments. It is positive and obeys
\[
                        QK+EK+m L^b_1K=0.                 \tag{1}
\]
Here \(L^b_1\) is the even compensated jump generator with measure \(d\nu(w)=|w|^{-1-\sigma}dw\). Equation (1) follows by differentiating its matched backward terminal convolution, or by changing variables in its characteristic function. Any constant fractional-Laplacian normalization is included in \(m\).

For \(p\ge1\) set \(N_p=\int K^p\), \(\phi=K^p/N_p\). At a genuine base point let \(q(w)=q(-w)\in[\lambda,\Lambda]\) be the dimensionless physical multiplier and \(r(w)=K(a,b+w)/K(a,b)\). Direct substitution in (1) gives
\[
 \frac{(Q+E)\phi+L^b_q\phi}{\phi}
    =-(p-1)Q+J_p,\quad
 J_p=\operatorname{pv}\int
       [q(w)(r(w)^p-1)-pm(r(w)-1)]\,d\nu(w).             \tag{2}
\]
A pointwise normalized generator bound with clock \(\Gamma/h\) requires the right side to be at least \(-\Gamma\). Multiplication by \(h^{-\Gamma}\) then gives an increasing backward test along the original process. Grube, Theorem 1.1, gives the upper bound \(K(a,b)\le C(1+|a|+|b|)^{-D}\) and a matching lower bound on the cone \(ab<0\). Thus the normalized mass of \(\phi\) outside a Euclidean ball of radius \(L\ge1\) is comparable to \(L^{2-pD}\). The upper estimate supplies a physical fine error \(O_{d_0}(h^{(pD-2)/\sigma})\) at any fixed positive phase separation \(d_0\) and \(h\le1\). The cone lower gives this same order for the event that the physical velocity perturbation exceeds \(d_0\), by restricting to \(|b-a|\) comparable to \(|a|+|b|\). In particular
\[
                        (pD-2)/\sigma=(p-1)Q+1.           \tag{3}
\]
This compares a normalized density tail and an unconditioned clock. The time-integrated genuine removal term additionally needs \(\Gamma<1\) for a uniform near-horizon age integral, as in EFO29.

## 2. Positive compact gain and flattening of bounded-gain sequences

For \(p\ge2\) the minimum over \(r>0\) of
\(q(r^p-1)-pm(r-1)\) is \(pm-q-(p-1)m(m/q)^{1/(p-1)}\), uniformly bounded below by \(-C_{\lambda,\Lambda,m}\). Also \(r^p-1\ge p(r-1)\). Pair the \(\pm w\) terms, use evenness of \(q\), and use the relative second derivative bound for \(K\) along unit bounded \(b\)-translations from Hou--Zhang, Theorem 1.1 (see SKR28). The paired integrand is bounded below by \(-C\min(1,p|w|^2)\) for \(|w|\le1\) and by \(-C\) elsewhere. Its total negative part after pairing is \(O(p^{\sigma/2})\).

On any compact set \(H\) of base points there is a fixed annulus \(W<|w|<2W\) on which \(r(w)\le1/2\) uniformly. This follows from positivity on \(H\) and decay of the shifted density. Its contribution to \(J_p\) is at least \(\nu(W<|w|<2W)(pm/2-\Lambda)\). Hence
\[
                    \inf_{H,q}J_p\ge c_H p-C_H-Cp^{\sigma/2}.       \tag{4}
\]
A related diagnostic applies to moving bases. If \(p_n\to\infty\) and \(J_{p_n}\) stays bounded above, then \(r_n\to1\) locally uniformly. Indeed, the relative derivative bounds provide compactness on every fixed mark interval. An interval where a limit lies below \(1-\delta\) gives a positive lower bound of order \(p_n\), and one where it exceeds \(1+\delta\) gives an exponential gain. On such an interval bounded away from zero the term of the opposite sign of \(w\) is bounded below independently of \(n\) by the scalar minimum. The uniform bound on the integrated paired negative part proves the assertion. Formula (4) concerns \(J_p\) itself; the separate normalization cost in (2) must still be paid.

## 3. Every power pays the interior-cone clock

Fix \(a=-R,b=R\) and let \(R\to\infty\). For every fixed \(w\),
\[
                        \frac{K(-R,R+w)}{K(-R,R)}\longrightarrow1.   \tag{5}
\]
In Grube's centered notation \(x=\xi-\eta/2\), \(v=\eta\). The base becomes \((x,v)=(0,2R)\); its translate becomes \((w/2,2R+w)\). Both have the same parameters \(\kappa=0,\iota=+\infty\) in Proposition 3.1, and the ratio of the two normalizing power factors there tends to one. A fixed multiplier \(m\) rescales both coordinates together and preserves this argument.

Theorem 1.1 also gives \(\sup_{R\ge1,w}r_R(w)<\infty\): the fixed coordinate \(a=-R\) keeps every translated point at distance at least \(c R\), whereas the base is in the cone and \(K(-R,R)\ge c R^{-D}\). For every fixed finite \(p\ge1\), the paired small-mark differences of \(r_R^p\) and \(r_R\) are bounded by \(C_p w^2\) on \(|w|\le1\); this is again the fixed-order relative derivative estimate. Dominated convergence, applied separately to the absolute value of each paired difference, proves
\[
                \sup_{\lambda\le q=q(-\cdot)\le\Lambda}
                           |J_p(-R,R;q)|\longrightarrow0.          \tag{6}
\]
In particular any global pointwise clock for this normalized power satisfies \(\Gamma\ge(p-1)Q\), even for constant \(q=m\) when that row is admissible. A genuine stopping loss with the elementary positive-profile \(L^1\) horizon estimate needs \(p<1+1/Q\) even before the adverse compact part is addressed. This conclusion is specific to a spatially uniform pointwise clock for these normalized profiles.

## 4. A marginal condition on a general positive profile

Suppose a smooth integrable \(\phi(a,b)>0\) obeys
\[
                   (Q+\Gamma)\phi+E\phi+L^b_m\phi\ge0             \tag{7}
\]
for the constant row. Suppose all required \(b\)-boundary terms vanish, the conditional first moment has an \(a\) derivative, and integration of the generator in \(b\) is justified (compact truncation and dominated convergence suffice). With \(M=\int\phi\,db,\;N=\int b\phi\,db\), integration in \(b\) gives
\[
                      (\Gamma+1/\sigma)M+(a/\sigma)M'+N'\ge0.     \tag{8}
\]
For a product \(F(a)G(b)\), \(N=\bar b M\). If \(aF'/F\to-A\) at \(+\infty\) with \(A>1\), then \(\Gamma\ge(A-1)/\sigma\). In particular a centered product with pure spatial marginal power cannot gain strict margin against the marginal probability of normalized tails of that same exponent. The statement concerns standardized marginal tails; it does not equate every such marginal to a physical separation event.

Putting the second factor on a tilted line also has a pointwise obstruction. Suppose \(F(a)G(b+c a)\) has a regular power tail as above with \(aF'/F\) bounded at both ends and \(G>0\) smooth, nonconstant, with finite \(L^b_mG\). Along \(b+c a=t\) the coefficient of \(G'(t)/G(t)\) in \(E\log\phi\) is \((1+1/\sigma+c)t-c(1+c)a\). The other drift factor \((t+(1/\sigma-c)a)F'/F\) and the jump ratio are bounded at fixed \(t\). If \(c\not\in\{0,-1\}\), choose \(t\) where \(G'(t)\ne0\) and let \(a\) tend to the adverse end. No finite uniform \(\Gamma\) can make (7) hold there. This does not rule out the varying angular widths of the actual one-jump cone, a position-dependent multiplier in a global current, or a different autonomous test.

Primary sources: D. Grube, *Pointwise estimates of the fundamental solution to the fractional Kolmogorov equation*, Theorem 1.1 and Proposition 3.1, https://arxiv.org/html/2411.00687v1. H. Hou and X. Zhang, *Heat kernel estimates for nonlocal kinetic operators*, Theorem 1.1, https://arxiv.org/html/2410.18614v2. Internal dependencies: SKR28 v2 d6d1362764f835a282ded962c6af64925e17fe31 and EFO29 v1 2396882e831582759d01da301b05732794d2e9e6.
