# BRC30 — A true lower height boundary retains a positive paired receiver reserve

**18 November 2026, version 1. Status: proved scalar and full-stable
auxiliary estimates; independent audit requested.** A convex cube root of
the actual height loss yields a stronger receiving estimate near the true
lower height boundary. At zero sending height, reciprocal dual shifts have
a strictly positive paired reserve. For small positive sending height,
the full stable loss of that reserve is proportional to
\(a^{2-\sigma}\), for every \(0<\sigma<2\).

This does not prove the general native-minus-copy comparison. It keeps the
negative paired curvature of the actual observation dual explicit.

Sources: CRF30 (whole convex-root true-receiver estimate),
6155d58c3a40212084c9c2c6780911535a878a0e;
QHC30, 891b775225ae9baefb3890fc871068566fa76a0b;
HPC30, 13fe94d49f16e503a0c12362478f74c3f65c6eea.
The new point is retaining the true lower receiving boundary in the
root minimization, rather than minimizing over an unrestricted tangent
coordinate.

## 1. Exact capped root minimization

Let \(\Phi:[0,\infty)\to(0,\infty)\) be decreasing, differentiable, with
\(\zeta(h)=-\Phi'(h)/\Phi(h)>0\), and assume \(\Phi^{1/3}\) is convex.
Fix a sending height \(h\ge0\), and put
\[
 a=\frac{h\zeta(h)}3.
\]
For every TRUE receiver \(y\ge0\) and every dual log increment \(A\),
the normalized true-tangent cost is
\[
 {\mathfrak c}_h(A,y)
 =e^A\frac{\Phi(y)}{\Phi(h)}-1+\zeta(h)(y-h).
 \tag{1}
\]
Convexity of the cube root gives
\[
 \frac{\Phi(y)}{\Phi(h)}
 \ge\left(1-\frac{\zeta(h)}3(y-h)\right)_+^3.
\]
Set \(s=\zeta(h)(y-h)/3\). The true boundary is exactly \(s\ge-a\).
Consequently
\[
 {\mathfrak c}_h(A,y)\ge H_a(A),
\]
where the exact scalar minimum of this lower model is
\[
 H_a(A)=
 \begin{cases}
 2(1-e^{-A/2}),
       & A\ge-2\log(1+a),\\[2mm]
 e^A(1+a)^3-1-3a,
       & A\le-2\log(1+a).
 \end{cases}
 \tag{2}
\]
Indeed the unrestricted critical point is \(s=1-e^{-A/2}\);
otherwise the constrained minimum is \(s=-a\). The model is convex
in \(s\), including its positive-part endpoint.

The two branches match in value and first derivative. Moreover
\[
 H_a'(A)\ge0,\qquad H_a'(A)\le1+a,\qquad
 H_a(A)\ge-1-3a .
 \tag{3}
\]
These are global statements for all real \(A\). The tangent in (1)
is the height tangent; it has not been replaced by a log-weight tangent.

For the higher-power weights of HPC,
\(\Phi(h)=e^{-P(h/\alpha)}\), cube-root convexity is
\(P''/P'^2\le1/3\). The explicit HPC parameter choice can be strengthened
from \(1/2\) to \(1/3\) by increasing the fixed ratio \(L/c\).
Then
\[
 a=\frac{xP'(x)}3,\qquad x=h/\alpha .
\]

## 2. Reciprocal pair, including a positive boundary reserve

For \(t\ge0\), put \(u(t)=1-e^{-t/2}\) and
\[
 F_a(t)=H_a(t)+H_a(-t).
\]
The exact formula is
\[
 F_a(t)=
 \begin{cases}
 -4[\cosh(t/2)-1],
       & 0\le t\le2\log(1+a),\\
 u(t)^2+[(1+a)^3-1]e^{-t}-3a,
       & t\ge2\log(1+a).
 \end{cases}
 \tag{4}
\]
In particular,
\[
 \boxed{\qquad F_0(t)=(1-e^{-t/2})^2.\qquad}
 \tag{5}
\]
At a TRUE zero sending height, arbitrary nonnegative receiving heights
therefore leave the positive paired reserve (5). There is no negative
height-curvature payment in this assertion.

For every \(0\le a\le1\) and every \(t\ge0\),
\[
 \boxed{\qquad
 F_a(t)\ge\frac12u(t)^2
                 -18\min\{u(t)^2,a^2\}.
 \qquad}
 \tag{6}
\]
Here is a direct proof with no small-\(t\) asymptotics.
On the first branch,
\(u\le a/(1+a)\) and
\[
 F_a=-\frac{2u^2}{1-u}\ge-4u^2.
\]
On the second branch,
\[
 F_a\ge u^2-3a(1-e^{-t})
       \ge u^2-6au.
\]
If \(u\ge a\), completing the square gives
\(u^2-6au\ge u^2/2-18a^2\).
If \(u<a\), the second-branch condition gives
\(u\ge a/(1+a)\ge a/2\), hence
\(u^2-6au\ge-11u^2\).
These bounds imply (6), including \(a=0\).

## 3. Actual nonreciprocal duals: retain their negative log curvature

For the actual two true dual shifts, define
\[
 A_\pm=\log\frac{C(z_{\pm w})}{C(z)},\qquad
 D=\frac{A_+-A_-}{2},\qquad
 L=\frac{A_++A_-}{2}.
\]
Keep the actual full-population dual \(C\); it is not recomputed after
restricting a sending subset.

For \(0\le a\le1\), (1)--(6) imply
\[
\begin{split}
 {\mathfrak c}_h(A_+,y_+)
 +{\mathfrak c}_h(A_-,y_-)
 \ge{}&\frac12(1-e^{-|D|/2})^2\\
 &-18\min\{(1-e^{-|D|/2})^2,a^2\}\\
 &-9\min\{(-L)_+,1\}.
\end{split}
 \tag{7}
\]
If \(L\ge0\), monotonicity gives the reciprocal bound directly.
If \(-1\le L<0\), the Lipschitz bound \(H_a'\le1+a\le2\)
costs at most \(4(-L)\) for the pair.
If \(L<-1\), each true cost is at least \(-1-3a\ge-4\);
the right side of (7) is at most \(1/2-9<-8\).
This proves every case.

Thus (7) is a genuine original-mark estimate with three explicitly
different terms: a positive odd-dual reserve, a small sending-height
debit, and a negative even-log-dual-curvature debit. The last term has
not been discarded or identified with a height clock.

For a positive mixture of Gaussians with the same covariance,
\[
 L\ge-\frac12\beta_{\rm obs}|w|^2 .
\]
Consequently its truncated negative-curvature integral is finite and
bounded by \(C_{d,\sigma}\beta_{\rm obs}^{\sigma/2}\).
This is only a crude bound. Using it loses the special observed
curvature and does not establish copy coercivity.

## 4. Full stable integration for an affine log dual

Suppose on the entire true velocity fiber
\[
 \log C(z_w)-\log C(z)=\xi\cdot w .
 \tag{8}
\]
Then \(D=\xi\cdot w\) and \(L=0\), for all physical marks.
Let the ACTUAL increment-even row obey
\(0<\underline q\le q(z,w)\le\overline q\).
Define the normalized paired current
\[
 {\mathcal J}
 =\frac12\int_{\mathbb R^d}q(z,w)
     [ {\mathfrak c}_h(A_+,y_+)
       +{\mathfrak c}_h(A_-,y_-)]
                        |w|^{-d-\sigma}\,dw .
 \tag{9}
\]
The true receivers are arbitrary nonnegative heights. The positive
part of this integral is permitted to be infinite; its negative part
is bounded below by the finite estimate below. No infinity-minus-infinity
definition is needed.

For any unit vector \(e\), put
\[
 I_{d,\sigma}=\int_{\mathbb R^d}
       (1-e^{-|e\cdot w|/2})^2|w|^{-d-\sigma}dw
                  \in(0,\infty),
\]
\[
 J_{d,\sigma}
 =|S^{d-1}|\,2^{-\sigma}
        \left[\frac1{2-\sigma}+\frac1\sigma\right].
\]
The first integral is rotation invariant, finite by its quadratic
origin and bounded tail, and strictly positive. Since
\(u(t)\le t/2\),
\[
 \int\min\{u(|\xi\cdot w|)^2,a^2\}|w|^{-d-\sigma}dw
 \le J_{d,\sigma}a^{2-\sigma}|\xi|^\sigma .
 \tag{10}
\]
This follows by bounding \(|\xi\cdot w|\le|\xi||w|\) and making the
exact radial split at \(2a/|\xi|\). The zero \(\xi\) and zero \(a\)
cases follow directly.

Equations (6), (9), and (10) yield
\[
 \boxed{\quad
 {\mathcal J}\ge
 \left[\frac{\underline q}{4}I_{d,\sigma}
       -9\overline q J_{d,\sigma}a^{2-\sigma}\right]
                      |\xi|^\sigma .
 \quad}
 \tag{11}
\]
In particular, if
\[
 0\le a\le
 a_*:=\min\left\{1,
   \left[\frac{\underline q I_{d,\sigma}}
                   {72\overline qJ_{d,\sigma}}\right]^{1/(2-\sigma)}
                 \right\},
\]
then
\[
 {\mathcal J}\ge
       \frac{\underline q}{8}I_{d,\sigma}|\xi|^\sigma .
 \tag{12}
\]
This retains the same variable even row, every stable mark, and every
true receiver. The original favorable height clock can be added
without weakening the estimate; it was not used.

More weakly, the possible negative reciprocal-pair current is bounded
by \(9\overline qJ_{d,\sigma}a^{2-\sigma}|\xi|^\sigma\).
The vanishing power \(2-\sigma\) is valid at every stable order below
two, rather than only above one.

## 5. Actual-law scope and next obligation

The pointwise estimate (7) may be multiplied by the actual sending
weight \(\omega_i\nu_i(dz)C_i(z)\). It also applies on an actual subset
of senders satisfying \(a\le1\), while keeping the same full-population
dual and all receiving marks. At fixed classical parameters the
Gaussian/seed finiteness interface is the one in HPC.

The affine case (8) is a calibration and a usable special case, not a
claim that a general optimized dual has affine log. For a general
population, the negative even-log-dual curvature in (7), the copy
current, and the contribution of larger sending heights remain.
The existing sharp-field and actual physical-time requirements are
not replaced by a static arbitrary-prior estimate.

A potential next step is to combine the \(a^{2-\sigma}\) loss with a
genuine small-height or clock budget at the ACTUAL reverse-output
weight, while retaining the exact negative-dual-curvature term.
Neither that payment nor the general moderate-risk inequality is
proved here. The unrestricted target remains open.
