# Horizon localization and persistence of actual high-future-cost entries

**FPL29 v1, 18 November 2026.** This auxiliary result uses the frozen compact top-hat estimate DGF29 v1 `7929cdb233d9389f64ea34c7c0ef4e1f5275ca47`, reviewed in `a039d9d271359eae8567aa0bc54d94d05b719007`, on the same ordinary original conditional laws as JOC29 `b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab` and MCF `6089f1d8d659daccad4dc4132495015b6910bfac`. It also distinguishes constraints implied by a martingale budget from the native classifier structure.

Fix a positive-measure Lebesgue horizon set \(J\), cap \(M\), and \(h>0\). Assume \(I_h(T)=[T-2h,T-h]\) is in the specified compact elapsed-time strip and eligible JOC band for \(T\in J\), with its true postmark compact and uniform positive starting compact masses. Let \(K>0\) satisfy \(4K<\inf_{T\in J,\ t\in I_h(T)}L_T(t)\). Fix either of the two original colors, and write \(A^T_t\), \(N^T_t=E[A^T_{t_f}\mid\mathcal F_t]\), \(U^T_t=N^T_t-A^T_t\) as in JOC. The original nonnegative running cost satisfies
\[
 0\le dA^T_t\le L_0\,dt/(T-t),\qquad 0\le U^T_t,N^T_t\le H_M\le C M
\]
for structural constants on the declared prefix. Write
\[
 C_J=\sum_i\int_J E_i A^T_{t_f}\,dT,\qquad
 a=\gamma/\sigma\in(0,1),\qquad b=\gamma+a,
\]
with \(\gamma\) the exponent of the same compact top-hat theorem. Retain the original order of fixed-prefix and native approximations. Define separate true first entries
\[
 \tau^N_{i,T}=\inf\{s:N^T_s>K\},\qquad
 \tau^U_{i,T}=\inf\{s:U^T_s>K\},
\]
up to \(t_f(T)\), with the empty infimum \(+\infty\).

## Physical-time localization over actual horizons

The following bound holds for either choice \(\rho_{i,T}=\tau^N_{i,T}\) or \(\tau^U_{i,T}\), with the same choice made in each application. For every \(R\ge4h\),
\[
 \sum_i\int_J P_i(T-R<\rho_{i,T}<T-h)\,dT
 \ \ge\ c h^b\left[\,|J|-C C_J/(K R^b)\,\right]_+ .               \tag{1}
\]
One may also retain the weighted near-entry lower bound
\[
 \sum_i\int_J E_i[W_{T,h}(\rho_{i,T});
                         T-R<\rho_{i,T}<T-h]\,dT
 \ \ge\ h[\,c|J|-C C_J/(K R^b)\,]_+,                            \tag{2}
\]
where \(W_{T,h}(s)=(T-s)^{-\gamma}\int_{I_h(T)\cap(s,\infty)}(t-s)^{-a}dt\); set \(W=0\) for \(s\ge T-h\).

Indeed, before either first entry the ordinary left-limit future cost \(U^T_{t-}\) is at most \(K\). DGF's arbitrary-stopping result and the same JOC dyadic upper bound thus imply \(\sum_i E_i W_{T,h}(\rho_{i,T})\ge ch\) for each eligible \(T\). Right continuity gives \(N_{\tau^N}\ge K\), respectively \(U_{\tau^U}\ge K\), when finite. For every event \(E\) at the stopped record contained in \(\{\rho<\infty\}\), optional sampling yields
\[
 K P(E)\le
 \begin{cases}
 E[A^T_{t_f}\mathbf1_E],&\rho=\tau^N,\\
 E[(A^T_{t_f}-A^T_\rho)\mathbf1_E],&\rho=\tau^U .
 \end{cases}                                                       \tag{3}
\]
In particular the integrated total hitting mass is at most \(C_J/K\). If \(T-s\ge R\), then for \(t\in I_h(T)\) we have \(t-s\ge (T-s)/2\), giving \(W_{T,h}(s)\le C h R^{-b}\). In its entire range \(W_{T,h}(s)\le C h^{1-b}\) since \(a<1\). Subtract the actual far charge, then divide the remaining weighted mass by this maximum to get (2) and (1). These estimates do not identify the stopping times of distinct horizons. Joint measurability for the Lebesgue integral follows from MCF's Borel horizon and state costs on its common path population. Extend the terminal martingale constantly beyond \(t_f(T)\); its right limits along a deterministic countable dense time set give a jointly measurable version, càdlàg for each fixed horizon almost surely. First entries into the open half-line are determined by that same dense set, also when the hit occurs at the terminal boundary. Null versions for individual \(T\)'s disappear under Fubini.

For the true remaining-cost entry \(\rho=\tau^U\), (1) and (3) give the stronger localization to actual *future* running cost. Write \(E_{i,T}=\{T-R<\rho_{i,T}<T-h\}\). Then
\[
 \sum_i\int_J E_i\!\left[\mathbf1_{E_{i,T}}
                    \int_{\rho_{i,T}}^{t_f}dA^T_s\right]\,dT
 \ \ge\ c K h^b[\,|J|-C C_J/(K R^b)\,]_+.                         \tag{4}
\]
In particular \(R\) can be chosen of order \((C_J/(K|J|))^{1/b}\) with a sufficiently large constant, subject to \(R\ge4h\). This forces a nontrivial part of the charge onto actual late original paths whenever \(K\) is large on an eligible band.

## Persistence after entry into high remaining cost

Fix \(T,i\) and \(\rho=\tau^U_{i,T}\). For any event \(E\in\mathcal F_{\rho\wedge t_f}\) contained in \(\{\rho\le t_f\}\), define \(S_\ell=T-(T-\rho)e^{-\ell}\) there, for \(0\le\ell\le K/(2L_0)\). Off this event use the corresponding time from \(\rho\wedge t_f\), capped at \(t_f\). These are stopping times because the deterministic map is increasing and is at least its argument. On a finite entry the conditional remaining cost is bounded above by \(L_0\log((T-\rho)/(T-t_f))\), so \(S_\ell\le t_f\) throughout the indicated interval. Optional sampling and the pathwise rate bound yield
\[
 E[U^T_{S_\ell}\mathbf1_E]
 = E[(U^T_\rho-(A^T_{S_\ell}-A^T_\rho))\mathbf1_E]
 \ \ge\ (K-L_0\ell)P(E).
\]
Consequently, with \(S_*=S_{K/(2L_0)}\),
\[
 E\!\left[\mathbf1_E\int_\rho^{S_*}U^T_t\,\frac{dt}{T-t}\right]
   \ge\frac{3K^2}{8L_0}P(E),\qquad
 E\!\left[\mathbf1_E\int_\rho^{S_*}\mathbf1_{\{U^T_t\ge K/4\}}
                  \frac{dt}{T-t}\right]
   \ge\frac{K^2}{8L_0H_M}P(E).                                     \tag{5}
\]
For the second inequality, \(U^T_{S_\ell}\le H_M\) and its expectation on \(E\) is at least \(K P(E)/2\), so the probability on \(E\) above \(K/4\) is at least \(K P(E)/(4H_M)\). The pathwise logarithmic substitution and Tonelli prove (5). Apply this at the actual records \(E_{i,T}\) in (1) before horizon integration. Neither persistence statement requires that high values stay high on every trajectory, or that those paths remain inside the preparatory compact after the record.

## A concentrated first-entry law consistent with these martingale facts

Fix a structural stable kinetic path with constant symmetric row and bounded deterministic start. Its exterior jumps above a chosen radius form a Poisson clock of any prescribed positive rate, by varying that radius. Use the very same path and clock for every \(T\) in a fixed compact interval away from zero. Take \(K\) proportional to \(\log(1/h)\), \(p=h^b<1/2\), and any \(0<\delta\le h/4\). Choose the clock rate \(-\log(1-p)/\delta\). Define \(B_T\) as the occurrence of a clock jump in \((T-3h-\delta,T-3h]\). Its probability is \(p\). Give the path an adapted nonnegative running cost
\[
 dA^T_s=\mathbf1_{B_T}\mathbf1_{\{T-3h<s<t_f\}}\frac{ds}{T-s},
       \qquad t_f=T-3h e^{-2K}.
\]
The event is known when this charge starts; \(A^T_{t_f}=2K\mathbf1_{B_T}\). Before the first clock jump in the window its conditional probability is at most \(p\), and at that first jump \(N^T\) becomes \(2K\) and stays there. Thus both true first entries into \(N^T>K\) and \(U^T>K\) are that actual first jump, or infinity if the window is empty. They have no fixed positive-time atom. After entry, \(U^T\) stays high until the running cost has spent a logarithmic time of order \(K\).

Every finite entry has \(3h\le T-\rho\le3h+\delta\), hence \(W_{T,h}(\rho)\asymp h^{1-b}\). It follows that \(E W_{T,h}(\rho)\asymp h\) for every \(T\), while \(\int_J E A^T_{t_f}\,dT=2K h^b|J|\) and the entry window can be arbitrarily thinner than \(h\). The underlying filtration and true physical jumps are shared across the whole continuum of horizons. This example tests the implications of horizon averaging, bounded logarithmic running rate and martingale persistence. Its deliberately chosen history cost does not have MCF1's prescribed spatial classifier and displacement form. It provides no native counterexample. Quantitatively excluding (2), (4) or (5) for that particular cost still requires input about the actual classifier or its original path history beyond these martingale facts.
