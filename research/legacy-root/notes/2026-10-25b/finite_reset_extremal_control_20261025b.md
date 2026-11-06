# Finite added velocity resets preserve the near-extremal energy interface

Date: 2026-10-25. Author: `/root/extremal_profiles`. Status: complete auxiliary argument, independent audit requested. This is a positive extension of `extremal_solution_occupation_overlap_20261025b.md` (ESO), not a proof of the missing projected overlap. It does not remove or freeze the original small jumps.

The finite-rate path likelihood mechanism is already used in the repository's N15/finite-rate focus arguments. The point here is the additional **solution-specific** estimate: a bounded solution close to its extremum retains small carré-du-champ energy under an added finite-rate reset, without assuming that the unbounded energy itself has an \(L^2\) path estimate.

## FRE1. Actual laws and finite-rate perturbations

Use ESO's actual backward comparison law \(P\), starting at a fixed later physical time, with kernel \(K\), source velocity bounded by \(R\) before a bounded stopping time \(\tau\leq T\), and bounded-test Dynkin formulas for \(f,f^2\). Include any approximation residual in
\[
 G_P f=b,\qquad |b|\leq\eta,\qquad 0\leq f\leq1.
 \tag{1}
\]
The bounded exterior values at an exit jump are included in this convention, exactly as in ESO. All statements below can first be made for an actual regularized process for which the stopped formulas hold.

Add a predictable nonnegative jump density \(j(r,z,w)\) in velocity, evaluated at the pre-jump state (and, if used, the pre-jump history), and write
\[
 Jf(r,z)=\int[f(r,x,v+w)-f(r,x,v)]j(r,z,w)\,dw.
\]
Assume before stopping
\[
 \int j(r,z,w)\,dw\leq J_0<\infty,
 \qquad 0\leq j(r,z,w)\leq A K(r,z,w)
 \tag{2}
\]
for fixed constants \(A,J_0\). Let \(Q\) be the corresponding law with jump kernel \(K+j\), the same free transport, and the same pathwise stopping rule. The new jumps can be interlaced at rate \(J_0\) with an existing actual process, so this is a finite-rate modification; for the repository's explicit actual approximants the construction is immediate. Alternatively the path likelihood below constructs it directly. The added kernel need not be increment-even. Thus \(Q\) is an auxiliary comparison law, not asserted to solve the original PDE with the same source.

Put \(a=j/K\), with value zero where \(j=0\). The likelihood up to \(r\wedge\tau\) is the usual point-process exponential
\[
 R_r=\exp\left\{\int_0^{r\wedge\tau}\!\int\log(1+a)\,\mathcal N(ds,dw)
                      -\int_0^{r\wedge\tau}\!\int j\,dw,ds\right\}.
 \tag{3}
\]
Here \(\mathcal N\) is the actual velocity-jump measure and the compensator under \(P\) is \(K\,dw\,ds\). The stopped predictable integrand uses \(1_{\{s\leq\tau\}}\), so the exit jump itself is included. Infinite activity causes no divergent expression: \(\log(1+a)\leq a\), \(\int aK=\int j\leq J_0\), and \(a^2K\leq A j\). Formula (3) can first be truncated and then defined by its integrable nonnegative jump sum. The compensator bounds give
\[
 \mathbb E_P R_r=1,\qquad
 \mathbb E_P R_r^2\leq e^{AJ_0T}=:C_L^2.
 \tag{4}
\]
One direct verification applies the jump product formula to \(R^2\): its drift is \(R_-^2\int a^2K\leq AJ_0R_-^2\), so localization and Grönwall give the second-moment bound. The resulting uniform integrability proves the mean-one assertion and the limit of finite truncations. Under \(R_TdP\), the jump compensator is \((1+a)K=K+j\). This is the claimed law \(Q\); the uncompensated finite change in jumps adds exactly \(J\) to the generator.

In particular every bounded nonnegative path random variable \(H\leq1\) satisfies
\[
 \mathbb E_Q H\leq C_L\sqrt{\mathbb E_P H}.
 \tag{5}
\]
This includes stopped endpoint gaps and their time slices. The estimate transfers bounded gaps, not automatically \(\int\Gamma f\), which need not have a second moment.

The needed Dynkin formulas under \(Q\) do follow from this likelihood construction. The jump covariation with \(R\) adds \(Jf\) to the drift, and \(|Jf|\leq J_0\). Hence the stopped \(f\) minus its \((b+Jf)\) drift is a bounded local martingale and therefore a true martingale. Localize its squared-test identity first; monotone convergence applies to the nonnegative \(\Gamma_Q f\) term, while the bounded endpoint and drift terms pass by bounded convergence. This supplies the \(Q\)-energy identity used below without an assumed second moment of the original energy.

## FRE2. Near-extremum preservation and the reset drift budget

Set
\[
 d=\varepsilon+\eta T,
 \qquad \delta=\min\{1,C_L\sqrt d\}.
 \tag{6}
\]
For a high start \(f_+\geq1-\varepsilon\), apply Dynkin under \(P\) and then (5) to obtain
\[
 \mathbb E_Q[1-f(Z_{r\wedge\tau})]\leq\delta,
 \qquad 0\leq r\leq T.
 \tag{7}
\]
For a low start \(f_-\leq\varepsilon\), the analogous bound is
\[
 \mathbb E_Q f(Z_{r\wedge\tau})\leq\delta.
 \tag{8}
\]
These assertions allow separate added kernels and separate reference processes for the two starts, provided their constants have common bounds.

For the high start, positivity of \(j\) and \(f\leq1\) imply pointwise
\[
 (Jf)^+\leq J_0(1-f).
 \tag{9}
\]
The stopped Dynkin identity under \(Q\), where \(G_Qf=b+Jf\), gives
\[
 \mathbb E_Q\int_0^\tau Jf\,dr
 =\mathbb E_Q f(Z_\tau)-f(Z_0)-\mathbb E_Q\int_0^\tau b\,dr.
\]
Consequently, using (7),
\[
 \mathbb E_Q\int_0^\tau|Jf|\,dr
 \leq 2J_0T\delta+\delta+\eta T.
 \tag{10}
\]
Indeed the positive part costs at most \(J_0T\delta\), and the negative part is at most that positive part plus \(f(Z_0)-\mathbb E_Qf(Z_\tau)+\eta T\leq\delta+\eta T\).

For the low start use instead \((Jf)^-\leq J_0f\) and the same Dynkin identity; its positive part is at most its negative part plus \(\mathbb E_Qf(Z_\tau)-f(Z_0)+\eta T\leq\delta+\eta T\). Thus (10) holds in both cases. This favorable sign uses **added nonnegative** jumps. It is not claimed for a general signed deletion of a jump component.

## FRE3. The carré-du-champ is small under the modified law

Let
\[
 \Gamma_Q f=\int|f(r,x,v+w)-f(r,x,v)|^2(K+j)(r,z,w)\,dw.
\]
The squared-test identity is
\[
 G_Q(f^2)=2f(b+Jf)+\Gamma_Qf.
\]
For the high start, \(f(Z_\tau)^2\leq1\) and \(1-f(Z_0)^2\leq2\varepsilon\) give
\[
 \mathbb E_Q\int_0^\tau\Gamma_Qf\,dr
 \leq2\varepsilon+4\eta T+2(2J_0T+1)\delta.
 \tag{11}
\]
For the low start, \(\mathbb E_Q f(Z_\tau)^2\leq\delta\), so
\[
 \mathbb E_Q\int_0^\tau\Gamma_Qf\,dr
 \leq4\eta T+(4J_0T+3)\delta.
 \tag{12}
\]
Both follow by inserting (10). Thus, for fixed \(A,J_0,T\), the modified-law energy still tends to zero as \(\varepsilon+\eta T\to0\). This deduction uses only bounded endpoint gaps, the reset sign, and Dynkin; it does not transfer the energy by an unsupported likelihood Hölder estimate.

Since \(K+j\geq K\), the fixed lower stable bound remains available for ESO3's fiber-mean comparison. Let \(\nu_+^Q,\nu_-^Q\) be the projected \((t,x)\) occupation measures of the two modified paths. Combining (7)–(12) with the unchanged ESO3–4 calculation yields
\[
 \|\nu_+^Q\wedge\nu_-^Q\|
 \leq C\big[\varepsilon+\eta T+(1+T+J_0T)\delta\big],
 \tag{13}
\]
where \(C\) depends on the common lower kernel bound, the stopped source velocity radius, and the receiving velocity ball. For any fixed finite reset parameters, a positive overlap lower bound for these **modified** laws would therefore also exclude simultaneous near-maximal and near-minimal starts as their gap tends to zero.

## FRE4. A concrete admissible reset and the remaining obligation

While \(|v|\leq R\), choose a receiving ball \(B_r\) and reset at rate \(\rho\) to its uniform distribution:
\[
 j(z,w)=\frac{\rho}{|B_r|}1_{\{v+w\in B_r\}}.
\]
Then \(J_0=\rho\), and \(j/K\leq\rho(R+r)^{d+\sigma}/(\lambda|B_r|)\). Thus (2) holds with structural constants for any chosen finite \(\rho\). At a reset the new velocity is independent of its old value, while the spatial position does not change. One may also use any bounded-density receiving distribution on the same ball, with the evident constant change.

The remaining problem is concrete: obtain a uniform positive projected occupation overlap for suitable nearby high/low starts after such finite added resets (possibly with a predictable bounded-rate reset choice), **while retaining the full original residual jumps**. Conditioning on no residual jumps above a vanishing cutoff incurs a rate diverging to infinity and does not provide that bound. Nor does a reset of velocity make two different positions equal. This note pays the solution-value and energy cost of finite added resets; it does not pay the missing spatial overlap.
