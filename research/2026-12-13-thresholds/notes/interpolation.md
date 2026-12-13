# Why a pointwise interpolation fails

A connected nonempty failure set for every ratio at a fixed dimension
would be equivalent to quasiconvexity in $s$ of the critical ratio
$R_c(d,s)$ in [the main paper](../proof/thresholds.tex), §5. Here is
one constraint on attempts to prove this by interpolating its formula (3).

Fix any $d\ge1$, $1\le R<\infty$ and
$0<\sigma_1<\sigma_2<\sigma_3<2$. Write $E_{\sigma,R}(\phi;z)$
for the pointwise least absolute source, the inner maximum in (3)
with $s=\sigma/2$. At one fixed sender $z=(3/4,0,0)$ there are
smooth, compactly velocity-supported data independent of $(t,x)$,
bounded in absolute value by one, with

$$
 E_{\sigma_1,R}(\phi;z)=E_{\sigma_3,R}(\phi;z)=0,\qquad
 E_{\sigma_2,R}(\phi;z)\longrightarrow\infty .
$$

Indeed take a smooth nonzero radial bump $0\le g\le1$ supported
in $1<|v|<2$. For $L>2$ put $X_i=L^{\sigma_i}$ and choose

$$
 b=\frac1{X_1+X_3},\qquad c=\frac{X_1 X_3}{X_1+X_3},
 \qquad M=\max(1,b,c).
$$

For $r>0$ let

$$
 \phi(v)=\frac{g(v/r)-b\,g(Lv/r)-c\,g(v/(Lr))}{M}.
$$

The supports are disjoint. At the sender the normalized positive
and negative parts of the paired integral are

$$
 A_+=\frac{r^{-\sigma}}{M}
       \int g(w)|w|^{-d-\sigma}\,dw,\qquad
 A_-=(b L^\sigma+c L^{-\sigma})A_+ .
$$

At either extreme order the parenthesis equals one, so even the
constant multiplier one has zero residual there. At $\sigma_2$
the parenthesis is at most
$L^{\sigma_2-\sigma_3}+L^{\sigma_1-\sigma_2}$, hence below $1/(2R)$
for a sufficiently large fixed $L$. The lower extremal is at least
$A_+/2$ and the transport derivative vanishes. Sending $r$ to zero
proves the claim. We may keep the entire support inside $B_1$.
The same divergence with endpoint residuals tending to zero holds
for the rational polynomial tests of §2, by approximating each
fixed example with arbitrarily small errors through two derivatives,
then rescaling by a rational factor close to one to preserve the bound.

This refutes interpolation using only the two endpoint residuals
**at the same sender**, even with a bounded-data error term. It
does not control the supremum of either endpoint residual over other
senders. The compactly supported example has large residuals there.
It supplies no counterexample to quasiconvexity of $R_c$. A next
test is to use the full family of neighboring sender inequalities
to bound how these sign changes can persist across a phase region.
