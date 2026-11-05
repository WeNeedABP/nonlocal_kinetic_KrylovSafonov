# A large-power capped native barrier with explicit constants

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: MCB. Status: proved source lemma. This does not close the
native future-time contact problem.

The input is ATP, frozen at
37a3b5ea95e200f7536ecf76bb6f27d94f758088, together with its AHB/NCI
native range and classical-source interface. ATP allows arbitrary fixed
spatial power in the capped branch, but hides its constant. The point
here is the explicit polynomial dependence on that power. No generator
of a divergent artificial barrier is used.

## MCB1. Statement and order of parameters

Let \(0<\sigma<2\), \(M\ge2\), and
\(0<\alpha<\sigma/8\). Write, at native time \(t\ge0\),
\[
 V=\langle v\rangle,\qquad
 y=\frac{x-tv}{1+t},\qquad Y=\langle y\rangle,\qquad
 \Psi_M=Y^M V^{\sigma-M}+V^\sigma,
\]
and
\[
 \ell_\alpha(t)=[1+\log(2+t)](2+t)^{\alpha/\sigma}.
\]
The structural constants below depend on \(d,\sigma,\lambda,\Lambda\)
and the fixed native range constant, but not on \(M,t,\alpha\).

For either native deficit \(W_i=W\) or \(W_i=1-W\), set
\[
 u_i=W_i+K\alpha(\ell_\alpha+\Psi_M),\qquad F_i=-\log u_i.
\]
One fixed sufficiently large \(K\), independent of \(M\), gives
\[
 u_i\ge cK\alpha(\ell_\alpha+\Psi_M)>0.                 \tag{MCB1}
\]
This has ATP's precise native meaning: parameters, a finite contact
compact, and \(\alpha\) are fixed before the expanding classical index
is taken. There is no assertion of a single classical realization on
all future times.

Suppose \(F_i\) has a global velocity contact with an upper quadratic
allowance \(b|q|^2\) about its source. For the original native equation
\(TW_i+L_{k_i}W_i=g_i\), the capped estimate is
\[
 \begin{split}
 TF_i\ge{}&
 -C b^{\sigma/2}-C M^\sigma V^{-\sigma}
 -\frac{K\alpha\ell_\alpha'}{u_i}\\
 &+\frac{K\alpha M}{(1+t)u_i}
       \frac{|y|^2}{1+|y|^2}Y^M V^{\sigma-M}
 -\frac{|g_i|}{u_i}.                                  \tag{MCB2}
 \end{split}
\]
In particular the time-source debit can be absorbed in the displayed
\(C M^\sigma V^{-\sigma}\), while the nonnegative spatial term can be
retained.

The same proof applies to \(F=-\log(u_0+u_1)\) at a global pair contact.
With \(Z=u_0+u_1\), sum the two curvature allowances
\(C b_i^{\sigma/2}\), replace \(u_i\) by \(Z\) in the exact source
terms, and charge
\[
 C M^\sigma(V_0^{-\sigma}+V_1^{-\sigma}).                \tag{MCB3}
\]
Thus, when \(V_0,V_1\) are comparable to a relative speed \(\Delta\),
the capped phase source is \(C M^\sigma\Delta^{-\sigma}\).
The original two rows remain the actual marginal rows.

## MCB2. Positivity is uniform in the power

Put \(r=Y/V\). Then
\[
 \Psi_M=V^\sigma(1+r^M)\ge
 \begin{cases}
 V^\sigma,&r\le1,\\
 Y^\sigma,&r\ge1,
 \end{cases}
\]
because \(M\ge2>\sigma\). Hence
\[
 \Psi_M\ge2^{-\sigma}(Y+V)^\sigma.                       \tag{MCB4}
\]
ATP's range split, with phase exponent \(\sigma\), gives
\[
 Q_\alpha(t,x,v)\le C[\ell_\alpha(t)+(Y+V)^\sigma]
                 \le C[\ell_\alpha+\Psi_M],
\]
uniformly in \(M\). Choosing \(K\) after this constant proves MCB1.

For later receiving estimates fix
\(\gamma=\sigma/2\). ATP's original range calculation also yields
\[
 Q_\alpha(t,x,v+q)
 \le C\{\ell_\alpha(t)+(Y+V+|q|)^\gamma\}.                \tag{MCB5}
\]
Here the logarithmic range factor is absorbed using
\(\alpha<\gamma/4\); it is not dropped while retaining exponent
\(\alpha\). In particular
\[
 \frac{Q_\alpha(t,x,v+q)}
      {\ell_\alpha+\Psi_M(t,x,v)}
 \le C(1+|q|/V)^\gamma.                                \tag{MCB6}
\]
Both constants are independent of \(M\). The time part of the range
is paid by \(\ell_\alpha\), and the phase part by MCB4.

## MCB3. Uniform logarithmic derivatives

Let \(a=\log Y-\log V\) and
\(f=e^{Ma}/(1+e^{Ma})\). Direct differentiation gives
\[
 \log\Psi_M=\sigma\log V+\log(1+e^{Ma}),
\]
\[
 \nabla_v\log\Psi_M
   =\sigma\nabla_v\log V+Mf\nabla_v a,                   \tag{MCB7}
\]
\[
 D_v^2\log\Psi_M
 =\sigma D_v^2\log V+MfD_v^2a
       +M^2f(1-f)\nabla_v a\otimes\nabla_v a.            \tag{MCB8}
\]
The coefficient of \(v\) in \(y\) has norm at most one, so
\[
 |\nabla_v\log Y|\le Y^{-1},\quad
 |D_v^2\log Y|\le C Y^{-2},
\]
and likewise with \(V\). For \(j=1,2\), \(M\ge2\) gives
\[
 fY^{-j}
 =V^{-j}\frac{r^{M-j}}{1+r^M}\le V^{-j}.                \tag{MCB9}
\]
For \(r\le1\), use \(M-j\ge0\); for \(r\ge1\), use
\(r^{M-j}/(1+r^M)\le r^{-j}\). Consequently
\[
 |\nabla_v\log\Psi_M|\le CM/V,\qquad
 |D_v^2\log\Psi_M|\le CM^2/V^2,\qquad
 |D_v^2\Psi_M|\le CM^2\Psi_M/V^2.                       \tag{MCB10}
\]
These bounds hold globally at every source; no hidden factor
exponential in \(M\) occurs.

Choose a fixed sufficiently small structural \(c_*>0\) and set
\(r_*=c_*V/M\). On the segment \(v+\theta q\), \(|q|\le r_*\),
\(V(v+\theta q)\) is comparable to \(V(v)\). Integrating the first
bound in MCB10 along the segment shows
\[
 \Psi_M(v+\theta q)\le C\Psi_M(v)
\]
with a constant independent of \(M\). Applying the second derivative
bound along both segments therefore gives
\[
 |\delta_q^2\Psi_M(v)|
       \le C\Psi_M(v)M^2|q|^2/V^2,\qquad |q|\le r_*.
                                                               \tag{MCB11}
\]
The shrinking comparison radius \(V/M\) is essential. A comparison
on all \(|q|\le cV\) would generally introduce an exponential
constant and would not prove MCB2.

## MCB4. Capped integration on the original row

On \(|q|\le r_*\), the quadratic logarithmic contact gives
\[
 \frac{\delta_q^2u_i}{u_i}
 \ge 2e^{-b|q|^2}\cosh(p\cdot q)-2
 \ge-2\min\{b|q|^2,1\}.
\]
Using the exact identity
\(\delta_q^2W_i=\delta_q^2u_i-K\alpha\delta_q^2\Psi_M\)
and MCB1, MCB11, the adverse small-mark contribution is bounded by
\[
 C\int_{|q|\le r_*}
   \left[\min\{b|q|^2,1\}
               +M^2|q|^2/V^2\right]|q|^{-d-\sigma}\,dq
 \le Cb^{\sigma/2}+CM^\sigma V^{-\sigma}.               \tag{MCB12}
\]
The exact linear-gradient cosh is nonnegative; no adverse estimate
of the contact gradient is required.

For the remaining marks use the ORIGINAL range lower bound
\(W_i(v\pm q)\ge-C\alpha Q_\alpha(v\pm q)\), together with
\(W_i(v)\le u_i(v)\). It gives the direct cap
\[
 \frac{\delta_q^2W_i(v)}{u_i(v)}
 \ge-C[1+(1+|q|/V)^\gamma].                             \tag{MCB13}
\]
For \(r_*<|q|\le V\) this is a constant, and the rate is at most
\(CM^\sigma V^{-\sigma}\). For \(|q|>V\), the integral is
\(CV^{-\sigma}\), since \(\gamma<\sigma\). This proves
\[
 L_{k_i}W_i/u_i
 \ge-Cb^{\sigma/2}-CM^\sigma V^{-\sigma}.                \tag{MCB14}
\]
The normalization factor \(1/2\) in the centered generator is
absorbed in \(C\). This argument never integrates
\(\delta_q^2\Psi_M\) on the large marks. In particular it remains
valid at the borderline phase growth \(\beta=\sigma\).

Finally,
\[
 T\Psi_M=-\frac{M}{1+t}
   \frac{|y|^2}{1+|y|^2}Y^M V^{\sigma-M},
\]
and
\[
 TF_i=L_{k_i}W_i/u_i-g_i/u_i
         -K\alpha\ell_\alpha'/u_i-K\alpha T\Psi_M/u_i.
\]
These identities and MCB14 prove MCB2. Since
\[
 \ell_\alpha'(t)
 =(2+t)^{\alpha/\sigma-1}
   \left[1+\frac{\alpha}{\sigma}(1+\log(2+t))\right]\le C
\]
uniformly for the stated range of \(\alpha\), MCB1 and
\(\Psi_M\ge V^\sigma\) imply
\(K\alpha\ell_\alpha'/u_i\le CV^{-\sigma}\).

For the sum logarithm, apply the same contact calculation in one
velocity coordinate at a time. The denominator \(Z\) only makes the
barrier fractions smaller; the original source value satisfies
\(W_i/Z\le u_i/Z\le1\). This proves MCB3 without changing the rows.

## MCB5. Native-source and contact scope

At an essential-source contact, first fix the finite source compact,
\(\alpha\), \(M\), and all penalty parameters. The small receiving
annulus is classical and admits the usual extremal passage. The
omitted negative tail is dominated by MCB13, an integrable majorant
independent of the classical index. Thus the same finite-annulus
Pucci/source repair used in ATP applies, with the displayed
\(M^\sigma\) constant. One must still take the native index after the
chosen compact. This lemma does not remove that order requirement.

MCB gives an explicit price for increasing normalized spatial
confinement. It does not prove that a proposed contact lies where a
dimensionless transport penalty has a favorable derivative. In
particular, an optimization in a center parameter must control the
TOTAL velocity penalty gradient. The relative hinge gradient can
cancel the ratio gradient on a cheap characteristic. The pending
A-optimization calibration by /root/core_challenge addresses that
separate issue; MCB must not be read as a closure of that construction.
