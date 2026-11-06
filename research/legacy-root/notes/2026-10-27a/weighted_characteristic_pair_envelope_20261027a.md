# A weighted characteristic pair envelope with an O(alpha) point estimate

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary derivation, author checked; separate review
requested. The exact all-order Holder target remains unresolved.

This construction uses a global weighted oscillation maximum. It has an
exact zero contact and a globally nonnegative pair-velocity deficit.
There is no power-profile term in its equation, no floor, no amplification,
and no unfavorable exterior tail. A characteristic confinement makes the
source O(alpha), independently of the winning spatial positions.

Inputs: the exact joint-kernel realization ELC in
full_dimensional_elliptic_levy_coupling_20261027a.md; the classical
envelope calculation and ordinary nonlocal parabolic point estimate in
buffered_pair_envelope_parabolic_20261027a.md; and the independently
audited TVA/TRC approximation for the viscosity passage. Only the
precise ordinary point-estimate statement in BPE3 is imported as an
external theorem. Its primary source and normalization are recorded there.

## WCE1. Assumptions, fixed lag, and characteristic confinement

Fix \(d\geq1\), \(0<\sigma<2\), and the allowed ellipticity bounds.
Put \(p=1+\sigma\). Choose

\[
  0<\alpha\leq\alpha_0<{\min(1,\sigma)\over4},\qquad
  q={\min(1,\sigma)\over2},\qquad
  \phi_q(a)=(1+|a|^2)^{q/2}-1.
\]

The restriction on \(\alpha_0\) is harmless for a zero-exponent failure
sequence; no conclusion about larger exponents is asserted here.

Suppose \(u\) is a continuous ancient homogeneous viscosity Pucci
sandwich, with the exact sharp global modulus

\[
 |u(z)-u(z')|\leq\rho(z,z')^\alpha.
\]

Use the ZEP smooth gauge

\[
 \rho(z,z')^8
 =|t-t'|^{8/\sigma}+|v-v'|^8+
 \left|x-x'-{t-t'\over2}(v+v')\right|^{8/p}.
\]

Assume a normalized contact

\[
 u(\tau,x_*,v_*)-u(0,0,0)=1,\qquad
 \rho((\tau,x_*,v_*),(0,0,0))=1,\qquad \tau\leq0.
\]

In particular \(|\tau|,|v_*|\leq1\) and
\(|x_*-\tau v_*/2|\leq1\), hence \(|x_*|\leq3/2\).
Subtract the harmless
constant \(u(0,0,0)\), so that this value is zero.
For common time \(t\leq0\)
and \(V=(v,w)\in\mathbb R^{2d}\), write

\[
 A(t,x,y,V)=u(t+\tau,x,v)-u(t,y,w),
\]
\[
 P(x,y,V)=
 \left(|\tau|^{8/\sigma}+|v-w|^8+
       |x-y-\tau(v+w)/2|^{8/p}\right)^{\alpha/8}.
\]

Thus \(|A|\leq P\), and \(P\) is independent of the common time.
Define the nonnegative smooth confinement

\[
\begin{split}
 \Psi(t,x,y,v,w)={}&t^2+
       \phi_q(x-tv-x_*)+\phi_q(y-tw)\\
       &+\phi_q(v-v_*)+\phi_q(w).
\end{split}                                                    \tag{WCE1.1}
\]

It is zero at the original normalized contact in pair variables.
The pair transport operator
\(\mathcal T=\partial_t+v\cdot D_x+w\cdot D_y\) satisfies exactly

\[
                         \mathcal T\Psi=2t.                    \tag{WCE1.2}
\]

The characteristic coordinates in (WCE1.1) use common time \(t\);
the fixed lag \(\tau\) in the first copy does not change this identity.

## WCE2. An attained weighted maximum in one structural compact

Set

\[
 M_\alpha=\sup_{t\leq0,\ x,y,v,w}
             {A(t,x,y,v,w)\over1+\alpha\Psi(t,x,y,v,w)}.
                                                                  \tag{WCE2.1}
\]

Then \(M_\alpha\geq1\). The supremum is attained at a point
\(\widehat Z=(\widehat t,\widehat x,\widehat y,\widehat v,\widehat w)\)
in a compact set independent of \(\alpha\) and \(u\), and

\[
               1\leq M_\alpha\leq1+C\alpha.                     \tag{WCE2.2}
\]

Here and below constants may depend on the fixed structural parameters
and on \(\alpha_0,q\), but not on the individual profile.

To prove the compactness, let

\[
 R=2+|t|+|x|+|y|+|v|+|w|.
\]

From (WCE1.1),

\[
 R\leq C(1+\Psi)^{\,1/q+1/2},\qquad
 \Psi\geq cR^{q_{\rm eff}}-C,\qquad
 q_{\rm eff}={2q\over q+2}>\alpha_0.                            \tag{WCE2.3}
\]

Indeed \(|t|\leq\sqrt\Psi\), the velocities and characteristic
positions are at most \(C(1+\Psi)^{1/q}\), and
\(x=(x-tv)+tv\), similarly for \(y\). Also \(\rho_\tau\leq CR\).
At every competitor with ratio at least one,

\[
 \Psi\leq {P-1\over\alpha}
 \leq(CR)^{\alpha_0}\log(CR).                                  \tag{WCE2.4}
\]

The last inequality follows from
\((r^\alpha-1)/\alpha\leq r^{\alpha_0}\log r\), \(r\geq1\).
Equations (WCE2.3)--(WCE2.4) bound \(R\) by one constant.
Outside this compact the ratio is strictly below one; at infinity it
tends to zero. Continuity and the original competitor of value one
give attainment. The same compact bound gives (WCE2.2).

The maximum may occur at the terminal time \(\widehat t=0\).
All subsequent parabolic statements then use the past-time convention;
no extension to positive times is required.

## WCE3. The globally nonnegative ordinary pair deficit

Define

\[
 W_\alpha(t,x,y,V)
 ={A(t,x,y,V)\over M_\alpha}-1-\alpha\Psi(t,x,y,V),
\]
\[
 F_\alpha(t,V)=\sup_{x,y\in\mathbb R^d}W_\alpha(t,x,y,V),
 \qquad G_\alpha=-F_\alpha.                                  \tag{WCE3.1}
\]

Weighted maximality gives \(W_\alpha\leq0\) everywhere, including
when \(A<0\). Consequently \(G_\alpha\geq0\) at every receiving
velocity and every \(t\leq0\). The supremum in (WCE3.1) is attained:
for fixed \(t,V\), the negative spatial confinement grows with power
\(q\), while \(A\) grows with spatial power at most \(\alpha/p<q\).
This coercivity is uniform on compact \(t,V\) sets, so \(F_\alpha\)
and \(G_\alpha\) are continuous.

At the weighted maximizing point,

\[
                 G_\alpha(\widehat t,\widehat V)=0,
                 \qquad \widehat V=(\widehat v,\widehat w).
                                                                  \tag{WCE3.2}
\]

For every fixed \(T<\infty\), a fixed spatial competitor, for example
\((x,y)=(x_*,0)\), gives

\[
 0\leq G_\alpha(t,V)\leq C_T(1+|V|)^q,
                         \qquad -T\leq t\leq0.                 \tag{WCE3.3}
\]

Here use \(|A|\leq P\), \(\alpha<q\), and \(M_\alpha\geq1\).
Thus all the pair-velocity stable tails are integrable, uniformly in
\(\alpha\) on bounded time strips. No exterior value is discarded.

## WCE4. Exact characteristic source bound

Let \(J\) be any ELC joint kernel whose two marginals are the original
allowed kernels at the two receiving points. Then, for \(-T\leq t\leq0\),

\[
                         |L_J\Psi|\leq C(1+T^\sigma)            \tag{WCE4.1}
\]

uniformly in every spatial and velocity coordinate.

For clarity, the basic one-variable estimate is

\[
 \sup_a\left|\int
       [\phi_q(a+j)+\phi_q(a-j)-2\phi_q(a)]
                  k(j)|j|^{-d-\sigma}\,dj\right|\leq C.
                                                                  \tag{WCE4.2}
\]

It holds for every increment-even \(k\) with the upper stable bound
and \(q<\sigma\). Split at a fixed multiple of \(1+|a|\).
The Hessian bound is \(C(1+|a|)^{q-2}\), and the far growth is
bounded by \(C(|j|^q+(1+|a|)^q)\); both contributions are at most
\(C(1+|a|)^{q-\sigma}\leq C\). Centered differences make the
calculation valid for all \(0<\sigma<2\).

For \(\phi_q(x-tv-x_*)\), change variable \(j\mapsto-tj\).
The bound is \(C|t|^\sigma\), including the zero value at \(t=0\).
The two velocity terms have bound \(C\), and the time term has
zero jump operator. Exact marginals, or the corresponding stable
projection calculation, prove (WCE4.1).

Combining (WCE1.2) and (WCE4.1),

\[
            |\mathcal T\Psi-L_J\Psi|\leq C_T.                 \tag{WCE4.3}
\]

This bound has no dependence on a spatial winner, on \(G_\alpha\),
or on an auxiliary floor.

## WCE5. The ordinary parabolic supersolution inequality

Let \(\mathcal M^-_*\) be the ordinary nonlocal extremal in dimension
\(2d\) with the ELC ellipticity constants, in the convention of BPE.
Then

\[
 \partial_tG_\alpha-\mathcal M^-_*G_\alpha
                         \geq-C_T\alpha
        \quad\hbox{on }[-T,0]\times\mathbb R^{2d}              \tag{WCE5.1}
\]

in the patched nonlocal viscosity sense. The constant is independent
of the spatial maximizing points.

First take classical inputs. At an upper test of \(F_\alpha\), hold a
winning pair \(x,y\) fixed. Spatial stationarity gives

\[
 {D_xu_1\over M_\alpha}=\alpha D_x\Psi,\qquad
 {D_yu_2\over M_\alpha}=-\alpha D_y\Psi.
\]

The exact marginal identity is
\(L_J A=L_1u_1-L_2u_2\). Consequently

\[
 \partial_t W_\alpha-L_JW_\alpha
 ={h_1-h_2\over M_\alpha}
       -\alpha(\mathcal T\Psi-L_J\Psi).                        \tag{WCE5.2}
\]

The patched upper test and the full receiving envelope lie above this
fixed-pair function with equality at the base point. Thus their joint
generator is at least \(L_JW_\alpha\). At a past-terminal upper
contact the test derivative is at most the classical derivative,
which is favorable. Formula (WCE4.3) yields

\[
          \partial_tF_\alpha-\mathcal M^+_*F_\alpha
                 \leq C_T\alpha+2H/M_\alpha.
\]

Negate it and take \(H=0\) to obtain (WCE5.1). The use of one global
physical spatial supremum is essential: the old spatial winner is an
admissible competitor after every joint velocity jump.

### Viscosity input and tails

The same conclusion holds for the stated viscosity profile by the
audited TVA/TRC passage. The following details specify the limiting
order and prevent a hidden global equation assumption on approximants.

Fix \(\alpha>0\), a compact time strip, and a compact local pair-velocity
region. Clip \(u\) by one common monotone one-Lipschitz scalar map at
levels of size \(L_R=C R^\alpha\). For large \(R\), the weighted
maximizer in WCE2 is unchanged. Clipping preserves the sharp modulus
and satisfies \(A_R\leq\max(A,0)\), so the corresponding weighted
envelope remains globally nonpositive with the same \(M_\alpha\).

For classical TVA approximants of the fixed clipped input, their
global norm is at most \(L_R+o(1)\). The confinement therefore puts
all spatial winners for the chosen local \(t,V\) region in a ball
of radius

\[
                   D_R\leq C_{\alpha,T,V}(1+R^{\alpha/q}).
\]

This is \(o(R)\), since \(\alpha<q\). On this whole spatial ball and
the fixed local velocities, the clipping changes only receiving
velocities larger than a constant multiple of \(R\), after increasing
the fixed clipping constant \(C\). The global sharp-growth bound
therefore makes its two-sided viscosity source at most
\(C_{\alpha,T,V}R^{\alpha-\sigma}\), tending to zero.
The TVA equation region can be chosen to include this ball.

Use TRC to obtain convergence on every prescribed receiving compact.
For this fixed clipped input the global norm bound and the \(q\)-growth
of the confinement dominate all pair-envelope tails. Coercivity gives
local uniform convergence of their spatial suprema, and splitting the
joint jumps into a test ball, a finite annulus, and an integrable far
tail passes the ordinary viscosity inequality. No sharp modulus for
the classical approximants is required.

Now let \(R\to\infty\). The clipped envelopes converge locally uniformly
to (WCE3.1). Their global nonnegativity and (WCE3.3) hold uniformly,
because \(|A_R|\leq|A|\leq P\). The same annulus/tail passage yields
(WCE5.1). The source from clipping has disappeared before the later
zero-exponent limit. Every pair kernel has the same ELC bounds.

## WCE6. Uniform weak-L-epsilon control of the normalized deficit

Center an ordinary pair-velocity parabolic cylinder at
\((\widehat t,\widehat V)\), with any fixed radius \(r>0\) and time
length comparable to \(r^\sigma\). Choose its earlier and later
subcylinders as in BPE3, with the zero point in the closure of the
later one. WCE2 keeps its center in one structural compact.
Continuity gives infimum zero in the later subcylinder, including when
\(\widehat t=0\) is its terminal endpoint.

The ordinary point estimate, applied directly to the globally
nonnegative \(G_\alpha\), gives constants \(C_r<\infty\) and
\(\varepsilon_*>0\), independent of \(\alpha,u\), such that

\[
 {|\{G_\alpha>k\alpha\}\cap Q^-|\over|Q^-|}
                     \leq C_r k^{-\varepsilon_*},
                         \qquad k\geq1.                       \tag{WCE6.1}
\]

In particular, for every \(0<\theta<\varepsilon_*\),

\[
       {1\over|Q^-|}\int_{Q^-}
              (G_\alpha/\alpha)^\theta\leq C_{r,\theta}.
                                                                  \tag{WCE6.2}
\]

The source is \(C_T\alpha\); there is no dependence on the global
norm of \(G_\alpha/\alpha\). Its nonnegative stable tails are retained
exactly as required by the cited point estimate.

If the point estimate is stated for bounded supersolutions, first use
\(G_{\alpha,N}=\min(G_\alpha,N)\). These bounded caps satisfy the same
lower inequality with the same source: below the cap, reducing the
exterior values only improves that inequality; at a cap contact the
function has its global maximum \(N\), and the constant branch is
a supersolution. They have the same zero contact. Apply the estimate
with constants independent of \(N\), then let \(N\to\infty\).
Thus no boundedness convention in the external theorem affects
(WCE6.1)--(WCE6.2).

## WCE7. Concrete near-extremal spatial winners and the remaining issue

At a point with \(G_\alpha(t,V)\leq k\alpha\), where \(k\alpha\leq1/2\),
every spatial winner satisfies

\[
 {A\over M_\alpha}=1+\alpha\Psi-G_\alpha\geq1-k\alpha.
                                                                  \tag{WCE7.1}
\]

For \(t,V\) in a fixed compact set, its spatial coordinates obey

\[
 |x|+|y|\leq C(1+k)^{1/q}.                                    \tag{WCE7.2}
\]

Indeed \(A>0\), \(M_\alpha\geq1\), and
\(\alpha\Psi=A/M_\alpha-1+G_\alpha\leq P-1+k\alpha\).
The logarithmic upper bound for \((P-1)/\alpha\) grows more slowly
than the spatial confinement of power \(q\), so absorb half that
confinement and obtain \(\Psi\leq C(1+k)\).

The sharp modulus also gives

\[
                  \rho_\tau(x,y,v,w)\geq e^{-2k}.             \tag{WCE7.3}
\]

Thus (WCE6.1) supplies, on a full ordinary time/pair-velocity cylinder,
many near-unit oscillation pairs with uniformly controlled spatial
locations and an O(alpha) gap debit. This extends the endpoint-fibre
information to an actual parabolic family of near-extremal winners.

It still does not identify a common spatial winner for different
velocities, and it does not assert fibre purity at every point in
that family. Turning the pair-envelope information into a common
physical receiving region, or into a contradictory transport geometry,
remains an additional mathematical obligation.

The separate quadratic-confinement calculation proposed by
/root/direct_hitting gives source
\(C\alpha+C\sqrt{\alpha G_\alpha}\), absorbable by a zero-order
reaction term. The characteristic choice above avoids that reaction
and directly yields (WCE5.1).
