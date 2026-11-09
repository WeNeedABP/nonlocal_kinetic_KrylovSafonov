# Continuous-clock traces and purity of the complete power-transform record

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: CPR.

Status: **written auxiliary theorem; independent audit requested**.
This retains the physical phase and time at killing. It does not identify a
survival-conditioned probability law with the unnormalized height transform.

## 1. OPS extends to an arbitrary continuous adapted clock

Use the original common-family setting of OPS. Let \(B_t\) be its cadlag
posterior modification and \(b^{\rm fine}(t,z)\) its single deterministic
future trace. Fix \(T\) strictly below the common-family terminal horizon.
For every continuous adapted nondecreasing \(A\), with \(A_0=0\) and
\(A_T<\infty\) almost surely,

\[
\int_0^T|b^{\rm fine}(t,Z_t)-B_t|^m\,dA_t=0
\quad\hbox{almost surely},\qquad 0<m<\infty.                \tag{CPR1}
\]

Indeed for each deterministic \(u\ge0\), the inverse-clock time
\(S_u=\inf\{t:A_t>u\}\wedge T\) is a bounded stopping time.
OPS identifies the two values there almost surely. Multiply by
\(1_{\{u<A_T\}}\), integrate first over a bounded deterministic interval
of \(u\)'s, and use Tonelli. The usual change of variables for a continuous
Stieltjes clock gives CPR1 after increasing that interval to infinity.
Plateaus affect only a Lebesgue-null set of clock levels. No simultaneous
all-stopping-times null set or optional section theorem is required.

Consequently the trace can be used on NRH's actual \(dK/G\) clock and
NPG's continuous concavity clocks, not only on ordinary occupation and
physical-jump receiving measures.

If \(E e^{A_T}\le C_A\) and
\(W_*=\sup_{t\le T}|I-B_t|^2\) satisfies \(0\le W_*\le1\),
\(EW_*\le4D\) by OPS, then for every fixed \(q>1\),

\[
E\int_0^T|I-b^{\rm fine}(t,Z_t)|^2\,dA_t
\le E[W_*A_T]\le C_{q,C_A}(4D)^{1-1/q}.                    \tag{CPR2}
\]

This is genuine clock-weighted native smallness. It uses a moment of the
actual clock and the actual maximal error, not an unsupported independence.

### 1.1. Sharper exponential-clock bound

The following refinement was supplied by `/root/receiving_trace` and
reconstructed by the author on 2026-11-09. For any \(0\le W\le1\), put
\(\delta=EW\). If \(\delta>0\), Jensen's inequality under the probability
measure \(W\,dP/\delta\) gives

\[
\exp\!\left(\frac{E[WA_T]}{\delta}\right)
\le\frac{E[W e^{A_T}]}{\delta}\le\frac{C_A}{\delta}.
\]

Consequently CPR2 has the stronger exact form

\[
E\int_0^T|I-b^{\rm fine}(t,Z_t)|^2dA_t
\le\delta\log(C_A/\delta),\qquad \delta=EW_*.
\tag{CPR2a}
\]

At \(\delta=0\) its right side is defined to be zero. In particular the
clock-weighted error is \(O(D\log(e/D))\) as \(D\downarrow0\), with the
same actual law and no independence premise. This argument uses the
boundedness of the error, in addition to its small mean.

## 2. A conservative stopped-record measure for a power transform

Use the notation and exact clocks of NPG,
[native concave-power action](native_concave_power_ground_state_action.md),
version c0038d1bb7167b002456d57a2fe4cf26dc415958.
In addition to \(a_t\le bG_t\), assume

\[
|a_t|\le bG_t.                                             \tag{CPR3}
\]

NRH's actual setting has this bound: \(a_t=\eta+B\alpha a_Q\),
\(|a_Q|\le C_QQ\), \(G\ge\alpha Q\), and \(\eta\le C_\eta\alpha\).
Enlarge \(b\) once if needed.

Set \(X_t=e^{-bt}G_t/G_0\) and fix \(0<p<1\). Define

\[
D_t^{(p)}=X_t^p,\qquad
L_t^{(p)}=\mathcal D_t^{(p)}
+p\int_0^t[b-a_s/G_{s-}]ds.
\]

Here \(\mathcal D^{(p)}\) is exactly NPG4. The clock \(L^{(p)}\)
is continuous increasing and

\[
0\le L_T^{(p)}
\le\mathcal D_T^{(p)}+2pbT,\qquad
Ee^{L_T^{(p)}}\le e^{3pbT}C_0^p.                         \tag{CPR4}
\]

The exact power formula says

\[
dD_t^{(p)}=dN_t-D_{t-}^{(p)}dL_t^{(p)}.                    \tag{CPR5}
\]

This is stronger than a merely unspecified loss of mass. Since \(X\)
is a nonnegative supermartingale with \(X_0=1\), its maximal inequality gives

\[
E\bigl(\sup_{t\le T}X_t\bigr)^r\le\frac1{1-r},
\qquad 0<r<1.                                             \tag{CPR6}
\]

Therefore \(D^{(p)}\) has an integrable maximum and is of class D.
Localize CPR5, use this class-D bound for its stopped endpoint, and use
monotone convergence for its nonnegative compensator. This proves the
exact mass identity

\[
E D_T^{(p)}
+E\int_0^T D_t^{(p)}dL_t^{(p)}=1.                         \tag{CPR7}
\]

In particular no additional strict-local-martingale mass loss is being
hidden for this fixed power \(p<1\). The same localization gives the
conditional identity between deterministic times.

On original paths define a probability measure with a killing-time mark
\(\kappa\in[0,T]\cup\{\infty\}\) by

\[
E^{\rm rec}\Phi=
E\left[
D_T^{(p)}\Phi(\omega,\infty)
+\int_0^T D_t^{(p)}\Phi(\omega,t)dL_t^{(p)}
\right].                                                  \tag{CPR8}
\]

Its total mass is one by CPR7. For events in the original history up
to time \(s\), the conditional identity following CPR7 gives

\[
P^{\rm rec}(B,\kappa>s)=E[1_BD_s^{(p)}].                   \tag{CPR9}
\]

Thus its alive prefix is exactly NPG's power-height transform. At killing
we retain \((\kappa,Z_\kappa)\) as the observed terminal phase record,
rather than collapsing every death to one tag-blind state.
This finite-horizon construction suffices for the estimate below.
Any application requiring a global strong Markov realization must retain
its own common-family/extension check; no such condition is supplied by
renormalizing at the terminal time.

## 3. The alive-plus-death density has a genuine higher moment

For every \(1<q<1/p\), choose \(k>1\) with \(pqk<1\).
By CPR4, CPR6 and Hölder,

\[
\begin{aligned}
J_T&:=D_T^{(p)}+\int_0^T D_t^{(p)}dL_t^{(p)}
\le (\sup_{t\le T}X_t)^p(1+L_T^{(p)}),\\
E J_T^q
&\le
\left[E(\sup X)^{pqk}\right]^{1/k}
\left[E(1+L_T^{(p)})^{qk/(k-1)}\right]^{(k-1)/k}
\le C_{p,q,T}.                                           \tag{CPR10}
\end{aligned}
\]

The exponential clock supplies every fixed polynomial moment in the
second factor. The condition \(pq<1\), not an unproved full moment of
\(\sup X\), is essential.

Consider only the LAST observed record

\[
(\kappa\wedge T,\ Z_{\kappa\wedge T},\ 1_{\{\kappa\le T\}}).
\]

The preceding path is used to construct the measure, but is not included
in this observation; revealing the whole initial path could trivialize
the tag inference. Use \(b^{\rm fine}\) as its estimator.
CPR1 identifies this estimator on the continuous death clock and OPS
identifies it at the alive endpoint. Hence

\[
\begin{aligned}
E^{\rm rec}|I-b^{\rm fine}(\kappa\wedge T,Z_{\kappa\wedge T})|^2
&\le E[J_T W_*]\\
&\le C_{p,q,T}(EW_*)^{1-1/q}
\le C_{p,q,T}(4D)^{1-1/q}.                              \tag{CPR11}
\end{aligned}
\]

For every prescribed \(0<\theta<1-p\), take \(q=1/(1-\theta)<1/p\).
Then the entire conservative stopped record has Bayes risk at most

\[
C_{p,\theta,T}D^\theta.                                \tag{CPR12}
\]

The actual optimal posterior can only improve the displayed estimator.
This includes the death population, not just the surviving population.
The weaker exponent is the price of the higher-moment estimate.

### 3.1. The endpoint purity exponent with a logarithmic factor

There is also an endpoint improvement of CPR12, supplied and reconstructed
in the same exchange. Let

\[
Y=\sup_{t\le T}X_t,\qquad L=L_T^{(p)},\qquad
C_L=e^{3pbT}C_0^p,\qquad \delta=EW_*\le1.
\]

Doob's inequality gives \(P(Y>y)\le\min(1,1/y)\). For any random
\(0\le W\le1\) with \(EW=d\), layer cake and the split at \(y=d^{-1}\)
therefore give

\[
\begin{aligned}
E[Y^pW]
&\le\int_0^\infty p y^{p-1}\min(d,1/y)dy\\
&=\frac{d^{1-p}}{1-p}.
\end{aligned}
\tag{CPR12a}
\]

This remains valid when \(W\) is correlated with \(Y\). Apply it first to
\(W_*\), and then to \(W_*1_{\{L>u\}}\). Since \(Ee^L\le C_L\),

\[
E[W_*1_{\{L>u\}}]\le\min(\delta,C_Le^{-u}).
\]

Nonnegative Fubini and the pointwise bound \(J_T\le Y^p(1+L)\) yield

\[
\begin{aligned}
E[J_TW_*]
&\le\frac1{1-p}\left[
\delta^{1-p}+\int_0^\infty
       \min(\delta,C_Le^{-u})^{1-p}du\right]\\
&=\frac{\delta^{1-p}}{1-p}
  \left[1+\log(C_L/\delta)+\frac1{1-p}\right].
\end{aligned}
\tag{CPR12b}
\]

The \(\delta=0\) value is again zero. Thus the risk of the complete
alive-plus-death phase record has the stronger native rate

\[
O_{p,T}\!\left(D^{1-p}\log(e/D)\right)
\quad\hbox{for each fixed }0<p<1.
\tag{CPR12c}
\]

CPR10's genuine \(L^q\) density statement remains valid. The sharper error
estimate uses a weak-type maximal bound at its endpoint and the actual
exponential death clock; it does not claim an \(L^{1/p}\) moment for
\(J_T\), and it does not remove the killing record or change its prior.

## 4. Scope

The argument resolves a specific bookkeeping issue in using the power
height transform: death need not be sent to an information-destroying
single cemetery state. Its true time and phase carry a rigorously paid
native estimator. It also supplies an explicit \(L^q\) density envelope,
rather than only a first-moment assertion about a correlated error.

It does not restore increment evenness or structural stable bounds for
\(q(G'/G)^p\), remove its changed truncation drift, or prove a common spatial
component. The retained death phase is a different state from a surviving
phase at the same later physical time. Comparing those records as if they
were a common-time occupation would be invalid.

Exact inputs are OPS's fixed-stopping-time trace and maximal inequality,
NRH's positive corrected height, and NPG's exact concave-power clock.
No source-receiver symmetry, coefficient modulus, or independent
observation-noise factor after conditioning has been imposed.


Version record: the original CPR source, blob
`a3d5234469d9e7d5cc63edb3ad1c09f14ceb580e`, is preserved in
`../versions/continuous_clock_trace_and_power_record_purity_v1.md`.
Sections 1.1 and 3.1 add the separately derived endpoint refinements.
