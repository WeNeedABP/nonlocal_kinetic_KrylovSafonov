# A slow source age also pays the copied Brier source

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **SCF**. Status: auxiliary theorem; independent audit requested.
The mean-velocity part of the spatial transport score remains open.

This combines the SAME-law DLF logarithmic noisy trace with SRC's exact seeded
source weight. It provides a copied source/refit estimate, rather than silently
transferring a physical risk through a copy. A double-logarithmically slow age
allows a polynomially small spatial copy, so one ordinary color-flux score can
also be paid. No full current, coarse-face contradiction, or target theorem is
claimed.

## 1. Same actual law and a spatial-only observation

Fix the DLF transformed law, its constant genuine reset rate \(a>0\), its
receiver, a fixed horizon \(T\), and all observed birth/time coordinates.
They are fixed before the native smallness parameter \(\alpha\downarrow0\).
Write \(m_{\alpha,i}(t,dx)\) for its two tagged spatial populations.
Assume the exact DLF logarithmic trace on this law:
\[
 \int_J r(K_r m_\alpha(t))dt\le \frac C z,
 \qquad r=e^{-z},\quad z\ge z_0,\quad
 \alpha z\le1+\sigma,
 \tag{SCF1}
\]
on a fixed positive-length observation interval \(J\subset[0,T]\).
The constants absorb its length. DLF12 and its linear absolute spatial
fidelity are the stated sufficient hypotheses for SCF1, after the prescribed
fixed-\(\alpha\) native limit. Approximation and actual exit errors are
removed in that order; they are not assigned a uniform spatial derivative.

Here \(K_r\) is one common independent **spatial-only** copy. The source
projects to \(m_\alpha\) before this channel. A velocity-dependent
observation such as \(X+\tau V\) has a different observed source and is
not covered by this identification.

Gaussian noise is allowed in SCF1 and all source/refit statements below. For
the score estimate in Section 4 choose instead one fixed positive smooth
Student density \(k\), of exponent larger than \(d+1\), and put
\(k_r(x)=r^{-d}k(x/r)\). Then
\[
 \mathbb E|Y|<\infty,\qquad
 |\nabla k_r|\le C_k r^{-1}k_r.
 \tag{SCF2}
\]
The DLF proof gives SCF1 for this copy too. Indeed its low/high level-set
separation is at least \(c e^{-z/4}\) when the level tolerance is
\(\alpha z/[16(1+\sigma)]\). The probability that \(e^{-z}Y\)
crosses one third of that separation is at most
\(C\mathbb E|Y|e^{-3z/4}\) by Markov's inequality. The bad-level mass
is \(C/z\). Thus no Gaussian-specific tail theorem is needed for this
extension.

## 2. Exact copied risk and refit bounds

Use SRC's path weight
\[
 L_h(t)=e^{-t/h}+(ah)^{-1}\sum_{0<S\le t}e^{-(t-S)/h},
 \qquad
 n_{h,i}(t,dx)=\mathbb E[L_h(t)1_{\{I=i\}}\delta_{X_t}(dx)].
 \tag{SCF3}
\]
Every descendant uses the full actual continuation. The same reset count
identity gives
\[
 \mathbb E L_h(t)^2
       =1+\frac{1-e^{-2t/h}}{2ah},\qquad
 n_{h,i}(t)\ge e^{-t/h}m_i(t).
 \tag{SCF4}
\]
Suppress \(\alpha\). Put \(p_i=K_r m_i\), \(q_i=K_r n_{h,i}\),
and write \(u=p_1/(p_0+p_1)\), \(U=q_1/(q_0+q_1)\). These are ordinary
posteriors on the same spatial observation, with time/birth revealed.

Use \(u\) as a comparison estimator on the weighted path law and attach
the independent copy on that same space. Its squared loss \(W\) is bounded
by one, and \(\int_J\mathbb EWdt=\int_Jr(p)dt\). Cauchy--Schwarz
and SCF4 give, for \(0<h\le1\),
\[
 \boxed{\quad
 \int_J r(q(t))dt
 \le\int_J\mathbb E[L_h(t)W]dt
 \le C h^{-1/2}z^{-1/2}.
 \quad}
 \tag{SCF5}
\]
There is no independence assumption between the count and the physical
decoder. Only the added spatial noise is independent.

Copying preserves the componentwise lower measure bound in SCF4. Conditional
least squares therefore gives at every time
\[
 r(p)+\int|u-U|^2p\le e^{t/h}r(q).
 \tag{SCF6}
\]
The **copied** source in the spatial population equation is \((p-q)/h\).
Its exact Brier directional derivative is
\[
 S_h^r(t)=\frac1h\left[r(p)-r(q)+\int|u-U|^2p\right].
 \tag{SCF7}
\]
Combining SCF5--7 proves
\[
 \boxed{\quad
 \int_J|S_h^r(t)|dt
 +\frac1h\int_J\int|u-U|^2p\,dt
 \le C e^{T/h}h^{-3/2}z^{-1/2}.
 \quad}
 \tag{SCF8}
\]
The two terms on the left can be summed by changing the constant. This is a
new copied estimate based on SCF1; SRC's physical squared error alone did not
supply it. Other components of a changing-copy derivative are not included.

## 3. Two legal diagonals, including a polynomial copy

Let \(L=\log(1/\alpha)\to\infty\). Fix any \(\beta>0\) and
\(c>2T\). Choose
\[
 r_\alpha=\alpha^\beta,\qquad z_\alpha=\beta L,
 \qquad h_\alpha=\frac{c}{\log z_\alpha}.
 \tag{SCF9}
\]
For small enough \(\alpha\), \(h_\alpha\le1\), \(z_\alpha\ge z_0\),
and \(\alpha z_\alpha\le1+\sigma\). The bound in SCF8 becomes
\[
 C(\log z_\alpha)^{3/2}
                  z_\alpha^{T/c-1/2}\longrightarrow0.
 \tag{SCF10}
\]
Both copied risks tend to zero as well. Thus the source age may go to zero
only as \(1/\log\log(1/\alpha)\), while the spatial copy has a fixed
positive power of \(\alpha\). The age is constant across physical time
inside each experiment; no derivative of \(h(t)\) is hidden.

For comparison, the faster physical diagonal in SRC also admits a copied
version if its copy is much finer. Choose \(h=c/L\), with \(c>2T\),
and choose \(2T/c<\kappa<1\). Then
\[
 z=\alpha^{-\kappa},\qquad r=e^{-\alpha^{-\kappa}},
 \qquad
 e^{T/h}h^{-3/2}z^{-1/2}
       \le C L^{3/2}\alpha^{\kappa/2-T/c}\longrightarrow0.
 \tag{SCF11}
\]
Again \(\alpha z\to0\). This ultrafine floor is valid, but SCF9 has
a better interface with an ordinary first-derivative score. Neither diagonal
controls the whole family of copy radii up to a fixed coarse face.

## 4. One part of the spatial transport score is also paid

Assume the fixed FGT weight has \(M>4\), so
\(\mathbb E\int_0^T|V_t|^4dt\le C\), and use the same native squared
spatial fidelity \(O(\alpha)\) as SRC1 on the DLF law. Let
\(B_h=dn_{h,1}/dn_h\), let \(G_{h,i}=\int v\,\nu_{h,i}(dv)\)
be the actual fluxes, and set
\[
 E_h=G_{h,1}-B_hG_h.
\]
SRC4 bounds the ordinary spatial risk by
\(\int r(n_h)dt\le C h^{-1/2}\sqrt\alpha\).
Cauchy--Schwarz on path space, using SCF4 and the fourth moment, gives
\(\int\int|v|^2d\nu_hdt\le C h^{-1/2}\). Hence
\[
 \int_0^T\|E_h(t)\|_{\rm TV}dt
 \le\left[\int r(n_h)dt\right]^{1/2}
      \left[\int\int|v|^2d\nu_hdt\right]^{1/2}
 \le C h^{-1/2}\alpha^{1/4}.
 \tag{SCF12}
\]
This is a measure inequality; no derivative of \(B_h\) is used.

For the Student copy in SCF2, its copied posterior satisfies
\(|\nabla U|\le C_k/r\). The exact transport term in the copied Brier
identity is
\[
 2\int[U(K_rG_h)-K_rG_{h,1}]\cdot\nabla U.
 \tag{SCF13}
\]
Decompose its bracket as
\[
 \int k_r(y-x)[U(y)-B_h(x)]G_h(dx)-K_rE_h(y).
 \tag{SCF14}
\]
The contribution of the second term is bounded in absolute integrated value by
\[
 C r^{-1}h^{-1/2}\alpha^{1/4}.
 \tag{SCF15}
\]
On SCF9 this tends to zero whenever \(0<\beta<1/4\). Thus source/refit,
fine copied risk, and this ordinary color-flux defect are simultaneously paid
at one polynomial copy scale.

The first term in SCF14 is **not** paid. Its exact remaining expression is
\[
 \boxed{\quad
 2\int\nabla U(y)\cdot
      \int k_r(y-x)[U(y)-B_h(x)]G_h(dx)\,dy.
 \quad}
 \tag{SCF16}
\]
It correlates the spatially copied posterior error with the actual conditional
mean velocity. A small ordinary spatial risk does not bound this copied
posterior error. A crude Cauchy--Schwarz bound from copied risk and moments
still multiplies \(r^{-1}\) and does not vanish on SCF9. Neither SCF8 nor
SCF15 is a substitute for its sign or a same-prior coercive estimate.

## 5. Scope and exact evidence

The proven refinement is copied source/refit payment at a slow source age,
with a compatible ordinary color-flux score estimate. It does not establish
uniform spatial occupation, whole-clock Brier control, or a positive coarse
face for this family. The unresolved term SCF16 must be retained in any
subsequent transport calculation.

Sources read completely:

- DLF, `double_even_source_removal_and_linear_spatial_fidelity.md`,
  frozen `c3c92502eb29eb6fb70f8c9886b7c8cec1a6abf7`; the use here is exactly its DLF12--13
  classifier premise on its specified changed law. SCF2 rederives the
  finite-first-moment noise extension.
- SRC, `seeded_constant_reset_physical_refit_and_source_cancellation.md`,
  frozen `0902b10295b966c4f4f785e91f00b5370c97144e`, for the actual count
  weight, its exact second moment, the seeded componentwise comparison and
  the true receiving source equation.
- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  frozen `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, for fixed-weight
  stopping and fourth moments. The transformed law and actual velocity
  paths are those supplied by DLF, to which FGT applies.

Next executable action: independently reconstruct SCF5--15, then estimate
SCF16 on the SAME copied/source prior. Any physical-time or copy-scale
integration must also retain its boundary faces and any changed age parameter.
