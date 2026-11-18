# A common ordinary-time forecast carrier and full phase decoder for residual horizons

RHD29 v1, 18 November 2026. Fix \(d\ge1,\ 0<\sigma<2\), and \((\sigma-1)_+<D_0<1\). On \(0\le t\le1\) write \(Y_t^H=X_t^1+(H-t)V_t^1\) for the scalar physical forecast at horizon \(H\in[0,1]\). For any prescribed countable \(D_{\rm pres}\subset[0,1]\) there exist the following objects.

* A single Borel deterministic increment-even kinetic row with a fixed \(\lambda>0\), upper bound one, and genuine conservative laws from every initial phase.
* A dense relative \(G_\delta\) set \(E\subset[0,1]\) containing \(D_{\rm pres}\), of Hausdorff dimension zero and packing dimension one, and a single Borel Lebesgue-null \(B\subset\mathbb R\) of Hausdorff dimension at most \(D_0\).
* A joint Borel decoder \(d(t,H,y)\), independent of which actual law or initial phase is used.

For every actual law with this row and \(X'=V\), there is **one full ordinary-time path event** on which simultaneously for every \(H\in E,\ H\ne t\),
\[
           Y_t^H\in B,\qquad d(t,H,Y_t^H)=(X_t,V_t).                \tag{1}
\]
Precisely, for almost every realized path, the assertions hold at every \(t\) in a full Lebesgue-measure subset of its elapsed strip. The path/time exceptional set at this step is independent of \(H\). In particular it may discard \(E\) itself since that set is time-null. A deterministic earlier starting time inside the unit strip is allowed. The theorem includes arbitrary prescribed countable positive-lag ordinary forecasts and an uncountable residual family at once. It does not supply the actual spatial read \(X_t^1\) at the observation's own horizon. The common carrier's dimension bound is Hausdorff; a dense residual set of horizons is compatible with packing dimension one of its affine images.

## Controlled digit batches and the true row

Use the scalar periodic Lyapunov test \(\phi\), the continuous even control \(A_f(y,u)\in[0,1]\), and lattice distance \(z(y)\) of LVC29 `c95a619e834cacec42042ac15f4505fac8e18587`, (2)–(6). In detail choose \(0<p<\min(1,\sigma)\), \(0<c<\min(1,(2-\sigma)/(2-p))\) with \(1-c<D_0\). For small desired bad fraction \(\delta\), take a large integer \(A\), \(f=A^{-c}\), and \(r_n=A^{-n}\). The smoothed lattice power satisfies \([\phi]_{C^p}+\|\phi\|_\infty\le C,\ \|\phi''\|_\infty\le C f^{p-2}\). The own control is supported on \(f/4<|u|<C\), only at nonpositive paired curvatures of \(\phi\). When \(z(y)\ge2f\), it integrates to negative drift of magnitude at least a fixed constant in normalized scalar stable units by the strict near-radial concave-power estimate of LVC29. Errors from the baseline, strictly finer marks \(|u|\le C/A\), and strictly coarser marks \(|u|\ge c' f A\) are bounded by
\[
           C[\lambda f^{p-\sigma}
                    + f^{p-2}A^{-(2-\sigma)}+(fA)^{-\sigma}].       \tag{2}
\]
Constants here may absorb fixed geometric factors. Choose \(\delta\) small first, \(A\) sufficiently large next, and one fixed positive \(\lambda\le1/2\) last, so the normalized errors are as small as required. These choices also ensure the dimension estimate below. The parameters do not depend on the batch index.

Let \(Z_t=(X_t+(2-t)V_t,V_t)\in\mathbb R^{2d}\). These coordinates, like \(Y_t^H\), have no remaining flight drift. A velocity jump \(w\) changes \(Z_t\) by \(C_t w=((2-t)w,w)\), uniformly bounded in operator norm. Enumerate as \(G_\ell\) a countable family of bounded smooth functions on \(\mathbb R^{2d}\), one for every rational-center ball of radius \(2^{-k},\,k\ge1\). It takes values in \([0,1/2]\), equals 0 on the indicated ball, and equals \(1/2\) off its double. The first two derivative bounds may depend on \(\ell\).

Enumerate batches \(j\) with parameters \(H_j\in[0,1],\ \ell_j\ge1,\ m_j\ge8\) integer, repeating every triple of a center in \(D_{\rm pres}\cup(\mathbb Q\cap[0,1])\), query \(\ell\), and integer \(m\) infinitely often. Batch \(j\) uses consecutive integer scales \(\mathcal N_j=[s_j,e_j]\cap\mathbb Z\), of length \(L_j\). Gaps between batches may be arbitrarily large and have no active controls. Let \(\psi_m(a)\) be smooth between zero and one, zero on \(|a|\le1/(2m)\), one on \(|a|\ge1/m\). At \(a_j=H_j-t\), the coefficient is
\[
 q(t,x,v,w)=\lambda+(1-\lambda)
       \sum_j\sum_{n\in\mathcal N_j}\psi_{m_j}(a_j)
      A_f\left(\frac{x^1+a_jv^1}{r_n}-G_{\ell_j}(x+(2-t)v,v),
                          \frac{a_j w^1}{r_n}\right).               \tag{3}
\]
In batch \(j\) physical active marks have \(c' f r_n<|w^1|<C m_j r_n\). Neighboring scales of the same batch use the same lag, so their supports are disjoint at every time. Choose the gaps to satisfy \(C m_j r_{s_j}\le c' r_{e_{j-1}}/A^2\), as well as requirements below. Distinct batches are then disjoint in \(|w^1|\), and the full row is in \([\lambda,1]\). For an own scale with \(|a_j|\ge1/m_j\), all finer bands in its normalized \(u=a_jw^1/r_n\) lie in \(|u|\le C/A\), including those of later batches. All coarser ones lie in \(|u|\ge c' f A\), including previous batches. Constants are independent of \(m_j\) through the chosen gap. Slicing \(w\mapsto w^1\) in the \(d\)-dimensional stable measure gives a fixed positive multiple of the scalar stable kernel. Hence (2) applies to the projected test while all physical marks remain in the true row.

Finite batch/scale truncations have a full additive stable baseline plus a finite upper rate of additional marks and admit ordinary weak Poisson interlacing. Their characteristics are uniformly tight by large-jump counting and the small-jump compensated square estimate, with \(X=\int V+X_0\). Generator tails of smooth compact phase tests converge uniformly: the omitted region has \(|w^1|\) tending uniformly to zero, and its contribution is bounded by \(C\int_{\{|w^1|\le\epsilon\}}(1\wedge|w|^2)\nu_d(dw)\to0\). The hyperplane \(w^1=0\) has zero stable measure. Finite generator images are continuous in phase and time. Localization and weak passage in their martingale identities thus give true limiting laws from every initial state. The bounds proved next need only the characteristics of an actual solution.

## The slowly varying code in the sending test

For \(n\in\mathcal N_j\) use the exact bounded test \(\phi(y)\), \(y=Y_t^{H_j}/r_n-G_{\ell_j}(Z_t)\). Its material derivative is zero. At a velocity jump the argument changes by \(a_j w^1/r_n-[G_{\ell_j}(Z_t+C_t w)-G_{\ell_j}(Z_t)]\). If one drops the square-bracket term for the generator comparison only, the full paired-integrand error is at most
\[
 C_\ell\big[(|w|^2+|w|\min(1,|w|/r_n))1_{|w|\le1}
                                        +1_{|w|>1}\big].             \tag{4}
\]
Indeed Taylor-expand \(G_\ell\) to first order at the sender. The equal and opposite linear shifts are multiplied by \(\phi'(y+a_jw^1/r_n)-\phi'(y-a_jw^1/r_n)\); its absolute value is bounded by \(C\min(1,|w|/r_n)\). The bounded second derivatives of the two functions bound the remaining quadratic terms. At large marks use boundedness of \(\phi\). After integration against the true upper row and multiplication by \(r_n^\sigma\), (4) is \(O_\ell(r_n+r_n^\sigma(1+|\log r_n|))\). For each batch take \(s_j\) large so this error is sufficiently small compared to \(\delta m_j^{-\sigma}\) at all its scales.

On any time cell where \(|a_j|\ge1/m_j\), (2)–(4) give the actual generator bound
\[
 (\partial_t+v\cdot\nabla_x+L_q)\phi(y)
   \ \le\ |a_j|^\sigma r_n^{-\sigma}
             [-c_0 1_{\{z(y)\ge2f\}}+c_1\delta].                    \tag{5}
\]
The fixed tolerance used in (2) and (4) can be reduced by any fixed factors. In particular the conditional average bad fraction below can be chosen as small as desired. All calculations can first stop on compact senders; bounded tests, the global generator bounds at a fixed scale, and conservativeness remove localization.

Let \(g_n(t)\in[0,1]\) be a Lipschitz function of the actual \(y\) between the indicators of \(z(y)\ge3f\) and \(z(y)\ge2f\), with Lipschitz constant \(C/f\). Fix the batch. Choose nested dyadic time cells of lengths \(h_n\) between \(K(m_jr_n)^\sigma\) and \(2K(m_jr_n)^\sigma\) on the elapsed observation strip, as in LVC29 §2. Here \(K\) is large; ensure \(h_n\ll1/m_j\) by enlarging \(s_j\). A fixed later starting time changes only finitely many initial batches, taking \(m_jr_{s_j}\to0\) rapidly. Let \(U\) be independently uniform on the elapsed strip, \(S_n\) the left endpoint of its cell, and \(\mathcal G_n\) the revealed cell and the history through \(S_n\). Use a deterministic Lipschitz \(\chi_j(t)\) supported at \(|H_j-t|\ge2/m_j\), equal to one at \(|H_j-t|\ge3/m_j\). If a cell intersects its support, the entire cell has \(|a_j|\ge1/m_j\) and the ratio of its maximum and minimum \(|a_j|\) is bounded by a fixed constant. Integrating (5) conditionally, the endpoint oscillation of the bounded test costs \(C (m_jr_n)^\sigma/h_n\). Thus after the stated choice of \(K\) and of the error tolerance,
\[
           \mathbb E[\chi_j(U)g_n(U)\mid\mathcal G_n]\le\delta.      \tag{6}
\]
On other cells the left side vanishes.

The same conditional upper-jump estimates give a \(q_1\)-moment bound \(C h_n^{q_1/\sigma}\) for the supremum of increments of all the projected martingale coordinates over this cell, for \(0<q_1<\min(1,\sigma)\). Their jump multipliers are bounded deterministic linear maps and symmetric compensation cancels drift. For \(i<n\) in this batch, the value \(\chi_j(U)g_i(U)\) can therefore be replaced in \(L^1\) by its \(\mathcal G_n\)-measurable left-endpoint value at cost at most \(C_{m_j,\ell_j}(r_n/r_i)^{q_1}\), using Lipschitz truncation, the physical time cutoff and \(h_n\lesssim (m_jr_n)^\sigma\). The constants do not depend on the proposed horizon \(H_j\) or on the length of its batch. Subtract the conditional means in (6). Pairing the two bounded centered variables and subtracting the measurable earlier-digit approximation gives the same covariance bound, as in LVC29 (8)–(9). Summation of the geometric covariances yields variance at most \(C_{m_j,\ell_j}/L_j\) for their batch average.

Choose the recursively available \(L_j\) so large that \(L_j\ge j^2(s_j+1)\) and \(C_{m_j,\ell_j}/(\delta^2 L_j)\le2^{-j}\). This is compatible with all subsequent gaps. Chebyshev and Borel–Cantelli then give **one** almost-sure path/ordinary-time event: for all sufficiently large \(j\) with \(|H_j-U|\ge3/m_j\), at least \(1-2\delta\) of the scales \(n\in\mathcal N_j\) satisfy
\[
             z\big(A^nY_U^{H_j}-G_{\ell_j}(Z_U)\big)<3f .           \tag{7}
\]
Changing strict endpoint conventions for digits has no effect on the estimates. The exceptional event here is independent of all subsequent choices of horizon.

## Residual directions, common small-dimensional set and the inverse code

Put \(\epsilon_j=r_{e_j}/j\). Let \(E\) contain the points \(H\in[0,1]\) belonging to infinitely many intervals \((H_j-\epsilon_j,H_j+\epsilon_j)\) for *each* query pair \((m,\ell)\), \(m_j=m,\ell_j=\ell\); take exactly their intersection of limsups. Every tail union for each pair is open and dense by the repeated rational centers. The prescribed points are exact centers infinitely often. Since \(\sum_j\epsilon_j^s<\infty\) for every \(s>0\), \(E\) has Hausdorff dimension zero. A dense \(G_\delta\) in a nondegenerate interval has packing dimension one: any countable cover by bounded sets of upper box dimension strictly below one consists of nowhere dense closures, contrary to Baire's theorem.

Fix one path/time satisfying (7), an arbitrary \(H\in E\) different from \(t=U\), and an integer \(m\) with \(|H-t|>4/m\). For each query there are infinitely many matching batches of this \(m\). Every sufficiently late match meets the lag condition in (7). On it, throughout the entire batch,
\[
               |A^n(Y_t^H-Y_t^{H_j})|\le |V_t^1|/j .
\]
Consequently at least \(1-2\delta\) of its digits lie within \(4f\) on the circle of the same value \(G_{\ell_j}(Z_t)\). The implication is deterministic once (7) holds, hence simultaneous in \(H\).

Let \(B\) be the limsup of the sets of real \(y\) having such a fraction of digits in batch \(j\) within \(5f\) of some common circle center, with the center allowed to vary by batch. Using a finite \(f\)-net of centers makes a Borel superset sufficient here. For each fixed center a successful next base-\(A\) digit has at most \(C f A+C\) possible symbols; at most \(2\delta L_j\) others are arbitrary. Earlier digits are unrestricted. Up to fixed integer translates, the logarithm of the number of length \(A^{-(e_j+1)}\) cover intervals is at most
\[
 (s_j+O(1))\log A
  +L_j[(1-2\delta)\log(CfA+C)+2\delta\log A+
                H_{\rm bin}(2\delta)]+O(\log L_j+|\log f|).
\]
Since \(s_j/L_j\to0\), choosing the original \(\delta\) small and \(A\) large makes this less than \(D'(e_j+1)\log A\) for a fixed \(D'<D_0\), eventually. The \(D_0\)-cost of the limsup covers is summable. This proves the common Hausdorff bound and \(Y_t^H\in B\).

For the inverse, put \(C_j(y)=L_j^{-1}\sum_{n\in\mathcal N_j}\cos(2\pi A^n y)\). When \(Z_t\) belongs to the query's indicated ball, its offset is zero; all sufficiently late matching batches have \(C_j(Y_t^H)>1/2\). When \(Z_t\) is outside the doubled ball the offset is \(1/2\) and the averages are \(<-1/2\). These margins use only small fixed \(f,\delta\). For \(t\ne H\) choose measurably the first \(m\ge8\) with \(4/m<|H-t|\). For each query answer yes if the limsup of \(C_j(y)\) over matching batches of that query and \(m\) is positive; use a default if there are finitely many. These are joint Borel rules in \(t,H,y\). At each radius \(2^{-k}\) take the first rational center with a yes. For a true record such a center exists and is within \(2^{1-k}\) of \(Z_t\). Taking the limit recovers \(Z_t\); on failed records assign any fixed default. The algebraic inverse recovers \(V_t,X_t\). Fubini in the initially independent \(U\) yields the pathwise ordinary-time assertion.

## The physical diagonal

For every \(C>0\), \(\sum_j |\{t:|H_j-t|\le C r_{s_j}\}|<\infty\). Thus for Lebesgue-almost every \(t\), \(|H_j-t|/r_{s_j}\to\infty\) through all batches. Also \(V_t^1\ne0\) for almost every ordinary time of every actual law by SVP29 `b35d12be5656e76e42f7d41be8fc8c506e73f5a1`'s scalar negative-moment bound. On this common event the undiscounted displacement \(|Y_t^{H_j}-X_t^1|/r_n\) diverges uniformly over each late batch. Low-dimensional ordinary velocity support, if separately available, does not change this magnitude argument. Cancellation *modulo* the velocity digit lattice would be an additional arithmetic condition, and is not inferred. The fact that \(E\) is dense only supplies a sequence converging to an ordinary \(t\); the common \(B\) need not be closed and its low Hausdorff dimension is not preserved by taking its closure. A nonzero Frostman measure of any positive exponent on \(E\) is impossible. Consequently this construction supplies neither a direct spatial singularity at ordinary physical time nor a counterexample to the classical estimate.
