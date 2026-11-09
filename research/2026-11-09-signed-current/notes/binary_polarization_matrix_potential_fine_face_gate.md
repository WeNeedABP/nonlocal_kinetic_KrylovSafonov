# Binary polarization and the fine-face scaling of a matrix potential

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: BPF.
Status: **exact algebra and an obstruction to a specified parameter estimate**.
No universal impossibility theorem for signed potentials is claimed.

The GFT Gaussian bound controls a linear matrix entropy potential. This
note checks what happens when it is polarized between two colors and
the density exponent p tends to one. The distinction matters when a
raw sharp-profile copy must be taken at an exponentially small scale.

## 1. Exact binary density and matrix polarizations

At an output with total density P>0 let

\[
P_0=aP,\quad P_1=bP,\quad a=1-u,\ b=u,\quad
U=u(1-u),
\]
\[
A_i=N_i/P_i,\quad A=aA_0+bA_1,\quad
\Delta=A_1-A_0,\quad p=1+\varepsilon,\quad\varepsilon>0.
\]

Matrix norms and inner products below are Frobenius. Ratios at a zero
color are interpreted by the corresponding limiting formula. Define
the density polarization

\[
R_p=\int[P^p-P_0^p-P_1^p]
   =\int P^p h_\varepsilon(u),\qquad
h_\varepsilon(u)=1-a^{1+\varepsilon}-b^{1+\varepsilon}.
\tag{BPF1}
\]

For each fixed 0<u<1,

\[
h_\varepsilon(u)=\varepsilon h(u)+O(\varepsilon^2),
\qquad h(u)=-a\log a-b\log b,
\tag{BPF2}
\]

and globally on [0,1],

\[
0\le h_\varepsilon(u)\le\varepsilon h(u).
\tag{BPF3}
\]

The inequality uses \(1-e^{-x}\le x\). On a fixed compact subinterval
of (0,1), \(h_\varepsilon(u)\ge c\varepsilon\) for all sufficiently
small epsilon. A common positive copied density and posterior bounded
away from both endpoints on a fixed set therefore give a coarse
density-polarization floor of order epsilon, not order one.

Now polarize the linear tensor potential:

\[
\Phi_p=\int\left[
 \frac{\|N_0\|^2}{P_0^{\,2-p}}
+\frac{\|N_1\|^2}{P_1^{\,2-p}}
-\frac{\|N\|^2}{P^{\,2-p}}\right].
\tag{BPF4}
\]

Its integrand has the exact alternative form

\[
P^p\left[
 U\|\Delta\|^2
 -a(1-a^\varepsilon)\|A_0\|^2
 -b(1-b^\varepsilon)\|A_1\|^2\right].
\tag{BPF5}
\]

Indeed \(\sum_i u_i\|A_i\|^2-\|A\|^2=U\|\Delta\|^2\).
Consequently

\[
\Phi_1=\int P\,U\|\Delta\|^2
      =\int\frac{\|N_1-uN\|^2}{P\,U}.
\tag{BPF6}
\]

This leading term does not contain epsilon. It is the conditional
variance explained by the color, and it may be nonzero when the
ordinary ambiguity is small.

For bounded matrix labels \(\|A_i\|\le M\), a direct nonnegative
correction is

\[
Q_p=\Phi_p+M^2R_p
=\int P^p\!\left[
U\|\Delta\|^2+
\sum_{i=0}^1 u_i(1-u_i^\varepsilon)
              (M^2-\|A_i\|^2)\right].
\tag{BPF7}
\]

Thus

\[
\int P^pU\|\Delta\|^2
 \le Q_p
 \le\int P^pU\|\Delta\|^2+M^2R_p.
\tag{BPF8}
\]

This is only a size/positivity statement. BPF7 has not been shown to
satisfy the current inequality in FPRC.

The lack of an epsilon factor is not an artifact of an estimate.
For example, on a set of unit measure take P=1, u=D, scalar A_0=1,
A_1=2, and M=2. Then
\(Q_p\ge D(1-D)\), while
\(R_p\le\varepsilon h(D)\).
This is an algebraic coarse-prior example, not a native kinetic
counterexample. It shows that a native bound of size D for coarse
ambiguity alone cannot be reinterpreted as an epsilon-D bound for
this polarization.

## 2. Fine-face estimates and the kernel-density inflation

Suppose an additional copy has age tau and its smoothed total density
satisfies

\[
\|P_\tau\|_\infty\le C\tau^{-m}
\tag{BPF9}
\]

on the relevant fine range, with m>0 independent of epsilon.
For a pure fixed vertical observation followed by a Gaussian kinetic
copy, one may take m=3d/2 from the spatial Gaussian marginal and the
fixed vertical kernel's supremum. The ballistic spatial covariance
variant described in Section 5 instead has m=d. A fixed vertical
kernel followed by the genuine sigma-stable kinetic copy has
\(m=d(1+1/\sigma)\). These are kernel upper bounds, not assertions
about an unsmoothed actual density.

If the fine coefficient-color variance is bounded by \(C D^\vartheta\),
then the unscaled matrix term is bounded by

\[
\int P_\tau^{\,1+\varepsilon}U_\tau\|\Delta_\tau\|^2
 \le C^\varepsilon\tau^{-m\varepsilon} C D^\vartheta.
\tag{BPF10}
\]

The fixed bounded-label baseline gives at most the linear exponent
vartheta=1 from a native coarse ambiguity of size D. GFT's Gaussian
moment transfer generally gives vartheta<1 unless an additional
argument improves it. Neither interface supplies vartheta>1.

For comparison, if the Brier ambiguity
\(\delta=\int P_\tau U_\tau\) is small and P has mass one, then

\[
\int P_\tau h(u_\tau)
 \le C\delta\log(e/\delta).
\]

One proof is to put \(e(u)=\min(u,1-u)\), use
\(e(u)\le2U\), \(h(u)=h(e(u))\), and apply concavity of h followed by
its elementary small-argument bound. Therefore

\[
R_p(\tau)\le
 C\varepsilon\,C^\varepsilon\tau^{-m\varepsilon}
       \delta\log(e/\delta).
\tag{BPF11}
\]

The binary density entropy itself carries the desired epsilon factor.
The matrix variance in BPF10 does not.

## 3. Exact optimization at the raw-profile copy scale

This section is a parameter test of the stated bounds, not a proof
that a candidate potential must attain their upper bounds.

Suppose the available raw estimator error is of the form
\(D+C\tau^{c\alpha}\), with c>0 fixed, and one chooses a fine floor

\[
\tau_{\rm f}=D^{K/\alpha},\qquad K>0,
\tag{BPF12}
\]

to make the modulus contribution comparable to or smaller than D.
RTC records the raw spatial exponent alpha/(1+sigma) and its
exponentially small guaranteed separation scale. Applying that
modulus to a CPB prelimit still requires the same-law approximation
and its order of limits; BPF12 is not a transfer from the older TSC
law to a new law.

After division by a coarse floor \(c\varepsilon\), the estimate BPF10
has the decisive factor

\[
F(\varepsilon)
 =\frac{D^\vartheta
       \exp[m\varepsilon\log(1/\tau_{\rm f})]}
       {\varepsilon}.
\tag{BPF13}
\]

For every \(L=\log(1/\tau_{\rm f})>0\),

\[
\inf_{\varepsilon>0}
 \frac{D^\vartheta e^{mL\varepsilon}}{\varepsilon}
 =e\,mL\,D^\vartheta,
\quad
\varepsilon_{\rm opt}=1/(mL).
\tag{BPF14}
\]

This follows by differentiating \(\log F=mL\varepsilon-\log\varepsilon\).
With BPF12,

\[
\inf F=e\,mK
 \frac{D^\vartheta\log(1/D)}{\alpha}.
\tag{BPF15}
\]

At a fixed physical horizon the available native scale is
D comparable to alpha. For vartheta<=1, BPF15 does not tend to zero;
for vartheta=1 it grows like \(\log(1/\alpha)\).
Restricting epsilon to any smaller admissible range cannot improve
this infimum. The innocuous factor \(C^\varepsilon\) merely replaces
mL by mL+log C.

Thus neither epsilon proportional to alpha nor a different choice of
epsilon closes this PARTICULAR unscaled-potential estimate. A genuine
epsilon prefactor in the current/potential inequality, a sufficiently
stronger native fine variance, a different fine-face cancellation,
or a different observation would change the calculation. The
optimization is not a theorem excluding those alternatives.

If a valid candidate were instead \(\varepsilon Q_p\), its matrix
fine bound after normalization would be
\(D^\vartheta e^{mL\varepsilon}\). Choosing epsilon of order 1/L
would make this vanish for every vartheta>0. Obtaining that prefactor
without losing it elsewhere is therefore a concrete analytic gate.

## 4. Why the prefactor is not automatic in a de Bruijn payment

Here is an exact scalar one-velocity calculation identifying the
density-score term. It uses smooth positive data and legitimate
integration by parts, or a periodic phase variable. It is an algebraic
test of the local tensor current, not an assertion of additional
regularity of the actual row.

Let the physical colored equations be

\[
\partial_t P_i=\partial_{vv}(P_i A_i),
\quad A_i\ge\lambda_*,
\]

and use a common copy heat generator \(\theta\partial_{vv}\), with
0<=theta<lambda_*. Put \(g=\partial_v\log P\),
\(\Delta=A_1-A_0\), \(U=u(1-u)\). For Shannon conditional entropy
\(H=\int P h(u)\), the exact physical derivative is

\[
\partial_tH
=\int P(\partial_v\Delta+\Delta g)\partial_vu
 +\int P\,\frac{uA_0+(1-u)A_1}{U}
                     |\partial_vu|^2.
\tag{BPF16}
\]

To verify it directly, differentiate \(P h(P_1/P)\), integrate the
two fluxes twice, use \(h''=-1/U\), and integrate
\(-P\Delta\,\partial_{vv}u\) once. Every density-score term then has
the sign shown in BPF16.

The copy derivative of H is
\(\theta\int P|\partial_vu|^2/U\).
Therefore the copy-minus-physical current is

\[
J_H=-\int P(\partial_v\Delta+\Delta g)\partial_vu
 -\int P\,\frac{uA_0+(1-u)A_1-\theta}{U}
                       |\partial_vu|^2.
\tag{BPF17}
\]

Writing lambda=lambda_*-theta, the elementary Young estimate gives

\[
J_H\le
 \frac1{4\lambda}\int P U
              |\partial_v\Delta+\Delta g|^2.
\tag{BPF18}
\]

A retained half of the negative square is available by doubling the
constant on the right. The issue is the term \(PU\Delta^2g^2\), not
only \(\partial_v\Delta\).

At p=1 the linear-potential polarization has the exact UNIT-RATE
common-heat derivative (multiply the right side by theta for rate theta)

\[
-\partial_\tau\Phi_1
=2\int P\left[
 U|\partial_v\Delta|^2
 -2\Delta(\partial_v A)(\partial_vu)
 +\Delta^2|\partial_vu|^2\right].
\tag{BPF19}
\]

Indeed each linear pair obeys
\(-\partial_\tau\int P_iA_i^2=2\int P_i|\partial_vA_i|^2\).
Subtract the total pair and use
\(\partial_v A=a\partial_vA_0+b\partial_vA_1+\Delta\partial_vu\).
Formula BPF19 contains no density-score square and is not generally
nonnegative.

For p=1+epsilon, the GFT10 quadratic for a linear pair contains

\[
p(p-1)P^p A^2|\partial_v\log P|^2.
\]

After color polarization, the coefficient of the pure \(g^2\) term is
exactly \(p(p-1)\) times the integrand of Phi_p. Its leading
conditional-variance contribution is therefore

\[
\varepsilon\,P\,U\Delta^2g^2+O(\varepsilon^2)
\tag{BPF20}
\]

on fixed smooth bounded jets away from zero density and zero color.
Other polarized gradient terms and their signs remain; BPF20 alone
is not a positive lower bound for the full derivative.

On the same fixed jets the density polarization and its current have
leading order epsilon times the Shannon quantities. Consequently a
direct absolute Young payment of the density-score part of
epsilon J_H by the GFT de Bruijn score term uses an UNscaled
matrix potential: the dissipation supplying that score is itself
only of order epsilon. Multiplying the potential by an additional
epsilon would supply order epsilon^2 at this step.

This locates the missing prefactor in that standard estimate. A
different signed cancellation could avoid BPF18 or combine the
remaining terms in BPF19--20. No such cancellation is proved here,
and BPF18 is not declared a necessary step of every possible method.

## 5. A covariance variant with a small entropy clock, and its limit

The following exact variation of GFT explains why p tending to one was
tested. Use GFT's Galilean notation, h=t-s, beta=H^2/2, and define

\[
K=\beta[L_tL_t^\top+h^2EE^\top]+\theta\Sigma_{s,t}.
\tag{BPF21}
\]

The additional x Gaussian is ballistic in scale. In the frame s=0,

\[
K=
\begin{pmatrix}
2\beta h^2+\theta h^3/3&-\beta h-\theta h^2/2\\
-\beta h-\theta h^2/2&\beta+\theta h
\end{pmatrix}\otimes{\rm Id},
\]
\[
\det K=\beta^2h^2+\tfrac43\beta\theta h^3
                         +\theta^2h^4/12.
\]

The leverage of the actual physical segment direction is uniformly
bounded by \(2/\beta\): this also follows from
\(K\ge\beta[L_tL_t^\top+h^2EE^\top]\) and direct inversion.
Thus the fixed-tensor Gaussian likelihood and entropy bounds retain
uniform constants. At fixed t,

\[
\partial_s K=-2\beta hEE^\top-\theta L_sL_s^\top.
\]

The full observed density equation is now

\[
\partial_s p
=D_s^2:(n-\theta p\,{\rm Id})
                  -2\beta h\Delta_y p+j.
\tag{BPF22}
\]

The mixed flux has become an explicit negative spatial diffusion.
Its sign has not disappeared.

For a Gaussian mixture with covariance 2K,
\(D^2\log p\ge-(2K)^{-1}\).
Integration by parts therefore gives the weighted Fisher bound

\[
\int p^p|\partial_e\log p|^2
 \le\frac{e^\top K^{-1}e}{2p}\int p^p.
\tag{BPF23}
\]

Since \(E^\top K^{-1}E\le1/(\beta h^2)\), the positive contribution of
the negative spatial diffusion in BPF22 to the density p-entropy is
at most

\[
\frac{d(p-1)}h\int p^p.
\tag{BPF24}
\]

This is a small-coefficient critical clock. It is not an integrable
clock at zero age, and integrating it still loses a power of the fine
scale. Moreover, polarizing a total-density upper estimate does not
give an upper estimate for the binary difference by subtraction.
Sections 1--4 check precisely why the density bound cannot simply
be renamed a binary closure.

## 6. Provenance and next obligation

- GFT, \`gaussian_fixed_tensor_entropy_and_shear_geometry.md\`,
  blob \`b23ab2b0d716549e79b4621a2edfae7258285b9a\`:
  Gaussian square domination, matrix entropy and exact signed shear.
- FST v2, \`fixed_segment_tensor_native_coarse_refit.md\`,
  blob \`59d39643e1bcfea79a06556ecbedca48b80b5d34\`:
  same-law coarse refit, bounded Student labels and Gaussian moments.
- FPRC, \`fixed_physical_time_potential_rectangle_closing_criterion.md\`,
  blob \`69127e75d8c458e52af236d9be511b51efe55ca8\`:
  the actual fixed-time derivative and fine-face conditions.
- RTC, \`../../2026-11-08-endpoint-communication/notes/raw_tsc_cohort_decoder_and_copy_current_gate.md\`,
  blob \`63823e2abd360d50e506a018ab3124928fd72626\`, Section 6:
  raw spatial exponent and the exponentially small guaranteed scale.
- CPB v2, \`classical_prelimit_common_folded_transport_bridge.md\`,
  blob \`9c264371414cff9e6206dfe9c9abb6c36147c00d\`:
  the actual classical prelimit and its native order of limits.

The next executable test is a SIGNED binary matrix-potential identity
that avoids the absolute density-score payment BPF18, or an actual
cancellation of its coefficient-variance fine face. The density
p-entropy bound and the small clock BPF24 alone do not supply either.

