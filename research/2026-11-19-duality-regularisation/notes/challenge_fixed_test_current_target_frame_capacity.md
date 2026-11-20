# A fixed-test current-target frame debit paid by actual root capacity

Date: 2026-11-19. Author: regularisation_challenge.

Status: exact fixed-test auxiliary lemma. It pays a literal Gaussian
frame change against the actual current root-jump capacity. It does NOT
pay the change of a nonlinear Brier first variation between those frames.
The latter remains explicit below.

## F1. Original current endpoint and one bounded test

At an original current mark with variance label q, let
\[
 0\le g_-\le1,\qquad0\le G_q\le1
\]
be the literal pre-current feature and its actual current POST feature,
respectively. G_q is at the same physical time as the current mark,
not at a future target t+r. Its conditional row law is the original one.
Define
\[
 c_t(q)=E[(\sqrt{G_q}-\sqrt{g_-})^2
                         \mid\hbox{original prehistory},q],
\qquad
 {\cal C}_t=\int c_t(q)\,\nu(dq),
\]
with nu(dq)=c_nu q^{-1-a}dq, a=sigma/2 in (0,1).

Let C>0 be a Gaussian heat covariance and L the current observation
direction. Write K_C for convolution by actual covariance 2C, and let
\[
 \ell=\|L^TC^{-1}L\|.
\]
For one common bounded test phi, ||phi||_infty<=1, Gaussian differentiation
and L1 contraction give
\[
 \|(K_{C+qLL^T}-K_C)\phi\|_\infty
 \le C_d\min(q\ell,1).                                      \tag{F1}
\]
Indeed the covariance heat derivative has L1 norm at most C_d ell at
q=0; convolution by further positive Gaussian covariance contracts that
norm, giving the linear bound for every q. The trivial bound two gives
the cap. No latent state moment is involved.

The test may depend on the original past and on the strictly future
clock. It can even be chosen separately for each q, provided the SAME
test is used in the two operators in F1 and its bound is uniform.

## F2. Full-mark capacity estimate

The scalar identity
\[
 |G_q-g_-|
 =|\sqrt{G_q}-\sqrt{g_-}|(\sqrt{G_q}+\sqrt{g_-})
 \le2|\sqrt{G_q}-\sqrt{g_-}|
\]
gives
\[
 |E[G_q-g_-\mid\hbox{prehistory},q]|\le2\sqrt{c_t(q)}.
\]
Consequently the literal fixed-test frame debit satisfies
\[
 \begin{aligned}
 &\left|\int \nu(dq)\,
 E[G_q-g_-\mid\hbox{prehistory},q]\,
 [(K_{C+qLL^T}-K_C)\phi](z_-)\right|\\
 &\qquad\le
 C\sqrt{{\cal C}_t}
 \left[\int\min(q\ell,1)^2\,\nu(dq)\right]^{1/2}
 \le C_{a,d}\sqrt{{\cal C}_t}\,\ell^{a/2}.                  \tag{F2}
 \end{aligned}
\]
All q are retained. The exact radial integral, without the Gaussian
comparison constant, is
\[
 \int_0^\infty \min(q\ell,1)^2 c_\nu q^{-1-a}dq
 =c_\nu\ell^a\left[\frac1{2-a}+\frac1a\right].              \tag{F3}
\]
This is a root-capacity estimate, not a total variation bound on the
original jump generator.

## F3. The actual strictly future Gramian gives an integrable lag cost

Take the full-phase strictly future Gaussian Gramian C=b Gamma_(t,r)
and L=D_r, with b fixed positive. Its clock-only inverse-moment scaling
gives
\[
 E[\ell^{a/2}]\le C_b r^{-1/2}.                             \tag{F4}
\]
The current q is excluded from Gamma. The original current-target
quantity C_t depends on the original prehistory and actual endpoint
row, not on the future clock. Therefore the future-clock expectation in
F4 factors after taking the uniform test bound in F2. No original
source inequality is conditioned on the future clock.

If the actual current root capacity has finite total expectation
\[
 K_{\rm cap}=E\int_0^T{\cal C}_t\,dt,
\]
then Cauchy--Schwarz in physical time and integration of r^{-1/2} give
\[
 \boxed{\displaystyle
 \int_0^Rdr\,E\int_0^T|\hbox{fixed-test frame debit}(t,r)|\,dt
 \le C_b\sqrt{T R K_{\rm cap}}.}                            \tag{F5}
\]
The same proof works on a finite lag band, with the corresponding
integral of r^{-1/2}. It retains the original sender, current receiver
and variance label, and does not normalize a rare cohort.

For a current-target square-root interpolation the left entrance
difference is exactly
\[
 (E\sqrt{G_q})^2-g_-
   =E[G_q-g_-]-\operatorname{Var}(\sqrt{G_q}).               \tag{F6}
\]
The variance term is nonnegative and is separately bounded by the same
actual root capacity. F5 concerns the E[G_q-g_-] part when it is paired
with a common bounded first-variation test through the two frames.

## F4. The nonlinear first-variation gap is still open

In a nonlinear Brier entrance/source comparison the two frames can have
different first variations. The actual expression can be
\[
 K_{C+qLL^T}\phi_{C+qLL^T}-K_C\phi_C,
\]
which decomposes as
\[
 (K_{C+qLL^T}-K_C)\phi_{C+qLL^T}
       +K_C(\phi_{C+qLL^T}-\phi_C).                         \tag{F7}
\]
F5 pays the first term. It does not pay the second.

Boundedness of the two first variations alone does not make their
difference small with q ell. Rare-prior Gaussian posterior tests can be
sensitive to small relative covariance changes; a uniform derivative
bound cannot be inserted without proof. Thus F5 is a distinct linear
frame repair, not a complete current-target nonlinear source bridge.

A next exact task is to estimate the second term in F7 after pairing
with the SAME original signed current feature change, using its actual
capacity and the same observation. An unrecorded replacement by the
future-target feature, a different coefficient label, or a freshly
conditioned law would change the problem.
