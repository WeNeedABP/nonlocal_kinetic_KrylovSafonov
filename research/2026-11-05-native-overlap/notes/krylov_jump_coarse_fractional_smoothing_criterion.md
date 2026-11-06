# A fractional smoothing criterion for the coarse covariance telescope

Date: 2026-11-05. Author: /root/kjn_audit.
Claim ID: KCR.
Status: complete auxiliary criterion and stated proper-class application;
author reconstruction completed, independent audit requested.

The exact target is unchanged and unresolved. This note supplies a
sufficient fractional smoothing sum for the fixed coarse observation.
It does not assume that the full phase measure has a density. The
criterion applies to some actual laws whose entire phase occupation is
purely singular. Its unpaid general premise retains physical time.

## KCR0. Historical checks and scope

The following complete sources were read before this calculation:

- [FHD](../../2026-10-30-second-window/flux_fine_scale_rectangle_hardy_debit.md),
  blob ec46a9ed0df4367cf12839b3b3e9e1679e5eed1c: the exact bounded
  logarithmic radial derivative, the old absolute Hardy debit, and the
  sufficiency of a genuinely fixed velocity observation for its
  source-concentration interface.
- [SMT](../../2026-10-30-second-window/root_scale_dependent_matrix_telescope_obstruction.md),
  blob a98afafafa1f59fd6a70da92a939130e3b78ace5: bounded radial derivative
  alone does not give the telescope, even with a coarse observation.
- [SOL](../../2026-10-30-second-window/flux_sheared_observation_entropy_limit.md),
  blob df061798315054df177103b00ae1a394d6923814: a changing coarse shear
  cannot silently be identified with its lag-zero entropy limit.
- [PTC](../../2026-10-28-continuation/source_power_terminal_projection_concentration.md),
  blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, and
  [its audit](../../2026-10-28-continuation/source_power_terminal_projection_concentration_audit.md),
  blob e186a2682c2534d91c2c9efce5d7206a1a6d5408: actual terminal velocity
  and linear phase projections have a structural positive Frostman
  exponent. The original one-jump input
  [FCR2](../../2026-10-28-continuation/counter_bv_focal_rigidity.md),
  blob 775a04e4550b65c10e010bb23cd901c08bf592b7, was also read.
- [HPS](../../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md),
  blob 8f244906d70a0c2a365decf155a6e44f2c2261c4, its
  [audit](../../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity_source_audit.md),
  blob 1fc903ca6bb5f8b6101983b27b4e517ccd49129c, and
  [SSP](../../2026-10-28-continuation/row_smooth_shell_pure_phase_extension.md),
  blob b43cb70fdcd22cde81333172af9ab479b2f84435: actual unrestricted
  velocity occupation can be purely singular. An unrestricted
  velocity-density Krylov estimate cannot be used as an input here.
- [AVS](../../2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md),
  blob 5f78f1e140f75db3cb166590e10f0c04935012a6, and
  [its audit](../../2026-10-28-continuation/row_autonomous_velocity_singularity_source_audit.md),
  blob b682bf0ec41d36c78bf123051373e579bd7dbec2: an independent smooth
  initial position gives smooth spatial marginals while the phase
  occupation remains singular.

KCR changes the false full-density premise to the explicit weaker sum
below. It does not discard FHD's tail debit, SOL's changing-information
issue, or any native law/profile/decoder obligation.

## KCR1. Measures, labels, and the sufficient sum

Work on \(\mathbb R^{2d}\). Fix \(0<\sigma<2\), \(1<p\le2\),
\(0<\theta_0<\theta_1\), and a coarse velocity width \(R_0>0\). Put
\(q=2/\sigma-1\), and define
\[
 \Sigma_h=\int_0^h r^q
 \begin{pmatrix}-rI_d\\I_d\end{pmatrix}
 \begin{pmatrix}-rI_d\\I_d\end{pmatrix}^{\mathsf T}\,dr .
 \tag{KCR1}
\]
As before, \(g_{\Sigma}\) has covariance \(2\Sigma\).
Let \({\sf C}_h\) be convolution with \((-hZ,Z)\),
\(Z\sim N(0,R_0^2I_d)\).

Let \(\mu\) be any finite positive phase measure. Let \(B_h(z)\) be a
scalar, vector, or finite matrix label, measurable in phase and locally
absolutely continuous in \(\log h\) at \(\mu\)-almost every phase point.
Assume
\[
       |B_h|\le M,\qquad |h\partial_hB_h|\le L
       \quad\mu\text{-a.e.},\quad 0<h\le H\le1 .
 \tag{KCR2}
\]
Matrix norms are Frobenius norms. Define
\[
 P_h^\theta=\mu*{\sf C}_h*g_{\theta\Sigma_h},\qquad
 Q_h^\theta=(B_h\mu)*{\sf C}_h*g_{\theta\Sigma_h},
\]
\[
 {\cal V}(h,\theta)=\int |Q_h^\theta|^2(P_h^\theta)^{p-2}.
 \tag{KCR3}
\]
The zero measure is trivial; otherwise \(P_h^\theta>0\).

Set \(c=\theta_0/2\), \(T_n=2^{-n-1}H\), and
\(\kappa_p=1-1/p\). The sufficient fractional smoothing sum is
\[
 {\mathfrak F}_p(\mu;H)
   =\sum_{n=0}^{\infty}
        T_n^{\kappa_p/\sigma}
        \|\mu*g_{c\Sigma_{T_n}}\|_p^p .
 \tag{KCR4}
\]
Then
\[
 0\le\int_0^H
       [{\cal V}(h,\theta_0)-{\cal V}(h,\theta_1)]\,\frac{dh}{h}
       \le C\,{\mathfrak F}_p(\mu;H).
 \tag{KCR5}
\]
The constant depends only on the displayed fixed parameters,
\(d,M,L\), and the label dimension. It is independent of the measure,
all lower age cutoffs, and any smoothness of \(B_h\) in phase.

This is a sufficient condition, not a necessary characterization.
For example, if \(\mu\) has an \(L^p\) density, then
\({\mathfrak F}_p\le C H^{\kappa_p/\sigma}\|\mu\|_p^p\).
More generally, a bound
\(\|\mu*g_{c\Sigma_T}\|_p^p\le A T^{-\eta}\), with
\(\eta<\kappa_p/\sigma\), makes the sum finite even when \(\mu\) is
singular.

The genuine normalized truncated covariance is included. For a
measurable elliptic row,
\[
 B_R=\frac12R^{\sigma-2}\int_{|w|\le R}
                  ww^{\mathsf T}k(z,w)|w|^{-d-\sigma}\,dw ,
\]
polar integration gives, for almost every \(R\),
\[
 R\partial_RB_R
   =(\sigma-2)B_R+
      \frac12\int_{\mathbb S^{d-1}}
                   \omega\omega^{\mathsf T}k(z,R\omega)\,d\omega.
 \tag{KCR6}
\]
Thus \(B_h=B_{h^{1/\sigma}}\) satisfies KCR2 with structural \(M,L\).
This statement is pointwise in the latent state, so it remains valid
when \(\mu\) is singular.

## KCR2. A Fourier bound on one age band

Fix \(0<T\le1/2\), put \(\rho=T^{1/\sigma}\), and write \(h=Tu\),
\(1\le u\le2\). Since \(\Sigma_h-\Sigma_T\) is positive semidefinite,
the two residual covariances
\[
              \theta_i\Sigma_h-c\Sigma_T,\quad i=0,1,
\]
are positive definite. Let \({\cal T}_{T,u}\) be convolution by
\[
 {\sf C}_{Tu}*
       [g_{\theta_0\Sigma_{Tu}-c\Sigma_T}
          -g_{\theta_1\Sigma_{Tu}-c\Sigma_T}].
 \tag{KCR7}
\]
For every \(f\in L^p(\mathbb R^{2d})\),
\[
 \|{\cal T}_{T,u}f\|_{L^p([1,2]_u\times\mathbb R^{2d})}
                \le C_p\rho^{1-1/p}\|f\|_p .
 \tag{KCR8}
\]

Here is the proof, including the age resonance. For phase frequency
\(\xi=(\xi_x,\xi_v)\), put
\[
              A=T\rho\,\xi_x,\qquad B=\rho\,\xi_v,\qquad
              r=(|A|^2+|B|^2)^{1/2}.
\]
Uniformly for \(u\in[1,2]\),
\[
 E_u:=\xi^{\mathsf T}\Sigma_{Tu}\xi
             \asymp |A|^2+|B|^2 .
\]
The Fourier multiplier in KCR7 is
\[
 e^{-R_0^2|B-uA|^2/(2\rho^2)}
       e^{cE_1}(e^{-\theta_0E_u}-e^{-\theta_1E_u}).
\]
Because \(cE_1\le(\theta_0/2)E_u\), its square is at most
\[
 C\min(r^4,1)e^{-c_1r^2}
                    e^{-R_0^2|B-uA|^2/\rho^2}.
 \tag{KCR9}
\]
If \(|A|\ge r/4\), integrating the last Gaussian along the line
\(B-uA\) gives at most \(C\min(1,\rho/|A|)\). Multiplication by
the first factor in KCR9 bounds the result by \(C\rho\).
If \(|A|<r/4\), then for \(1\le u\le2\)
\[
              |B-uA|\ge(\sqrt{15}/4-1/2)r .
\]
The integral is then \(O(\rho^2)\), and hence at most \(C\rho\).
The zero frequency has multiplier zero. Therefore
\[
 \sup_\xi\int_1^2
       |\widehat{\cal T}_{T,u}(\xi)|^2du\le C\rho.
 \tag{KCR10}
\]
Plancherel gives the \(L^2\)-to-\(L^2(u,z)\) bound \(C\rho^{1/2}\).
The \(L^1\)-to-\(L^1(u,z)\) norm is at most two, because KCR7 is
a difference of probability convolutions. Riesz–Thorin interpolation
gives KCR8 for \(1<p\le2\).

No phase derivative of an input or coefficient is used.

## KCR3. Retaining the changing covariance label without a Hardy loss

On this band put
\[
 f_T=\mu*g_{c\Sigma_T},\qquad
 F_u=(B_{Tu}\mu)*g_{c\Sigma_T}.
\]
The fixed smoothing, KCR2, and dominated differentiation give an
\(L^p\)-absolutely-continuous curve with
\[
 |F_u|\le M f_T,\quad
 |\partial_uF_u|\le (L/u)f_T,\quad
 \|F_1\|_p+\int_1^2\|\partial_uF_u\|_pdu
                           \le C(M,L)\|f_T\|_p .
 \tag{KCR11}
\]
The correct way to use the bounded radial derivative here is the exact
identity
\[
 F_u=F_1+\int_1^2 1_{\{a\le u\}}\partial_aF_a\,da.
\]
Apply \({\cal T}_{T,u}\), then Minkowski and KCR8, including restriction
of its output to \(a\le u\). This gives
\[
 \|{\cal T}_{T,u}F_u\|_{L^p(u,z)}
       \le C\rho^{1-1/p}
          \left(\|F_1\|_p+\int_1^2\|\partial_aF_a\|_pda\right)
       \le C\rho^{1-1/p}\|f_T\|_p .
 \tag{KCR12}
\]
The same estimate applies to the constant input \(f_T\).

This argument does not bound a changing-label source absolutely by
\(\int H(h)\,dh/h\). It keeps the signed fine-amplitude difference in
the operator before integrating the label variation.

## KCR4. Passing from the linear estimate to the potential

At either amplitude, both \(P_{Tu}^{\theta_i}\) and
\(Q_{Tu}^{\theta_i}\) are obtained from \(f_T,F_u\) by a common
probability convolution. In particular,
\[
 |Q_{Tu}^{\theta_i}|\le M P_{Tu}^{\theta_i},\qquad
 \|P_{Tu}^{\theta_i}\|_p\le\|f_T\|_p .
\]
On the cone \(|Q|\le MP\), the gradient of
\(\Phi(P,Q)=|Q|^2P^{p-2}\) is bounded by \(C(M,p)P^{p-1}\).
The segment between two points of this cone stays in the cone.
The mean-value formula and Hölder's inequality therefore give
\[
 \begin{split}
 |{\cal V}(Tu,\theta_0)-{\cal V}(Tu,\theta_1)|
 \le C\|f_T\|_p^{p-1}
   \big(&\|P_{Tu}^{\theta_0}-P_{Tu}^{\theta_1}\|_p\\
       &+\|Q_{Tu}^{\theta_0}-Q_{Tu}^{\theta_1}\|_p\big).
 \end{split}
 \tag{KCR13}
\]
Those differences are precisely
\({\cal T}_{T,u}f_T\) and \({\cal T}_{T,u}F_u\).
Integrating over \(1\le u\le2\), using \(dh/h=du/u\), KCR8,
and KCR12, proves the band estimate
\[
 \int_T^{2T}
      [{\cal V}(h,\theta_0)-{\cal V}(h,\theta_1)]\,\frac{dh}{h}
       \le C T^{\kappa_p/\sigma}
                    \|\mu*g_{c\Sigma_T}\|_p^p .
 \tag{KCR14}
\]
The difference is nonnegative by joint convexity of \(\Phi\) and
common additional fine Gaussian convolution at fixed \(h\).
Summing the disjoint dyadic bands proves KCR5.

## KCR5. An actual singular-phase class satisfies the criterion

Now take \(d=1\). Let \(V\) be any actual increment-even
stable-comparable velocity semimartingale in the full class of PTC.
Choose \(X_0\) independently of its entire path, with probability density
\(a\in L^\infty(\mathbb R)\), and set
\[
          X_t=X_0+\int_0^tV_r\,dr,\qquad \nu_t=\operatorname{Law}(V_t).
\]
The joint law \(\mu_t\) obeys the measure domination
\[
                  \mu_t(dx,dv)\le\|a\|_\infty\,dx\,\nu_t(dv).
 \tag{KCR15}
\]
This uses independence of \(X_0\), not just regularity of the spatial
marginal. PTC gives a structural exponent \(0<\beta<\min(1,\sigma)\)
(after decreasing its exponent if needed) such that
\[
       \sup_b\nu_t([b-r,b+r])
          \le C\min\{1,(r/t^{1/\sigma})^\beta\},\qquad t>0.
 \tag{KCR16}
\]
A Gaussian at velocity scale \(\rho=T^{1/\sigma}\) therefore satisfies
\[
       \|\nu_t*g_{c_v\rho^2}\|_\infty
                    \le C t^{-\beta/\sigma}\rho^{\beta-1}.
 \tag{KCR17}
\]
For example, split the Gaussian integral into doubling intervals and
sum \(2^{j\beta}e^{-c4^j}\). This bound remains valid when
\(\rho>t^{1/\sigma}\), although the trivial \(C/\rho\) bound is then
better.

KCR15 and the velocity marginal of the joint Gaussian imply
\[
       \|\mu_t*g_{c\Sigma_T}\|_\infty
          \le C\|a\|_\infty
                  t^{-\beta/\sigma}\rho^{\beta-1}.
\]
The smoothed law has mass one, so
\[
       \|\mu_t*g_{c\Sigma_T}\|_p^p
          \le C\|a\|_\infty^{p-1}
             t^{-\beta(p-1)/\sigma}
             \rho^{-(1-\beta)(p-1)} .
 \tag{KCR18}
\]
Choose
\[
                    1<p<\min\{2,(1-\beta)^{-1}\}.
 \tag{KCR19}
\]
Then
\[
 \kappa_p-(1-\beta)(p-1)
       =(p-1)(\beta-1+1/p)>0,
\]
so KCR4 is finite. The factor in physical time is integrable on
\((0,1]\), because \(\beta<\sigma\) and \(p<2\). Thus
\[
       \int_0^1{\mathfrak F}_p(\mu_t;H)\,dt<\infty,
 \tag{KCR20}
\]
with the displayed structural and initial-density dependencies.
Applying KCR5 gives a finite physical-time-integrated coarse covariance
telescope for this class.

In particular, take the actual autonomous-velocity HPS/SSP process
and independent smooth initial position used in AVS. Its entire phase
occupation is purely singular, yet KCR20 holds. This demonstrates
that the criterion does not hide full phase absolute continuity.

PTC is inherited. The new steps are the smoothing sum KCR4, its
coarse-telescope bound, and the application through KCR15–KCR18.

## KCR6. The general unpaid premise is conditional phase geometry

Velocity-marginal Frostman bounds alone do not imply KCR4. A simple
test is the static measure
\[
                      \mu=\operatorname{Law}(Z,Z),
                  \qquad Z\sim N(0,1),
 \tag{KCR21}
\]
on \(\mathbb R^2\). Both marginals have smooth bounded densities.
After adding \(N(0,2c\Sigma_T)\), its covariance is
\[
 \begin{pmatrix}1&1\\1&1\end{pmatrix}+2c\Sigma_T .
\]
For \(T\downarrow0\), one eigenvalue is bounded above and below by
positive constants and the other is comparable to \(\rho^2\).
Indeed the variance in the transverse direction \((-1,1)\) is
comparable to \(\rho^2\). Hence its determinant is comparable to
\(\rho^2\), and its exact Gaussian \(L^p\) power is comparable to
\(\rho^{-(p-1)}\). The summands in KCR4 grow like
\[
             \rho^{\kappa_p-(p-1)}
                  =\rho^{-(p-1)^2/p}.
\]
Thus KCR4 diverges for every \(p>1\) despite smooth marginals. This
diagnostic is a frozen measure; it is not asserted to be an actual
stable kinetic occupation.

For a general native law, the independence in KCR15 is not available.
The velocity row may depend on initial position and its future
transport. Conditioning on the position can destroy the marginal
Frostman bound. The remaining task is to establish KCR20, or a
different adequate fractional norm, for the same physical-time-retaining
native laws at compatible costs.

Time-erasing does not pay this premise. A fractional bound for
\(\int\mu_t\,dt\), perhaps obtained by spatial clock changes on
nonzero-velocity slabs, gives no upper bound for
\(\int\|\mu_t*g_{c\Sigma_T}\|_p^pdt\). Jensen has the opposite
direction. Conditioning that time-changed construction on its actual
physical arrival time reintroduces a kinetic transport/trace
obligation. No such conditioning is used or licensed here.

