# VFD30 — A genuine variable-row future oscillation inequality

**18 November 2026. Status: proved periodic-calibration lemma; independent
audit requested.** A finite genuine mark channel gives a physical-time
oscillation inequality for arbitrary increment-even stable-comparable
rows. Unlike PFL's constant-row velocity-average identity, this lemma
retains a measurable velocity-fiber oscillation defect. It neither
averages the coefficient out nor assumes a density for the actual law.

Sources: PFL30 \`d82cc1b6a1083f7ba11a179e35ec535f50dea0cd\`,
review \`87f3f752ba1bcc2a16d97f08833e0c35d3de2bec\`;
TFG30 \`fbdc887661338faea9fc86d670a6043427ab7618\`;
ZHS30 v2 \`65b4c8e2fafbd87da2c5dbfef52965b9b54653b1\`.
The purpose is to identify a genuine future restriction on the earlier
snapshot calibrations. A bound for the defect from native occupation
work is not supplied.

## 1. Periodic backward equation

Let \(Y(t,b,v)\) be periodic in each \(b\) coordinate with period
\(\epsilon>0\), and periodic in \(v\) with any fixed period vector.
Assume the classical regularity needed for the following stable
integrals and time derivatives, on a fixed time interval \(0\le t\le T\).
The free-coordinate backward equation is
\[
 \partial_tY+\mathcal L_t^qY=e,
\]
\[
 \mathcal L_t^qY(b,v)
 =\frac12\int_{\mathbb R^d}
  [Y(b-tw,v+w)+Y(b+tw,v-w)-2Y(b,v)]
                  q(t,b,v,w)|w|^{-d-\sigma}dw ,
 \tag{1}
\]
where \(q\) is measurable, even in \(w\), and
\(\lambda\le q\le\Lambda\).
All receivers are the TRUE periodic profile values. Let
\(E(t)=\|e(t,\cdot,\cdot)\|_\infty\).
Pointwise source bounds may be used directly; with essential source
norms use the same continuous-extremal representative repair as CB7.
A periodic extension of the sender row is harmless if needed; the
argument only uses its bounds at actual extrema.

Define
\[
 M(t)=\max_{b,v}Y,\quad m(t)=\min_{b,v}Y,\quad
 O(t)=M(t)-m(t),
\]
\[
 \delta(t)=\sup_b\{\max_vY(t,b,v)-\min_vY(t,b,v)\}.
 \tag{2}
\]
Thus \(0\le\delta(t)\le O(t)\). The extrema are attained on the
compact phase torus. Under the stated classical time regularity
they are absolutely continuous, and the inequalities below hold
almost everywhere; the corresponding Dini formulation also applies.

## 2. One finite original channel and the extremum inequalities

For \(t>0\), take the actual mark cube
\[
 B_t=[-\epsilon/(2t),\epsilon/(2t)]^d,\qquad
 R_t=\sqrt d\,\epsilon/(2t).
\]
The finite even density
\[
 j_t(w)=\lambda R_t^{-d-\sigma}1_{B_t}(w)
\]
is dominated by the ORIGINAL jump density
\(q(t,b,v,w)|w|^{-d-\sigma}\) at every sender.
Its rate is
\[
 a(t)=\int j_t(w)dw
   =c_{d,\sigma}\lambda(t/\epsilon)^\sigma,\qquad
 c_{d,\sigma}=2^{d+\sigma}d^{-(d+\sigma)/2}.
 \tag{3}
\]
This is a finite mark channel even though its support contains zero:
its density is bounded and its total mass is the finite number (3).

Put
\[
 \eta_t(b)=\min_vY(t,b,v),\qquad
 \bar\eta(t)=\epsilon^{-d}\int_{[0,\epsilon]^d}\eta_t(b)\,db.
\]
Uniform \(w\) on \(B_t\) makes \(b-tw\) uniform on one entire
spatial period. Its correlated velocity receiver need not be
independent, because pointwise
\[
 \eta_t(b-tw)\le Y(t,b-tw,v+w)
                         \le\eta_t(b-tw)+\delta(t).
\]

At a global maximum every residual receiving increment is nonpositive.
Removing the nonnegative residual kernel therefore gives an UPPER
bound for the full generator:
\[
 \mathcal L_t^qY(b_M,v_M)
       \le a(t)[\bar\eta(t)+\delta(t)-M(t)].
\]
At a global minimum every residual increment is nonnegative, giving
\[
 \mathcal L_t^qY(b_m,v_m)
       \ge a(t)[\bar\eta(t)-m(t)].
 \tag{4}
\]
All omitted marks have the favorable sign at these actual extrema.
There is no estimate of an absolute first-increment integral and
no discarded unfavorable tail. Classical extremality also makes
the individual small-mark increments quadratically integrable.

Equation (1) consequently implies
\[
 M'(t)\ge a(t)[M(t)-\bar\eta(t)-\delta(t)]-E(t),
\]
\[
 m'(t)\le a(t)[m(t)-\bar\eta(t)]+E(t).
\]
Subtracting gives the exact useful estimate
\[
 \boxed{\qquad
 O'(t)\ge a(t)[O(t)-\delta(t)]-2E(t).
 \qquad}                                                     \tag{5}
\]
No constant-row assumption appears.

## 3. Integrated future constraint

Let
\[
 S(t)=\int_0^t a(s)ds
 =\frac{c_{d,\sigma}\lambda}
           {(1+\sigma)\epsilon^\sigma}\,t^{1+\sigma}.
 \tag{6}
\]
Multiplication by \(e^{-S(t)}\) and integration of (5) give
\[
 \boxed{\quad
 O(0)\le e^{-S(t)}O(t)
     +\int_0^t e^{-S(s)}a(s)\delta(s)\,ds
     +2\int_0^t e^{-S(s)}E(s)\,ds .
 \quad}                                                     \tag{7}
\]
For a purely spatial free-coordinate profile, \(\delta=0\);
this is the full variable-row analogue of the basic stripe
amplification mechanism.

Suppose more generally that the genuine future strip obeys
\[
 O(0)\ge1-\eta,\qquad O(s)\le1+\eta\quad(0\le s\le t),
 \quad0\le\eta<1.
\]
Then (7) forces
\[
 \int_0^t e^{-S(s)}a(s)\delta(s)ds
 \ge1-e^{-S(t)}-\eta(1+e^{-S(t)})
                     -2\int_0^t e^{-S(s)}E(s)ds .
 \tag{8}
\]
Since \(\delta\le1+\eta\), the nonnegative clipped deficit satisfies
\[
 \boxed{\quad
 \int_0^t e^{-S(s)}a(s)
              [1-\min\{\delta(s),1\}]\,ds
 \le3\eta+2\int_0^t e^{-S(s)}E(s)\,ds .
 \quad}                                                     \tag{9}
\]
Thus a nearly unit initial oscillation with only a small amount of
allowed future growth requires almost full velocity-fiber
oscillation on most of this genuine weighted physical-time interval.

If instead \(\delta(s)\le\delta_0<1\) throughout that interval,
the sharper un-clipped estimate gives
\[
 (1-\delta_0)[1-e^{-S(t)}]
 \le2\eta+2\int_0^t e^{-S(s)}E(s)ds .
 \tag{10}
\]
For zero source and \(2\eta/(1-\delta_0)\le1/2\),
\[
 S(t)\le\frac{4\eta}{1-\delta_0},\qquad
 t\le C_{d,\sigma,\lambda}
       \left[\frac{\eta\,\epsilon^\sigma}{1-\delta_0}
                                             \right]^{1/(1+\sigma)}.
 \tag{11}
\]
With the earlier near-bit calibrations
\(\eta=O(\alpha\log\kappa)\), this has the corresponding PFL-type
lifetime scale, now with the explicit defect \(1-\delta_0\).

## 4. Exact scope

The theorem is about a genuinely evolving periodic solution on its
whole future time interval. It does not follow from an instantaneous
material jet, and it does not construct such an evolution for ZHS,
MNO, or FOS.

For arbitrary variable rows, the defect \(\delta(t)\) may approach
the full oscillation. The actual-law budget
\(E\int(|TU|+A_U)\,dt=O(\alpha)\) has not been shown to control
this supremum over all velocity fibers. One cannot replace the
supremum by an average over an unrelated occupation law.

The result therefore does not resolve the unrestricted target.
It supplies a concrete necessary future condition and precisely
identifies the additional velocity-fiber mixing estimate that a
periodic route would need.
