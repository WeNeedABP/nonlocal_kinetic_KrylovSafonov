# Identical multipliers at nearby orders can have separated projected occupations

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: complete auxiliary derivation, author checked; independent review
requested. This refutes a proposed **uniform order-continuity modulus for
laws**, not parameter openness of the Holder theorem and not the target.

Inputs: the actual finite-shell constructions and microscopic invariant
core from `variable_reference_stability.md` (VRS, frozen
`88f7f8ba2e73634805bc5db12243e4e862e49b84`); and the kinetic two-scale
extension VPO in
`projected_occupation_coefficient_discontinuity_20261027a.md`, frozen
`9d38b368a022afdbb60f60ebd46220b0a90b94b2`.
The new ingredient is the verified derivative of one microscopic
invariant mean with respect to the order.

## OPO1. Assertion and quantifiers

Fix \(d=1\), an interior order \(\sigma_0\in(0,2)\), and any strict
physical ellipticity interval \(0<\lambda<\Lambda\). There are
\(\varepsilon_j\downarrow0\), orders
\(\sigma_j=\sigma_0+\varepsilon_j<2\), and multipliers
\(k_j(v,w)\), such that the **same multiplier** is used in the pair

\[
 K_j^0(v,w)=k_j(v,w)|w|^{-1-\sigma_0},\qquad
 K_j^1(v,w)=k_j(v,w)|w|^{-1-\sigma_j}.                       \tag{OPO1.1}
\]

The multiplier is smooth in \(v\), independent of time and position,
even in \(w\), and satisfies

\[
 \lambda\le k_j\le\Lambda,
 \qquad k_j(v,w)=\lambda\quad\hbox{if }|w|<\delta_j,
                         \qquad\delta_j>0.                 \tag{OPO1.2}
\]

Every law is the unique explicit constant-small-jump/finite-proposal
kinetic law. All laws start from \(X_0=0\) and the same fixed even
probability density \(\rho\), supported on \([-1,1]\) and positive
on its interior. Fix any one nonzero
\(0\le\chi\in C_c^\infty((1/2,1))\). Then, for a constant
\(c_*>0\) independent of \(j\),

\[
 \left|E_j^0\int_0^1\chi(t)\cos X_t\,dt
             -E_j^1\int_0^1\chi(t)\cos X_t\,dt\right|
                             \ge c_* .                      \tag{OPO1.3}
\]

The separation also persists after killing on exit from one fixed
sufficiently large phase box. A fixed smooth compact spatial cutoff
of the cosine is allowed after that localization.

The multipliers may vary with \(j\); no discontinuity at a single
fixed multiplier is asserted. Within each pair their difference is
exactly zero. The physical two-sided bounds \((\lambda,\Lambda)\)
and the initial law and projected source are fixed throughout.

## OPO2. A microscopic invariant mean with a strictly positive order derivative

Choose a compact interval
\(I=[\sigma_-,\sigma_+]\Subset(0,2)\) containing \(\sigma_0\) in
its interior. Write

\[
 c_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}dw,
 \quad a=(\lambda+\Lambda)/2,
 \quad\kappa=(\Lambda-\lambda)/4.
\]

The function \(c_\sigma\) is positive and \(C^2\) on \(I\).
Differentiation under the integral is justified by the integrable
weights \(w^{1-\sigma_+}(1+|\log w|^2)\) near zero and
\(w^{-1-\sigma_-}(1+|\log w|^2)\) at infinity.

Choose a fixed small annulus radius \(r_*>0\), with \(2r_*<1\), so
that

\[
 \log(1/(2r_*))-sup_{\sigma\in I}|c'_\sigma/c_\sigma|
                                                    \ge1.  \tag{OPO2.1}
\]

For positive integers \(k\), set

\[
 q_{\sigma,r_*}(k)=
   \int_{r_*\le|w|<2r_*}(1-\cos(kw))|w|^{-1-\sigma}dw,
 \qquad
 r_k(\sigma)=\frac{q_{\sigma,r_*}(k)}{c_\sigma k^\sigma}.
                                                                  \tag{OPO2.2}
\]

Then \(0\le r_k\le1\). After the change of variable \(z=kw\),

\[
 r_k(\sigma)=c_\sigma^{-1}
 \int_{kr_*\le|z|<2kr_*}(1-\cos z)|z|^{-1-\sigma}dz.
\]

Consequently the first two order derivatives are uniformly bounded in
\(k\), by the full logarithmic integrals just described. In particular
choose a finite \(C_I\ge1\) with
\(\sup_{k,\sigma\in I}|r'_k(\sigma)|\le C_I\).
These uniform second-derivative bounds also imply differentiability
in the \(\ell^\infty\) operator norm below, not merely coordinatewise
differentiability.

For the first mode, differentiating the logarithm of its annular
integral gives

\[
 \frac{r'_1}{r_1}
 =\frac{\int_{r_*\le|w|<2r_*}
          (-\log|w|)(1-\cos w)|w|^{-1-\sigma}dw}
        {q_{\sigma,r_*}(1)}-\frac{c'_\sigma}{c_\sigma}
 \ge1.                                                     \tag{OPO2.3}
\]

In particular \(r_1>0\) and \(r'_1\ge r_1\) throughout \(I\).

Choose once and for all

\[
 0<\theta\le
 \min\left\{\frac1{16},\frac1{8\sqrt{C_I}},
                         \frac{\kappa}{4a}\right\},
                  \qquad\eta=2a\theta.                    \tag{OPO2.4}
\]

On the circle of length \(2\pi\), consider

\[
 M_\sigma\phi(y)
 =aL_\sigma\phi(y)
   +\eta\cos y\,L_{\sigma,[r_*,2r_*]}\phi(y).              \tag{OPO2.5}
\]

This is a positive even-increment kernel because \(a-\eta>0\).
The constant stable baseline and a finite annular perturbation give
an actual Feller process. Its uniform original reset channel on the
circle gives a unique invariant probability \(\pi_\sigma\), as in
VRS. The generator commutes with reflection, so uniqueness makes
\(\pi_\sigma\) even. Its cosine moments
\(m_k(\sigma)=\int\cos(ky)\,d\pi_\sigma\), with \(m_0=1\), obey

\[
 m_k=-\theta r_k(m_{k-1}+m_{k+1}),\qquad k\ge1.             \tag{OPO2.6}
\]

Let \(T_\sigma\) act on bounded sequences indexed by \(k\ge1\),
with the two off-diagonal coefficients \(\theta r_k\); omit the
zero-index term from its first row. Then

\[
 \|T_\sigma\|\le2\theta<1,
 \qquad \|T'_\sigma\|\le2\theta C_I,
 \qquad
 m=-\theta r_1(I+T_\sigma)^{-1}e_1.                        \tag{OPO2.7}
\]

The last formula is the unique bounded solution of the recurrence,
and therefore is the actual invariant moment sequence. Put
\(D=(1-2\theta)^{-1}\le2\). Neumann inversion and differentiation
in operator norm give the explicit bounds

\[
 \|m\|_\infty\le\theta D r_1,
 \qquad
 \|m'\|_\infty\le\theta D r'_1
                           +2\theta^2C_I D^2r_1.            \tag{OPO2.8}
\]

For the observable \(\psi=-\cos\), its invariant mean is
\(b(\sigma)=-m_1=\theta r_1(1+m_2)\). Hence

\[
 \begin{split}
 b'(\sigma)
 &\ge\theta r'_1
       [1-2\theta D-2\theta^2C_I D^2]\\
 &\ge\tfrac12\theta r'_1
 \ge\tfrac12\theta\min_{\sigma\in I}r_1(\sigma)
                         =:c_{\rm bias}>0.                 \tag{OPO2.9}
 \end{split}
\]

In the first inequality use \(r_1\le1\), \(r'_1\ge r_1\), and
(OPO2.8). For the second, (OPO2.4) and \(D\le2\) bound the two
subtracted terms by \(1/4\) and \(1/8\), respectively. This controls
the derivative of the Neumann remainder; the conclusion is not based
only on a first-order expansion in the amplitude.

## OPO3. Amplify the small order bias using one common multiplier

For \(\varepsilon>0\) sufficiently small, set
\(\sigma_1=\sigma_0+\varepsilon\in I\), and put
\(\Delta=b(\sigma_1)-b(\sigma_0)\ge c_{\rm bias}\varepsilon\).
Let \(\Phi_N\in[0,1]\) be a smooth gate of
\(N^{-1}\sum_{i=1}^N\psi(y_i)\), zero below
\(b(\sigma_0)+\Delta/4\) and one above
\(b(\sigma_0)+3\Delta/4\). With
\(N\ge128/\Delta^2\), Chebyshev gives

\[
 p_0:=\int\Phi_N\,d\pi_{\sigma_0}^{\otimes N}\le1/8,
 \qquad
 p_1:=\int\Phi_N\,d\pi_{\sigma_1}^{\otimes N}\ge7/8.       \tag{OPO3.1}
\]

Choose a finite separated integer list \(n_1>2\),
\(n_{i+1}>2n_i\), and define the single multiplier

\[
 \begin{split}
 k_{\varepsilon,\mathbf n}(v,w)=a
 &+\eta\sum_{i=1}^N\cos(n_iv)
       1_{\{r_*/n_i\le|w|<2r_*/n_i\}}\\
 &+\kappa\Phi_N(n_1v,\ldots,n_Nv)
       1_{\{3\le|w|<4\}}.                                 \tag{OPO3.2}
 \end{split}
\]

The shells are disjoint, and the coarse shell is separate. Thus
\(a-\eta\le k\le a+\kappa<\Lambda\), with lower bound strictly
above \(\lambda\). Both orders use exactly (OPO3.2), including the
same gate and the same finite frequency list.

For each of the two now-fixed orders, VPO3 applies with the annulus
\([r_*,2r_*]\) replacing \([1,2]\), and with the cosine perturbation
in (OPO2.5). Its characteristic-coordinate high-frequency calculation
is unchanged. Successively eliminate \(n_N,n_{N-1},\ldots,n_1\).
The two kinetic limits have additive velocity generators

\[
             aL_{\sigma_0}+\kappa p_0 L_{\sigma_0,M},
 \qquad      aL_{\sigma_1}+\kappa p_1 L_{\sigma_1,M}.        \tag{OPO3.3}
\]

All limits at this stage concern a fixed positive \(\varepsilon\)
and a finite \(N\). The finite nested choices are made simultaneously
for both orders. There is no uniform-in-\(N\) homogenization claim and
no nonunique process-law selection.

## OPO4. A projected source sees a fixed gap despite the small order change

For an additive coarse limit at order \(\sigma\) and gate average
\(p\in[0,1]\), define

\[
 Q_\sigma(t)=\int_0^t\int_{3\le|w|<4}
                 (1-\cos(rw))|w|^{-1-\sigma}\,dw\,dr,
\]
\[
 F(\sigma,p,t)=\widehat\rho(t)
 \exp\left[-\frac{a c_\sigma t^{1+\sigma}}{1+\sigma}
                          -\kappa pQ_\sigma(t)\right].     \tag{OPO4.1}
\]

This is \(E\cos X_t\), by VPO4. The fixed initial density has
\(\widehat\rho(t)\ge\cos1>0\) for \(0\le t\le1\).
At the common order \(\sigma_0\), (OPO3.1) gives the uniform gap

\[
 F(\sigma_0,p_0,t)-F(\sigma_0,p_1,t)\ge d_*>0,
                         \qquad1/2\le t\le1,                \tag{OPO4.2}
\]

where one may take

\[
 d_*=\frac34\kappa\cos1\,Q_{\sigma_0}(1/2)
 \exp\left[-\frac{a c_{\sigma_0}}{1+\sigma_0}
                         -\kappa Q_{\sigma_0}(1)\right].
\]

The function \(F\) is uniformly Lipschitz in \(\sigma\in I\),
for \(p\in[0,1]\) and \(t\in[1/2,1]\). This follows directly by
differentiating (OPO4.1): the stable constants have the bounds in
OPO2, \(\log t\) is bounded on this interval, and the coarse-shell
logarithmic integral is finite. Consequently, for all sufficiently
small \(\varepsilon\),

\[
 F(\sigma_0,p_0,t)-F(\sigma_1,p_1,t)\ge d_*/2.             \tag{OPO4.3}
\]

Let \(D_*=(d_*/2)\int\chi>0\). The two limiting projected source
expectations differ by at least \(D_*\). Choose the finite frequency
list so that each actual expectation differs from its corresponding
limit by at most \(D_*/8\).

For this fixed list, choose one common
\(\delta<r_*/n_N\), and replace the coefficient \(a\) by
\(\lambda\) on \(|w|<\delta\), in the multiplier itself. The
multiplier remains identical for the two orders. At each order,
the additive cutoff repair has squared maximal coupling error
\(O(\delta^{2-\sigma})\), and the fixed finite-remainder
bounded-perturbation argument transfers convergence to the actual
kinetic laws, exactly as in VPO5. Choose the same \(\delta\) small
enough that each additional source-expectation error is at most
\(D_*/8\). The final gap is at least \(D_*/2\).

Now let \(\varepsilon_j\downarrow0\), making these finite choices
for each \(j\). This proves OPO1. The order of choices is

\[
 I,r_*,\theta,\eta\ ;\quad
 \varepsilon_j,\Delta_j,N_j,\Phi_{N_j}\ ;\quad
 n_1,\ldots,n_{N_j}\ ;\quad\delta_j.
\]

The initial density and projected source never change. For localization,
choose a moment exponent smaller than \(\sigma_-\). VPO3.2 is then
uniform for all orders in \(I\), and one fixed large phase box makes
the loss of each bounded source expectation smaller than any prescribed
fraction of \(D_*\). This proves the claimed killed version as well.

## OPO5. Smooth-test continuity survives, but uniform resolvent continuity does not

For these identical multipliers, every bounded twice differentiable
velocity test still satisfies

\[
 \|(L_{\sigma_j,k_j}-L_{\sigma_0,k_j})\phi\|_\infty
 \le C_I\Lambda\varepsilon_j
             (\|D_v^2\phi\|_\infty+\|\phi\|_\infty).      \tag{OPO5.1}
\]

Use the centered representation, Taylor's bound on \(|w|<1\),
the bounded second difference on \(|w|\ge1\), and the mean value
formula in the order. The two radial integrals are bounded by
\((2-\sigma_+)^{-2}\) and \(\sigma_-^{-2}\), respectively.
The multiplier is merely bounded in this estimate; none of its large
base derivatives enters.

Thus the smooth-test parameter bound in PEC is fully compatible with
the fixed projected occupation gap. It cannot be promoted to an
operator-uniform weak/resolvent continuity modulus without an additional
premise. In particular there is no function \(\omega(\varepsilon)\to0\)
that bounds (OPO1.3) uniformly over identical admissible multipliers
at orders separated by \(\varepsilon\).

This can occur within a subclass already having uniform starting-point
Holder estimates: every multiplier here is position independent, and
the strict contrast interval may be arbitrarily narrow. It neither
contradicts the saved classical-to-viscosity parameter openness theorem
nor says that an admissible exponent vanishes at an endpoint. It blocks
the distinct proposed continuation mechanism that substitutes uniform
order-continuity of actual projected laws for that missing endpoint
control.
