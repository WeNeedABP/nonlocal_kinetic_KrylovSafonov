# SC-CRF30-A1 — Independent review of the whole-loss convex-root receiving identity

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Source reviewed: CRF30 v1, GitHub blob `6155d58c3a40212084c9c2c6780911535a878a0e`, intended path `research/2026-11-18-afternoon-continuation/notes/forecast_convex_root_full_receiver_fenchel.md`.

**Result: NO_GAP_FOUND in the stated scalar, convex-root, and localized convex-limit claims.** The source correctly leaves the complete native Fisher/covariance comparison open.

## 1. The exact identity includes both receiving remainders

Write \(f=L^{1/q}\), \(A=f(h)\), \(A'=f(h')\), and choose \(\xi\in\partial f(h)\). Convexity gives
\[
D_f=A'-A-\xi(h'-h)\ge0,
\qquad \ell=qA^{q-1}\xi\in\partial L(h).
\]
The scalar minimum of
\[
G'x^q-qGA^{q-1}x+(q-1)G^{q/(q-1)}(G')^{-1/(q-1)}A^q
\]
over \(x\ge0\) is zero, attained at
\(x=A(G/G')^{1/(q-1)}\). Thus the first reserve in CRF (2) is nonnegative for every actual \(A'\).

Expanding the two reserves and the inverse term gives exactly
\[
G'L(h')-GL(h)-G\ell(h'-h).
\]
The terms in \(A'\) cancel; the two inverse powers cancel; the remaining sending coefficient is \(-q+(q-1)=-1\). This checks the sign and normalization of the material tangent. At \(A=0\), \(q>1\) makes the tangent vanish and leaves precisely the nonnegative receiving loss. No receiver is replaced by the scalar minimizer.

Holding an output-dependent current decision fixed while applying this identity is legitimate. It is the same loss and actual receiving height at each original mark.

## 2. The high convex root applies to the whole TPG loss

For
\[
L_b(h)=(1-h)_+^r[(b+h_-)^m-h_-^m],
\]
let \(1\le q\le\min(r,m-1)\). On \(h=-u\le0\),
\[
L_b(-u)^{1/q}
=\left\|m^{1/q}(1+u)^{r/q}(u+s)^{(m-1)/q}
\right\|_{L^q(0,b)}.
\]
For each \(s\), the two factors are nonnegative, increasing, and convex. Their product is convex because its second distributional derivative consists of nonnegative terms (or by the elementary convex product inequality). Its pointwise convexity and Minkowski imply convexity of the norm. This also works at \(q=1\).

On \(0\le h\le1\), the root is \(b^{m/q}(1-h)^{r/q}\). Its derivative at zero on the negative side is
\[
-\frac rq b^{m/q}-\frac mq b^{m/q-1},
\]
and on the positive side is \(-\frac rq b^{m/q}\), an upward jump. At one, the derivative either matches zero or jumps upward to zero. The global root is therefore convex and nonincreasing.

For integer \(m\ge3\) and \(r\ge m-1\), the choice \(q=m-1>1\) yields the exact inverse-kernel exponent \(1/(m-2)\). A first-power coefficient in the expansion in \(b\) does not refute this whole-function statement. Treating that coefficient alone as a high-order hinge would still be incorrect.

## 3. Kinks, approximation, and the scope of passage

The right-shifted convolution
\[
f_\epsilon(h)=\int_0^\epsilon f(h+s)\eta_\epsilon(s)\,ds
\]
is smooth, convex, nonnegative, nonincreasing, at most \(f\), and identically zero on \(h\ge1\). The root converges locally uniformly and chooses consistent one-sided derivatives at a junction. The loss \(f_\epsilon^q\) is at least \(C^2\), which suffices for the classical calculation; for the intended integer \(q=m-1\), it is smooth outright. For general \(q>1\), the only possible issue is the zero set, and the usual nonnegative-function estimate \(|f_\epsilon'|^2\le C f_\epsilon\) on a compact set shows that the second derivative of its \(q\)-th power extends continuously by zero.

On each declared finite annulus and phase localization, all operations can be made classical. The retained receiving remainders and any convex curvature term have nonnegative sign. A full-mark or native unboxing passage still requires exactly the integrability and fixed-alpha limits identified in the source. The source does not claim that root smoothing preserves the polynomial decision profiles used by EXF.

For a native decomposition \(dH=dM-dK+e\,dt\), a nonincreasing loss has nonnegative contribution from \(-dK\) and from \(e\le0\). The tangent and compensator must use the same predictable derivative convention. An original nonzero receiving loss at a nongray exit remains present.

## 4. What is and is not resolved

CRF supplies a genuine whole-loss receiving inequality, with two available positive remainders and a tail exponent compatible with a sufficiently large fixed \(m\). It resolves TPG's particular low-degree-component concern.

It does not by itself preserve EXF's frozen observation Fisher term after the height changes simultaneously with the phase. High convex-root order alone is insufficient to infer such a comparison: for example, exponential tapers have convex roots of all orders, while the separately audited SCF30 unequal-slope calibration can cancel frozen local Gaussian Fisher production. Any complete native proof must use additional structure of this loss, the actual field and clock, or a proved integrated comparison. No unrestricted Hölder conclusion is asserted here.
