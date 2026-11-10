# Relative colored moments retain common spatial commutators

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **RCM**. Status: auxiliary bounds and exact relative ledger;
audit requested. No microscopic spatial trace or target resolution is claimed.

This checks whether the native colored moment errors can remove the common
transport term left in SCF16. The total centered stress has an exact source
cancellation. The relative colored stress has additional terms, displayed
below. The calculation never differentiates an original measurable row.

## 1. Same cohort and a native moment estimate

Use SRC/SCF's actual seeded source cohort \(\nu_{h,i}\), with one fixed
fast Student weight \(g(v)=c\langle v\rangle^{-M}\), actual constant
reset rate \(a>0\), and even receiver \(\eta\). The physical time
interval is fixed. Write \(m_i\) for the original spatial marginals and
\(n_i=\pi_x\nu_{h,i}\). Its exact phase equation is
\[
 (\partial_t-\mathcal A^*)\nu_{h,i}
            =(m_i\otimes\eta-\nu_{h,i})/h,
 \qquad \mathcal A=v\cdot\nabla_x+L_{\rm res}
                       +a(P_\eta-\operatorname{Id}).
 \tag{RCM1}
\]
The source uses the post-reset receiver, not the incoming velocity.
Set \(n=n_0+n_1\), \(\beta=dn_1/dn\), and let
\[
 \delta_h=\int_0^T\int\beta(1-\beta)\,dn\,dt.
\]
SCF's native input gives \(\delta_h\le C h^{-1/2}\sqrt\alpha\).
For any measurable scalar, vector, or tensor observable \(\Phi(t,x,v)\),
put
\[
 A_\Phi=\int\Phi\,d\nu_h,\quad
 e_\Phi=A_{\Phi,1}-\beta A_\Phi.
\]
These are spatial measures at each time. For every \(p>1\),
\[
 \int_0^T\|e_\Phi\|_{\rm TV}dt
 \le C_p\delta_h^{1-1/p}
       \left(\int_0^T\int|\Phi|^p\,d\nu_hdt\right)^{1/p}.
 \tag{RCM2}
\]
To prove it, write the measure as the conditional expectation of
\((I-\beta(X))\Phi\), apply Hölder on the tagged phase/time measure,
and use
\(E[|I-\beta|^{p/(p-1)}\mid X]\le2\beta(1-\beta)\).
No derivative of \(\beta\) is assigned.

The actual source representation in (RCM1) and FGT's product-start moment
bound also give the useful improvement
\[
 \sup_{0<h\le1}\sup_{t\le T}\int\langle v\rangle^P d\nu_h(t)
       \le C_{P,T},\qquad 0\le P\le M.
 \tag{RCM3}
\]
Indeed the cohort is the positive mixture of its initial product birth,
with weight \(e^{-t/h}\), and product births \(m(s)\otimes\eta\)
with weights \(h^{-1}e^{-(t-s)/h}ds\). Each descendant has the same
uniform product-start bound \(C_Pe^{C(t-s)}\); the weights sum to one.
This argument does not presume that the count weight is independent of
velocity. In particular, for \(\Phi=v^{\otimes k}\), \(k<M\),
RCM2 applies with any \(1<p\le M/k\) and a moment constant independent
of \(h\).

## 2. The full quadratic-generator moment is also integrable

Take \(M>d+4\), so the FGT Foster estimate with
\(W_4=\langle v\rangle^4\) is available. Set \(m=d+\sigma\).
The full residual drift and quadratic rate imply
\[
 |L_{\rm res}(v\otimes v)|
 \le C\langle v\rangle^{M-m+2}.
 \tag{RCM4}
\]
This retains both \(v\otimes b_{\rm res}+b_{\rm res}\otimes v\)
and the full large-mark quadratic contribution. It follows from RLB's
full drift bound and FGT's full quadratic-rate bound, not from evenness
of the transformed row.

Applying the localized source equation to \(W_4\), using
\(\mathcal A W_4\le C-c\langle v\rangle^{M-m+4}\), and discarding
only nonnegative terminal/loss terms gives
\[
 \int_0^T\int\langle v\rangle^{M-m+4}d\nu_hdt
       \le C_T(1+h^{-1}).
 \tag{RCM5}
\]
The source term is \(h^{-1}T\int W_4\eta\); the initial product
fourth moment is fixed. The standard stopped Dynkin/Fatou passage is the
one in FGT. Thus, with
\[
 p_2=\frac{M-m+4}{M-m+2}>1,
\]
RCM2 applies even to the measurable coefficient-dependent observable
\(\Phi=L_{\rm res}(v\otimes v)\), and gives
\[
 \int\|e_\Phi\|_{\rm TV}dt
       \le C\delta_h^{1-1/p_2}(1+h^{-1})^{1/p_2}.
 \tag{RCM6}
\]
The full residual first-moment production has the same type of bound.
These are estimates of observables; the rough function \(L_{\rm res}
(v\otimes v)\) is never itself placed in a generator domain.

For every fixed finite spatial derivative order \(k\), convolution with
the SCF Student copy consequently pays
\[
 \int\|D^kK_r e_\Phi\|_1dt
       \le C_k r^{-k}\int\|e_\Phi\|_{\rm TV}dt.
 \tag{RCM7}
\]
On SCF's slow-age diagonal, the powers of \(h^{-1}\) are logarithmic.
A sufficiently small fixed power \(r=\alpha^b\) therefore pays any
specified finite list of these native colored errors. This statement does
not extend to the common terms isolated next.

## 3. Copying a relative moment leaves a separate common term

Let \(q_i=K_rn_i\), \(q=q_0+q_1\), \(u=q_1/q\), and write
\(A_\Phi=a_\Phi(x)n(dx)\) using conditional expectation. The exact
copied relative moment is
\[
\begin{split}
 K_rA_{\Phi,1}(y)-u(y)K_rA_\Phi(y)
   ={}&K_re_\Phi(y)\\
    &+\int k_r(y-x)[\beta(x)-u(y)]a_\Phi(x)n(dx).
\end{split}
 \tag{RCM8}
\]
The second term is \(q(y)\operatorname{Cov}(\beta(X),a_\Phi(X)
\mid O=y)\) under this very copy. It does not vanish because the first
term is native-small. Centering \(\Phi\) by a fixed equilibrium moment
subtracts a constant from \(a_\Phi\), and leaves this covariance
unchanged.

This distinction is algebraically necessary. For a static prior with
\(I=\beta(X)\in\{0,1\}\), every un-copied \(e_\Phi\) is zero,
even if the conditional velocity distribution varies arbitrarily with
\(X\). A positive spatial copy mixing the two label regions can then
have a nonzero covariance in RCM8. One may take two smooth full-support
conditional Gaussian velocity laws with different means or covariances.
This is only a static no-cancellation test; it is not asserted to satisfy
the actual fixed-horizon native construction.

## 4. Both source equations in the relative hierarchy

All quantities in this section are copied by the same fixed \(K_r\).
Write \(p_i=K_rm_i\), \(p=p_0+p_1\),
\(\zeta=p_1-up\), and \(\gamma=a+h^{-1}\). Use
\[
 G_i=K_r\!\int v\,d\nu_{h,i},\quad
 P_i=K_r\!\int v\otimes v\,d\nu_{h,i},\quad
 Q_i=K_r\!\int v^{\otimes3}\,d\nu_{h,i}.
\]
Let \(\Sigma=\int v\otimes v\,\eta(dv)\),
\(S_i=P_i-\Sigma q_i\), and
\(H_{i,jk\ell}=Q_{i,jk\ell}-\Sigma_{jk}G_{i,\ell}\).
Finally put
\[
 F_i=K_r\!\int b_{\rm res}\,d\nu_{h,i},\qquad
 J_i=K_r\!\int L_{\rm res}(v\otimes v)\,d\nu_{h,i}.
\]
Summation without a color subscript means the total. The exact equations
are
\[
 \partial_tq_i+\operatorname{div}G_i=(p_i-q_i)/h,
 \quad \partial_tG_i+\operatorname{div}P_i=F_i-\gamma G_i,
 \tag{RCM9}
\]
\[
 \boxed{\quad \partial_tS_i+\operatorname{div}H_i
                         =J_i-\gamma S_i.\quad}
 \tag{RCM10}
\]
In RCM10 the immigration \(\Sigma p_i/h\) cancels exactly against
\(\Sigma\) times the zeroth-moment source. The actual reset gain
\(a\Sigma q_i\) cancels as well. This verifies the total and tagged
centered-stress identity, with no omitted source term.

Now define relative quantities
\[
 E=G_1-uG,\quad S^\circ=S_1-uS=P_1-uP,\quad
 H^\circ=H_1-uH,\quad F^\circ=F_1-uF,\quad J^\circ=J_1-uJ.
\]
Subtracting \(u\) times each total equation gives
\[
 q\partial_tu+G\cdot\nabla u+\operatorname{div}E=\zeta/h,
 \tag{RCM11}
\]
\[
 \boxed{\quad
 \partial_tE+\operatorname{div}S^\circ+\gamma E
            =F^\circ-P\nabla u-G\partial_tu,
 \quad}
 \tag{RCM12}
\]
\[
 \boxed{\quad
 \partial_tS^\circ+\operatorname{div}H^\circ+\gamma S^\circ
            =J^\circ-S\partial_tu-H\mathbin{\cdot}\nabla u.
 \quad}
 \tag{RCM13}
\]
Here \((H\mathbin{\cdot}\nabla u)_{jk}=\sum_\ell
H_{jk\ell}\partial_\ell u\). Thus source cancellation in RCM10
does not remove the common stress and third-moment terms from the relative
equation. Inserting RCM11 into RCM13 gives exactly
\[
 J^\circ-(H-S\otimes G/q)\mathbin{\cdot}\nabla u
       -(S/q)(\zeta/h-\operatorname{div}E)
 \tag{RCM14}
\]
on its right. The copied source refit \(\zeta\), the common conditional
moments, and the relative momentum divergence all remain visible.

Similarly the force in RCM12 can be written
\[
 F^\circ-\left(P-\frac{G\otimes G}{q}\right)\nabla u
       -\frac Gq(\zeta/h-\operatorname{div}E).
 \tag{RCM15}
\]
The matrix in parentheses is positive semidefinite conditional velocity
covariance. No positive lower bound is inferred from its total second
moment or from weak local equilibrium.

These copied identities are legal distributionally in time at each positive
copy radius. RCM3 supplies third moments; RCM5 supplies the full quadratic
production. The total/source equations thus give locally integrable time
derivatives of the copied moments. Localize where \(q>\varepsilon\)
for the product rules, then pass to the limit. Relative copy scores and
conditional Hölder bound the products involving \(\partial_tu\) by
the existing second/third moments and the componentwise seed comparison
\(p_i\le e^{T/h}q_i\). This avoids differentiating an un-copied
conditional moment or the original row.

## 5. Result of the test

The useful new payment is that all finite polynomial colored moments, and
the full unbounded quadratic-generator production, have native-small
un-copied relative errors with explicit integrability. Their copied
derivatives are compatible with a sufficiently small polynomial fine floor.

The two exact source equations do cancel the explicit centered-stress
immigration. They do not cancel RCM8's common conditional-moment
commutators. The relative equations RCM12--15 display the surviving common
terms even after that source cancellation. A damped-moment substitution
therefore still needs a new estimate for those combined terms, or a genuine
conditional covariance bound. A replacement of each copied relative moment
by its native-small un-copied error would be incorrect.

Exact sources:

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, especially its full Foster
  and full quadratic-rate statements.
- RLB, `source_start_residual_small_time_bracket_and_drift_moments.md`,
  `c44860608dfb7f2ea970a4f48432859ea3b15ba7`, for the full residual drift.
- SRC, `seeded_constant_reset_physical_refit_and_source_cancellation.md`,
  `0902b10295b966c4f4f785e91f00b5370c97144e`, for the actual source equation.
- SCF, `seeded_source_copied_refit_slow_age_and_remaining_transport.md`,
  `f7a6b462c9564c8b0380d8ed564c6c55aae382d7`, read in full;
  only its explicit native risk bound, same source prior,
  fixed Student copy, and slow-age schedule are used above.
