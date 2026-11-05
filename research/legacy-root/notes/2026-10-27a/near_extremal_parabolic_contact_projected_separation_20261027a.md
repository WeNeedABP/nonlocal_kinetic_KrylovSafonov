# Projected separation at controlled near-extremal parabolic contacts

**Date:** 2026-10-27.  
**Status:** auxiliary written proof; author checked; independent audit pending.  
**Inputs:** ZEP/QPS; VCB; AMP in
\`amplified_pair_envelope_phase_separation_20261027a.md\`; TVA/TRC.  
The conclusion concerns actual upper contacts with stated jet bounds.
It is not asserted at every near-maximal envelope value.

## NPC1. Contact hypotheses

Let \(u\) be a continuous ancient viscosity solution of the homogeneous
Pucci sandwich, with the global sharp bound
\[
 |u(z)-u(z')|\le L_\alpha\rho(z,z')^\alpha,\qquad
 1\le L_\alpha\le1+\ell\alpha,\qquad
 0<\alpha\le\alpha_0<\sigma.                         \tag{NPC1.1}
\]
All constants below may depend on the fixed \(\ell\).

Take two receiving points
\[
 z_1=(t_0+\tau,x_1,v_1),\qquad z_0=(t_0,x_0,v_0),
\]
in a fixed normalized compact set, with \(\tau\le0\), and suppose
\[
                         A_*=u(z_1)-u(z_0)\ge1-a\alpha. \tag{NPC1.2}
\]
Their coordinates, and in particular both velocities, are bounded by a
fixed constant \(K\).

Suppose these points form an interior spatial winner for an upper
pair-envelope contact of the form
\[
 c[u(t+\tau,x,v)-u(t,y,w)]-P(x,y,v,w)
                          -\alpha cb\psi(t,x,y,v,w)-C,
 \qquad c\ge2,
\]
tested from above by \(\phi(t,v,w)\). The constant \(C\) is immaterial.
The original physical spatial pair is held fixed when taking receiving
increments. Assume the upper-contact comparison holds on a fixed
pair-velocity ball of radius \(r_0>0\), with the past-time convention.

Define the fixed-pair function
\[
 Q(t,v,w)=\frac{\phi(t,v,w)+P(x_1,x_0,v,w)
                         +\alpha cb\psi(t,x_1,x_0,v,w)+C}{c}.
\]
It supports the pair difference from above. Assume
\[
 |D_VQ(t_0,v_1,v_0)|
       +\sup_{B_{r_0}(v_1,v_0)}|D_V^2Q(t_0,\cdot)|
 \le J\alpha,                                       \tag{NPC1.3}
\]
and
\[
 \frac{\phi_t+
       (\partial_t+v_1\cdot D_x+v_0\cdot D_y)P
       +\alpha cb(\partial_t+v_1\cdot D_x+v_0\cdot D_y)\psi}{c}
 \ge-J\alpha                                        \tag{NPC1.4}
\]
at the contact. For a time-independent cost the \(P_t\) term is zero.
The derivatives of the displayed tests are ordinary smooth derivatives.

The constants \(a,K,r_0,J\) are fixed independently of \(\alpha\).
In the amplified construction, if \(B=cb\), the original-amplitude
bounds (NPC1.3)--(NPC1.4) can be independent of \(c\): divide the test
jets by \(c\), the profile jets by \(c\), and the buffer jets by \(c\).
A characteristic buffer makes its transport contribution in
(NPC1.4) exactly zero.

These are explicit hypotheses. A point with only a value deficit
\(O(\alpha)\) is not known automatically to have the required test
on a fixed velocity ball or the stated lower time-jet bound.

## NPC2. Actual endpoint fiber purity

Fix a smooth even compactly supported \(\chi\), equal to one near zero,
and decrease \(r_0\) if necessary so that \(\chi=1\) there.
There are vectors \(p_1,p_0\), with
\[
                         |p_1|+|p_0|\le C\alpha,
\]
such that
\[
 \begin{split}
 &\int_{\mathbb R^d}
  |u(t_0+\tau,x_1,v_1+h)-u(z_1)-p_1\cdot h\chi(h)|
                                         |h|^{-d-\sigma}\,dh\\
 &\quad+
 \int_{\mathbb R^d}
  |u(t_0,x_0,v_0+h)-u(z_0)-p_0\cdot h\chi(h)|
                                         |h|^{-d-\sigma}\,dh
 \le C\alpha.                                      \tag{NPC2.1}
 \end{split}
\]
The constant depends on the stated structural and contact parameters,
not on \(c\) when those parameters are uniform in \(c\).

Here is the classical calculation. Write
\[
 a_1(h)=u_1(v_1+h)-u_1(v_1)-p_1\cdot h\chi(h),\qquad
 a_0(h)=u_0(v_0+h)-u_0(v_0)-p_0\cdot h\chi(h),
\]
with
\(p_1=D_vQ\), \(p_0=-D_wQ\).
The local upper contact and (NPC1.3) give
\[
 a_1(h)\le C\alpha|h|^2,\qquad
 a_0(h)\ge-C\alpha|h|^2
 \quad (|h|<r_0).                                  \tag{NPC2.2}
\]

For larger \(h\), use the other actual endpoint and the global modulus:
\[
 u_1(v_1+h)-u_1(v_1)
 \le L_\alpha\rho(z_1+(0,0,h),z_0)^\alpha-A_*.
\]
The normalized coordinate bound gives
\(\rho(z_1+(0,0,h),z_0)\le C_K(1+|h|)\).
Together with (NPC1.2), the logarithmic power inequality, and the
\(O(\alpha)\) compensating slope, this yields
\[
 \int a_1^+\,d\nu+\int a_0^-\,d\nu\le C\alpha,
 \qquad \nu(dh)=|h|^{-d-\sigma}\,dh.                 \tag{NPC2.3}
\]
For the low endpoint use the reversed comparison with the high endpoint.
The fixed positive radius \(r_0\) is essential when integrating the
constant \(O(\alpha)\) deficit away from the local test region.

Spatial stationarity and the past-time upper-contact sign give
\[
 Tu(z_1)-Tu(z_0)\ge-J\alpha.                         \tag{NPC2.4}
\]
This is precisely (NPC1.4): the two gradients of the actual solution
are obtained by differentiating the spatially maximized expression.
There is no need to control the two individual time derivatives.

For the two original kernels \(K_1,K_0\), evenness removes the
compensating affine terms. Ellipticity gives
\[
 \begin{split}
 L_1u(z_1)-L_0u(z_0)
 \le{}&\Lambda\!\left(\int a_1^+d\nu+\int a_0^-d\nu\right)\\
      &-\lambda\!\left(\int a_1^-d\nu+\int a_0^+d\nu\right).
 \end{split}                                       \tag{NPC2.5}
\]
Combining the two actual equations with (NPC2.3)--(NPC2.4) controls the
remaining two signs by \(C\alpha\), proving (NPC2.1).

With a source bound \(H\), the same calculation gives \(C(\alpha+H)\).
A projected-separation conclusion at the present scale then needs a
uniform bound on \(H/\alpha\). The homogeneous ZEP profiles have \(H=0\).

## NPC3. Viscosity justification with the actual endpoint pair

Clip the input at height \(M_R\sim R^\alpha\), leaving the contact
neighborhood unchanged. The clipped input preserves (NPC1.1) and has
sandwich source \(O(R^{\alpha-\sigma})\), as in VCB2.

Use TRC to approximate this bounded input on all receiving compacts,
while retaining the exact realizing equations on a fixed neighborhood
of the two contact points. If the spatial winner is not unique, subtract
a vanishing positive quadratic penalty centered at the designated
\((x_1,x_0)\) from the maximized expression. It makes that winner strict
without changing its value or first derivatives there. The upper test
may similarly be made strict with a vanishing smooth perturbation.

Nearby local maxima for the classical approximants then converge to
the designated contact pair. Spatial stationarity and the lower
time-jet bound pass, and (NPC1.3) bounds their local positive/negative
parts as in (NPC2.2). On \(|h|\ge r_0\), TRC's uniform receiving-tail
convergence passes the favorable-sign bounds to those of the clipped
input, which obeys the global modulus. The classical equation therefore
gives (NPC2.1) with the clipping source and vanishing approximation error.
Fatou passes the absolute integrals. Remove the strict perturbation,
then let \(R\to\infty\); the clipping source vanishes and Fatou again
passes the full integrals.

Only a local strict maximization near the designated spatial pair is
needed for this argument. It is not necessary to assert that clipping
preserves every other winner of the original global envelope. This
avoids an otherwise unnecessary sign issue for negative pair differences.

At an ancient terminal cap, first make the upper contact strict in a
fixed backward neighborhood and replace the upper test for \(t<0\) by
\(\phi_\varepsilon=\phi+\varepsilon/(-t)\).
The maximized difference tends to minus infinity at the cap, so its
nearby maximizing contacts lie at negative times and approach the
original contact as \(\varepsilon\downarrow0\). Its time derivative is
\(\phi_t+\varepsilon/t^2\), which only improves the lower bound
(NPC1.4); its velocity jets are unchanged. This proves the capped
assertion by the same limiting argument. No positive time extension
is assumed.

## NPC4. Robust projected separation, including a \(1+O(\alpha)\) seminorm

Use a common absolute receiving-velocity annulus outside the fixed
ball containing \(v_0,v_1\), for example
\[
                       2K+2<|q|<2K+3.
\]
Both increments \(q-v_i\) stay in fixed annuli away from zero. Thus
(NPC2.1) and the compensating-slope bound imply
\[
 \mathop{\rm av}_{q}
 |u(t_0+\tau,x_1,q)-u(t_0,x_0,q)|
 \ge1-C_1\alpha.                                   \tag{NPC4.1}
\]
The same absolute velocity in the two values is indispensable.

Let \(D=|\tau|+|x_1-x_0|\). For \(D\le1\), the common-velocity
fixed-lag gauge obeys
\[
 \rho((t_0+\tau,x_1,q),(t_0,x_0,q))
                       \le C_K D^{1/(1+\sigma)}.
\]
By (NPC1.1),
\[
 1-C_1\alpha
 \le (1+\ell\alpha)
           [C_KD^{1/(1+\sigma)}]^\alpha.            \tag{NPC4.2}
\]
For \(C_1\alpha\le1/2\), take logarithms and divide by \(\alpha\):
\[
 \log C_K+\frac{\log D}{1+\sigma}
 \ge-2C_1-\ell.
\]
Consequently
\[
 |\tau|+|x_1-x_0|\ge
 c_*:=\min\{1,C_K^{-(1+\sigma)}
                   e^{-(2C_1+\ell)(1+\sigma)}\}>0.  \tag{NPC4.3}
\]
This is uniform in \(\alpha\), and in \(c\) if the contact parameters
are uniform in \(c\).

Thus exact seminorm one can be relaxed to \(1+O(\alpha)\).
A fixed factor larger than one still cannot be inserted: its logarithm
divided by \(\alpha\) would destroy the lower bound.

## NPC5. What this adds and what it does not

AMP gives a phase lower bound at every active amplified winner.
The present lemma gives a projected time/space lower bound at those
actual contacts that also satisfy the fixed-radius jet hypotheses.

For an ABP or point-estimate proof, it is therefore a precise possible
input to verify on the parabolic contact set. It does not assert that
the point estimate already provides such contacts with all the required
uniform jets, or that its generic near-maximal velocity states share a
single spatial pair. In particular, merely adding a small bump near an
arbitrary almost-maximizer can make the test radius shrink and the
constants in (NPC2.3) explode. That unresolved step cannot be bypassed
by calling the almost-maximizer an actual contact.

