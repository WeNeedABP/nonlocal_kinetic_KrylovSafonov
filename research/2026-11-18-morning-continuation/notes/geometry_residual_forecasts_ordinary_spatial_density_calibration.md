# A residual forecast code can coexist with square-integrable ordinary position

RDC29 v1, 18 November 2026. This is a free kinetic geometric calibration of RHD29 `2b3f9a351df89b6683c1d87cf93070007af40806` and of a proposed transfer from many outgoing forecasts to the ordinary spatial diagonal. It has no velocity jumps and makes no claim to solve the full-row equation.

For any \(d_F,d_V\in(0,1)\) with \(d_F+d_V>1\), there is a compactly supported scalar free phase law \(X_t=P+tU,\ V_t=U\) on \(0\le t\le1\) with all the following properties.

* The true velocity is supported by a compact set of packing dimension \(<d_V\).
* There are a dense \(G_\delta\) set \(E\subset[0,1]\) of packing dimension one and Hausdorff dimension zero, a single Borel set \(B\subset\mathbb R\) with \(\dim_H B<d_F\), and a Borel decoder. Simultaneously for every \(H\in E\), the exact ordinary forecast \(P+HU=X_t+(H-t)V_t\) lies in \(B\) and determines the **entire** phase given \(H,t\). The same deterministic implication holds for every constructed digit sequence; there is no horizon-dependent exceptional time or path.
* Nevertheless \(dt\,\operatorname{Law}(X_t)(dx)\) has an actual \(L^2(dt\,dx)\) density. In particular almost every physical spatial section is absolutely continuous.

The condition \(d_F+d_V>1\) can approach equality arbitrarily closely. If instead actual scalar variables have \(F^H\in B_F,\ V\in B_V\) for one fixed \(H\) on a common full time event and \(\dim_H B_F+\dim_P B_V<1\), then each such time's \(X=F^H-(H-t)V\) has a Lebesgue-null carrier by the usual product cover (or by the elementary Frostman cover argument below). The construction exhibits the failure of the converse inference just above this strict dimension threshold.

## Digit construction and common read

Choose a large odd integer \(A\) and integers \(b,c\ge2\) so
\[
 d_b=\log_A b<d_F,\qquad d_c=\log_A c<d_V,\qquad
                        d_b+d_c>1,\qquad b/A<1/32 .
\]
This is possible by choosing intermediate exponents with sum \(>1\). Let \(\zeta_n\) be independent uniform digits in \(\{0,\ldots,c-1\}\) and \(\eta_n\) independent uniform digits in \(\{0,\ldots,b-1\}\), independently of the first sequence. Set \(U=\sum_{n\ge1}A^{-n}\zeta_n\in[0,1)\). For \(l\ge1\) let \(D_l(U)\in\{0,1\}\) be its \(l\)-th binary digit in the terminating convention at dyadic rationals. These determine \(U\).

Assign consecutive digit batches \(\mathcal N_j=[s_j,e_j]\) with \(s_1=1,\ s_j=e_{j-1}+1\). Attach to each a query \(l_j\) and a horizon \(h_j\) in the \(A\)-adic rationals of \([0,1]\), repeating every such pair infinitely often. Let \(M_j\) be the largest exponent of an \(A\)-power denominator of \(h_1,\ldots,h_j\). Choose \(e_j\ge j^2(s_j+M_j+2)\). For \(n\in\mathcal N_j\) write \(j(n)=j\), and put \(L=(A-1)/2\). Define the compactly bounded initial position
\[
 P=\sum_{n\ge1} A^{-n}
         [\,\eta_n+L D_{l_{j(n)}}(U)-h_{j(n)}\zeta_n\,].            \tag{1}
\]
All terms are Borel functions of the random digits. Let \(E\) be the intersection over \(l\) of the limsup of intervals \(|H-h_j|<A^{-e_j}/j\) with \(l_j=l\). As in RHD29 each tail union is relatively open dense, while its horizon radii have summable powers of every positive exponent. Thus \(E\) is residual, has Hausdorff dimension zero, and has packing dimension one by Baire's theorem.

At the center \(H=h_j\), the contributions of the digits \(\zeta_n\) to \(P+H U\) cancel for every \(n\in\mathcal N_j\). The prefix \(n<s_j\) is a multiple of \(A^{-(s_j+M_j)}\), since both \(h_j\) and all earlier horizons have \(A\)-power denominators dividing \(A^{M_j}\). Take \(n_j=\lfloor(s_j+e_j)/2\rfloor\), ignoring finitely many initial batches. In \(A^{n_j-1}(P+h_jU)\) the entire prefix and earlier digits in the same batch are integers. The remaining own-batch digits from \(n_j\) through \(e_j\) contribute
\[
 L D_{l_j}(U)\sum_{n=n_j}^{e_j} A^{n_j-1-n}
                 +\sum_{n=n_j}^{e_j}\eta_n A^{n_j-1-n}.
\]
The first term tends to \(D_{l_j}(U)/2\) uniformly in the bit, and the second lies between zero and \((b-1)/(A-1)\). The future-batch remainder is \(O(A^{n_j-1-e_j})\). For \(|H-h_j|<A^{-e_j}/j\) replacing \(h_j\) by \(H\) has the same negligible effect because \(|U|\le1\). Hence on all sufficiently late matched batches the cosine of \(2\pi A^{n_j-1}(P+HU)\) lies \(>1/2\) when the specified bit is zero and \(<-1/2\) when it is one. Every query has infinitely many matches for every \(H\in E\). Taking the signs of these subsequence limsups gives a joint Borel decoder of \(U\); use defaults off the read set. Then \(P=y-HU\) and \(X_t=y+(t-H)U\) for the observed \(y\). This is an explicit pointwise same-sequence read.

To bound the common output set, at each \(h_j\) there are at most \((2bc)^{s_j}\) prefix values from (1): the extra factor two allows every earlier bit to be arbitrary. The current batch allows at most \(2b^{e_j-s_j+1}\) sums, since its bit is constant throughout. Later contributions to \(P+h_jU\) have magnitude \(O(A^{-e_j})\). Take the union of these finite lists of intervals of radius \(C A^{-e_j}\) for each batch, with \(C\) large enough also to cover the perturbation \(|H-h_j||U|\). Their limsup \(B\) contains \(P+HU\) for every \(H\in E\) and every constructed digit sequence. Since \(s_j/e_j\to0\), the covers have summable \(d'\)-cost for each \(d'>d_b\). Thus \(\dim_H B\le d_b<d_F\). It can have full packing dimension.

## Positive true spatial density on ordinary time

Write \(C_\eta=\sum A^{-n}\eta_n\); conditionally on the complete velocity digits, \(P\) is a translate of this independent Cantor variable. The standard digit count gives \(\mathbb P(C_\eta\in I_r)\le C_A r^{d_b}\) and \(\mathbb P(U\in I_r)\le C_A r^{d_c}\) for any interval of radius \(r\le1\). Indeed an \(A\)-adic cell at depth \(n\) contains mass at most \(b^{-n}\), respectively \(c^{-n}\), and an interval comparable to its size meets only a bounded number of such cells. The velocity support itself has upper box dimension \(d_c\), by the \(c^n\) depth-\(n\) cylinders. Consequently for \(\pi=\operatorname{Law}(P,U)\) any phase ball of radius \(r\) has mass at most \(C_A r^{d_b+d_c}\), by first integrating over its velocity interval and applying the conditional position bound inside it. In particular the full one-dimensional Riesz energy \(\iint |z-z'|^{-1}d\pi(z)d\pi(z')\) is finite via dyadic annuli and \(d_b+d_c>1\).

Here is the needed ordinary projection calculation without an exceptional-direction theorem. For \(z-z'=(a,b')\ne0\),
\[
 \big|\{t\in[0,1]:|a+t b'|<r\}\big|\le C r/(a^2+b'^2)^{1/2}.
\]
If the interval is nonempty, \(|a|\le |b'|+r\). Either the vector length is \(O(r)\), when the trivial unit bound suffices, or \(|b'|\) is comparable to that length and the time interval has length \(\le2r/|b'|\). If \(\pi_t=\operatorname{Law}(P+tU)\), mollify each \(\pi_t\) with a smooth spatial unit kernel of radius \(r\). Its autocorrelation is bounded by \(C/r\) and supported on separation \(O(r)\). Integrating the squared \(L^2\) norm over \(t\) and the independent phase pair now costs at most the finite energy of \(\pi\), uniformly in \(r\). Weak \(L^2(dt\,dx)\) compactness and distributional convergence give the claimed actual joint density. This argument tolerates arbitrary measurable dependence of the shift in \(P\) on the whole velocity digit sequence.

For the elementary strict-threshold implication, cover \(B_V\) by countably many bounded pieces with upper box dimension \(v<1-\dim_H B_F\), using the definition of packing dimension and enlarging \(v\) slightly. On each such piece the number of spatial intervals of radius \(r\) is \(O(r^{-v'})\) for any slightly larger \(v'\). Cover a bounded piece of \(B_F\) with variable radii \(r_i\) of arbitrarily small total \(\sum r_i^{1-v'}\), possible when \(\dim_H B_F<1-v'\). At each \(r_i\) cover the bounded velocity piece at precisely that resolution. The sum map into \(X=F^H-(H-t)V\) then has an interval cover of arbitrarily small total length. Countably many bounded pieces preserve nullity.

Finally, whenever a **single** full path/time event for an actual process satisfies \(Y_t^H\in B\) simultaneously for all \(H\in E\) with a **single** common \(B\), one ordinary \((t,\omega)\) with \(V_t^1\ne0\) already gives the affine embedding \(H\mapsto X_t^1+(H-t)V_t^1\) of \(E\) (discarding at most \(t\)) into \(B\). Thus \(\dim_H E\le\dim_H B\) and \(\dim_P E\le\dim_P B\), except for the trivial empty/singleton case. For the full positive original row, ordinary \(V_t^1\ne0\) follows from SVP29. In this common-carrier architecture a Frostman horizon dimension strictly larger than the carrier dimension is impossible. Different carrier sets at different horizons fall outside this elementary restriction.
