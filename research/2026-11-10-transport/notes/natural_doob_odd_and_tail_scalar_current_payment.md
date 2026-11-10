# A natural Doob tilt has only one unpaid scalar coefficient current

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **DOP**.
Status: frozen conditional-prior algebra; audit requested.
This is not a new native law realization or a current closing estimate.

The natural velocity multiplier used by the new Doob-law construction
destroys increment evenness and a full stable lower bound. This note
separates those two effects exactly. An even tempered reference floor
is globally dominated. With that floor, both the odd small-mark current
and the entire large-mark current have a constant-times-risk upper bound.
Only the even small-mark covariance remains unpaid.

## 1. Original and tilted rows

Fix \(0<\sigma<2\), \(m=d+\sigma\), and
\(\nu(dw)=|w|^{-d-\sigma}\,dw\).
Let the original latent row satisfy
\[
 \lambda\le q(w)\le\Lambda,\qquad q(w)=q(-w).
\]
It may depend measurably on every other latent physical coordinate.
Set
\[
 h(v)=\langle v\rangle^{-m},\qquad
 \ell(w)=\langle w\rangle^{-m},\qquad
 Q(v,w)=q(w)\frac{h(v+w)}{h(v)}.
 \tag{DOP1}
\]
A fixed positive scalar multiplying \(h\) cancels in the ratio.

The elementary inequality
\(\langle v+w\rangle\le\sqrt2\langle v\rangle\langle w\rangle\)
gives
\[
 Q(v,w)\ge a_*\ell(w),\qquad
 a_*=\lambda\,2^{-m/2}.
 \tag{DOP2}
\]
Choose \(0<A_0<a_*\) once and for all. Then
\[
 Q(v,w)-A_0\ell(w)\ge (a_*-A_0)\ell(w)>0.
 \tag{DOP3}
\]
This is a tempered stable comparison floor, not a full stable floor.
Using \(A_0\) in place of \(A_0\ell(w)\) in the formulas below is not
justified by (DOP2).

Write \(Q^{\rm e}(v,w)=(Q(v,w)+Q(v,-w))/2\) and
\(Q^{\rm o}(v,w)=(Q(v,w)-Q(v,-w))/2\). Since
\(|\nabla\log h|\le m/2\), for \(|w|\le1\),
\[
 |Q^{\rm o}(v,w)|\le C_m\Lambda |w|,\qquad
 0<Q^{\rm e}(v,w)\le C_m\Lambda.
 \tag{DOP4}
\]
Both bounds are uniform in the actual incoming velocity.

The full large-mark tilted rate is also uniformly bounded:
\[
 \sup_v\int_{|w|>1}Q(v,w)\,\nu(dw)\le C_{d,\sigma,\Lambda}.
 \tag{DOP5}
\]
For \(|v|\le2\), this is immediate. For \(|v|>2\), split according
to \(|v+w|\ge |v|/2\) and its complement. In the first region
\(h(v+w)\le C h(v)\), and the stable large-mark mass is finite.
In the second, \(|w|\ge |v|/2\), so
\[
 \int h(v+w)|w|^{-d-\sigma}dw
 \le C|v|^{-d-\sigma}\int h(z)dz\le C h(v).
\]
Here \(m>d\) is used. The tail is not deleted or replaced by a compact
receiver.

## 2. Arbitrary same-prior binary observation

Let \(I\in\{0,1\}\) and \(V\) be part of one actual latent record. Let
\(O\in\mathbb R^n\) be an observation, with finite total mass and posterior
\(u(o)=E[I\mid O=o]\). Put
\[
 U(o)=u(o)(1-u(o)),\qquad R=\int U\,dP.
\]
Condition \(Q(V,w)\) under this same prior:
\[
 a(o,w)=E[Q(V,w)\mid O=o],\quad
 c(o,w)=\operatorname{Cov}(I,Q(V,w)\mid O=o).
 \tag{DOP6}
\]
For any fixed linear map \(B:\mathbb R^d\to\mathbb R^n\), set
\(\Delta_wu(o)=u(o+Bw)-u(o)\). The scalar ballistic use has \(B=\tau I_d\).

Consider the full same-prior current
\[
 \mathcal T=
 \int P(do)\int
 \{2c(o,w)\Delta_wu
      -[a(o,w)-A_0\ell(w)]|\Delta_wu|^2\}\nu(dw).
 \tag{DOP7}
\]
The statement below is first an identity/inequality on finite symmetric
mark annuli. It passes to any positive-floor native/copy formulation
where the complete current and paired integrals are defined by its
established limiting procedure. This note does not supply the existence,
score bounds, or evolution equation for a tempered-copy observation.

The current in (DOP7) already contains its negative physical square.
No separate genuine-source square is added to that unchanged current.

## 3. The full large-mark action is paid

Let \(c^{\rm e},c^{\rm o}\) be the even and odd parts of \(c\). From
(DOP5), the conditional rates under either tag are at most the same
constant after integration over \(|w|>1\). The binary covariance
identity therefore gives
\[
 \int_{|w|>1}|c(o,w)|\,\nu(dw)
 \le 2C U(o).
 \tag{DOP8}
\]
This uses a bound on the integrated rate under the actual latent record;
no pointwise global upper bound for \(Q(V,w)\) is asserted.

Because (DOP3) makes the full negative square favorable, and
\(|\Delta_wu|\le1\),
\[
 \boxed{\qquad \mathcal T^{>1}\le C R.\qquad}
 \tag{DOP9}
\]
This bound retains all large marks and is uniform in the map \(B\).

## 4. The odd small-mark current is absorbed with a constant clock

For a pair \(w,-w\), write
\[
 S=\frac{\Delta_wu+\Delta_{-w}u}{2},\qquad
 Z=\frac{\Delta_wu-\Delta_{-w}u}{2},
\]
and define the paired negative quantity
\[
 N=\frac12\{[a(w)-A_0\ell(w)]|\Delta_wu|^2
          +[a(-w)-A_0\ell(w)]|\Delta_{-w}u|^2\}.
 \tag{DOP10}
\]
For \(|w|\le1\),
\[
 N\ge\delta(S^2+Z^2),\qquad
 \delta=(a_*-A_0)2^{-m/2}>0.
 \tag{DOP11}
\]
The paired current is exactly
\[
 2c^{\rm e}S+2c^{\rm o}Z-N.
 \tag{DOP12}
\]
In particular the odd coefficient is not falsely paired with a second
difference.

From (DOP4) and the binary covariance identity,
\[
 |c^{\rm o}(o,w)|\le C|w|U(o),\qquad |w|\le1.
 \tag{DOP13}
\]
Young's inequality and (DOP11) give
\[
 2c^{\rm o}Z
 \le \frac{\delta}{2}Z^2+\frac{2}{\delta}|c^{\rm o}|^2
 \le \frac12 N+C|w|^2U(o)^2.
\]
Since \(U^2\le U/4\) and
\(\int_{|w|\le1}|w|^2\nu(dw)<\infty\),
\[
 \boxed{\quad
 \mathcal T^{\le1}\le
 \int P(do)\int_{|w|\le1}
          \{2c^{\rm e}(o,w)S(o,w)-\tfrac12N(o,w)\}\nu(dw)
       +C R.
 \quad}
 \tag{DOP14}
\]
The estimate is uniform in \(B\), including a shrinking ballistic
factor \(B=\tau I_d\). There is no inverse-copy-age factor in the
odd-current payment. The half of the original paired negative square
on the right remains available.

Combining (DOP9),(DOP14) yields
\[
 \boxed{\quad
 \mathcal T\le C R+
 \int P\int_{|w|\le1}\{2c^{\rm e}S-\tfrac12N\}\nu(dw).
 \quad}
 \tag{DOP15}
\]

## 5. Exact remaining use-point

(DOP15) removes two technical debts from a possible scalar projection
of the natural Doob law: the drift-producing odd part and the complete
large-mark action. It does not control the even small-mark covariance.
That covariance obeys only the usual frozen estimate
\(|c^{\rm e}|\le C U\); a generic copy score again gives a critical
inverse-age clock.

To use (DOP7) as a derivative, one must build the actual independent
copy with mark density \(A_0\ell(w)\nu(dw)\), transport its spatial
increments by the ballistic factor, and establish its full positive-floor
chain rule and native faces. In particular, the noise at age \(\tau\)
would have characteristic exponent
\[
 A_0\int_0^\tau dr\int
        [1-\cos(r\,\xi\cdot w)]\ell(w)\nu(dw),
 \tag{DOP16}
\]
rather than the exactly stable exponent in BPS10. A full-stable copy
cannot be substituted merely because the two noises have the same
small-scale order.

This note is independent of a claimed native Girsanov or Hunt-family
construction: it applies once that same-prior tilted row is supplied.
The proposed Doob law and its native fidelity transfer require their
own source and audit. No target conclusion follows from (DOP15) alone.

Provenance: the parent and repository_recovery worker proposed the
natural Doob change of law and constant-rate reset. The present author
derived the global tempered floor and the odd/tail absorption above
while checking whether BPS18 could be reused on that law.

