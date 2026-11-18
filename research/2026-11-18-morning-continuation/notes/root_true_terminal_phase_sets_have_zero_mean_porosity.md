# Terminal phase laws and mean porosity at their actual endpoints

**MPD29 v1, 18 November 2026.** Fix the fully predictable, increment-even, stable-comparable kinetic law and deterministic positive terminal time \(T\) of PKE29 and VHC29. Denote its true terminal phase distribution by \(\mu\). For every Borel set \(S\), at \(\mu\)-almost every point \(z\in S\) and every \(\eta>0\), the proportion of dyadic radii \(2^{-j}\) admitting a \(d_K\)-ball of radius \(\eta 2^{-j}\) in \(B_K(z,2^{-j})\setminus S\) tends to zero. In particular any Borel set with positive upper frequency of such holes at each of its points has zero terminal probability. Every positive-mass subset has the full ambient kinetic Assouad dimension \(D=d(2+\sigma)\) in every neighborhood of almost every one of its points. The result concerns the actual terminal position and velocity, jointly, at all fixed contrasts. It gives a necessary geometry for any lower-dimensional carrier of the true law; it makes no assertion of absolute continuity. The nonkinetic applications of PKE29 have the identical conclusion in their Euclidean metric.

## The gap between a past forecast and the actual endpoint

Work initially with compact \(S=F\). Choose a lattice of remaining-time scales \(\rho_n=\rho_0L^{-n}\), \(s_n=T-\rho_n^\sigma\), from VHC29. For a fixed relative hole radius \(\eta\) and every integer \(A\ge1\) the same \(L\) can be used in VHC. Indeed, the far-step cutoff \(M\), the plateau and \(L\) depend on the ratio \(\eta\) and the structural maximal estimate, while only the two-mark entrance probability and hence the exponential constant depends on \(A\). We may take \(L=2^m\) for an integer \(m\). Use \(Y_s=(X_s+(T-s)V_s,V_s)\) in the forward convention. Set
\[
  J_n=d_K(Y_{s_{n+1}},Y_{s_n})/\rho_n,\qquad
  D_n=d_K(Y_T,Y_{s_n})/\rho_n .
\]
Choose \(0<p<\min(1,\sigma/2)\). PKE29 (2) implies \(\mathbb E[J_n^{2p}\mid\mathcal F_{s_n}]\le C\). Consequently almost surely
\[
     \limsup_{N\to\infty}N^{-1}\sum_{n<N}J_n^p\le C,\qquad
     J_n^p/n\longrightarrow0 .
\]
For the first statement subtract the conditional means. The martingale differences divided by \(n+1\) have a summable sequence of second moments, so their martingale partial sums converge, and summation by parts gives convergence to zero of their arithmetic means. The second follows by Markov's inequality with the uniform \(2p\)-moment and Borel–Cantelli.

There is almost surely no velocity jump at deterministic \(T\), by the time-absolutely-continuous jump compensator (first truncate marks away from zero). Thus \(Y_{s_n}\to Y_T\) at this endpoint. By the metric triangle inequality and subadditivity of the \(p\)-power,
\[
        D_n^p\le\sum_{j\ge0}L^{-pj}J_{n+j}^p .
\]
Averaging gives \(\limsup_N N^{-1}\sum_{n<N}D_n^p\le C'\) almost surely. In detail, the terms with \(n+j<N\) cost at most \((1-L^{-p})^{-1}N^{-1}\sum_{m<N}J_m^p\). The rest is bounded by a constant times \(N^{-1}\sum_{m\ge N}L^{-p(m-N)}J_m^p\), which tends to zero since \(\sup_{m\ge N}J_m^p/m\to0\) and \(N^{-1}\sum_{m\ge N} mL^{-p(m-N)}\) is bounded. Hence the upper frequency of \(D_n>A\) is almost surely at most \(C'A^{-p}\), for every integer \(A\).

## Measurable holes transfer from the forecast to the endpoint

At scale \(\rho_n\) set \(B_n=1\) if there is a ball of radius \(\eta\rho_n/2\), avoiding \(F\), with center within \((A+2)\rho_n\) of the observed forecast \(Y_{s_n}\). One may test a countable dense family of relative centers, with room because the endpoint hole below has twice that radius. On \(\{Y_T\in F\}\), VHC29 (1) shows that for each fixed \(A\) only finitely many of the \(B_n\)'s can equal one, almost surely. A radius-\(\eta\rho_n\) hole in \(B_K(Y_T,\rho_n)\) implies \(B_n=1\) whenever \(D_n\le A\). Therefore the upper frequency of terminal holes, along this lattice, is at most \(C'A^{-p}\) on \(\{Y_T\in F\}\). Intersect the probability-one conclusions for all integer \(A\) and let \(A\to\infty\). No distributional estimate conditional on the terminal event was used for \(D_n\).

Run the same argument for the finitely many starting radii making up the \(m\) dyadic residue classes, each chosen small enough that its whole physical starting interval is available. Their union includes every sufficiently small dyadic radius. A countable choice of positive rational \(\eta\)'s suffices for all real \(\eta>0\) by monotonicity. For arbitrary Borel \(S\), take compact subsets \(F_j\subset S\) whose union has full \(\mu\)-measure in \(S\), by inner regularity. A hole avoiding \(S\) also avoids each \(F_j\), proving the stated claim at almost every point of \(S\). The conclusion depends only on \(\mu\), even though the proof used each true prehistory.

For clarity, the local Assouad assertion means that the least power bounding the number of radius-\(r\) balls needed to cover the intersection with every radius-\(R\) ball at arbitrary smaller scales \(0<r<R\) is \(D\) on every such local piece. The upper bound follows by covering the product of velocity and spatial balls in \(d_K\). For its lower bound choose arbitrarily large integers \(K\) and an accuracy \(\eta\) equal to a small fixed multiple of \(1/K\). At a typical \(z\) there are arbitrarily small \(R\) at which there is no \(\eta R\) hole. Within \(B_K(z,R/2)\) choose a grid of at least \(c K^D\) points separated at \(4R/K\), using velocity spacing of order \(R/K\) and spatial spacing of order \((R/K)^{1+\sigma}\). Every grid point is within \(\eta R\) of \(S\), by the absence of holes and the margin to the boundary of the larger ball. The resulting \(S\)-points remain separated at more than \(2R/K\). Consequently no power smaller than \(D\) bounds the required covering number, even inside any preassigned neighborhood of \(z\). This does not raise the Hausdorff or packing dimension to \(D\); those dimensions use different covering scale quantifiers.

Inputs: PKE29 v1 f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525, VHC29 v1 ee188c4ce88c7f67135d571cb422f523c6c2907d.
