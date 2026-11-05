# Fractional pair dispersion and high-density weighted cores

Written by `/root/backward_coupling`, 2026-10-25. Status: complete auxiliary
candidate, author-checked; independent whole review requested. Root supplied
the decisive closure of the signed odd-power term by the velocity-slab bound.
The weighted-core transfer below was derived by this author after that closure.
No projected uniform integrability or target Holder theorem is claimed.

The unconditional new range is one spatial and velocity dimension and
`0<sigma<=1`. A precise conditional extension above sigma1 is stated below.
Every kernel retains the full increment-even two-sided stable bounds.

Dependencies read and reconstructed: VS1–VS3 in `velocity_slab.md`, frozen
`3f65b913c359299715b94c7002dc9d2f8d9a5619`; the actual odd-power identity in
`odd_power_interaction_20261025.md`, frozen
`97f4aa8f35cfdefe05679692ab2ec09e51225576`; JWP1 in
`joint_weight_core_persistence_20261025.md`, frozen
`d86cd4a07d12ca1c0ccff61dee5d3648b0e4fadc`.

## FDC1 — A uniform inverse moment of actual difference velocity

Let `(X,V)` and `(Y,W)` be independent actual kinetic processes with
`dX=Vdt,dY=Wdt`. Before a common stopping time `tau<=T`, their even velocity
jump coefficients lie in `[lambda,Lambda]` times the stable density. The
coefficients may depend predictably on their own full histories. Suppose
`|V_0|,|W_0|<=R_0`. Existence of these actual processes is assumed, as in CB7;
no limiting martingale problem is asserted here.

Their difference velocity `A=V-W` has even compensator coefficient between
`2lambda` and `2Lambda`. Independent copies have no simultaneous jumps,
because their jump compensators are absolutely continuous in time. VS1–VS3
therefore give a structural exponent `kappa_0>0` such that, for `0<rho<=1`,

\[
 \mathbb E\int_0^\tau\mathbf1_{\{|A_t|<\rho\}}dt
 \le C(1+T)\rho^{\kappa_0}.
 \tag{FDC1.1}
\]

The initial difference is bounded by `2R_0`. This application uses the actual
difference process and its full two-sided kernel; it does not replace the
marginal kernels by a common constant kernel.

For any `0<kappa<kappa_0`, layer cake yields, uniformly in `0<epsilon<=1`,

\[
 \mathbb E\int_0^\tau(|A_t|+\epsilon)^{-\kappa}dt
 \le T+C(1+T)\frac{\kappa}{\kappa_0-\kappa}
 \le C_\kappa(1+T).
 \tag{FDC1.2}
\]

Indeed `(a+epsilon)^(-kappa)<=1+kappa integral_0^1
rho^(-1-kappa) 1_{a<rho} d rho`. Tonelli and FDC1.1 prove the estimate.
The same bound also shows that the time occupation of `A=0` is zero.
All statements hold with arbitrary additional stopping before T; a stopping
jump is retained in endpoint formulas below.

## FDC2 — Positive pair dispersion with exponent below the kinetic threshold

Choose

\[
 0<\beta<\min(1,\sigma),\qquad \sigma-\beta<\kappa_0,
 \qquad p=1+\beta.
 \tag{FDC2.1}
\]

For `0<sigma<=1`, such a beta always exists: for example reduce kappa_0 if
needed and set `beta=sigma-kappa_0/2`. Thus

\[
 1<p<\min(2,1+\sigma).
 \tag{FDC2.2}
\]

For `sigma>1`, this choice exists precisely when the available slab exponent
satisfies `kappa_0>sigma-1`; no such inequality is asserted at arbitrary
ellipticity ratio. The theorem below is valid whenever FDC2.1 is satisfied.

Let `phi_delta` be any smooth nonnegative even spatial probability density.
Then

\[
 \boxed{\quad
 \mathbb E\int_0^\tau
 \phi_\delta(X_t-Y_t)|V_t-W_t|^p\,dt
 \le C(1+T),
 \quad}
 \tag{FDC2.3}
\]

with C depending on sigma,lambda,Lambda,R_0 and the chosen beta, but not on
delta, the shape of phi_delta, or the measurable base dependence of kernels.

**Proof.** Set `D=X-Y`,
`h_epsilon(a)=a(a^2+epsilon^2)^((beta-1)/2)`, and
`Theta_delta(x)=integral_0^x phi_delta(z) dz`, so `|Theta_delta|<=1/2`.
OPI1–2 prove

\[
 L h_\epsilon(A)=-\operatorname{sgn}(A)q_\epsilon(A),
 \qquad
 0\le q_\epsilon(A)
 \le C(|A|+\epsilon)^{-(\sigma-\beta)}.
 \tag{FDC2.4}
\]

In particular FDC1.2 bounds the time integral of `q_epsilon` uniformly in
epsilon. The exact stopped interaction identity is

\[
 \begin{aligned}
 &\mathbb E\int_0^\tau\phi_\delta(D_t)
 A_t^2(A_t^2+\epsilon^2)^{(\beta-1)/2}dt\\
 &=\mathbb E[\Theta_\delta(D_\tau)h_\epsilon(A_\tau)]
   -\mathbb E[\Theta_\delta(D_0)h_\epsilon(A_0)]\\
 &\quad+\mathbb E\int_0^\tau\Theta_\delta(D_t)
          \operatorname{sgn}(A_t)q_\epsilon(A_t)dt.
 \end{aligned}
 \tag{FDC2.5}
\]

The last term is now bounded in absolute value, rather than assigned a
favorable sign. Endpoint beta moments are at most `C(1+T)` by the same
stable Lyapunov estimate used in VS3; its exponent can be chosen strictly
between beta and sigma to justify uniform integrability under velocity
localization. Localize the actual pair by increasing velocity balls,
retaining every stopping overshoot. FDC1.2 is uniform under this extra stop,
and the transport integrand is nonnegative. The stopped Dynkin identity
therefore passes by uniform integrability on the endpoints and dominated
convergence for the fixed-epsilon bounded collision integrand, with monotone
convergence on the nonnegative stopped transport integrals.

Finally let epsilon decrease to zero. Since beta<1, the transport integrand
increases to `phi_delta(D)|A|^(1+beta)`. Monotone convergence proves FDC2.3.
No `(1+beta)` velocity moment at a fixed time has been assumed; it is the
spatially localized time integral that the identity bounds.

## FDC3 — The same estimate for surviving laws

Let mu_t be the law of one actual process, possibly killed at a stopping time
`zeta`, with initial velocity supported in `[-R_0,R_0]`. Take an independent
copy and apply FDC2.3 up to
`tau=T wedge zeta_1 wedge zeta_2`. Independence gives

\[
 \int_0^T\iint
 \phi_\delta(x-y)|v-w|^p\,
 d\mu_t(x,v)d\mu_t(y,w)\,dt\le C(1+T).
 \tag{FDC3.1}
\]

Here mu_t is the surviving subprobability law, so the formula includes both
survival indicators. This allows first-large-jump killing and interior
stopping: apply the full-class kernel bound before the first killing, and
retain its exit jump in FDC2.5. It does not try to apply the full lower bound
to a kernel from which the killing jumps have already been removed.

## FDC4 — High spatial density has a narrow weighted velocity core

Choose `1/2<m<(1+sigma)/2` and the joint weight JWP1 in d=1, with
`phi_delta(z)=W_(r,delta)(z,0)`. For a base `(t,x,v)`, define

\[
 m_\delta(t,x)=\int\phi_\delta(x-y)d\mu_t(y,w),
\]
\[
 M_{r,\delta}(t,x,v)=\int W_{r,\delta}(x-y,w-v)d\mu_t(y,w),
\]
\[
 J_{p,\delta}(t,x,v)=\int\phi_\delta(x-y)|v-w|^p d\mu_t(y,w).
\]

Since `1<p<2`, the elementary estimate
`1-(1+z^2)^(-m)<=C min(z^2,1)<=C |z|^p` gives

\[
 0\le m_\delta-M_{r,\delta}\le Cr^{-p}J_{p,\delta}.
 \tag{FDC4.1}
\]

For every `0<gamma<=1`, the joint weighted mass outside a velocity ball obeys

\[
 \int_{|w-v|>\gamma r}W_{r,\delta}(x-y,w-v)d\mu_t(y,w)
 \le(\gamma r)^{-p}J_{p,\delta}(t,x,v).
 \tag{FDC4.2}
\]

These are pointwise inequalities. They do not assume a conditional-mean
velocity field or a regular density for mu_t.

For `H>0` and `0<epsilon_0<1`, call a surviving state bad when
`m_delta(t,x)>=H` and either

1. `M_(r,delta)(t,x,v)<m_delta(t,x)/2`, or
2. its W-posterior places more than epsilon_0 of its mass outside
   `|w-v|<=gamma r`.

Equations FDC4.1–2 and FDC3.1 yield the actual-law occupation bound

\[
 \boxed{\quad
 \int_0^T\int\mathbf1_{\mathrm{bad}}(t,x,v)d\mu_t(x,v)dt
 \le\frac{C(1+T)}{\epsilon_0\gamma^p H r^p}.
 \quad}
 \tag{FDC4.3}
\]

For the first failure, FDC4.1 has left side at least H/2. On its complement,
M>=H/2, so the second failure gives outside mass at least epsilon_0 H/2;
apply FDC4.2. Integrating J against the actual surviving law is exactly the
pair interaction FDC3.1. This is an actual receiving-path estimate, not an
arbitrary-prior posterior statement.

At the kinetic scale `delta=Lr^(1+sigma)`, choose

\[
 H=r^{-p-a},\qquad 0<a<1+\sigma-p=\sigma-\beta.
 \tag{FDC4.4}
\]

Then the bad occupation is at most
`C(1+T)r^a/(epsilon_0 gamma^p)`, which tends to zero. Moreover
`H delta=L r^(1+sigma-p-a)` tends to zero, so this threshold is strictly below
the maximal smoothing size `O(delta^(-1))`. The strict inequality
`p<1+sigma` is what makes this physical-scale choice possible.

On every remaining high-density state, the joint weighted posterior has a
nearly total narrow core centered at the *actual velocity v*, and its local
mass is comparable from below to the spatially smoothed mass. A separate
weighted-score root construction can then recenter this core. No global or
across-scale root selection is asserted in FDC4.

## Precise limitation

FDC4 controls strong concentration above a scale-dependent threshold that
diverges as r tends to zero. It is not a bound uniform in a fixed density
threshold and does not itself give uniform integrability. The core-duration
and damping lemmas must still be combined with a legitimate actual-path
recursion or another mechanism that controls all concentration scales.
The theorem is unconditional in d=1 for `sigma<=1` within the stated actual-
process scope, and conditional on FDC2.1 above sigma1. The exact original
Holder problem remains unresolved in every dimension.
