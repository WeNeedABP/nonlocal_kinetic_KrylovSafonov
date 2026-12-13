# A polynomial interval for every finite ratio

13 December 2026. Proposed strengthening of research/2026-12-13-endpoint/proof/endpoint.tex, Git blob 31022e78537ffee9169252b6a9b801e0b66b6ebb (F). All references to F here use that original version. The positive matrix measure, local classical interpretation and reduction to a two-point observation are unchanged.

**Claim.** For \(D=2d+1\), the conclusion of F holds whenever
\[
 0<\Delta=2-2s\le 10^{-22}D^{-2}(\log D)^{-3}.
\]
Use natural logarithms and choose
\[
 b=D^{1024},\quad L=\log b,\quad
 \epsilon=\frac1{64D},\quad \kappa=D^{-12},\quad
 m=40,\quad \tau=D^{-96},\quad \alpha=(e/b)^{1/2}.
\]
Thus \(\Delta L^3\le1.074\cdot10^{-13}D^{-2}\). Use \(h_j=b^{-j}\), \(\delta=b^{-4\Delta N}\), \(\widehat S=S+\delta I\mu\), \(K=1+\operatorname{tr}S(\mathbb R^D)\), and the same \(A_j,U_j\), charts and tilings as F 199–225 and 307–329. Exceptions are negligible if their probability is at most \(Ce^{-cN}\), with \(N\) sufficiently large depending on the tuple, uniformly over rules and starts.

## The two matrix estimates

Freeze all shifts and sample the point by \(\mu\). The Loewner supermartingale and the update with step at most one remain unchanged. In particular \(U_j\succeq\delta I\) and \(D_j=d_*(U_j,A_j)\) satisfies
\[
 D_{j+1}\le(D_j-1)_+ + s_j,\qquad s_j=d_*(A_j,A_{j+1}),
\]
where \(D_0=s_{-1}\). We only need to count \(D_j>1\). Set \(\psi(s)=\min(s^2,s)\). Apply the scalar estimate in F 251–262 pointwise with \(t=\min(s_j,1)/(4(d+1))\), by continuity at zero. After subtracting the quadratic term the gain is at least \(\psi(s_j)/(8(d+1))\). Consequently
\[
 \mathbb E\left[\left(\frac{\det A_{j+1}}{\det A_j}\right)^{1/(2d)}
 e^{\psi(s_j)/(8(d+1))}\,\middle|\,\mathcal F_j\right]\le1 .
\]
The product telescopes. Since \(\det A_N\ge\delta^d\), the event \(\sum_{j=-1}^{N-1}\psi(s_j)>24(d+1)\Delta LN\) costs at most \(\sqrt K e^{-\Delta LN}\). Set \(R_j=(D_j-1/2)_+\). The recurrence gives
\[
 R_{j+1}\le R_j-\tfrac12\mathbf1_{\{D_j>1\}}+(s_j-1/2)_+ .
\]
Since \(R_0\le\psi(s_{-1})\), the number of \(D_j>1\) through \(N-1\) is at most \(48(d+1)\Delta LN<\epsilon N\) off this exception. Using total unsquared variation here would lose a power of the dimension.

For \(0\le j\le N-m\) define the nonnegative deficit
\[
 a_j=1-\mathbb E\left[\left(\frac{\det A_{j+m}}{\det A_j}\right)^{1/(2d)}
             \middle|\mathcal F_j\right].
\]
Indeed weighted AM–GM bounds the random ratio by \(1/2+\operatorname{tr}(A_j^{-1}A_{j+m})/(2d)\). The determinant ratio times \(e^{a_j}\) has conditional mean at most one. On each residue class modulo \(m\) start the iteration by multiplying by \((\det A_r)^{1/(2d)}\) at its first level \(r\), with expectation at most \(\sqrt K\) by the trace bound and Jensen. The last determinant factor is at least \(\sqrt\delta\). Thus, except with probability at most \(m\sqrt K e^{-\Delta LN}\),
\[
                  \sum_j a_j\le3m\Delta LN .                        \tag{1}
\]

On a positive cell \(P=P_j\) define \(p_R=\mu(R)/\mu(P)\) and \(M_R=A_j^{-1/2}\widehat S(R)A_j^{-1/2}/\mu(P)\) over all level \(j+m\) descendants \(R\). For \(p_R>0\) put \(T_R=M_R/p_R\), \(Y_R=\sqrt{T_R}-I\). Append eigenvalue \(1\) with weight \(1/2\), using weight \(1/(2d)\) for each eigenvalue of \(T\). AM–GM on the square roots shows
\[
 H(T)=\frac12+\frac{\operatorname{tr}T}{2d}-(\det T)^{1/(2d)}
 \ \ge\ \operatorname{Var}_{\rm weights}(\sqrt{\lambda_i})
 \ \ge\ \frac{\|\sqrt T-I\|_F^2}{4d}.
\]
The final inequality keeps only pairs involving the added index. Since \(\sum_R M_R=I\),
\[
 \sum_{p_R>0}p_R H(T_R)+\frac1{2d}\sum_{p_R=0}\operatorname{tr}M_R=a_j .
\]
Using \(T_R-I=2Y_R+Y_R^2\) and the Frobenius norm, for arbitrary symmetric \(H_R\) we obtain
\[
 \left|\sum_R H_R:(M_R-p_R I)\right|
 \le 4\sqrt{d a_j}\left(\sum_R p_R\|H_R\|_F^2\right)^{1/2}
       +6d a_j\sup_R\|H_R\|_{\rm op}.                              \tag{2}
\]
This keeps any mass of \(\widehat S\) on null descendants.

## Geometry and local equation

The chart shrinkage proof in F 331–345 is unchanged. For the interior counts F 347–367 still works since \(40D^2\kappa<\epsilon/2\) follows from \(D^9>5120\). At a fixed point exposing shifts successively gives fresh uniform remainders. At fixed shifts matrix and conditional estimates use the actual descendants.

Use \(r_i'>b^{-\epsilon N}\) at all levels as in F 369–394. The event that some cell on the sampled path has less than half its mass on this common margin set costs at most \(4D(N+1)^2 b^{-\epsilon N}\) after averaging. All velocity translates of length at most \(b^{-N}\sqrt{h_N\delta}\) stay in such cells because the velocity bins and therefore the position coordinates stay fixed. Thus, off a negligible exception,
\[
 A_j\succeq c_{d,s,\lambda} b^{-(3/2+2\Delta)\Delta N}I .
\]
For \(D_j\le1\) this gives \(\delta\|U_j^{-1}\|_{\rm op}\le b^{-100}\) for all sufficiently large \(N\). Also \(h_j B(P_j)\le b^{-100}\mu(P_j)\) fails at some \(j\ge\epsilon N\) with negligible probability by F 398–404.

Call \(P=P_j\) admissible when \(j\in[\lceil\epsilon N\rceil,N-m]\), \(\mu(P)>0\), \(D_j\le1\) and both bounds with \(b^{-100}\) hold. These properties are \(\mathcal F_j\)-measurable. Write \(\pi=(\Phi_j)_*(\mu|_P/\mu(P))\), \(\Omega=\operatorname{int}\Phi_j(P)\), \(W=U_j^{-1/2}A_j^{1/2}\), and \(C=WW^\top\), so \(e^{-1} I\preceq C\preceq eI\). Put \(\mathcal L_C=\partial_t+v\cdot\nabla_x+C:D_v^2\). For smooth tests supported compactly in \(\Omega\) with \(\|\phi\|_{C^3}\le b^{13}\), the weak estimate becomes
\[
 \left|\int\mathcal L_C\phi\,d\pi\right|
 \le b^{-4}+12\sqrt{d a_j}\|D_v^2\phi\|_{L^2(\pi;F)}
                   +18d a_j\|D_v^2\phi\|_{\infty;\rm op} .          \tag{3}
\]
Indeed normalize F 151–154 by \(h_j/\mu(P)\), replace \(S\) by \(\widehat S\), and apply (2) with \(W^\top D_v^2\phi W\) frozen at one point per descendant. That matrix varies in Frobenius norm by at most \(4edD^2\alpha^{40}b^{13}\). Undoing both freezes costs at most \(2d\) times this variation and replacing the frozen \(L^2\) norm costs at most \(4\sqrt d\) times it. These errors plus \((1+d)b^{-87}\) are bounded by \(b^{-4}\) as \(\alpha^{40}=e^{20}b^{-20}\). The Hessian factors use \(4e<12,\ 6e<18\).

## One smooth test for all heavy grandchildren

Use \(Q\) for an immediate child and \(R\) here for an immediate child of \(Q\). Require that the *whole closed tile* of \(Q\) have distance at least \(\kappa/2\) from \(\Omega^c\) in parent coordinates, and that the whole closed tile of \(R\) have distance at least \(\kappa/2\) from the complement of the interior of \(Q\) in the \(Q\) chart. These tiles are full, with no ancestral trimming. Whenever the sampled point is interior at \(j\) and \(j+1\), both requirements follow from \(4D\alpha<\kappa/2\) and the chart bound on differences. These two requirements depend only on the cells, with no condition on the exact point left inside \(R\).

Among these grandchildren of positive-mass children select all \(R\) with
\[
             \frac{\mu(R)}{\mu(Q)}>
             b^{-D+1/64}\frac{\det U_{j+2}}{\det U_{j+1}}.          \tag{4}
\]
The volume ratio of the complete tiles is \(b^{-D}\det U_{j+2}/\det U_{j+1}\) in any common affine coordinates. For each fixed \(Q\), summing (4) shows that the selected volume is at most \(b^{-1/64}|Q|\). The determinant in (4) is essential. Bounding it by \(e^d\) here would lose the polynomial interval.

Let \(E\) be the union of the selected tiles in parent coordinates. Expand \(E\) by sup distance \(b^{-4}\) and convolve the indicator with a smooth product probability kernel of radius \(b^{-4}\). Denote the result by \(F_0\), with \(0\le F_0\le1\) and \(F_0=1\) on \(E\). Use a one-dimensional kernel of radius one with \(L^1\) derivative norms bounded by \(8^k\) through order three. Four uniform probabilities on \([-1/8,1/8]\) convolved with a smooth probability bump of radius \(1/8\) suffice. Then \(\|F_0\|_{C^3}\le(8b^4)^3\) independently of the number of selected tiles.

For the inverse charts, when a tile lies \(n=1,2\) levels below the parent,
\[
 \|L_{j+n}^{-1}L_j\|_{\rm op}\le (eb)^{n/2},\qquad
 |L_j^{-1}(v_{j+n}-v_j)|\le\sqrt d .
\]
The position block gains a factor \(b^n\), and the time-to-position column is \(b^n L_{j+n}^{-1}(v_j-v_{j+n})\). Hence the sup norms of the linear parts of the maps from the parent chart into \(Q,R\) are at most \(4Db^{3/2}\) and \(8Db^3\), respectively. The total expansion by \(2b^{-4}\) stays inside the corresponding \(Q\) and at distance at least \(\kappa/4\) from \(\Omega^c\). In the \(R\) chart the enlarged set lies in the unit cube enlarged on each side by \(16D/b\). Its volume grows by at most \((1+32D/b)^D\le2\). Consequently
\[
   |\operatorname{supp}F_0\cap Q|\le 2 b^{-1/64}|Q|                 \tag{5}
\]
on each eligible child. Every parent has only finitely many intersecting children and grandchildren for fixed shifts since each affine map is invertible and the parent is bounded. The test construction needs no overlap estimate for derivatives of individual tile cutoffs.

## Comparing short Gaussian flows

Take a smooth \(0\le\chi\le1\) equal to one at distance at least \(\kappa/4\) from \(\Omega^c\), supported at distance at least \(\kappa/8\). Convolve the indicator of distance greater than \(3\kappa/16\) with the same product kernel of radius \(\kappa/16\). Derivatives of order \(k\) are bounded by \((128/\kappa)^k\). We have \(\chi F_0=F_0\).

Let \(P_l\) be the semigroup of \(\mathcal L_C\). It advances time by \(l\), with phase mean \((x+lv,v)\) and covariance
\[
 G_l=2\begin{pmatrix}l^3 C/3&l^2 C/2\\l^2 C/2&l C\end{pmatrix}.
\]
For \(0\le u\le2\tau\) put
\[
 \Psi_u=\int_0^u P_lF_0\,dl,\qquad I_u=\int\chi P_uF_0\,d\pi,\qquad
 M=\sup_{0\le u\le2\tau} I_u .
\]
Then \(\mathcal L_C\Psi_u=P_uF_0-F_0\), and \(I_0=\int F_0\,d\pi\). By direct differentiation, \(\|\chi\Psi_u\|_{C^3}\le 64(128/\kappa)^3(8b^4)^3\le b^{13}\).

The starting velocity score is Gaussian with covariance \(R_l=2C^{-1}/l\). Thus \(\|\nabla_v\Psi_u\|_\infty\le7\sqrt\tau\) by duality over unit vectors and \(\|\Psi_u\|_\infty\le2\tau\). The starting velocity Hessian kernel has factor \(\xi\xi^\top-R_l\) with \(\xi\) that score. For each symmetric \(H\) of Frobenius norm one, the centered quadratic form has variance \(2\operatorname{tr}(H R_l H R_l)\le 2\|R_l\|_{\rm op}^2\). Since \(F_0^2\le F_0\), duality gives
\[
                \|D_v^2P_lF_0(z)\|_F\le\frac8l\sqrt{P_lF_0(z)}.     \tag{6}
\]
Using the norm of the random matrix before averaging would introduce a spurious dimension factor.

Up to \(l=b^{-10}\), differentiate \(F_0\) directly in the integral. This contributes at most \(256d b^{-2}\le b^{-1}\) to the Hessian norm. Above that split point, (6) and Minkowski give
\[
 \|\chi D_v^2\Psi_u\|_{L^2(\pi;F)}\le b^{-1}+80L\sqrt M,\qquad
 \|\chi D_v^2\Psi_u\|_{\infty;F}\le b^{-1}+80L .
\]
Here \(\chi^2\le\chi\) is used inside the square root. The extra product derivatives in \(D_v^2(\chi\Psi_u)\) cost at most \(2\tau d(128/\kappa)^2+1792\sqrt{d\tau}/\kappa<D^{-22}\) pointwise. The commutator
\(\Psi_u\mathcal L_C\chi+2\nabla_v\chi\cdot C\nabla_v\Psi_u\)
costs at most \(2\cdot10^5D^2\tau/\kappa^2+5400\sqrt{D\tau}/\kappa<D^{-22}\). By (3), uniformly over \(u\),
\[
         |I_u-I_0|\le D^{-18}+1000L\sqrt{d a_j M}
                                     +1500L d a_j .                \tag{7}
\]

## Poincaré on the complete children

Average \(I_l\) over \([\tau,2\tau]\) against the triangular probability density \(w\), zero at the endpoints, with \(\int|w'|=4/\tau\). The density \(\rho\) of the averaged pushforward of \(\chi\pi\) is a mixture, over starting points \(z=(t,x,v)\), of
\[
           w(t'-t)\,g_{G_{t'-t}}(x'-x-(t'-t)v,v'-v).
\]
Its total mass is at most one. Every first weak derivative has \(L^1\) norm at most \(20D\tau^{-3/2}\). Indeed the inverse covariance has blocks \(6l^{-3} C^{-1},-3l^{-2} C^{-1},2l^{-1}C^{-1}\), bounding each phase score in \(L^1\) by \(5l^{-3/2}\). The time derivative of the mean contributes at most \(5\sqrt d\,l^{-3/2}/2\) since \(|v|\le\sqrt d/2\). The whitened covariance derivative \(G_l^{-1/2}G'_lG_l^{-1/2}\) has \(d\) nonzero eigenvalues \(4/l\), by \(G'_l=2(lI,I)^\top C(lI,I)\). Its centered Gaussian density derivative costs at most the trace \(4d/l\) in \(L^1\). The remaining contribution is \(4/\tau\) from \(w'\). This time average is needed because a single deterministic duration need not smooth time.

For each complete \(Q\) let \(H\) be the linear part of the map from its unit cube into parent coordinates, and \(\rho_Q\) the average of \(\rho\) there. Coordinate-by-coordinate integration on a unit cube gives \(\int|f-f_{\rm av}|\le\sum_k\int|\partial_kf|\) by telescoping conditional averages and applying the one-dimensional fundamental theorem. Change variables to obtain
\[
 \int_Q|\rho-\rho_Q|\le
         \sum_{k,i=1}^{D}|H_{ik}|\int_Q|\partial_i\rho| .
\]
Every entry is at most \(4D\alpha\) by the forward chart bound. Summing over disjoint full children and using (5) yields
\[
 \int_\tau^{2\tau} I_l w(l)\,dl
 =\int F_0\rho\le 2b^{-1/64}+80D^4\alpha\tau^{-3/2}
 \le3D^{-16}.                                                     \tag{8}
\]
There is no factor exponential in \(D\) from this \(L^1\) variation estimate.

Compare every \(I_u\) to (8) using (7) twice. This gives
\[
 M\le3D^{-16}+2D^{-18}+2000L\sqrt{d a_j M}+3000L d a_j .
\]
Young's inequality absorbs \(M/2\). Hence the conditional probability of the selected union in an admissible parent is at most
\[
                I_0\le M\le8D^{-16}+5\cdot10^6 L^2 d a_j .        \tag{9}
\]
The use of \(\sqrt M\) in (6) and (7) converts the deficit contribution in (9) to first power.

## Exponential counts and determinant telescope

Let \(E_j\) denote membership in a selected grandchild of an admissible parent, taking the event empty elsewhere. Since eligibility is tested on whole tiles, \(E_j\in\mathcal F_{j+2}\). Let \(p_j=\mathbb P(E_j\mid\mathcal F_j)\). At fixed shifts, (1) and (9) imply
\[
 \sum_j p_j\le(8D^{-16}+6\cdot10^8 d\Delta L^3)N
                                      \le\epsilon N/10
\]
off a negligible event. The conditional inequality
\(\mathbb E[\exp(\mathbf1_{E_j}-(e-1)p_j)\mid\mathcal F_j]\le1\)
iterates separately on even and odd levels. Except with additional probability \(2e^{-\epsilon N/4}\), the selected count is at most \((e-1)\sum p_j+\epsilon N/2\le\epsilon N\).

Discard at most \(6\epsilon N\) of the transitions \(i\to i+1\), \(0\le i<N\), for sufficiently large \(N\). Indeed \(i=j+1\) omits the first \(\lceil\epsilon N\rceil+1\) and at most \(m\) terminal transitions. Tracking costs at most \(\epsilon N\), interiority at either level costs at most \(2\epsilon N\), and selected occurrences cost at most \(\epsilon N\). The artificial matrix, remainder and common margin bounds already hold simultaneously off negligible exceptions.

For each retained \(i\) the reverse inequality to (4) holds with \(j=i-1\). At omitted transitions the mass ratio is at most one. To telescope determinants, \(\operatorname{tr} A_j\) is a nonnegative supermartingale at fixed shifts. Doob's inequality bounds the probability of \(\max_j\operatorname{tr} A_j>dK b^{\epsilon N}\) by \(b^{-\epsilon N}\). The weighted arithmetic mean dominates each update, so outside this exception \(U_N\preceq dK b^{\epsilon N}I\). Since \(U_0=KI\), the full determinant ratio is at most \(b^{2d\epsilon N}\) for large \(N\). Omitting a step costs at most \(e^d\). Thus
\[
 \mu(P_N)\le b^{-(D-1/64)(1-6\epsilon)N+2d\epsilon N}
                  e^{6d\epsilon N}
             \le b^{-(D-3/20)N}.
\]
The loss is at most \(1/64+6D\epsilon+2d\epsilon+6d\epsilon/L<3/20\).

## Returning to physical balls

Use exactly the balls and radii \(r_N=b^{-(1+4\epsilon)N/\sigma}\) of F 530–547. Containment works since \(\Delta<\epsilon/2\). The deterministic ball replaces the cell, removing shifts from the exceptional event. With \(Q_0=d(p+1)\),
\[
 \frac{1+4\epsilon}{\sigma}(\sigma+Q_0-1/2)
 = (1+4\epsilon)(D+d\Delta/\sigma-1/(2\sigma))
 < D-3/20.
\]
The strict inequality uses \(4D\epsilon=1/16\) and the upper bound on \(\Delta\). Interpolation at the fixed successive scale ratio gives the typical ball estimate in F with \(1/2\) replacing \(1/4\). F 567–618 then gives
\[
                  \|m_r\|_q^q\le C r^{-(q-1)/2}
\]
for \(1<q<2\) sufficiently close to one. This improves the first estimate in (10) of the directional paper since \((q-1)/2<(q-1)/q\). The derivative, averaging, positivity, compactness and [O] implication in F 620–664 apply with this change. All scale starts and exceptional rates may depend on the tuple. The admissible interval depends only on dimension.
