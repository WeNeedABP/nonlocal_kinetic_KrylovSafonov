# Broad velocity observation returns the exact spatial current

Date: 2026-11-09 UTC. Author: `/root/scalar_endpoint`.
Abbreviation: BVS.
Status: **proved auxiliary signed-current comparison; independent audit requested.**
This is a quantitative return to the original spatial-current gate, not
an upper bound for that gate.

## 1. Exact setting and inherited identities

Use the fixed complete law, reflected kinetic copy, and Student observation
from STP, frozen blob `4e9be74162b202664b30ab3cc0cda9405ffb64a2`.
For each parameter under consideration the physical law is independent
of the copy horizon. Its actual predictable full row is increment-even
and lies in one fixed structural stable interval. Its initial phase law
is fixed and compactly supported. Keep the initial immutable bit I,
all full velocity tails, and the genuine physical future. No new local
process or receiving-state row is introduced.

Write

\[
 \rho_i(t,\tau)=\mu_t^i*k_\tau,\quad
 P_{H,i}=\rho_i*_vp_H,\quad
 s_i(t,\tau,x)=\int\rho_i(t,\tau,x,v)\,dv,
 \qquad D=\partial_t-\partial_\tau.                         \tag{BVS1}
\]

Here \(p_H\) is STP1. Put \(E(a)=\int a_1^2/a\) and
\(r(a)=\pi_1-E(a)\). Denote \(r_X=r(s)\), \(r_H=r(P_H)\).
STP's exact identities are

\[
 D E(P_H)=T_q^H+W_H,\qquad
 W_H=-2\int(M_{H,1}-B_HM_H)\cdot\nabla_xB_H .               \tag{BVS2}
\]

Let \(W_X\) be the ORIGINAL copied spatial current. The spatial
projection has no velocity-jump source, so

\[
                         D E(s)=W_X.                     \tag{BVS3}
\]

The physical observed-velocity flux in this equation is the one from
the reflected kinetic copy. Adding the independent centered \(p_H\)
noise does not change it: \(\int M_{H,i}(x,v)\,dv=0\).
It must not be replaced by a new ballistic or local-diffusion flux.

For global spatial-current realization use the original unweighted
case of CST4--5, blob `884c5052649665bcac71244547ff76267aeabbb1`.
The bounded initial law and full even-row upper bound give its local
observed moment with exponent \(q>1\), even when \(\sigma\leq1\).
Remove the output cutoff at a fixed positive copy floor before the
comparisons below. This is the actual signed-current limit, not a
definition of a current from its information faces.

The transport covariance itself and the Student heavier-prior Stein
identity are inherited from VOF/VCC and VOC:

- VOF, `regularization_velocity_observation_horizontal_flux.md`,
  blob `1604c8c4a3612bb53d0aa69b42ff5ad29a15a338`;
- VCC, `core_velocity_observation_colored_current.md`,
  blob `73692896ea51051c34296cea82fb197c2dc4f5b7`;
- VOC, `flux_velocity_observation_covariance.md`,
  blob `503c222067bf015787f1c814423f5396eb0bec66`.

Those identities do not pay the spatial information current. The
contribution here is the quantitative large-H signed comparison,
uniform down to a fine copy horizon, and its compatible native scales.

## 2. A uniform large-H loss of velocity information

Fix finite physical and copy horizons \(T,H_c\), and choose

\[
                         0<\beta<\min(1,\sigma).
\]

The usual even-row stopped maximal estimate and the fixed copy imply

\[
 \sup_{0\leq t\leq T,\ 0\leq\tau\leq H_c}
                 \sum_i\int |v|^\beta\,\rho_i(t,\tau,dx\,dv)
                          \leq C_{T,H_c,\beta}.           \tag{BVS4}
\]

The statement includes \(\tau=0\) as a measure statement. Constants
are uniform over all the stated actual full rows. Only a sub-sigma
moment is used; no global first velocity moment is asserted.

The rescaled \(v\)-density of \(P_H\) satisfies

\[
 \sum_i\left\|H^dP_{H,i}(x,Hy)-s_i(x)p_1(y)\right\|_1
                              \leq C H^{-\beta},\quad H\geq1. \tag{BVS5}
\]

Indeed, write the left difference as the integral of
\(p_1(y-v/H)-p_1(y)\) against the same \(\rho_i(dx\,dv)\).
Since \(p_1\in W^{1,1}\),

\[
 \|p_1(\cdot-z)-p_1\|_1
       \leq\min(2,\|\nabla p_1\|_1|z|)
       \leq C_\beta |z|^\beta .
\]

Tonelli and BVS4 prove BVS5. This argument applies with a singular
spatial marginal by using its disintegration; at positive \(\tau\)
the displayed ordinary densities are available.

The binary perspective has both component derivatives bounded by one
on the positive cone. It is therefore Lipschitz in colored total
variation. Rescaling the observed velocity does not change its
information, while \(E(s_ip_1)=E(s)\). Discarding the velocity
observation is a common Markov channel. Consequently

\[
 0\leq C_H:=E(P_H)-E(s)=r_X-r_H\leq C H^{-\beta}.           \tag{BVS6}
\]

This is uniform in every positive fine copy floor.

## 3. The smoothed residual current is small in absolute value

In addition to the positive normalized bound in STP11, one has

\[
                              |T_q^H|\leq C H^{-\sigma}.  \tag{BVS7}
\]

For completeness, all \(v\) derivatives can fall on \(p_H\), giving
\(|D_v^jP_{H,i}|\leq C_jH^{-j}P_{H,i}\), \(j\leq2\), and hence
\(|D_v^jB_H|\leq C_jH^{-j}\), \(j=1,2\). For the binary perspective
test \(\Phi_i=2iB_H-B_H^2\), boundedness and the Hessian estimate give

\[
 |\delta_w^2\Phi_i|\leq C\min(1,|w|^2/H^2).
\]

Keep the multiplier of the actual history attached to that history in
the copied forward pairing. The full actual row and the subtracted
reference row are bounded in absolute value by \(C\nu(dw)\). Integrate
the last bound against \(\nu(dw)=|w|^{-d-\sigma}dw\), then against
the unit-mass incoming law. The radial integral is \(C H^{-\sigma}\).
No spatial derivative, posterior denominator, or receiving-state
coefficient is used. This proves BVS7 with the FULL core and tail.

Subtract BVS3 from BVS2:

\[
                   D C_H=T_q^H+W_H-W_X.                  \tag{BVS8}
\]

For any \(C^1\) scalar weight \(w(t,\tau)\) with \(Dw=0\), integration
over \([a,b]\times[\tau_0,H_c]\) gives

\[
 \int w(W_H-W_X)
       =\mathcal B_w(C_H)-\int w T_q^H,                    \tag{BVS9}
\]

where the complete four-face expression is

\[
 \mathcal B_w(F)=
 \int_{\tau_0}^{H_c}[w(b,\tau)F(b,\tau)-w(a,\tau)F(a,\tau)]\,d\tau
 +\int_a^b[w(t,\tau_0)F(t,\tau_0)-w(t,H_c)F(t,H_c)]\,dt .
\]

Thus, for bounded \(w\), the absolute value of the LEFT SIDE of BVS9
is at most \(C_w(H^{-\beta}+H^{-\sigma})\), uniformly in \(\tau_0>0\).
This is a signed integrated estimate. It does not control
\(\int|W_H-W_X|\), either positive part, or their pointwise sizes.

## 4. The regularized logarithmic current comparison

For \(\eta>0\), put

\[
 L_H=\log\frac{r_X+\eta}{r_H+\eta},\qquad
                  0\leq L_H\leq C H^{-\beta}/\eta .       \tag{BVS10}
\]

Because the tag mass is fixed, BVS2--3 give exactly

\[
 \frac{W_H}{r_H+\eta}
  =\frac{W_X}{r_X+\eta}
      -\frac{T_q^H}{r_H+\eta}+D L_H .                     \tag{BVS11}
\]

On the same four-face rectangle, or on the characteristic
\(t=L-\tau\) averaged over a fixed interval of \(L\), it follows that

\[
 \left|\int w\left\{\frac{W_H}{r_H+\eta}
                      -\frac{W_X}{r_X+\eta}\right\}\right|
      \leq\frac{C_w}{\eta}(H^{-\beta}+H^{-\sigma}).         \tag{BVS12}
\]

For a diagonal strip use its actual fine and coarse physical-time
strips, as in STP17. Its two \(L\)-side boundaries have zero \(D\)
flux. No physical face of a rectangle has been dropped.

The identity explains the limitation: erasing observed velocity with
a broad independent kernel turns the signed transport-covariance
problem into the original spatial-current problem. The absolute
collision term tends to zero, but the spatial current remains.

## 5. A native scale choice with paid fine faces

The argument is uniform over structural rows, so it can be used with
one SCS law for each native \(\alpha\), still independent of \(\tau\).
Set

\[
 H_\alpha=\alpha^{-p},\qquad \eta_\alpha=\alpha^\theta,
 \quad
 0<\theta<\frac{\beta}{\beta+\sigma},\qquad
 \frac{\theta}{\beta}<p<\frac{1-\theta}{\sigma}.             \tag{BVS13}
\]

For this paragraph retain SCS/STP's direct full-curvature drift margin
and native full clipped jump budget on the chosen complete law.
They hold uniformly under the structural row bounds and are the
inputs; an unbounded likelihood estimate is not substituted for them.
The SCS relation \(R=H/B\) is kept, with its fixed sufficiently large B.

BVS12 tends to zero since \(p\beta>\theta\) (and \(\beta<\sigma\)).
The native fine smoothing face is paid by STP19:

\[
 \eta_\alpha^{-1}\int_{J_0}r_{H_\alpha}(t,0)\,dt
       \leq C\alpha^{1-\theta}
                    (1+\alpha^{-p\sigma})=o(1).           \tag{BVS14}
\]

Here the fixed-horizon native budget is \(D_\alpha(T)\leq C_T\alpha\).
The fine copy floor is then chosen separately for each fixed
\(\alpha,H_\alpha,\eta_\alpha\) using the same approximate-identity
and moving-strip argument as STP20. No uniform modulus for the raw
field in \(\alpha\) is needed.

Consequently STP's forced logarithmic transport pressure can equally
be expressed as pressure for \(W_X/(r_X+\eta_\alpha)\), up to \(o(1)\).
This agrees with the inherited spatial-copy obstruction rather than
providing a new contradiction. A signed upper bound for that same
original spatial current, using the actual native field and source,
is still required.

## 6. Scope and next obligation

BVS9 and BVS12 compare genuine currents of the same law and include
all the time/copy faces. They do not propagate source scores, compare
different postsource futures, discard velocity tails, or provide a
conditional density theorem. The exact unrestricted Hölder target
remains unresolved.

The next executable task is to bound the signed spatial information
work \(W_X\) by a native variation or source ledger that includes its
coefficient/field covariance. A bound on horizontal flux action
alone, or an absolute-value estimate using a copy-scale spatial
score, is insufficient in the inherited VOF/VCC scope.

