# Independent review of QHC30

**18 November 2026. Reviewer: /root/repository_identity.**
Reviewed source: `891b775225ae9baefb3890fc871068566fa76a0b`,
`notes/forecast_quadratic_exponential_height_receiving_conjugate.md`.

**Verdict: NO_GAP_FOUND in the scalar full-receiver bound and the stated local paired calibration.** The source does not claim a complete native/copy estimate or a full-mark counterexample.

## 1. True domain and scalar minimization

With \(Q(h)=ah+bh^2\), \(\zeta=a+2bh\),
\[
 \Phi''=(\zeta^2-2b)\Phi.
\]
The strict assumption \(a^2>2b\), equivalent to \(L>\sqrt2\,c\), makes the actual decreasing weight convex on the entire receiver domain \([0,\infty)\).

For the exact height tangent,
\[
 c_h(A,y)=e^{A+Q(h)-Q(y)}-1+\zeta(h)(y-h),
\]
the derivative is
\(\zeta(h)-e^{A+Q(h)-Q(y)}\zeta(y)\).
Its zero is equivalent to
\[
 J(y)=J(h)+A,\qquad J(y)=Q(y)-\log\zeta(y).
\]
Since \(J'=(\zeta^2-2b)/\zeta>0\), the unique interior solution exists precisely above \(A_*(h)=J(0)-J(h)\); below it the minimum is the genuine receiver boundary \(y=0\). Thus (5) is exact, including its boundary branch.

At the branch junction both the values and first derivatives agree. On the interior branch,
\(f_h'=\zeta(h)/\zeta(y_A)\) and
\(f_h''=-f_h'2b/(\zeta(y_A)^2-2b)\).
This proves the negative quadratic expansion at every \(h>0\). It does not imply global concavity through the lower-height boundary. The finite lower bound \(-1-\zeta(h)h\) and the square-root large-positive-\(A\) growth have the stated signs.

## 2. Convex-root Fenchel inequality

For \(1<q\le a^2/(2b)\),
\[
 (\Phi^{1/q})''=q^{-2}\Phi^{1/q}(\zeta^2-2bq)\ge0
\]
on the ACTUAL domain. Convexity at sender \(h\) gives
\(F'(h)(y-h)/F(h)\le x-1\), where \(x=F(y)/F(h)\).
Hence the normalized true native expression is bounded below by
\(R x^q-1-q(x-1)\).
The minimum over \(x\ge0\) is exactly
\((q-1)(1-R^{-1/(q-1)})\).
This verifies (10), with no negative or fabricated receiving height.

At \(q=q_{\max}\), the coefficient \(k_0=1/(q_{\max}-1)\) gives (11). Its inverse-power dependence on the kernel ratio remains real; the source correctly leaves the full stable integral and actual seed dependence unpaid.

## 3. Exact zero-height-curvature pair

For
\[
 d=\frac{\zeta}{\zeta^2-2b}A,\qquad y_\pm=h\pm d,
\]
small nonzero \(A\) ensures both receivers are admissible. The true paired second height difference is zero. Direct evaluation gives
\[
 \frac{q_{\rm row}}2[c_h(A,h+d)+c_h(-A,h-d)]
       =q_{\rm row}[e^{-bd^2}\cosh(A-\zeta d)-1].
\]
Writing \(k=2b/(\zeta^2-2b)\), one has
\(\zeta d=(1+k)A\) and
\(bd^2=k(1+k)A^2/2\).
The standard elementary inequality \(\cosh t\le e^{t^2/2}\) gives the strict negative upper bound
\(q_{\rm row}(e^{-kA^2/2}-1)\).
The local expansion is \(-q_{\rm row}kA^2/2+O(A^4)\).

The pair is compatible with affine height and affine dual-log increments on a small mark ball. It proves that the negative defect survives paired receivers even when the original local height curvature vanishes. It does NOT control the extension of that pair through all other stable marks. The source retains this distinction.

## 4. Height tangent versus log-weight tangent

The identity
\[
 \log[\Phi(y)/\Phi(h)]
       =-\zeta(h)(y-h)-b(y-h)^2
\]
gives exactly
\[
 c_h(A,y)=e^{A+u}-1-u-b(y-h)^2.
\]
The last quadratic term cannot be removed by importing the exponential-height ledger. At \(A=0\), the true cost remains nonnegative by convexity; variable observation multipliers are the source of the new coupling defect.

The dimensionless \(k(h)\) and its maximum at \(h=0\) are correct. Its smallness is structural at fixed \(L/c\), not an alpha-vanishing error. The qualitative faster-than-power bad-height decay does not, by itself, pay this native defect or prove a fixed full native-minus-copy clock.
