# An exact temporal-scale contact identity

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: TSI. Status: algebraic calibration of the temporal penalty.
It does not construct native source fields or prove a contact theorem.

Input: RSC, challenge_ratio_scale_stationary_calibration.md,
91b472f90c28f1a4492b0493f70d6ee0703f601e, and its independent receipt
core_audit_ratio_scale_stationary_calibration.md,
351826728cf0f565b1d1b1f466de41882589d452.

## TSI1. Exact homogeneous identity

Work in one dimension with \(p=1+\sigma\), \(w=v_0-v_1<0\),
\(Y=x_0-x_1\), and an optimized scale \(A>0\). Consider the score
\[
 S=F-L(A)\phi(w/A)-C(A)\psi(s)
                     +q\log A-h(\tau),\quad
 s=\frac{Y}{|w|^p},\quad \tau=\frac{t}{A^\sigma}.
\]
Here \(F\) is independent of \(A\). The pure homogeneous denominator
is used on the region \(w<0\); no assertion through \(w=0\) is needed
for this calibration.

Evaluate at a cheap characteristic \(Y=tw\), but take all derivatives
FIRST with \(Y,t,w\) fixed as appropriate. Set
\[
 d=|w|/A,\quad
 G=w\partial_w[L(A)\phi(w/A)+C(A)\psi(s)],
\]
\[
 D_A=A L'(A)\phi(w/A)+A C'(A)\psi(s).
\]
The derivatives obey
\[
 w\partial_ws=-ps,\qquad s=-\tau d^{-\sigma}.
\]
At an interior \(A\)-stationary point,
\[
 q+\sigma\tau h'(\tau)=D_A-G-pC(A)s\psi'(s).              \tag{TSI1}
\]
The physical transport of the TOTAL penalty
\[
 P=L(A)\phi(w/A)+C(A)\psi(s)+h(\tau)-q\log A
\]
is consequently
\[
 A^\sigma T_{\rm pair}P
 =\frac1p\left[
 h'(\tau)-\frac q\tau+\frac{D_A-G}{\tau}\right].           \tag{TSI2}
\]
This is exact. Indeed physical transport holds \(w,A\) fixed, so
\(T_{\rm pair}s=w/|w|^p=-A^{-\sigma}d^{-\sigma}\) and
\(T_{\rm pair}\tau=A^{-\sigma}\); substitute TSI1.
At a maximizing lower boundary \(A=A_0\), the right derivative of
the score is nonpositive. The equality in TSI2 becomes an upper
bound with the same right side.

The term \(G\) is the TOTAL velocity-gradient projection. It cannot
be replaced by the relative-placement gradient alone. The amplitude
derivative \(D_A\) must also be retained if \(L\) or \(C\) vary with
the optimized scale.

## TSI2. Linear versus logarithmic temporal penalties

With frozen amplitudes and zero total gradient, TSI2 reduces to
\[
 A^\sigma TP=\frac{h'(\tau)-q/\tau}{1+\sigma}.
\]
For \(h(\tau)=\tau\), this has the positive sign at large \(\tau\)
found by RSC. For
\[
 h(\tau)=r\log(1+\tau),\qquad 0<r<q,
\]
it is negative for every \(\tau>0\). Thus a logarithmic time penalty
can repair that particular SIGN obstruction. This observation by
itself pays no collision or native source term.

The size issue is explicit. Take frozen \(L,C\), the hinge
\(\phi(\xi)=(1+\xi)_+^2\), and \(\psi(s)=\arctan s\). Let
\(C\to\infty\) and \(L\to\infty\), with the small-hinge branch
\(d=1-y\to1\). The two stationary equations with \(G=0\) are
\[
 q+\frac{\sigma r\tau}{1+\tau}=2Ldy,
\]
\[
 2Ldy=\frac{pC\tau d^{-\sigma}}
                           {1+\tau^2d^{-2\sigma}}.
\]
They have a large-\(\tau\) branch with
\[
 \tau\sim\frac{pC}{q+\sigma r},\qquad
 y\sim\frac{q+\sigma r}{2L}.
\]
For example, solve the first equation for its small positive \(y\)
and apply the implicit-function argument to the second after scaling
\(\tau=CH\); the limiting root
\(H=p/(q+\sigma r)\) has nonzero derivative.
At that branch,
\[
 A^\sigma TP\sim
 -\frac{(q-r)(q+\sigma r)}{p^2C}.
\]
The favorable size tends to zero, while a generic adverse collision
allowance remains of order \(\Delta^{-\sigma}\),
\(\Delta=|w|\asymp A\). The total gradient is zero, so its cosh gain
does not repair this size loss. Larger quadratic-curvature allowances
only make the comparison harder.

Thus the logarithmic time replacement is a valid sign improvement,
but it does not by itself close the future face. A successful use
would need an additional native estimate reducing the actual source/
collision debit at these configurations, or a different spatial
contact exclusion. No such estimate is proved here.
