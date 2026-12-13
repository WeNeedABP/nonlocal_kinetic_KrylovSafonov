# Independent review of the kinetic Gaussian comparison and PDE implication

**VERDICT NO_GAP_FOUND**

## Provenance and scope

Reviewed the complete 879-line source in research/2026-12-13-entropy/proof/entropy.tex, Git blob fa03b0f9115f0c6a63604576085725bd1b5ca2c6, SHA-256 9793046839ad92382a0bfb904d0259548c04e9932eb6e36f1e68ab3509eabc80. I verified the hashes locally. The audit packet has blob 3af6ddc1c92c16749987fab417b0c39aa2cfd2ca and the supplied launch text has blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50. I used the proof sources directly without consulting other reviews.

I reconstructed §§5–6 in detail, checked the supporting probability, geometry, concentration and parameter calculations in §§2–4 and 7, and followed the §8 dependencies through the direction of [O] needed for the PDE. The conclusion under review is a sufficient condition for every fixed finite ratio when \(0<2-2s\le 2\cdot10^{-8}/(D\log D)\), \(D=2d+1\). The constants are allowed to depend on the fixed tuple. This verdict does not decide the target for the entire range of orders.

## Comparison, including the kinetic shear

For \(\ell>0\), removing the factor \(H\) by congruence leaves the covariance block
\[
 \begin{pmatrix}2\ell^3/3&\ell^2\\ \ell^2&2\ell\end{pmatrix}
\]
with determinant \(\ell^4/3\). The inverse has diagonal entries \(6/\ell^3,2/\ell\), and off-diagonal entry \(-3/\ell^2\), all multiplied by \(H^{-1}\). The congruence by \(E_\ell\) in \(R_\ell\) changes the off-diagonal entry to \(+3/\ell^2\) and leaves those diagonal entries unchanged. In particular \(J^\top R_\ell J=2H^{-1}/\ell\). Both \(\mathrm{tr}\,\Sigma_\ell\) and \(\mathrm{tr}\,R_\ell^{-1}\) equal \(2(\ell+\ell^3/3)\mathrm{tr}\,H\).

For \(w=\log P_\ell^H e^F\), differentiation in the starting phase gives \(D_y^2w+R_\ell\) equal to the covariance of the score \(E_\ell^\top\Sigma_\ell^{-1}(z-E_\ell y)\) under the normalized exponential tilt of the terminal Gaussian. Thus the objective in the minimum has Hessian at least \(R_\ell\), is coercive, and has a smooth unique minimizer for positive \(\ell\). At that minimizer, \(a=\xi-y\), \(\nabla_y w=\nabla_\xi f=2R_\ell a\) and \(a^\top R_\ell a\le M_0\). This proves the asserted gradient estimate by Cauchy–Schwarz in the \(R_\ell\) metric. Holding the minimizer fixed gives \(D_v^2f\preceq4H^{-1}/\ell\).

The time-shifted Gaussian semigroup has generator \(\mathcal T+H:D_v^2\). Subtracting transport in the envelope gives
\[
 (\partial_\ell-\mathcal T)f
 = H:D_v^2 w+4|H^{1/2}J^\top R_\ell a|^2
   +a^\top R_\ell'a-2(R_\ell a)^\top B_0a.
\]
The last two terms sum to \(-2|H^{1/2}J^\top R_\ell a|^2\) by differentiating the congruence defining \(R_\ell\). In particular the remaining gradient term has the favorable sign. For the phase variations \(JH^{1/2}M^{1/2}e_i\) choose competitors varying by \(JH^{1/2}e_i\). The Hessian cost summed over \(i\) is \(4\|M^{1/2}-I\|_F^2/\ell\). This verifies the claimed lower inequality for every \(M\succeq0\), including singular matrices, with the order of the matrix factors as printed.

## Short-time regularization

For the actual admissible cells only \(cI\preceq H=H_j+cI\preceq 2C_0 I\) and \(\mathrm{tr}\,H_j\le C_0\) are available. These suffice. The bound \(M_0=2DL\le D^9\) holds already at \(D=3\) and the ratio decreases thereafter. Translation of the test through the Gaussian and simultaneous translation of both arguments of the minimum cost at most \(2b^{9/2}\) per unit Euclidean displacement. At \(\ell_0=b^{-10}\) Jensen and minimization of the linear loss against the quadratic penalty bound the initial error by
\[
 b^{-11/2}(1+D)+b^{-1/2}D^{17/2}+b^{-1}D^{17}<1
 \qquad (|v|\le D).
\]
Here both covariance traces above are bounded by \(D^{17}\ell\) at these durations. The smoothing neighborhood of the unit chart stays in this velocity range.

The product mollifier admits \(L^1\) derivative bounds \((5b^8)^k\) by assigning derivatives to distinct uniform factors of each differentiated coordinate, using their signed derivative measures. The remaining smooth factor makes the result smooth. Thus \(2\tau M_0(5b^8)^3\le b^{25}\). Integration of \(\sqrt{8 M_0/(c\ell)}\) to \(2\tau\) costs \(8\sqrt{M_0\tau/c}\). Both the one-sided Hessian and matrix mismatch costs integrate with factor \(4\log(u/\ell_0)\le40L\). In convolving the integrated inequality the sole nonconstant coefficient is the transport velocity. Its commutator is bounded by \(4\tau\sqrt D\, b^{-8}b^{9/2}\). The additional change in \(F\) costs \(\sqrt D\,b^{-8}b^{9/2}\). Together these are below one, leaving the total additive error at most two. This derivation uses a fixed matrix for the comparison at each point and no differentiation of the descendant matrix field.

## Reward, final logarithm and weak testing

The affine scaling of the weak formula cancels the center velocity and sends the second-order measure to the stated congruence because \(h_j L_j^{-1} S L_j^{-1}=U_j^{-1/2} S U_j^{-1/2}\). Pulling back tests compactly supported inside the cut parent avoids every boundary. Taylor integration has weight \(1-a\) and the second moment below one costs \(\Lambda|\mathbb S^{d-1}|/(2\Delta)\). Both the endpoint terms and both signs of the large-mark terms are covered by \(B\). The error after scaling is precisely bounded by \(b^{-30}\|\phi\|_\infty\). No velocity moment or density of the starting law is needed.

The cap bounds give the adjacent chart estimate in both directions, using the common point of the two tiles to bound the velocity-center difference. The forward diameter \(4D\alpha\) is much smaller than \(\kappa\), making each selected child and grandchild a full tile. The inverse map from parent to grandchild has norm at most \(16D^2 C_0 b^3\). Thus expansion by \(2b^{-4}\) has volume factor at most \((1+64D^2 C_0/b)^D\le2\), stays inside the child, and has parent margin greater than \(3\kappa/4\). The max construction dominates the reward on each selected grandchild even after smoothing, and has gradient at most \(5\sqrt D M_0 b^4\le b^{9/2}\). For \(Z_j(Q)>0\) the identity
\[
 |Q|e^{Z_j(Q)}=|C|\,\mu(Q)/\mu(C)
\]
holds in the parent chart by the full-volume formula \(V_k=h_k^D\det U_k\). Summing the enlarged supports costs at most \(2|C|\) for the integral of \(e^F-1\) in each child, regardless of overlap within that child. The indicated cutoff equals one on the reward support and its derivatives satisfy the stated bounds since \(40D^{12}\le D^{16}\).

For a child contributing to the time average, the entire child lies in the extended duration interval \([\tau/2,3\tau]\). On it the phase displacement from the mean has norm at most \(3\sqrt D\). From the explicit inverse,
\[
 \|\Sigma_\ell^{-1}\|\le72D^{24}\tau^{-3},\qquad
 \|(\Sigma_\ell^{-1})'\|\le384D^{24}\tau^{-4}.
\]
The log-density time derivative includes \(2d/\ell\), the derivative of the mean with speed at most \(\sqrt d\) and the inverse derivative in the quadratic form. Its magnitude is below \(2000 D^{25}\tau^{-4}<D^{36}\tau^{-4}\), and the same last bound holds for each phase derivative. Consequently the log oscillation is at most \(4D^{38}\alpha\tau^{-4}=4D^{-28}<\log 2\). The extended density is the phase Gaussian divided by \(\tau\), of total mass \(5/2\). The factor two in density variation and the factor two in the reward bound give an averaged excess at most ten. Jensen gives \(\log 11\), also after smoothing the start. This handles children straddling an endpoint of the original time slab.

On a positive descendant \(Q'\) the identity \(H^{1/2}MH^{1/2}=\mathcal S(Q')/\pi(Q')\) holds with no simultaneous diagonalization assumption. Replacing the \(\pi\)-mean of \(\chi D_v^2\psi\) by its values against \(\mathcal S\) costs the operator oscillation times the trace. Summing costs at most
\[
 4D\alpha^{64}D^2(1+D^{16})b^{25} C_0\le8D^{-6753}<b^{-2}.
\]
On null descendants one must **add back** their integral after extending the negative matrix integral to the entire parent. The upper Hessian bound alone suffices. The sum of their \(H^{-1}\)-weighted traces equals
\(\mathrm{tr}(I-\mathbb E_j M)-c\,\mathrm{tr}(H^{-1})\).
This is covered by the deficit in \(G_j\), even for singular \(\mathcal S\).

Applying the scaled formula to \(\chi\psi\) costs at most
\[
 2D^{-101}(b^{-30}+D^{17}+D^{45})+16D^{-19/2}<1.
\]
The second term includes both cross derivatives. Averaging now gives \(\mathbb E_j Z_j\le\log 11+2+1+b^{-2}+40L G_j\le8+40L G_j\). This is valid for each frozen admissible parent, without conditioning on success in the later probability bounds.

## Further constants and the projection argument

The determinant estimate uses the variance of the square roots of the eigenvalues including the additional value one. The pairs with that value give exactly the factor \(1/(4d)\). The regularization contribution follows by iterating the upper cap and the conditional supermartingale bound, giving \(2cd+C_0^{-64}\mathrm{tr}(cH^{-1})\). The latter trace is covered by the deficit. The resulting energy threshold is at most \(512(0.35\cdot1.024\cdot10^{-5}+D^{-23})N<0.00184N\). The margin radius \(b^{-0.55N}\) changes the normalized velocity by at most \(b^{-(0.05-6/1024)N}<b^{-\epsilon N}\). This yields the \(A_j\) lower bound and hence a determinant exponent \(0.275\Delta\) before absorbing fixed constants into \(0.3\Delta\). Iterating the inverse cap gives the claimed \(U_j\) floor. The exponential face-count and trace-count bounds have strict slack even at \(D=3\).

The parity split uses \(\mathcal F_{j+2}\)-measurability and conditional centering at \(j\). The loss coefficient is at most \(8/(1024\log 3)+0.0736+0.01<0.1\). The final exponent budget is below \(0.18<1/4\) after discards and determinant telescoping. For the intrinsic ball, \(2\epsilon-\Delta>\epsilon\) and the time shear error term has normalized size \(O(\sqrt d\,b^{-4\epsilon N})\). The exponent conversion follows from \(4\epsilon D=1/16\), \(3/(4\sigma)\ge3/8\) and \(d\Delta/\sigma<10^{-8}\). Removing the shifts is legitimate because the final bad ball event depends on the sampled point alone.

The maximal estimate gives the slice bound by staying in the larger ball for \(c_1r^\sigma\) with conditional probability at least one half. The terminal occupation interval extends to three, so this applies through time two. The exceptional set is absorbed by choosing \((q-1)Q_0<c\) where \(c\) is the power in the small exceptional probability. Fubini for normalized phase boxes and summable Gaussian tails then give the claimed \(q\)-power loss \(3(q-1)/4\). One may simultaneously impose \(q<4/3\) and \(pd(1-1/q)<2\).

## Source checks and limitations

I verified each cited blob against the packet.

- [A] endpoint.tex, 7653f4d78b71301fa61f129ef9e7995975aae11b. Compared the earlier theorem, chart geometry and weak formulation in §§4–5. The present proof supplies its own matrix argument and avoids assuming the earlier stronger admissibility.
- [E] directional.tex, 7cd2df06801c74e9c5bf5323f1379fde931e310d. Checked normalization, the definition of \(\beta\), and §§6–7 from (10). The first bound is stronger since \(3(q-1)/4<(q-1)/q=\sigma\beta\). The transport commutator and paired small jumps are dominated by \(C r^{-\sigma}m_{2r}\), and translating the weighted large jumps costs \(C r^{-\sigma}\|m_r\|_q\). The shell interpolation gain \(r^{1-1/q}\) exceeds the loss \(r^{-3(q-1)/(4q)}\) in norm. Undoing velocity smoothing costs a positive power by the stated restriction on \(q\). Low-frequency equicontinuity after cutoff and tightness give strong \(L^1\) compactness. In §7 the selected jump is only marked, preserving the original dynamics. At fixed launch the cube masses are at most \(C(hr)^d\), compensating the factor \((hr)^{-d(q-1)}\) in the scaled \(q\)-power via bounded overlap. Averaging over launch clock uses translation, without an additional \(1/h\) in the final norm. This gives the uniform integrability needed to approximate indicators and obtain positivity of every limit. The restriction (A) of [E] was used to derive its own input estimate and does not reappear in these deductions.
- [O] overlap.tex, bff14ffdcaf62b8cfa62d87f78c7cace50dd566c. Checked Theorem 1 and the relevant annular approximation, localization, terminal-energy and blow-up arguments in §§2, 4–5. The time-position laws include the observation time and use a common rule. The integrated minimum is continuous under simultaneous strong \(L^1\) convergence. Positivity thus gives \(A>0\), then \(P>0\) by the square-energy comparison, then a positive Euclidean exponent by the fixed-pair blow-up argument. Local clipping and the continuous extremal interval used there handle essential bounds and the measurable PDE coefficients. The original PDE needs no annular excess condition.
- [T] thresholds.tex, 50b7746bb5cd83f07008a261c2822928fb35a93c. Checked §6 for the critical ratio convention. Goodness of all finite ratios forces \(R_c(d,s)=\infty\) on this band. No independent audit of its other threshold assertions was needed.

I found no mathematical defect in the stated implication. The classical convention in [O] includes individual local first-derivative bounds, continuous transport derivative and locally uniform vanishing of the absolute paired small-jump tails. Local continuous first derivatives in time and position and two in velocity suffice. I did not infer the result for a broader convention based solely on pointwise principal value existence. The reference to “Part II” in [E] is superfluous in the standalone file, where §§6–7 and display (10) identify the material unambiguously.
