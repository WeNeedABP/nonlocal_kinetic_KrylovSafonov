# All-order signed copy commutator and the complete gamma-two entropy identity

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **ASC**.
Status: **proved auxiliary extension; independent audit requested**.

This note removes the restriction \(1<\sigma<2\) from the legality of
GTR's finite-floor entropy identity. It uses a faster, fixed Student
observation, which is still a genuine source allowed by TFV1. The
original actual velocity can have infinite first moment. The decisive
object is the signed kernel \(y_v\cdot\nabla_x k_\tau\), not its
uncompensated first-moment upper bound.

No estimate of GTR's remaining coefficient covariance or transport
remainder is asserted here. The stronger fixed-floor small-age estimate
is the separate GTF/PSC task. All arrivals, physical time, and the true
terminal atom remain those of the same capped actual law.

## 1. Scope and one admissible observation

Fix \(0<\sigma<2\), \(0<\lambda\le q\le\Lambda\), an increment-even
actual row, and \(0<A_0<\lambda\). Use GTR's unchanged common actual
kinetic family, including physical time, frozen at the deterministic
time \(T\). Let its fixed tagged birth have the form
\[
B_i(dt,dz)=B_{i,t}(dz)\,dt,\qquad
\sum_i\int B_{i,t}(1)\,dt<\infty,
\]
supported in \([a,b]\), where \(b<T\). This includes the genuine
bounded-rate product birth in GTR/QSR. No phase density or first
velocity moment of the subsequent actual law is assumed.

Choose once and for all
\[
0<\beta<\min(1,\sigma),\qquad
r_H(w)=c_{d,k}H^{-d}(1+|w|^2/H^2)^{-k},\qquad
2k>d+\max(\sigma,1+\beta).
\tag{ASC1}
\]
Then
\[
\int(1+|w|)^{1+\beta}r_H(w)\,dw<\infty,\qquad
r_H(w)\le C_{d,k,\sigma}H^\sigma |w|^{-d-\sigma}.
\]
Thus TFV's marked physical channel \(f_Hr_H(w)\,dw\), with sufficiently
small fixed \(f_H>0\), is still dominated by the full actual row.
Selecting this observation does not alter the actual dynamics.

Use the reflected stable density and the observation
\[
\widehat g_\tau(\xi,\eta)=
\exp\left[-A_0c_{d,\sigma}\int_0^\tau|\eta-r\xi|^\sigma dr\right],
\qquad
k_\tau=g_\tau*(D_{-\tau})_\#r_H,\quad
D_{-\tau}w=(-\tau w,w).
\tag{ASC2}
\]
All constants below are uniform for \(\tau\) in a fixed compact
interval \([\tau_0,\tau_1]\subset(0,\infty)\). Their dependencies are
only the displayed parameters, this interval, and the chosen fixed
Student moments. In particular they do not use a first moment of the
actual occupation or an initial phase density.

## 2. A signed fractional identity replaces a missing first moment

For a phase function \(f\), let
\[
L_Df(z)=\frac12\int
 [f(z+Dw)+f(z-Dw)-2f(z)]\,|w|^{-d-\sigma}dw.
\]
Write \(L_v=L_{D_0}\). With the Fourier convention
\(\widehat f(\xi,\eta)=\int e^{i(\xi x+\eta v)}f(x,v)\,dx\,dv\), put
\[
j^g_\tau(y)=y_v\cdot\nabla_xg_\tau(y).
\]
The exact distributional identity is
\[
\boxed{\quad j^g_\tau=A_0(L_{D_{-\tau}}-L_v)g_\tau.\quad}
\tag{ASC3}
\]
Indeed Fourier multiplication gives
\(\widehat{j^g_\tau}=-\xi\cdot\nabla_\eta\widehat g_\tau\), whereas
\[
\xi\cdot\nabla_\eta\widehat g_\tau
=A_0c_{d,\sigma}
(|\eta-\tau\xi|^\sigma-|\eta|^\sigma)\widehat g_\tau.
\]
This also checks both signs in
\[
\partial_\tau g_\tau=A_0L_{D_{-\tau}}g_\tau
=j^g_\tau+A_0L_vg_\tau.
\]

For \(\|f\|_{1,\beta}=\int(1+|y|)^\beta|f(y)|\,dy\), the elementary
translation estimate and the second-difference formula imply
\[
\|L_D f\|_{1,\beta}
\le C_{\sigma,\beta,D}
 \left(\|f\|_{1,\beta}+\|D^2f\|_{1,\beta}\right).
\tag{ASC4}
\]
For \(|w|\le1\), integrate the second derivative along the segment;
the weight under bounded translations changes by a fixed factor.
For \(|w|>1\), its change is at most \(C(1+|w|^\beta)\), and
\(\int_{|w|>1}|w|^\beta\nu(dw)<\infty\) because \(\beta<\sigma\).
There is no integral of \(|w|^{1+\beta}\nu(dw)\) in ASC4.

The genuine copy's fixed-floor derivative bounds, used already by
QSR, imply
\(\|\partial^\alpha g_\tau\|_{1,\beta}<\infty\) for every fixed finite
multi-index. One may obtain the weighted bound by the unit-time
relative derivative estimates and the ordinary sub-\(\sigma\) stable
moment, followed by the exact kinetic scaling. Applying ASC4 to
\(\partial^\alpha g_\tau\) and ASC3 proves
\[
\|\partial^\alpha j^g_\tau\|_{1,\beta}<\infty.
\tag{ASC5}
\]
Since \(g_\tau\) is smooth, its distributional \(j^g_\tau\) is the
displayed classical product. Its integrability follows from the
signed identity; estimating that product by an absolute velocity
moment would be an invalid loss at low orders.

For the actual observation define \(j_\tau(y)=y_v\cdot\nabla_xk_\tau(y)\).
An exact decomposition is
\[
j_\tau
=j^g_\tau*(D_{-\tau})_\#r_H
 +\int w\cdot\nabla_xg_\tau(\,\cdot-D_{-\tau}w\,)r_H(w)\,dw.
\tag{ASC6}
\]
The weighted translation estimate and ASC1 pay the second term by
\[
C_{\tau_1}\|\nabla_xg_\tau\|_{1,\beta}
 \int |w|(1+|w|)^\beta r_H(w)\,dw.
\]
The same proof holds after any fixed number of phase derivatives.
Consequently
\[
\|\partial^\alpha k_\tau\|_{1,\beta}
+\|\partial^\alpha j_\tau\|_{1,\beta}<\infty,\qquad
\partial_\tau k_\tau=j_\tau+A_0L_vk_\tau
       \quad\hbox{in }L^1_\beta.
\tag{ASC7}
\]
All these bounds have finite polynomial losses at a positive floor,
by the scaling \(v\sim\tau^{1/\sigma}\),
\(x\sim\tau^{1+1/\sigma}\). No particular optimal exponent is needed
for the legality result.

The finite \(1+\beta\) Student moment is a sufficient hypothesis.
ASC does not assert the same absolute \(L^1_\beta\) conclusion for a
fixed Student having only stable-order tails when \(\sigma\le1\).

## 3. The copy commutator is a finite signed convolution

Let \(C_\tau f(z)=\int f(z+y)k_\tau(y)\,dy\) and
\(T_0=\partial_t+v\cdot\nabla_x\). For compact smooth tests,
\[
[T_0,C_\tau]f(z)
=-\int y_v\cdot\nabla_xf(z+y)k_\tau(y)\,dy
=\int f(z+y)j_\tau(y)\,dy.
\tag{ASC8}
\]
The last expression extends the commutator to every bounded
measurable test as a finite signed-kernel action. The intermediate
expression is needed only when its integral is legal. In particular
the bound of this commutator is \(\|j_\tau\|_1\), not
\(\int|y_v|k_\tau(y)\,dy\).

The time cap preserves observation time. Exactly as in GTR4,
\[
\partial_\tau C_\tau
=[T^T,C_\tau]+A_0C_\tau L_v+1_{\{t=T\}}[T_0,C_\tau].
\tag{ASC9}
\]
The last term remains at the terminal atom. ASC7--8 make it a finite
signed convolution for every \(0<\sigma<2\).

## 4. Kinetic Sobolev regularity of the actual copied occupation

Let
\[
\mu=BR_h^T,\qquad \nu=B(R_h^T)^2,\qquad
P_i=\mu_iC_\tau,\quad Q_i=\nu_iC_\tau,\quad
F_i=B_iC_\tau.
\]
On the interior time strip, write \(P_i(t,z)\,dt\,dz\) for the
convolved occupation. The original resolvent equation and ASC8 give
the exact distributional equation
\[
T_0P_i
=\mathcal A_{\mu_i,\tau}+\mu_i^\circ*j_\tau
  +(F_i-P_i)/h,
\tag{ASC10}
\]
where the actual collision convolution is
\[
\mathcal A_{\mu_i,\tau}(t,o)
=\frac12\int \mu_{i,t}^\circ(dz)\int q(t,z,w)
 \big[k_\tau(o-z-(0,w))+k_\tau(o-z+(0,w))
                   -2k_\tau(o-z)\big]\,\nu(dw).
\]
Evenness is used at the unchanged source point \(z\). No receiving
value of \(q\), derivative of \(q\), or physical density appears.
Two derivatives of \(k_\tau\) pay the small marks; its mass pays the
large marks. Therefore
\[
\|\mathcal A_{\mu_i,\tau}\|_{L^1(dt\,do)}
\le C_\tau\mu_i^\circ(1),\qquad
\|T_0P_i\|_{L^1}\le
C_\tau\mu_i^\circ(1)+h^{-1}\big(B_i(1)+\mu_i^\circ(1)\big).
\tag{ASC11}
\]
This argument uses the signed commutator before any transport moment
estimate. The right side does not contain
\(\int |v|\,\mu^\circ(dt,dx,dv)\).

Conjugate \(P_i\) by the determinant-one kinetic shear
\((t,x,v)\mapsto(t,x+tv,v)\). Its distributional time derivative is
the shear of \(T_0P_i\), in \(L^1\). Thus it has the ordinary
\(W^{1,1}\) time representative with values in phase \(L^1\).
The same holds locally for its scalar sections. This proves the
kinetic chain rule for the binary perspective
\(\Phi(p_0,p_1)=p_0p_1/(p_0+p_1)\), with value zero at zero:
its first derivatives are bounded and are \((i-u)^2\).

On \(\{P>0\}\), \(u=P_1/P\) has the weighted directional derivative
\[
\int P|T_0u|
\le \|T_0P_1\|_1+\|T_0P\|_1<\infty.
\tag{ASC12}
\]
There is no assertion that \(\partial_tu\) and
\(v\cdot\nabla_xu\) are separately globally integrable. Local quotient
derivatives and positive-floor phase scores are sufficient; zero
mass sections contribute zero to the perspective identity.

RSE gives
\(\nu\le[1+(T-a)/h]\mu\). Consequently ASC12 also pays
\(\int Q|T_0u|\) at each fixed \(h>0\). This is a legality bound,
not the small-age estimate needed to close GTR.

## 5. Cutoffs, terminal traces, and the complete entropy identity

One can pass from compact tests using
\[
\chi_R(x,v)=\chi(x/R^2)\chi(v/R).
\]
Its transport error satisfies
\[
|v\cdot\nabla_x\chi_R|\le C/R
\tag{ASC13}
\]
because its velocity factor is supported in \(|v|\le2R\).
This pays the error against any finite occupation without a first
moment. The collision cutoff errors converge to zero by even
second differences and the full finite large-mark rate. For the
product cross term, use
\[
|\Delta_w\chi_R\,\Delta_w u|
\le C\min(|w|/R,1)\min(C_\tau|w|,1)
\]
and dominated convergence, first on bounded marks and then on the
integrable large-mark tail. The commutator passage is dominated
directly by \(\|j_\tau\|_1\). Thus no hidden high-velocity transport
boundary survives. Equivalently the global kinetic shear gives the
same chain rule without a spatial boundary.

The complete time cap must still be handled separately. Stochastic
continuity of the actual process at the deterministic \(T\), together
with \(L^1\) translation continuity of \(k_\tau\), gives the exact
colored phase traces
\[
P_i^\circ(T-)=P_{i,\mathrm{cap}}/h,\qquad
Q_i^\circ(T-)=(Q_{i,\mathrm{cap}}-P_{i,\mathrm{cap}})/h.
\tag{ASC14}
\]
For example the first formula follows by comparing
\[
h^{-1}\int_a^b e^{-(t-s)/h}B_{i,s}Q_{s,t}\,ds
\quad\hbox{with}\quad
\int_a^b e^{-(T-s)/h}B_{i,s}Q_{s,T}\,ds
\]
after convolution and letting \(t\uparrow T\). The second uses the
gamma-two density \((t-s)h^{-2}e^{-(t-s)/h}\) and cap survival
\(e^{-(T-s)/h}(1+(T-s)/h)\).
In particular the current posterior \(u\) has compatible interior
and cap traces. An arbitrary test with different traces would incur
the corresponding terminal flux; it is not used here.

At fixed \(h\), ASC7 gives an \(L^1\) copy-age derivative. At fixed
\(\tau\), the complete resolvent identity gives
\[
\partial_h\mu=(\nu-\mu)/h=\nu G.
\]
These derivatives are taken on the common observation space with
reference time measure \(dt+\delta_T\). The Lipschitz perspective
chain rule therefore gives GTR7. ASC10--14 justify testing the weak
replacement by its current loss. Finally
\[
\mathcal L_u(PT^T)
=-2\int P\,\mathbb E[I-u\mid O]\,T_0u=0
\tag{ASC15}
\]
with an integrable integrand, by ASC12.

It follows that **GTR10--12 hold unchanged for all
\(0<\sigma<2\)** under ASC1 and the genuine birth scope above.
The paired full collision terms are integrable by the same
positive-floor second scores; their receiving tails are not cut off.
The exact remaining transport term can also be written as GTR15:
\[
K_h=2\int Q^\circ(v_Q-u)T_0u
     -\mathcal L_u((\nu-\mu)[T^T,C_\tau]).
\tag{ASC16}
\]
Every displayed term here exists at fixed \(h,\tau>0\). No bound
uniform as \(h\downarrow0\) is deduced from the domination alone.

The cap error satisfies the first-moment-free bound
\[
|E_{\mathrm{cap}}|
\le \big(C_\tau+\|j_\tau\|_1\big)\,
          B(1)e^{-(T-b)/h}.
\tag{ASC17}
\]
If a separate \(h\)-derivative of a cap mass is used, its actual
polynomial factor, including the possible \(h^{-2}\), remains.

This note uses the same deterministic time cap as GTR. It does not
replace a true spatial exit by a truncated jump or an artificial
velocity kill. When applied to CPB's un-stopped common continuation,
its already explicit true-exit probability remains in the native
error. A different stopping construction would require its own
boundary ledger.

## 6. Provenance and remaining obligation

The signed Fourier repair ASC3 was suggested by /root; the
independent computation above checks its signs and weighted norm.
The possibility of a faster fixed physical receiver and observation
was independently identified by /root/receiving_trace; its
fixed-floor small-age implementation is assigned to
/root/coefficient_potential.

Exact dependencies:

- GTR, gamma_two_resolvent_full_current_and_transport_remainder.md,
  ebacd3ea016f40c164bdae0aeab26e90531c616d.
- TFV, transported_fixed_velocity_observation_and_native_fine_face.md,
  68c81526cb857e6d7cbc8a123e24260e9ea595f0.
- RSE, complete_resolvent_scale_markov_and_posterior_energy.md,
  efc2329ebdb49d3d6bd016154da3709ecf9ffa05.
- QSR v2, quantitative_copied_source_refit_from_time_regular_birth.md,
  021ee2f2971ff65903a2f6c544bf7c9f722fa710.
- Historical LVM, research/2026-11-02-evening/trace_actual_local_velocity_moments.md,
  40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878, already gives
  all-order local moments and a cutoff-defined signed information
  balance. ASC does not claim those as new; it supplies the specific
  fixed-Student signed-kernel and complete-resolvent interface needed
  for GTR.

The remaining mathematical task is still an upper estimate for the
complete same-prior gamma-two coefficient and transport current
compatible with a global age/copy schedule and the native fine face.
Legality at all orders does not furnish that estimate.
