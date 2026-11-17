# Separated-level source crossing at the transport scale

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **SLT26**, version 1.
Status: complete proper-class source estimate; independent audit requested.

The full receiving energy and even a smooth gray-band energy can diverge
in the actual one-color future-reward constructions NSM and RGT.
A jump crossing two FIXED separated values is more restrictive.
This note proves that its literal product-source intensity is bounded by
source fidelity times ONE power of the pointwise transport bound.
The estimate retains every velocity center, receiver, and tail.

The uniform-center ground localization was derived independently by
/challenge_geometry and /native_information. The adaptive scale yielding
linear dependence on the transport bound was supplied by /native_information.
The proof below reconstructs both steps. This is not an unrestricted native
source theorem: the resulting fidelity-weighted transport quantity is not
known to vanish on the full native sequence.

## 1. Exact statement and conventions

Fix dimension \(d\), order \(0<\sigma<2\), and bounds
\(0<\lambda\le\Lambda<\infty\). Put
\[
 \nu(dw)=c_{d,\sigma}|w|^{-d-\sigma}\,dw,\qquad
 g(v)=c_g(1+|v|^2)^{-(d+\sigma)/2},\qquad
 \eta(v)=g(v)^2/Z,\quad Z=\int g^2.
\]
The original coefficient \(q(t,x,v,w)\) is even in \(w\) and lies between
\(\lambda\) and \(\Lambda\), on the COMPLETE mark space. Write
\[
 L_q f(v)=\operatorname{PV}\int q(t,x,v,w)
                          [f(v+w)-f(v)]\,\nu(dw).
\]
The canonical natural generator is defined by the exact ground identity
\[
 L_q^g U=g^{-1}\{L_q(gU)-U L_qg\}.                       \tag{SLT1}
\]
Its jump coefficient is
\[
 Q(t,x,v,w)=q(t,x,v,w)\frac{g(v+w)}{g(v)}.
\]
When \(\sigma\ge1\), SLT1 fixes the compensated first-order convention;
the ground-transformed jump expression is not assigned an arbitrary
different drift.

At a fixed \((t,x)\), let \(U=U(t,x,\cdot)\) take values in \([0,1]\).
It is enough that the original viscosity inequalities used below hold.
For the native applications considered here, \(U\) and \(q\) are the
actual smooth-stage objects, and all identities are classical. Assume
\[
 \kappa(t,x):=\sup_{v\in\mathbb R^d}|L_q^g U(t,x,v)|<\infty.
                                                                  \tag{SLT2}
\]
For a field satisfying
\[
 (\mathcal T+L_q^g)U=F,\qquad \mathcal T=\partial_t+v\cdot\nabla_x,
\]
one may use any measurable bound for
\(\sup_v|F(t,x,v)-\mathcal TU(t,x,v)|\) in place of \(\kappa\).
In particular, on the native pre-reward strip \(F=0\).

Fix \(0<a<b<1\), and define
\[
 \mathsf K_{a,b}(u,u')
   ={\bf1}_{\{\min(u,u')\le a,\ \max(u,u')\ge b\}},\qquad
 m_{a,b}=\min(b,1-a).
\]
For either immutable bit \(i\in\{0,1\}\), set
\[
 \epsilon_i(t,x)=\int\eta(v)|U(t,x,v)-i|\,dv .
\]
There is a constant depending only on
\(d,\sigma,\lambda,\Lambda,g,a,b\) such that
\[
 \boxed{\ 
 \int\eta(v)\int Q(t,x,v,w)
       \mathsf K_{a,b}(U(v),U(v+w))\,\nu(dw)\,dv
 \le C_{a,b}(1+\kappa(t,x))\,\epsilon_i(t,x).
 \ }                                                        \tag{SLT3}
\]
Multiplication of the crossing integrand by \(|U(v+w)-U(v)|^2\)
preserves the same upper bound.

The left side in SLT3 is a nonnegative count intensity, with no PV
interpretation and no discarded receivers. The inequality holds for EACH
bit; it does not average or reassign a bit at a receiver. The bound concerns
one frozen time-position fiber and therefore integrates against an arbitrary
actual parent marginal without a density premise.

## 2. Full Student tail bounds

For every \(0<r\le1\),
\[
 \sup_v\int_{|w|>r}\frac{g(v+w)}{g(v)}\,\nu(dw)
                                      \le C r^{-\sigma}.    \tag{SLT4}
\]
For \(r<|w|\le1\), the relative Student ratio is uniformly bounded,
so the bound is \(Cr^{-\sigma}\). For \(|w|>1\), take first
\(|v|\ge4\). On \(1<|w|\le |v|/2\), \(g(v+w)\le Cg(v)\), and the
kernel is integrable. On \(|w|>|v|/2\), the kernel is bounded by
\(C(1+|v|)^{-d-\sigma}\le Cg(v)\), and \(\int g<\infty\).
For bounded \(v\), \(g(v)\) is bounded below and the same integral is
bounded directly. This proves SLT4 including the complete remote tail.

Evenness of the ORIGINAL coefficient and bounded relative first and second
derivatives of \(g\) give
\[
 |L_qg(v)|\le Cg(v).                                      \tag{SLT5}
\]
Indeed pair the small marks into
\(\tfrac12q(w)[g(v+w)+g(v-w)-2g(v)]\), whose absolute value is at most
\(Cg(v)|w|^2\) for \(|w|\le1\). Integrability follows from \(\sigma<2\).
Use SLT4 and the trivial sender term on \(|w|>1\).

For every nonnegative \(f\), the same tail estimate also yields
\[
 \int\eta(v)\int_{|w|>r}Q(v,w)f(v+w)\,\nu(dw)\,dv
       \le Cr^{-\sigma}\int\eta(u)f(u)\,du.                \tag{SLT6}
\]
To verify this, change variables \(u=v+w\), use \(q\le\Lambda\), and
divide the receiving coefficient by \(\eta(u)\). The quotient is
\[
 \Lambda\int_{|w|>r}\frac{g(u-w)}{g(u)}\,\nu(dw)
 \le Cr^{-\sigma}.
\]
No identity between the original coefficients \(q(v,w)\) and
\(q(v+w,-w)\) has been asserted. Increment evenness is not receiving
symmetry, and SLT6 uses only the coefficient upper bound after exchange.

## 3. Uniform velocity modulus at the adaptive scale

Fix \((t,x)\), abbreviate \(\kappa=\kappa(t,x)\), and put
\[
 r=(1+\kappa)^{-1/\sigma}\le1.                              \tag{SLT7}
\]
Choose one smooth cutoff \(\chi\), equal to one on \(B_2\),
supported in \(B_3\), with \(0\le\chi\le1\).
For an ARBITRARY velocity center \(v_0\), define the globally bounded
function of \(z\in\mathbb R^d\)
\[
 W_{v_0,r}(z)=\chi(z)\frac{g(v_0+rz)}{g(v_0)}\,U(v_0+rz).
                                                                  \tag{SLT8}
\]
On the support of \(\chi\), the ground ratio and its first two
\(z\)-derivatives are bounded uniformly over \(v_0\) and \(r\le1\).
In particular,
\[
 \|W_{v_0,r}\|_\infty\le C.                                 \tag{SLT9}
\]
The translated and rescaled ORIGINAL row is
\[
 q_{v_0,r}(z,h)=q(t,x,v_0+rz,rh).
\]
It remains even in \(h\), with the SAME bounds \(\lambda,\Lambda\).
For \(z\in B_1\), the original operator applied to SLT8 equals
\[
 \begin{split}
 L_{q_{v_0,r}}W_{v_0,r}(z)
 ={}&r^\sigma\frac{g(v_0+rz)}{g(v_0)}
                     L_q^gU(v_0+rz)\\
 &+r^\sigma\frac{U(v_0+rz)}{g(v_0)}L_qg(v_0+rz)\\
 &+\frac{r^\sigma}{g(v_0)}
    \int q(t,x,v_0+rz,w)
       [\chi(z+w/r)-1]g(v_0+rz+w)U(v_0+rz+w)\,\nu(dw).
 \end{split}                                             \tag{SLT10}
\]
The cutoff error has \(|w|>r\), because \(\chi=1\) on \(B_2\).
There is no singular product-rule remainder at the sender: \(\chi\)
is constant in a neighborhood of \(z\in B_1\).
The first two terms have absolute value at most
\(Cr^\sigma(\kappa+1)\le C\), by SLT5 and SLT7.
For the last term, SLT4 and the uniformly bounded local ratio give
\[
 \frac{r^\sigma}{g(v_0)}
   \int_{|w|>r}q\,g(v_0+rz+w)\,\nu(dw)
 \le Cr^\sigma r^{-\sigma}=C.                             \tag{SLT11}
\]
This explicitly pays the entire cutoff exterior, including very remote
receivers. No uniform tightness of the natural tail in the center is used.

Consequently the globally bounded \(W_{v_0,r}\) satisfies the two original
stable extremal inequalities in \(B_1\), with one uniform bounded
right side. Caffarelli--Silvestre's interior theorem gives constants
\(\alpha\in(0,1)\) and \(C\), depending only on the fixed ellipticity
tuple, such that
\[
 [W_{v_0,r}]_{C^\alpha(B_{1/2})}\le C.                     \tag{SLT12}
\]
The theorem is source-checked in Section 6. Dividing by the local
ground ratio preserves this estimate with uniform constants.
In particular,
\[
 |U(v_0+w)-U(v_0)|\le C(|w|/r)^\alpha,
                         \qquad |w|\le r/4.              \tag{SLT13}
\]
For the division step, the ground ratio is bounded away from zero on
\(B_{1/2}\), and its reciprocal is uniformly Lipschitz there. The
Lipschitz contribution is bounded by a constant times \(|w|/r\),
hence by \(C(|w|/r)^\alpha\) on this range.

Because \(v_0\) was arbitrary, SLT13 holds UNIFORMLY at every velocity
sender. It is stronger than a compact-velocity statement obtained by
simply dividing a global bound for \(gU\) by the small number \(g(v_0)\).

## 4. Excluding small crossing marks and paying the source

Put \(\Delta=b-a>0\) and choose
\[
 c_{a,b}=\min\{1/8,(\Delta/(2C))^{1/\alpha}\}>0.
\]
If \(\mathsf K_{a,b}(U(v),U(v+w))=1\), SLT13 implies
\[
 |w|>c_{a,b}r.                                            \tag{SLT14}
\]
For either fixed bit \(i\), elementary endpoint comparison gives
\[
 \mathsf K_{a,b}(u,u')
 \le \frac{|u-i|+|u'-i|}{m_{a,b}}.                         \tag{SLT15}
\]
For \(i=0\), a crossing has an endpoint at least \(b\). For \(i=1\),
it has an endpoint at most \(a\). This proves the inequality for both
bits without assuming an ordering of sender and receiver.

Apply SLT4 to the first endpoint error and SLT6 to the second, with
physical cutoff \(c_{a,b}r\). The whole crossing intensity is at most
\[
 C m_{a,b}^{-1}(c_{a,b}r)^{-\sigma}\epsilon_i
 =C m_{a,b}^{-1}c_{a,b}^{-\sigma}(1+\kappa)\epsilon_i.
\]
This is SLT3. Since \(0\le U\le1\), inserting \(|U'-U|^2\le1\)
can only decrease its nonnegative integrand.

A possible explicit dependence, with structural constants suppressed, is
\[
 C_{a,b}\le C\,m_{a,b}^{-1}
                 \{1+(b-a)^{-\sigma/\alpha}\}.             \tag{SLT16}
\]
The value levels are fixed in every application here. There is no
assertion of a uniform constant as their gap tends to zero.

## 5. Literal native consequence and remaining interface

Let \(\mathfrak m_i(dt,dx)\) be the ACTUAL parent source measure carrying
the immutable bit \(i\), with any prescribed nonnegative predictable
source weights. Its fresh receiving velocity is exactly \(\eta(v)dv\).
Then SLT3 integrates to
\[
 \begin{split}
 &\sum_{i=0}^1\int\mathfrak m_i(dt,dx)\int\eta(v)\int Q\,
              \mathsf K_{a,b}(U,U')\,\nu(dw)\,dv\\
 &\hspace{20mm}\le C_{a,b}\sum_{i=0}^1
       \int(1+\kappa(t,x))\,\epsilon_i(t,x)\,
                                      \mathfrak m_i(dt,dx).
 \end{split}                                             \tag{SLT17}
\]
A fixed actual product-reset rate multiplies both sides by that rate.
No arbitrary snapshot replaces \(\mathfrak m_i\), and no receiver is
conditioned on a future path. All source weights stay on the same
original parent population. No spatial density or comparison with a
reference occupation is needed.

For a family with \(\sup_{t,x}\kappa\le K<\infty\) and literal source
fidelity tending to zero, the COMPLETE separated-level source crossing
intensity tends to zero at least linearly in that fidelity. This is a
proper-class statement valid simultaneously for both bits.

More generally, the precise sufficient quantity is
\[
 \sum_i\int(1+\kappa(t,x))\epsilon_i(t,x)
                      \mathfrak m_i(dt,dx)\longrightarrow0.       \tag{SLT18}
\]
The unrestricted native premises do not presently imply SLT18.
At each individual smooth stage \(\kappa\) may be finite, but its growth
along the stage sequence is not controlled by a uniform ellipticity
bound. Treating stagewise smoothness as a uniform bound would be an error.

In the NSM/RGT architecture the baseline has uniformly bounded velocity
derivatives, and the implant has uniformly bounded transport derivative.
The full natural small-mark and tail bounds therefore give a uniform
\(\kappa\) for those families. Thus their divergent full or smooth-gray
receiving energies do not contradict SLT17: those quantities count
arbitrarily small value changes, whereas SLT17 concerns two FIXED
separated values. The critical FHT threshold supplies a separate
direct modulus for each fixed laminate; this note does not rely on
that template-specific calculation.

The remaining exact target-facing question is whether native fidelity,
true-source chronology, and the actual two-color structure can pay the
small-mark separated crossing trace WITHOUT SLT18, or can control a
suitable localized replacement of \(\kappa\). Neither result is proved
here. The bounded-transport joint-Holder gate BTG independently explains
why a fixed-tuple all-positive-exponent counterfamily cannot have a
uniformly bounded normalized transport derivative.

## 6. Source check and provenance

The sole external regularity input is Caffarelli and Silvestre,
*Regularity Theory for Fully Nonlinear Integro-Differential Equations*,
CPAM 62 (2009), 597--638, published Theorem 12.1, printed page 631
(PDF page 35):
https://www.math.uchicago.edu/~luis/preprints/Regularity%20theory%20for%20nonlocal.pdf

The theorem was read in full in this window by the author for FHT,
and independently by /native_information. It applies to a globally
bounded function satisfying both extremal inequalities in a ball,
for the symmetric stable ellipticity class, and concludes a positive
interior Holder exponent. The fixed-order normalization \(2-\sigma\)
is absorbed into the fixed ellipticity constants. SLT9--11 verify the
global bound and both local inequalities for the ORIGINAL even row.
No kernel-derivative hypothesis from the paper's later \(C^{1,\alpha}\)
theorem is imported, and no elliptic theorem is applied directly to
the nonsymmetric natural jump coefficient.

Local dependencies and scopes:

- FHT26, \`challenge_fixed_template_holder_threshold_and_transport_gate.md\`,
  **59f372111cdefc55f49fb4f71256df63fdf7123c**, checked the compact ground
  application and the primary theorem; the adaptive all-center estimate
  above is proved here.
- SLB26, \`native_separated_level_crossings_and_exact_receiving_boundary.md\`,
  contains the literal full-tail fidelity payment above a prescribed
  physical cutoff and the exact actual convex age-boundary identity.
  SLT4--6 and SLT15 reconstruct the needed cutoff payment directly,
  without relying on a source header or an unreviewed age-trace claim.
- RGT26, \`challenge_remote_gray_receiver_energy_with_small_native_fidelity.md\`,
  **afec2527e8471fb27d532a8d132757bf1a0653e4**, supplies the distinct
  actual one-color smooth-gray energy obstruction.
- BTG26, \`root_bounded_transport_velocity_to_joint_holder_gate.md\`,
  **ad915aca23bacdeef33dedca2b120b6371495715**, gives the independent
  kinetic rectangle implication under a bounded transport derivative.

No complete resolution, fixed-tuple all-exponent disproof, unrestricted
source trace, or new regularity regime for the original target is claimed.

