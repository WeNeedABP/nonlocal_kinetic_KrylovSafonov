# A linear cutoff potential, its outer primitive, and native damping

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: LCP.
Status: **exact scalar cutoff calculus and auxiliary damped-current
inequality; not a full kinetic observation ledger; audit requested**.

This is the explicit changing-cutoff calculation requested after the
linear monomial potential SLP. Linearity does not make the raw shell
term disappear. An outer-action primitive does remove its interior
variation, leaving a fine-observation boundary and a favorable
normalization damping. The proof below keeps a FIXED pure-velocity
Student factor. It therefore does not remove that observation's mixed
kinetic transport term. Neither a moving Student scale nor a
matrix covariance divergence is silently identified with the scalar
heat derivative below.

## 1. Fixed physical law and two independent observation parameters

This note treats one scalar velocity direction, hence the scalar local
flux in dimension one. At a fixed physical time, retain the actual
colored finite measures \(\mu_i\) and the original increment-even row
\(\ell\le q(z,w)\le L\), \(\nu(dw)=|w|^{-1-\sigma}dw\),
\(0<\sigma<2\). No coefficient derivative is used. Let \(M_{i,r}\)
be the exact full segment tensor over \(|w|\le r\), and let
\(J_{i,r}^{\rm out}\) be its full outer receiving action. Thus
\[
L_q^*\mu_i=\partial_v^2M_{i,r}+J_{i,r}^{\rm out},\qquad
\partial_rJ_{i,r}^{\rm out}
       =-\partial_v^2(\partial_rM_{i,r}).                    \tag{LCP1}
\]
These are FST/NSB identities, with the row at its true source.
The radial derivative exists for almost every \(r>0\).

Take a fixed stable-tail Student density
\[
r_H(v)=c_\sigma H^\sigma(H^2+v^2)^{-(1+\sigma)/2},\qquad H>0.
                                                                    \tag{LCP2}
\]
One may convolve with another fixed positive common phase kernel to
make all densities and integrations classical. That kernel is held
fixed throughout the following derivatives. In particular, \(E(0)\)
below means zero PURE-VELOCITY auxiliary heat with the SAME other
spatial observation; it is not automatically a zero-spatial-copy
native face. Write \(G_\eta\) for
unit pure-velocity heat, \(\partial_\eta G_\eta=\partial_v^2G_\eta\),
and set
\[
P_i(\eta)=\mu_i*_v r_H*G_* *G_\eta,\quad
N_{i,r}(\eta)=M_{i,r}*_v r_H*G_* *G_\eta,
\quad j_{i,r}=J_{i,r}^{\rm out}*_v r_H*G_* *G_\eta.              \tag{LCP3}
\]
In particular \(P_i\) does not depend on the cutoff \(r\).
The label \(N_{i,r}\) does. This distinction is essential.

Use the global weight \(w=\omega^{1-p}\) in SLP9, fixed independently
of \(r,\eta\), and the monomial
\(R=P_0^aP_1^b\), \(p=a+b<1\). Define
\[
E(\eta)=\int wR,\quad
\mathcal L_r(\eta)=\int w\sum_iN_{i,r}R_i,\quad
\mathcal T_r(\eta)=\int w\sum_{i,j,k}N_{i,r}R_{ijk}P_j'P_k',
\]
\[
\mathcal O_r(\eta)=\int w\sum_iR_i j_{i,r},\qquad
\mathcal W_r(\eta)
=\frac12\int w''R\bar A_r
 +\int w'R(\bar A_r M-M_{A,r}).                              \tag{LCP4}
\]
Here \(A_{i,r}=N_{i,r}/P_i\), and the score notation is SLP2.
All assertions are initially on positive copy floors. The fixed
Student scores and the integrable weight justify the indicated
velocity integrations; any additional phase regularization is removed
only if the displayed measures and terms converge.

## 2. The raw shell term is still present

Let \(\mathcal P(\eta)\) denote the full physical collision derivative
of \(E\). It is independent of \(r\). SLP11 and LCP1 give exactly
\[
\mathcal P
=\frac12\partial_\eta\mathcal L_r
 +\frac12\mathcal T_r+\mathcal W_r+\mathcal O_r.               \tag{LCP5}
\]
Hence
\[
\partial_r\mathcal O_r
=-\frac12\partial_\eta\partial_r\mathcal L_r
 -\frac12\partial_r\mathcal T_r-\partial_r\mathcal W_r.        \tag{LCP6}
\]
The right side is not \(-\partial_r\mathcal L_r\).

For example put \(\gamma=2-\sigma\),
\(r(\tau)=\tau^{1/\sigma}\),
\(\eta(\tau)=\kappa r(\tau)^2\), and
\(c(\tau)=\eta'(\tau)=(2\kappa/\sigma)r^\gamma\).
Replacing a fixed-cutoff observation derivative by the derivative of
the raw normalized potential \(\mathcal L_r/(2c)\) adds
\[
\frac{1}{2\sigma\tau c}
  \big[r\partial_r\mathcal L_r-\gamma\mathcal L_r\big].        \tag{LCP7}
\]
It is linear in the tensor, but does not have a fixed sign.

This is visible in NSB's source-independent radial diagnostic
\(q(w)=m+\delta\sin(\log|w|)\) near zero. If the two colors are
fixed positive multiples of a smooth Gaussian prior and the
observation is fixed, then
\[
r^{-\gamma}\mathcal L_r
=pC\,B(\log r)\int wP^p+O(r^2),\qquad
B(s)=\frac m\gamma+delta\frac{\gamma\sin s-\cos s}
                                      {\gamma^2+1}.          \tag{LCP8}
\]
The logarithmic derivative has an analogous \(O(r^2)\) error.
The Gaussian shift integral, also with this polynomial weight, has
the required local analytic expansion. Thus the positive variation
of the raw normalized linear potential can be infinite near zero.
This is only a fixed-prior potential diagnostic. The full physical
entropy still includes \(\mathcal O_r\), and no native-profile
counterexample is asserted.

## 3. An exact primitive eliminates the interior shell variation

Define
\[
\mathcal Q_r^{\#}(\eta)
=\frac12\mathcal L_r(\eta)
  +\int_0^\eta[\mathcal O_r(s)+\mathcal W_r(s)]\,ds.            \tag{LCP9}
\]
Whenever the lower face is initially a positive floor \(\eta_0\),
replace zero by \(\eta_0\) in this definition and all lower-face
terms below. Differentiating and using LCP5--6 gives
\[
\partial_\eta\mathcal Q_r^{\#}
=\mathcal P-\frac12\mathcal T_r,
\qquad
\partial_r\mathcal Q_r^{\#}(\eta)
=\frac12\partial_r\mathcal L_r(0)
 -\frac12\int_0^\eta\partial_r\mathcal T_r(s)ds.               \tag{LCP10}
\]
The weight errors were included in the primitive, so none was dropped
from the second identity. This is the precise linear cancellation
available from the full outer generator.

Fix \(0<r\le r_*\le H\). Student translation comparison on
\(|w|\le r_*\), and the full angular average (the two signs in
dimension one), give structural constants \(c_*,C_*\) such that
\[
c_*\ell r^\gamma\le A_{i,r}\le C_*Lr^\gamma,
\quad
c_*\ell r^{\gamma-1}
\le\frac{\partial_rN_{i,r}}{P_i}
\le C_*Lr^{\gamma-1}.                                      \tag{LCP11}
\]
The constants are uniform in the original merely measurable row.
Choose one fixed small \(p>0\) so that the SLP third-derivative
positivity applies to both displayed intervals. Then
\[
\mathcal T_r\ge c_0r^\gamma\int wRS,
\qquad \partial_r\mathcal T_r\ge0,
\qquad
0\le\partial_r\mathcal L_r(0)
\le CpLr^{\gamma-1}E(0).                                   \tag{LCP12}
\]
Thus the only unfavorable cutoff term in LCP10 is a genuine
fine-observation boundary.

## 4. Positivity and size of the primitive

For \(0<r\le H\), the full truncated stable tail obeys
\[
r_H*\big(1_{|w|>r}|w|^{-1-\sigma}\big)
\le C_\sigma r^{-\sigma}r_H.                               \tag{LCP13}
\]
For \(|v|>2H\), split the convolution into \(|w|\le|v|/2\) and
its complement; the first part compares the Student factor at
\(v-w\) with that at \(v\), while the second compares
\(|w|^{-1-\sigma}\) with \(|v|^{-1-\sigma}\) and integrates the
Student probability. For \(|v|\le2H\), the Student maximum and its
positive lower bound on this interval suffice. The factor
\(H^{-\sigma}\) from the second part is at most \(r^{-\sigma}\).
This proves LCP13, without a receiving-row replacement.

The actual upper row bound and positivity of the remaining common
convolutions therefore imply
\[
|\mathcal O_r(\eta)|\le CpLr^{-\sigma}E(\eta).                \tag{LCP14}
\]
In contrast to a direct weighted jump chain rule, this estimate uses
pointwise domination of the actual incoming and outgoing densities.
All outer receiving tails remain.

Fixed Student relative velocity scores give \(|s_i|\le C/H\).
Consequently the local weight error in LCP4 satisfies
\[
|\mathcal W_r(\eta)|\le C_{H,w}pLr^\gamma E(\eta).            \tag{LCP15}
\]
The weighted heat identity gives
\(E'(\eta)\ge-C_wE(\eta)\), hence
\(E(s)\le e^{C_w(\eta-s)}E(\eta)\) for \(0\le s\le\eta\).
Together with
\(cp\ell r^\gamma E\le\mathcal L_r\le CpLr^\gamma E\),
LCP14--15 show that, for one sufficiently small fixed \(\kappa>0\),
\[
cp\ell r^\gamma E(\eta)
\le\mathcal Q_r^{\#}(\eta)
\le CpLr^\gamma E(\eta),
\qquad 0\le\eta\le\kappa r^2.                              \tag{LCP16}
\]
The constants may depend on fixed \(H,r_*,w,p,\ell,L,\sigma\),
but not on copy floors or the native index. The choice of \(\kappa\)
also accounts for the finite exponential factor in the preceding
heat bound. This is why the signed primitive can still be a
nonnegative, risk-comparable potential.

## 5. Natural-scale normalization produces favorable damping

Use the schedule in LCP7 and define
\[
Q(\tau)=\frac{\mathcal Q_{r(\tau)}^{\#}(\eta(\tau))}{c(\tau)}.
                                                                    \tag{LCP17}
\]
For fixed choices above, \(c_1E\le Q\le C_1E\).
The scalar backward collision-plus-copy action is
\[
\mathcal J(\tau)=-\mathcal P(\eta(\tau))
                         +c(\tau)E'(\eta(\tau)).            \tag{LCP18}
\]
Using LCP10 and the full chain rule,
\[
\mathcal J
=-\frac{dQ}{d\tau}
  +\frac{r'}c\partial_r\mathcal Q_r^{\#}
  -\frac{\gamma}{\sigma\tau}Q
  -\frac12\mathcal T_r+cE'.                                \tag{LCP19}
\]
Choose \(\kappa\) smaller if necessary so that
\(c\le(c_0/4)r^\gamma\). SLP12 and LCP12 absorb the positive
copy Fisher term into half of the physical third-derivative term.
The bounded weight second derivative contributes only \(CE\).
The positive shell term is bounded using LCP12. Thus
\[
\boxed{
\mathcal J(\tau)
\le-\frac{dQ}{d\tau}
   -\frac{\gamma}{\sigma\tau}Q
   +\frac{C}{\tau}E(0)+CE(\eta(\tau)).}                     \tag{LCP20}
\]
A nonnegative multiple of
\(r^\gamma\int wRS\) can also be kept on the favorable side.

The native lower-face term \(E(0)/\tau\) should not be interpreted
as an isolated positive critical clock. It occurs together with the
negative term \(-\gamma Q/(\sigma\tau)\), and \(Q\) is comparable
to \(E\). If LCP18 were the complete derivative of a scalar risk
ledger, then \(G=E+Q\) would satisfy, for structural \(c_2>0\),
\[
G'+\frac{c_2}{\tau}G
\le\frac C\tau E(0)+CG.                                   \tag{LCP21}
\]
After multiplication by \(\tau^{c_2}e^{-C\tau}\), the lower-face
source is integrable and gives \(G(\tau_*)\le CE(0)\), with
the fine boundary kept. This elementary consequence explains the
use of the damping; it is not an assertion that the actual kinetic
ledger consists only of LCP18.

By SLP14, \(E(0)\le\operatorname{Risk}(P(0))^{\min(a,b)}\)
for mass one. Native fixed-velocity source trace estimates can make
this boundary small if the OTHER spatial observation has already
been removed in its legal limiting order. If that other observation
is instead a spatial copy at the same changing scale \(\tau\), then
the lower face is \(E(0,\tau)\), a generally non-small copied overlap.
The term \(CE(0,\tau)/\tau\) is not paid by a native zero-spatial-copy
trace. It also comes with the extra spatial-copy derivative of the
potential. Neither issue is included in the scalar conclusion above.

## 6. Exact limitations

1. The pure-velocity Student scale \(H\) is fixed. If \(H\) changes
   with \(r\), then \(P_i\), the lower face in LCP10, and both
   primitive integrands change through a second observation flow.
   Those derivatives are absent from LCP20 because they are absent
   from its stated assumptions; they must be restored in that variant.
2. Pure velocity heat does not create spatial communication between
   separated spatial tags. A genuine kinetic observation adds spatial
   and mixed covariance evolution. A fixed coarse velocity factor
   also has its known mixed transport flux. None is bounded here.
   Simultaneously changing a spatial copy changes both the total
   derivative in LCP19 and its lower-face overlap, as just explained.
3. In dimension greater than one, SLP yields a matrix covariance
   divergence, not a scalar heat derivative of the trace potential.
   The present scalar chain rule cannot be substituted for it.
4. The primitive needs its complete outer action. Keeping only a
   favorable source or invoking raw tensor monotonicity would not
   give LCP10 or LCP20.

The new result is a precise way that a LINEAR tensor potential can
improve on NSB's quadratic normalized-shell diagnostic: the interior
shell variation cancels after an explicit signed outer primitive,
while its native boundary is accompanied by favorable damping.
The unrestricted target remains unresolved.

### Frozen inputs

- SLP, `sublinear_overlap_linear_tensor_potential.md`,
  `7879700e381e7b3ac2a2572ad3c697e79888163c`.
- FST, `fixed_segment_tensor_native_coarse_refit.md`,
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`.
- NSB, `natural_cutoff_tensor_positive_shell_boundary.md`,
  `6fe4667b43f26549738c5c23b7d86673f90c0df0`.

SLP's monomial was proposed by /root; this primitive, weighted
normalization calculation, and native damping test were derived here.
