# QHC30 — Exact receiving conjugate for a convex quadratic-exponential height weight

**18 November 2026, version 1.** Exact scalar and paired native calculations for the proposed super-Gaussian height weight. The full receiving inequality is proved. A zero-height-curvature paired calibration shows the new negative score defect is real. No native/copy closure is claimed.

Sources: CRF30 6155d58c3a40212084c9c2c6780911535a878a0e, audit aa49e690e3cf0c40871af6c882a7f2f2c32254be; RHC30 5542ec3c38c7dcca88b003870e9fe1609bdf55b1. The proposal and the need to keep the genuine material/native ledger were supplied by the root agent.

## 1. Weight and exact convexity threshold

Assume the ACTUAL shifted height has a deterministic lower bound \(h\ge0\). Fix
\[
 \Phi(h)=e^{-Q(h)},\qquad
 Q(h)=a h+b h^2,\qquad
 a={1\over c\alpha},\quad
 b={1\over L^2\alpha^2}>0 .
 \tag{1}
\]
Put
\[
 \zeta(h)=Q'(h)=a+2bh,\qquad \zeta'=2b.
\]
Then
\[
 \Phi'=-\zeta\Phi,\qquad
 \Phi''=(\zeta^2-2b)\Phi .
\]
Thus \(\Phi\) is convex decreasing on \([0,\infty)\) if
\(L\ge\sqrt2\,c\). Below we use the strict inequality
\[
 L>\sqrt2\,c,
 \tag{2}
\]
so the scalar inverse formulas are nondegenerate even at zero height.

If a source-free actual height satisfies \(dH=dM-dK\), the favorable first-order clock coefficient for this loss is
\(-\Phi'(H)=\zeta(H)\Phi(H)\).
The following calculations retain the true height tangent associated with that derivative.

## 2. Exact one-mark receiving minimization

Fix a sending height \(h\ge0\), a log receiving/output multiplier \(A\in\mathbb R\), and a TRUE admissible receiving height \(y\ge0\). The normalized native cost is
\[
 \mathfrak c_h(A,y)
 =e^A{\Phi(y)\over\Phi(h)}-1+\zeta(h)(y-h).
 \tag{3}
\]
It is convex in \(y\). Define
\[
 J(y)=Q(y)-\log\zeta(y),\qquad
 J'(y)={\zeta(y)^2-2b\over\zeta(y)}>0,
\]
and
\[
 A_*(h)=J(0)-J(h)
       =-Q(h)+\log{\zeta(h)\over a}\le0.
 \tag{4}
\]
The exact minimizer is
\[
 y_A=
 \begin{cases}
 0,& A\le A_*(h),\\
 J^{-1}(J(h)+A),& A>A_*(h).
 \end{cases}
\]
Therefore
\[
\boxed{
 f_h(A):=\inf_{y\ge0}\mathfrak c_h(A,y)
 =
 \begin{cases}
 e^{A+Q(h)}-1-\zeta(h)h,&A\le A_*(h),\\
 {\zeta(h)\over\zeta(y_A)}-1+\zeta(h)(y_A-h),
            &A>A_*(h).
 \end{cases}}
 \tag{5}
\]
The two branches and their first derivatives match at the threshold.

On the interior branch,
\[
 f_h'(A)={\zeta(h)\over\zeta(y_A)},\qquad
 f_h''(A)=-f_h'(A)\,k(y_A),\qquad
 k(y)={2b\over\zeta(y)^2-2b}>0.
 \tag{6}
\]
For an interior sender \(h>0\), this gives the local expansion
\[
 f_h(A)=A-\frac12k(h)A^2+O_h(A^3).
 \tag{7}
\]
The exponential weight \(b=0\) had a linear interior conjugate. The quadratic height exponent introduces a genuine negative score curvature.

The lower-height boundary remains important:
\[
 f_h(A)\ge-1-\zeta(h)h
 \quad\hbox{for all }A.
 \tag{8}
\]
As \(A\to-\infty\), the cost approaches that finite limit. As
\(A\to+\infty\), it grows like
\(\zeta(h)\sqrt{A/b}\), up to lower-order terms. The interior concavity in (6) therefore must not be extended through the boundary branch as a global concavity claim.

## 3. Complete true-receiver convex-root bound

For a root exponent \(q>1\),
\[
 (\Phi^{1/q})''
 ={1\over q^2}\Phi^{1/q}(\zeta^2-2bq).
\]
It is nonnegative on the ACTUAL receiver domain \([0,\infty)\) whenever
\[
 1<q\le q_{\max}:={a^2\over2b}={L^2\over2c^2}.
 \tag{9}
\]
CRF applies on this convex domain without requiring a negative-height receiver. With \(R=e^A\), it gives, for every true \(y\ge0\),
\[
\boxed{\quad
 R\Phi(y)-\Phi(h)-\Phi'(h)(y-h)
 \ge(q-1)\Phi(h)\left[1-R^{-1/(q-1)}\right].
 \quad}                                                     \tag{10}
\]
All original marks and receiving heights are retained.

A direct proof is short. Convexity of \(F=\Phi^{1/q}\) gives
\(F(y)-F(h)\ge F'(h)(y-h)\). If \(x=F(y)/F(h)\), the normalized left side is at least
\(Rx^q-1-q(x-1)\). Its minimum over \(x\ge0\) is
\((q-1)(1-R^{-1/(q-1)})\).

At the largest allowed root, put
\[
 k_0={1\over q_{\max}-1}
       ={2c^2\over L^2-2c^2}.
\]
Then the exact scalar conjugate satisfies the global bound
\[
 f_h(A)\ge {1-e^{-k_0A}\over k_0}.
 \tag{11}
\]
This is a genuine full-receiver Fenchel bound, but it is an inverse-POWER kernel estimate. A uniform all-mark estimate for its inverse kernel, its actual seed dependence, and the kinetic copy remain additional obligations. Small \(k_0\) alone does not supply them.

## 4. A true paired negative score cost with ZERO original height curvature

Fix an interior sending height \(h>0\), and set
\[
 k=k(h)={2b\over\zeta(h)^2-2b}.
\]
Choose a small nonzero log-dual increment \(A\), and choose the actual receivers
\[
 y_\pm=h\pm d,\qquad
 d={\zeta(h)\over\zeta(h)^2-2b}\,A .
 \tag{12}
\]
Take \(A\) small enough that \(|d|<h\). The actual second height difference is EXACTLY zero:
\[
 y_++y_--2h=0.
\]
Thus every original curvature-clock contribution proportional to
\(|\delta^2h|\) vanishes for this pair.

Let the paired dual logs be \(A\) and \(-A\), and let the common even row value be \(q_{\rm row}>0\). The height tangents cancel. The exact paired native cost is
\[
\begin{split}
 {q_{\rm row}\over2}
  [\mathfrak c_h(A,h+d)+\mathfrak c_h(-A,h-d)]
 &=q_{\rm row}
       [e^{-bd^2}\cosh(A-\zeta(h)d)-1]\\
 &=q_{\rm row}
   \left[
       e^{-\frac12 k(1+k)A^2}\cosh(kA)-1
   \right].
\end{split}                                                    \tag{13}
\]
Using \(\cosh t\le e^{t^2/2}\),
\[
 \boxed{\quad
 \hbox{paired native cost}
 \le q_{\rm row}(e^{-kA^2/2}-1)<0
 \quad(A\ne0).
 \quad}                                                     \tag{14}
\]
In particular it is
\(-q_{\rm row}kA^2/2+O(A^4)\).

The pair can be realized by an affine height on a small physical mark ball and an affine log-dual profile there. It is a local finite-pair calibration. Extending the field outside that ball while keeping every full stable tail is a separate question; no full-target or full-mark counterexample is inferred from (14).

What (14) DOES prove is that the negative quadratic score term is not merely an artifact of independently minimizing the two receiving heights. It persists with a genuine zero-curvature height pair and hence cannot be absorbed by the original paired height-curvature clock alone.

## 5. Exact relation to the log-weight variable

Let
\[
 u=\log[\Phi(y)/\Phi(h)]
   =-\zeta(h)(y-h)-b(y-h)^2.
\]
Then (3) can also be written exactly as
\[
 \mathfrak c_h(A,y)
 =e^{A+u}-1-u-b(y-h)^2 .
 \tag{15}
\]
The last term is the difference between the TRUE height tangent and the tangent of the logarithmic weight. It must not be silently removed by applying the exponential-height HVP/RHC ledger to \(u\).

For \(A=0\), convexity of \(\Phi\) keeps (3) nonnegative. For a varying observation/decision multiplier, the extra quadratic term is precisely the new coupling issue exposed in (13).

In dimensionless sending height \(s=h/\alpha\),
\[
 k(h)=
 {2/L^2\over(1/c+2s/L^2)^2-2/L^2}
 \le {2c^2\over L^2-2c^2}.
\]
It can be made structurally small by \(L/c\) large, but it does not vanish with alpha at fixed parameters.

## 6. Consequence for the proposed fine-decay route

The bounded quadratic-exponential weight has useful features: it is convex on the true nonnegative-height domain, has arbitrarily high fixed convex roots when \(L/c\) is large, and its own-height bad population decays faster than every fixed power of age.

The price is explicit. Its native receiving conjugate is not linear in the dual log multiplier. Therefore the exponential range/semiconvex clock cannot be imported unchanged. One must control the additional score-dependent defect, or retain a sufficient genuine positive native reserve against it and against the actual Gaussian copy.

Equations (5), (10), and (13) provide the exact scalar interface for that task. They do not prove a fixed full native-minus-copy clock, and the observation-kernel tail/seed dependence is still required.
