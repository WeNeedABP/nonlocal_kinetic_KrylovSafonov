# Rotation of the kinetic noise forces a time-averaged phase dimension

**RIC29 v1, 18 November 2026.** Use the actual kinetic laws, free-phase pair \(Z=(e\cdot(X-tV),e\cdot V)\), and normalized ordinary-time occupation \(\bar\Gamma=\Gamma/(t_1-t_0)\) of [SFD29](root_fixed_free_phase_packing_dimension_obstruction.md). Write \(B=e\cdot V\). Let \(\beta\in(0,\min(1,\sigma))\) be the structural exponent of the signed-power velocity potential [SVP29, (2)–(3)](geometry_signed_power_front_occupation_and_fourier.md), taken for the difference of two conditionally independent true continuations. In particular \(\beta>(\sigma-1)_+\) at every fixed tuple. Define
\[
     d_\beta=\frac{\sigma}{1+\sigma}\left(\frac12+\beta\right).
\]
Every deterministic Borel set of packing dimension \(<\max(\beta,d_\beta)\) has zero ordinary-time mass for this pair. This strictly improves the contrast-independent dimension floor to at least \(\sigma(1/2+(\sigma-1)_+)/(1+\sigma)\), and at every fixed contrast the strict positive gain in \(\beta\) is available. In dimension \(d>1\) the argument applies to every scalar projected pair. These conclusions constrain a common carrier through ordinary time.

Here is a tube estimate with explicit dependence on its covering number. For a bounded nonempty compact \(K\subset\mathbb R^2\), \(N=N(K,\delta)\) its number of Euclidean radius-\(\delta\) covering balls, put
\[
 a=\delta^{\sigma/(1+\sigma)},\qquad J=7+1/\sigma+3/\beta .
\]
Then, on every fixed positive physical-time strip,
\[
 \bar\Gamma(K_\delta)
       \le C\left[a^{\beta/3}+(N^2a^{1+2\beta})^{1/J}\right].       \tag{1}
\]
In particular a set of upper box dimension strictly below \(d_\beta\) has power decay of its tube occupation. At the critical index it is enough that \(\liminf_{\delta\to0} \delta^{d_\beta}N(K,\delta)=0\) to exclude exact mass. The constant depends on the strip and tuple. The proof uses a genuine conditional square-mass bound on velocity cells and the fact that their physical slopes rotate.

## True short-time pairs with a common history

Set \(r=\delta^{1/(1+\sigma)}\), so \(a=\delta/r\). For small \(\delta\) partition the time strip into equal deterministic cells of length \(\ell\in[r^\sigma/2,r^\sigma]\). At any cell's left endpoint \(\tau\), take a conditional distribution of the whole actual future path given its canonical past. Two independent copies of this conditional distribution have a joint law in which the relative velocity has zero symmetric drift, no continuous martingale part, and predictable even scalar multiplier between two positive structural bounds. Indeed pass to the canonical path law by predictable projection of the original compensator, which retains both stable bounds and evenness. After a regular conditional law of the future, the marginal martingale equations persist for a countable determining core. Independence of the two futures conditional on the shared past preserves the marginal martingales in the product future filtration. Absolutely continuous time compensators exclude simultaneous jumps; the relative scalar multiplier is the sum of the projected rows, with the second reflected. This construction does not presume uniqueness or a Markov property. Equivalently all inequalities below can be integrated first over the common canonical past.

Use the uniform signed-power estimate SVP29 on the normalized cell with relative velocity divided by \(\ell^{1/\sigma}\). It holds also from coincident initial velocities. For \(s>0\),
\[
 \frac1{\ell}\int_\tau^{\tau+\ell}
   E\left[\Pr\bigl(|B^1_t-B^2_t|\le sr\mid\mathcal F_\tau\bigr)\right]dt
       \le C s^\beta.                                               \tag{2}
\]
For a single true continuation the conditional maximal velocity tail on the cell, and \(X'=V\), show that
\[
  \Pr(|e\cdot X_t-F_{\tau,t}|>L\delta\mid\mathcal F_\tau)
       \le C L^{-\sigma},\qquad
  F_{\tau,t}=e\cdot(X_\tau+(t-\tau)V_\tau),\quad L\ge1 .           \tag{3}
\]
Both endpoints in (2) use the same \(t\). The shared forecast in (3) is known at the cell start for that specified physical time.

## Counting separated pairs observed at a common physical slope

Let \(m=\bar\Gamma(K_\delta)>0\). Cover \(K\) by \(N\) balls, and assign each \(Z_t\in K_\delta\) to the first center \(z_i=(a_i,v_i)\) within \(2\delta\) (increase the constant if using open neighborhoods). At time \(t\) in its cell and given its history at \(\tau\), write \(w_i\) for the conditional mass assigned to \(i\) and satisfying \(|e\cdot X_t-F_{\tau,t}|\le L\delta\). Use normalized joint integration over physical \(t\) and the histories at the corresponding cell start; its total mass is one. Put \(w=\sum_iw_i\). By (3), choosing \(L=C_0m^{-1/\sigma}\) gives \(\int w\ge 3m/4\), hence the set on which \(w\ge m/2\) has joint measure at least \(m/4\).

Let \(S=\sum_i w_i^2\). Via the conditionally independent copies, \(S\) is the probability of a common assigned center and both clipping events. It is bounded above by the probability that the true velocities differ by at most \(4\delta\). Therefore (2) gives
\[
           \int S\le C a^\beta .                                   \tag{4}
\]
Set \(\eta=c_0m^{3/\beta}\). If \(a>\eta/4\), the first term in (1) already suffices. Otherwise, for the close-center pair mass
\[
 P_{\rm near}=\sum_{|v_i-v_j|\le\eta r} w_iw_j
\]
equation (2) gives \(\int P_{\rm near}\le C(\eta+4a)^\beta\le C'\eta^\beta\). With \(c_0\) small enough, the set \(P_{\rm near}>m^2/8\) has measure \(<m/16\). By (4), \(S>C_1a^\beta/m\) also has measure \(<m/16\) with \(C_1\) large. The remaining good base/time pairs with \(w\ge m/2\) have joint measure at least \(m/8\).

Write \(P_t(a,v)=a+t v\). If \(w_i>0\), then
\(\left|P_tz_i-F_{\tau,t}\right|\le C(L+1)\delta\), because \(P_t Z_t=e\cdot X_t\). Let \(A(t)\) count the ordered center pairs for which \(|v_i-v_j|>\eta r\) and \(|P_t(z_i-z_j)|\le C'(L+1)\delta\). For every good base/time pair, Cauchy–Schwarz over the deterministic index pairs yields
\[
 \frac{m^2}{8}\le\sum_{\rm far}w_iw_j
 \le \sqrt{A(t)}\,\left(\sum_{i,j}w_i^2w_j^2\right)^{1/2}
 =\sqrt{A(t)}\,S .
\]
In particular \(A(t)\ge c m^6 a^{-2\beta}\) on such histories. Integrating in histories and normalized physical time supplies the lower bound \(c m^7 a^{-2\beta}\) on \(\int A(t)\,dt/(t_1-t_0)\).

For each fixed ordered pair counted in \(A\), its range of physical times has Lebesgue length \(\le C(L+1)\delta/(\eta r)\): the projection difference is exactly affine in \(t\) with slope \(v_i-v_j\). Thus
\[
     c m^7 a^{-2\beta}\le C N^2 (L+1)a/\eta
                         \le C' N^2 m^{-1/\sigma-3/\beta} a .
\]
This proves the second term in (1). For larger \(\delta\) use \(m\le1\) and enlarge \(C\).

## Dimensions and the role of the full target

For a compact \(K\) of upper box dimension \(<d_\beta\), use \(N(K,\delta)\le M\delta^{-d_0}\) with \(d_0<d_\beta\), so \(N^2a^{1+2\beta}\to0\) at a power rate. The countable-cover characterization of packing dimension gives null mass for every Borel set of packing dimension \(<d_\beta\). Separately SVP29 applied to the original scalar velocity shifted by an arbitrary constant gives \(\bar\Gamma\{|B-c|\le b\}\le C b^\beta\). Covering a common planar set by Euclidean balls gives zero mass if its Hausdorff dimension is \(<\beta\). Together these yield the claimed maximum. For \(\sigma>1\), even substituting just \(\beta=\sigma-1\) gives a floor larger than \(\sigma-1\), since their difference is \((1-\sigma/2)/(1+\sigma)>0\). For \(\sigma\le1\) the fixed-tuple gain over SFD29 is strictly positive. Nothing in (1) supplies an overlap of two differently colored laws of large dimension.
