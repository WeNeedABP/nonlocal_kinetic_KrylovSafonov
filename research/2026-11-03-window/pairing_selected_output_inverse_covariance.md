# Selected-output covariance and inverse-eigenvalue moments

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new quantitative refinement of NPF; independent audit requested.
Root proposed the selected-output argument and its explicit mass exponent.
The correlated minimum-eigenvector step below is new here and was separately
reconstructed by Communication before this writeup.

The conclusion uses actual conditional stable characteristics, not merely
unconditional projection concentration. It does not yet supply a favorable
EWR current sign or arbitrary Borel graph exclusion.

## NPE1. Exact setup and selected-output theorem

Use NPF's original conservative law, positive independent spatial
observation \(Q=X_T+N_\ell\), and bounded-score density
\(|\nabla k|\le A k\). Let \(W\) be either:

1. the original \(V_T\), with \(E|V_T|^2<\infty\); or
2. a bounded vector readout \(F_R(V_T)\) equal to \(V_T\) on
   \(\{|V_T|\le R\}\), with its actual tail paid below.

Write
\[
 \rho(y)=E k_\ell(y-X_T),\quad
 m(y)=E[W\mid Q=y],\quad
 \Sigma(y)=\operatorname{Cov}(W\mid Q=y),\quad
 \zeta(y)=\lambda_{\min}\Sigma(y).                  \tag{NPE1}
\]
The finite covariance matrices are continuous; bounded kernels and
their relative first derivatives justify the moment formulas in both
cases above. No lower bound for \(\rho\) is assumed.

Fix a Borel output set \(E\subset\mathbb R^d\), and put
\[
 \mathfrak m=P(Q\in E)>0,\qquad
 \eta_E=\int_E\rho(y)\zeta(y)\,dy.                   \tag{NPE2}
\]
In case 2 require
\[
 P(|V_T|>R)\le\mathfrak m/8.                        \tag{NPE3}
\]
Case 1 has no tail loss.

Let \(\beta>0\) be the structural scalar concentration exponent after
the bounded BGS matrix transformation, and define
\[
 p_*=\frac2\beta+\frac{2}{\sigma(1+\sigma)},\qquad
 a_*=\frac2{1+\sigma}.                              \tag{NPE4}
\]
For all sufficiently small observation scales, with
\(c_*\ell^{\sigma/(1+\sigma)}\le T\), one has
\[
 \boxed{\quad
 \eta_E\ge c\,\mathfrak m^{\,1+p_*}\ell^{a_*}.
 \quad}                                           \tag{NPE5}
\]
The constants are structural, including the observation score bound.
They are independent of the Borel geometry of \(E\), of the readout
amplitude, and of its allowed clipping radius.

This controls the SMALLEST posterior eigenvalue integrated over the
selected outputs. It is stronger than applying NPF separately to a
fixed set of directions and then taking the minimum.

## NPE2. Posterior matrix comparison and a measurable eigenvector

The likelihood ratio of the posterior at \(y\) to the posterior at
\(z\) is between
\(\exp(-2A|y-z|/\ell)\) and \(\exp(2A|y-z|/\ell)\).
For every fixed vector \(e\), minimize the posterior quadratic
deviation over its center. This proves the Loewner inequalities
\[
 \Sigma(y)\preceq
       e^{2A|y-z|/\ell}\Sigma(z),\qquad
 \Sigma(z)\preceq
       e^{2A|y-z|/\ell}\Sigma(y).                   \tag{NPE6}
\]
They hold even for singular covariances.

For any symmetric nonnegative matrix \(S\), choose a unit eigenvector
\(e_{\min}(S)\) for its smallest eigenvalue by a Borel rule.
One explicit construction takes the limit
\[
 P_{\min}(S)
   =\lim_{n\to\infty}\exp[-n(S-\lambda_{\min}(S)I)]
\]
and normalizes the first nonzero column of this orthogonal projector.
There is always such a column. This gives a Borel selection, including
eigenvalue multiplicities.

Let \(\delta>0\), \(S_0=T-\delta\), enlarge the initial filtration by the
independent observation noise, and use the same predictable focal
center as NPF:
\[
 C=X_{S_0}+\delta V_{S_0}+N_\ell.
\]
Set
\[
 e_C=e_{\min}(\Sigma(C)).
\]
This direction is measurable from the enlarged left history.
On \(\{|Q-C|\le\ell\}\), NPE6 gives
\[
 e_C^T\Sigma(Q)e_C
 \le e^{2A}\zeta(C)
 \le e^{4A}\zeta(Q).                                \tag{NPE7}
\]

## NPE3. The correlated direction is paid by a pointwise matrix inequality

The direction \(e_C\) can be correlated with the terminal residual
\[
 R_Q=W-m(Q).
\]
It is therefore invalid simply to replace
\(E[|e_C\cdot R_Q|^2\mid Q]\) by
\(e_C^T\Sigma(Q)e_C\). The following pointwise argument is the
required payment.

Let \(\Sigma(Q)^+\) be the Moore--Penrose inverse and define
\[
 \mathcal H=R_Q^T\Sigma(Q)^+R_Q.
\]
Conditionally on \(Q\), the residual belongs to
\(\operatorname{Range}\Sigma(Q)\) almost surely. Indeed the
conditional squared norm of its projection onto the orthogonal
kernel is the trace of that projection times \(\Sigma(Q)\), hence
zero. Consequently, on ONE full-probability event, for EVERY vector
\(e\),
\[
 |e\cdot R_Q|^2
 \le(e^T\Sigma(Q)e)\mathcal H.                      \tag{NPE8}
\]
This is Cauchy--Schwarz after applying the square root and its
pseudoinverse; it does not require \(e\) to be independent.

Also
\[
 E[\mathcal H\mid Q]=\operatorname{rank}\Sigma(Q)\le d.
\]
Therefore, using NPE7 only on its stated near-center event,
\[
 \begin{split}
 &P\{Q\in E,\ |Q-C|\le\ell,\
                      |e_C\cdot R_Q|>\epsilon\}\\
 &\qquad\le
 e^{4A}\epsilon^{-2}
       E[1_E(Q)\zeta(Q)\mathcal H]
 \le d e^{4A}\eta_E/\epsilon^2.                    \tag{NPE9}
 \end{split}
\]
The factor \(\zeta(Q)1_E(Q)\) is output-measurable, so the last
conditional expectation is exact. This is the step that permits
a minimum-eigenvalue assertion rather than only fixed-direction
covariance bounds.

## NPE4. The selected graph and all probability losses

Choose
\[
 M=M_0\mathfrak m^{-1/\sigma},\qquad
 c_0=c_{00}\mathfrak m^{1/(1+\sigma)},\qquad
 \delta=c_0\ell^{\sigma/(1+\sigma)},\qquad
 a=a_0\mathfrak m^{1/\beta},\qquad
 \epsilon=a\delta^{1/\sigma}.                      \tag{NPE10}
\]
Here \(M_0\) is chosen large, then \(c_{00}\) small, and then
\(a_0\) small, all using only structural data.

The original conditional maximal estimate gives
\[
 P(|V_T-V_{S_0}|>M\delta^{1/\sigma})
       \le C M_0^{-\sigma}\mathfrak m
       \le\mathfrak m/16,
\]
and
\[
 P(|Q-C|>\ell)
       \le C c_{00}^{1+\sigma}\mathfrak m
       \le\mathfrak m/16.                          \tag{NPE11}
\]
For \(c_{00}\) sufficiently small and \(\ell\le1\), also
\(\delta\le1/8\). The time availability follows from the fixed
scale premise because \(\mathfrak m\le1\).

On the left-history event
\(\{\zeta(C)\le e^{2A}\epsilon^2\}\), NPE6 and NPF6 imply
\[
 \sup_{y\in B(C,\ell)}
       |\nabla[e_C\cdot m(y)]|
       \le A e^{2A}\epsilon/\ell .
\]
Project onto that ball, exactly as in NPF, to make a global scalar
Lipschitz extension. Form the full terminal graph by placing this
scalar component in direction \(e_C\) and freezing the transverse
components at \((I-e_C\otimes e_C)V_{S_0}\). Outside the stated
left-history event use a constant parallel component.

The resulting graph is fixed by the enlarged left history,
jointly measurable, and has the deterministic slope bound
\(L_*=A e^{2A}\epsilon/\ell\). Its BGS matrix satisfies
\(\|A_T-I\|\le C\delta L_*\). The transverse residual cost is paid
because
\[
 M c_0^{1+1/\sigma}
 =M_0c_{00}^{1+1/\sigma}
\]
is independent of \(\mathfrak m\). Also
\(\delta L_*\le C a_0 c_{00}^{1+1/\sigma}\).
Thus the same choices as NPF ensure
\(|e_C\cdot Z_T|\le3\epsilon\) on the following actual event:
\[
 \begin{split}
 \mathcal A_E=\{&
 Q\in E,\ |Q-C|\le\ell,\
 |V_T-V_{S_0}|\le M\delta^{1/\sigma},\\
 &\zeta(Q)\le\epsilon^2,\
 |e_C\cdot[W-m(Q)]|\le\epsilon,\
 |V_T|\le R\}.
 \end{split}                                      \tag{NPE12}
\]
The final clipping condition is omitted in case 1.
Near-center comparison ensures the required left-history
small-eigenvalue event whenever \(\zeta(Q)\le\epsilon^2\).

Conditional scalar PTC applies to the direction \(e_C\), because
it is known initially and the constants are uniform in every unit
direction. It gives
\[
 P(\mathcal A_E)\le C(3a)^\beta
       \le\mathfrak m/4                           \tag{NPE13}
\]
after the fixed choice of \(a_0\).

Conversely, NPE3, NPE9, NPE11 and Markov's inequality for
\(\zeta(Q)1_E(Q)\) give
\[
 P(\mathcal A_E)
 \ge \tfrac34\mathfrak m
        -(1+d e^{4A})\eta_E/\epsilon^2.             \tag{NPE14}
\]
No regularity or initial measurability of \(E\) is needed: it is
used only in the final ordinary probability ledger. The chosen
graph never tests membership in \(E\).

Combining NPE13--14 yields
\[
 \eta_E\ge c\mathfrak m\epsilon^2
 =c\mathfrak m^{1+2/\beta+2/[\sigma(1+\sigma)]}
                  \ell^{2/(1+\sigma)},
\]
which is NPE5.

## NPE5. Global inverse moments for the finite-second-moment law

Assume \(W=V_T\) with \(E|V_T|^2<\infty\), so no clipping-tail
threshold restricts the output sets. Apply NPE5 to
\[
 E_u=\{y:\zeta(y)\le u\ell^{a_*}\},\qquad
 \mathfrak m_u=P(Q\in E_u).
\]
Its upper bound
\(\eta_{E_u}\le u\ell^{a_*}\mathfrak m_u\) gives
\[
 P\{\lambda_{\min}\Sigma(Q)\le u\ell^{a_*}\}
       \le C u^{1/p_*},\qquad 0<u\le1.             \tag{NPE15}
\]
In particular the posterior covariance is positive definite for
almost every output; the proof did not presume this.

For every \(0<q<1/p_*\), layer cake now gives
\[
 \boxed{\quad
 \int\rho(y)[\lambda_{\min}\Sigma(y)]^{-q}\,dy
       \le C_q\ell^{-2q/(1+\sigma)}.
 \quad}                                           \tag{NPE16}
\]
For example the dimensionless integral over levels \(0<u<1\)
is bounded by
\(Cq\int_0^1u^{1/p_*-q-1}\,du\), which is finite exactly in the
stated range. Nothing is inferred at the endpoint \(q=1/p_*\).

For a FIXED bounded clipped readout with tail
\(\tau_R=P(|V_T|>R)\), the same reasoning only supplies
\[
 P\{\zeta(Q)\le u\ell^{a_*}\}
       \le 8\tau_R+C u^{1/p_*}.                   \tag{NPE17}
\]
One cannot integrate away that constant tail floor to claim a
uniform negative moment for the fixed clipped posterior.
This limitation matters in a full stable law with infinite
ordinary second moment.

## NPE6. A pointwise density-weighted covariance floor

Still in the unbounded finite-second-moment case, fix any output
\(y\) and apply NPE5 to \(E=B(y,\ell)\).
The observed density itself has
\(|\nabla\rho|\le(A/\ell)\rho\), so its mass satisfies
\[
 c_{d,A}\ell^d\rho(y)\le
 \mathfrak m_y\le C_{d,A}\ell^d\rho(y).
\]
By NPE6,
\[
 \eta_E\le e^{2A}\mathfrak m_y\zeta(y).
\]
Thus
\[
 \boxed{\quad
 \Sigma(y)\ge
 c[\ell^d\rho(y)]^{p_*}
       \ell^{2/(1+\sigma)}I_d
 \quad\text{for every }y. \quad}                   \tag{NPE18}
\]
The density factor is essential. This is not NVC's stronger
unweighted pointwise lower floor. A clipped analogue requires
the additional local mass condition
\(\mathfrak m_y\ge8\tau_R\).

The inverse-moment estimate NPE16 is a separate global consequence
of selected-output control. It is not obtained by integrating
NPE18 and silently assuming an integrable negative density power.

## NPE7. Bounded-jump conditional renewal

For the inherited bounded-jump/small-floor law, the actual velocity
increment after any starting history has a finite conditional
second moment. The conditional version of NPE5 may therefore be
applied WITHOUT clipping to that increment.

More precisely, let \(S\) be an actual bounded stopping history,
let \([S,S+h]\) be available, and put
\(\ell=h^{1+1/\sigma}\). Observe
\(Q_h=X_{S+h}+N_\ell\) with fresh independent noise, and define
\[
 \Sigma_{S,h}(y)=
 \operatorname{Cov}(V_{S+h}-V_S
                  \mid Q_h=y,\mathcal F_S).
\]
For all sufficiently small \(h\), depending on the fixed retained
small-mark floor, the actual conditional law gives
\[
 E\!\left[
    [\lambda_{\min}\Sigma_{S,h}(Q_h)]^{-q}
         \,\middle|\,\mathcal F_S\right]
       \le C_q h^{-2q/\sigma},
 \qquad 0<q<1/p_* .                                \tag{NPE19}
\]
The conditional second moment follows from the bounded jump
quadratic characteristic; no bound on the incoming \(V_S\) is
needed after subtracting it.

To check the random history carefully, first disintegrate its
actual future law. The selected output mass \(\mathfrak m\),
posterior matrices and the \(\mathfrak m\)-dependent parameters
in NPE10 are then known at that history. The internal fresh
interval is shorter than \(h\), and the auxiliary observation
noise can again be independently revealed at its left endpoint.
No actual future event is conditioned upon.

Small-floor PTC is supplied only after straightening, by SBG's
independent finite-tail completion of \(Z\). Its multiplicative
cost is bounded on these short intervals. Physical \(X,V\) and
every source POSTfuture remain unchanged.

## NPE8. What is new and what still does not follow

NPF provides all-order/all-dimension averaged matrix coercivity.
NPE strengthens it to arbitrary selected Borel outputs, the
minimum posterior eigenvalue, uniform negative moments in the
finite-second-moment case, and the density-weighted pointwise
bound. The conditional bounded-jump statement preserves actual
temporal renewal.

Inherited NVC has a stronger unweighted pointwise floor in its
one-dimensional, order-above-one weighted scope. The present
result does not improve that proper-class floor, but extends
different quantitative coercivity and inverse-moment information
to every dimension and order.

These statements do NOT make the fine-copy covariance uniformly
elliptic as \(\ell\downarrow0\). They do not control the difference
between two colors' observed coefficient matrices, identify an
old-chart nonlinear age current, or pay a favorable original EWR
current sign. SOC's warning against inferring communication from
averaged power coercivity alone remains intact.

The positive next interface is now precise: test whether the
actual conditional inverse-covariance moment NPE19 pays a named
source/current error in the existing same-field analysis. A
generic appeal to observed ellipticity, or to phase density,
would not complete that step.

## Exact supporting versions

- NPF, pairing_natural_scale_observed_covariance_floor.md,
  2f3fe17c8d1cc49384ed7af5d26b5012b341344f.
- BGS, pairing_burgers_straightening_graph_tubes.md,
  a935b84da29d86a1e3d7c55344cef92f1fe33aad.
- PTC, source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
- SBG, communication_small_floor_burgers_graph_tubes.md,
  0bd2280dd819daf034483a513641f8f91fe6c024, with its
  scope companion8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4
  and independent audit24ac6ea0a75ae8f2fcb5659db9c0fe6f941baaf3.
- NVC, natural_scale_weighted_covariance_coercivity.md,
  b64896b6faf6a2e5044ddf9d4c87f6c232829aae, read in full.

All source, stopping, conditioning and observation distinctions in
those sources remain in force. No original future was replaced
to obtain the posterior eigenvalue estimates.
