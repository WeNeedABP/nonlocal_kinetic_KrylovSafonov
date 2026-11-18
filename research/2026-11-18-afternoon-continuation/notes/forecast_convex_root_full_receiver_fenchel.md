# CRF30 — A whole-loss convex-root Fenchel lemma with true receivers

**18 November 2026, version 1.** Exact algebra and a convex-kink passage. This resolves the low-order-component warning in TPG30; it does not resolve the full native frozen-Fisher comparison.

Inputs: FNH30 `dea844896c405a7027642b6d49dd67c5190eb1f7`; TPG30 v1 `8c71fd220d143c1c69d4d6821e0a279fa8c14284`. The \(L^q\)-norm proof below extends identity's independently derived square-root proof. Root and identity independently checked the extension before this note was frozen.

## 1. General scalar lemma

Let \(q>1\), and suppose a nonnegative loss \(L\) has a globally convex nonnegative root \(f=L^{1/q}\). At a sending height \(h\), choose any subgradient \(\xi\in\partial f(h)\), put \(A=f(h)\), and use the corresponding loss subgradient
\[
 \ell=qA^{q-1}\xi\in\partial L(h).
\]
At the TRUE receiving height \(h'\), let \(A'=f(h')\). Convexity gives
\[
 D_f(h,h'):=A'-A-\xi(h'-h)\ge0.                            \tag{1}
\]
For any two positive observation densities \(G,G'\), define
\[
 {\cal R}_{q}(G,G';A,A')
 =G'(A')^q-qG A^{q-1}A'
       +(q-1)G^{q/(q-1)}(G')^{-1/(q-1)}A^q .
\]
This is nonnegative by the exact scalar minimum over \(A'\ge0\).
There is an exact identity
\[
\begin{split}
 G'L(h')-GL(h)-G\ell(h'-h)
 &= {\cal R}_{q}(G,G';A,A')\\
 &\quad+qG A^{q-1}D_f(h,h')\\
 &\quad+(q-1)GL(h)
       \left[1-\left({G\over G'}\right)^{1/(q-1)}\right].
\end{split}                                               \tag{2}
\]
All terms are defined when \(A=0\); then the two terms involving \(A^{q-1}\) vanish and the identity reduces to \(G'L(h')\ge0\).

In particular,
\[
 \boxed{\quad
 G'L(h')-GL(h)-G\ell(h'-h)
 \ge(q-1)GL(h)
       \left[1-\left({G\over G'}\right)^{1/(q-1)}\right].
 \quad}                                                   \tag{3}
\]
The proof does not replace \(h'\), condition the native law, or require that \(L\) itself be a single power hinge. Both nonnegative receiving remainders in (2) may be retained.

For a loss parameter \(b\), this lemma is uniform in \(b\) whenever the same exponent \(q\) gives convexity of \(L_b^{1/q}\). Consequently an output-selected decision can be held fixed while (2) is applied to every actual mark.

## 2. The entire TPG loss has a high-order convex root

Recall
\[
 L_b(h)=(1-h)_+^r[(b+h_-)^m-h_-^m],
 \quad m\ge3,\quad r\ge2.
\]
For every real exponent
\[
 1\le q\le\min(r,m-1),                                    \tag{4}
\]
the function \(L_b^{1/q}\) is globally convex and decreasing.

For \(u=-h\ge0\), the exact integral identity
\[
 (b+u)^m-u^m=m\int_0^b(u+s)^{m-1}\,ds
\]
gives
\[
 L_b(-u)^{1/q}
 =\left\|m^{1/q}(1+u)^{r/q}
                    (u+s)^{(m-1)/q}\right\|_{L^q(0,b)}.
 \tag{5}
\]
For each \(s\), both exponents in the positive product are at least one. Each factor is increasing and convex, so their product is increasing and convex. Pointwise convexity followed by Minkowski proves convexity of the norm in (5). It is increasing in \(u\), hence decreasing in \(h\).

For \(0\le h\le1\), the root is
\[
 b^{m/q}(1-h)^{r/q},
\]
which is convex decreasing. At \(h=0\), the derivative on the negative side is
\[
 -{r\over q}b^{m/q}-{m\over q}b^{m/q-1},
\]
while the derivative on the positive side is
\(-{r\over q}b^{m/q}\). The jump is upward. At \(h=1\), the derivative matches zero if \(r/q>1\), and jumps upward to zero if \(r/q=1\). Thus the pieces fit to a globally convex function.

In particular, if \(r\ge m-1\), choose
\[
 q=m-1.
\]
The full receiving lemma then has inverse-kernel exponent
\[
 {1\over q-1}={1\over m-2}.                               \tag{6}
\]
The order-one coefficient in the positive-polynomial expansion of \(L_b\) does NOT invalidate (6). Applying a high-power estimate to that coefficient in isolation would be wrong; applying (2) to the WHOLE loss is valid.

## 3. Classical approximation and the actual kink convention

The scalar identity (2) is already exact at a kink, for every chosen root subgradient. A native semimartingale calculation must use one consistent predictable subgradient in its tangent and its compensator. Convex Itô--Meyer adds a nonnegative curvature term when needed; that term is not an adverse error.

A concrete smooth approximation is available without losing the literal gray zero. Choose a nonnegative smooth kernel supported in \((0,\epsilon)\) and define the right-shifted root average
\[
 f_\epsilon(h)=\int_0^\epsilon f(h+s)\eta_\epsilon(s)\,ds,
 \qquad L_\epsilon=f_\epsilon^q.
\]
Then \(f_\epsilon\) is smooth, convex, nonnegative, and decreasing,
\(0\le f_\epsilon\le f\), and
\[
 f_\epsilon(h)=0\quad\hbox{for every }h\ge1.
\]
It converges locally uniformly to \(f\); derivatives converge to the corresponding one-sided derivatives away from the finitely many junctions. Formula (2) holds for each approximation with the SAME exponent \(q\). On a fixed classical stage and a finite annulus/phase localization, all terms can first be computed classically. In the convex limit, retain the nonnegative remainders and any nonnegative curvature measure. The inverse term is bounded by its original loss factor on every region where that inverse kernel has the declared integrability.

This approximation is only a justification of the convex-root receiving calculation. It is not permission to identify the smoothed root profiles with TPG's exact positive-polynomial profiles, or to exchange the native classical, box, and alpha limits. If the original TPG loss is used in the frozen EXF step, its native tangent must be obtained by the consistent convex limit just described, or directly by the convex chain rule.

At a gray receiver the original and right-shifted approximating losses are both exactly zero. Actual nonzero receivers at all other true exits remain present.

## 4. What this supplies to the native current

For an actual scaled folded height \(h_t\) with a nonpositive residual drift beyond its native increasing clock, a decreasing convex loss gives a nonnegative clock contribution. Applying (2) at every real jump retains the complete physical mark and gives two nonnegative receiving remainders plus the single stated inverse-kernel term. The same law and the same output decision are used throughout.

This is precisely the algebra needed to invoke a full-mark kernel estimate with exponent (6), if its tail and transport hypotheses have independently been checked. It removes an algebraic obstruction; it does not make the inverse term itself a small-\(p\) clock.

The remaining main obligation is to compare the complete joint native current with EXF's retained frozen Gaussian Fisher current, or otherwise retain enough of the nonnegative remainders in (2) to pay the actual kinetic covariance dilation. Discarding both positive remainders and quoting only an unsigned inverse-kernel upper bound does not provide that comparison.
