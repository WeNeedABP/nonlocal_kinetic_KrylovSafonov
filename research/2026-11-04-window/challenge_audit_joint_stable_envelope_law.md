# Independent audit of the joint stable-envelope actual law

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `core_joint_stable_envelope_actual_law.md` (JSE), frozen blob
`e63712914b06e38720522aef1134762d1bae7f0c`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** The source does
not claim a common component for its unrestricted infinite-small-mark
feedback laws. Its fixed-core debit is essential and is retained.

## 1. Exact contact geometry

For the penalty
\(A|x-y-t(c-v)|^2+B|c-v|^2\), moving the output by
\((t,x)\mapsto(t+h,x+hc)\) and the input by \(y\mapsto y+hv\)
leaves both quadratic terms unchanged. Shifting output \(c\) and input
\(v\) by the same mark also leaves them unchanged. These two explicit
competitors prove the transport inequality and the nonnegative paired
receiving gap. They preserve the actual physical identity \(X'=C\).

Varying only the input velocity gives
\(\delta_w^2F\le2(B+At^2)|w|^2\); varying output velocity gives the
corresponding semiconvex lower bound for \(\delta_w^2G\). The global
maximum bounds the input second difference above by \(2D\). All these
statements hold at every active input; no unique maximizer is assumed.

## 2. Row algebra and the fixed-core correction

With \(l=\lambda/2\), \(u=\Lambda+\lambda/2\), choosing the larger
row on positive input second differences and the smaller row on negative
ones gives
\((a-k)f\ge l|f|\) for all original \(k\in[\lambda,\Lambda]\).
Together with \(g-f\ge0\), this pays both \(|f|\) and the receiving
gap on the same actual generator.

For the constant inner row \(a_0\in[l,u]\), subtracting the two desired
work terms from \(a_0g-kf\) gives

\[
(a_0-l)g-kf\quad(f\ge0),\qquad
(a_0-l)g+(k-2l)|f|\quad(f<0).
\]

The first expression is bounded below by a constant times
\(- (A+B)|w|^2\), using \(g\ge f\) and the input upper bound. The
second has the same lower bound by semiconvexity of \(G\), since
\(k-2l\ge0\). Integrating gives exactly the stated
\(C(A+B)r^{2-\sigma}\) correction. In particular the inner FULL work
is retained; it is not silently omitted or transferred from another law.

## 3. Finite actual construction and true exits

At fixed alpha and fixed output localization, all active inputs lie in
a common compact. Taking a larger classical input compact with the
prescribed finite receiving margin makes the finite envelope continuous,
attained, and measurably selectable. The finite annular proposal process
has exact free transport \(X'=C\); its feedback changes only an acceptance
probability. Thus no nonunique feedback ODE is inserted.

The finite free-flight competitor is valid because the active inputs
remain inside the classical compact. Ordinary compensation treats the
finite jump increments. In particular an exit jump keeps its literal
postjump envelope value: the shifted input receiver is still in the
chosen larger compact. The original Borel exterior enters only through
the positive maximum-gap tail bound. The essential-source repair uses a
continuous finite-radius Pucci expression and the same tail bound.

The initial output is the original phase anchor, so its zero-penalty
input competitor yields \(D(0)=O(\alpha)\), independently of \(A,B\).
The stopped maximum increment is also \(O(\alpha)\). The resulting
nonnegative work ledger and the tail Gronwall estimate are consistent.

## 4. Limits and remaining scope

Stable upper bounds give uniform stopped moments and tightness. Retaining
the active input occupation and the relaxed mark control is necessary:
the output kernel need not be a pointwise function of the output phase.
The uniform small-jump second-moment bound excludes an unrecorded
continuous covariance or symmetric drift. On each fixed receiving
annulus, the limiting field, envelope, and active graph are continuous
on the retained compact. Lower semicontinuity and nonnegativity then
pass the two work clocks before increasing the cutoffs.

The conclusions are consequently actual-law height, full-curvature,
receiving-gap, and input/output-displacement estimates. The actual
limiting kernel still permits arbitrary predictable feedback at
infinitely many small marks. Neither finite-clock density results nor a
common-component theorem for a constant inner row apply to it without
their own additional argument. JSE records this limitation and the
fixed-core price accurately. The exact repository target remains open.
