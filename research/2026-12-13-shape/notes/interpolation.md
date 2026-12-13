# Fixed terminal tests cannot interpolate the optimized contrast

Write $\sigma=2s$. This note concerns the terminal version $P$ of
[O, Theorem 1](../../2026-12-13-characterization/proof/overlap.tex).
The full space process starts from $(x,v)=(0,0)$ or $(e_1,0)$ at time
zero, with terminal time $T=2$, drift $\dot X=V$ and jump measure
$$
    (1+\varepsilon b(t,x,v,w))\,|w|^{-d-\sigma}\,dw\,dt.
$$
Use the annular Borel rules of O §2 with $0\le b\le1$ even in $w$ and
the same rule for both starts. For a smooth compactly supported
terminal phase test $0\le g\le1$, define
$$
 D_\sigma(g)=\sup_b
   \left|\mathbb E^b_{0,\sigma}g(X_T,V_T)-
          \mathbb E^b_{1,\sigma}g(X_T,V_T)\right|,\qquad
 D_\sigma^*=\sup_g D_\sigma(g)=1-P.
$$
The last identity follows by regular approximation of measurable
tests and O's density lemma. The supremum for each fixed test is
also unchanged if restricted to O's finite dyadic binary rules,
by the randomization argument in that lemma. Rules at different
orders can be chosen independently.

**Proposition.** Let
$$
   \sigma_\circ=\log_2\left(\frac{\log 3}{\log(3/2)}\right)-1
                =0.43803265\ldots.
$$
For every $d\ge1$ and every $0<\sigma_1<\sigma_\circ<\sigma_3<2$,
at each sufficiently small fixed $\varepsilon>0$ there are common
smooth compactly supported tests $0\le g_N\le1$ such that
$$
   D_{\sigma_i}(g_N)\to D_{\sigma_i}^*>0\quad(i=1,3),
   \qquad
   \sup_{b,\;c\in\{0,1\}}\mathbb E^b_{c,\sigma_\circ}g_N(X_T,V_T)\to0 .
$$
The tests can therefore be simultaneously asymptotically optimal
at both outer orders and asymptotically useless at the middle one.
All three times, both initial points, and the ellipticity bounds are
fixed, including as $N\to\infty$.

This gives an obstruction to passing a prescribed common near-optimal
terminal test through an interpolation argument, even with a new
optimizing rule in the middle. It does **not** disprove connectedness.
The middle order is still free to optimize over different terminal
tests. Also, in this proposition the outer values are strictly below
one by the earlier small-contrast estimates. Thus it leaves open even
a same-test argument specialized to outer gaps tending to one.

## 1. First variation at a high frequency

Project on the first axis and write
$$
 Y_t=X_t^{(1)}+(T-t)V_t^{(1)},\quad
 c_\sigma=\int_{\mathbb R^d}(1-\cos w_1)|w|^{-d-\sigma}\,dw,\quad
 q_n(t)=c_\sigma n^\sigma (T-t)^{1+\sigma}/(1+\sigma).
$$
The deterministic flight preserves $Y$. The base operator on
$e^{iknY_t}$, with $k\ne0$ integral, acts by multiplication by
$q_n'(t)|k|^\sigma$ since a jump adds $(T-t)w_1$. For the extra
operator the multiplier has modulus at most
$\varepsilon |q_n'(t)|\,|k|^\sigma$, by evenness of the row.
Consequently for $t\ge u$,
$$
 \left|\mathbb E\left[e^{iknY_t}\mid\mathcal F_u\right]\right|
 \le e^{-|k|^\sigma(q_n(u)-q_n(t))}+\varepsilon .
 \tag{1}
$$
Indeed the integrating factor for the constant background gives
a time integral of the extra generator bounded by
$\varepsilon(1-e^{-|k|^\sigma(q_n(u)-q_n(t))})$.
Here and below the compensated formula applies directly to bounded
trigonometric tests of the forecast, with integrable paired second
differences near zero and finite intensity in the tail. Equivalently
one can apply the jump formula to the scalar integral giving $Y$.

Put $L=2^\sigma$, $\phi(x)=\cos x+a\cos 2x$ with small $a>0$, and
$F_r(x)=e^{-r}\cos x+a e^{-Lr}\cos 2x$. The background drift of
$F_{q_n(t)}(nY_t)$ cancels exactly. For $t<T$ let
$y=n(T-t)w_1$, and set $M(y)=2(1+\cos y)$.
The instantaneous extra drift, divided by
$\varepsilon|q_n'(t)|$, is bounded above by
$$
 H_r(x)=e^{-r}\int_{\mathbb R}
       [-\cos x-a e^{-(L-1)r} M(y)\cos 2x]_+\,\rho_\sigma(dy),
 \quad r=q_n(t),\quad x=nY_{t-},
$$
where $\rho_\sigma$ is the probability proportional to
$(1-\cos y)|y|^{-1-\sigma}dy$. This follows by integrating out the
transverse coordinates and using
$1-\cos(2y)=M(y)(1-\cos y)$. Before maximization the normalized
extra drift has absolute value at most $(1+4a)e^{-r}$. Choosing
$b=1$ on the positive part of this bracket and $b=0$ elsewhere
realizes $H$ up to annular truncation. The choice is even and Borel.

For the Haar average $\bar H_r$ on the circle, (1) implies
$$
  \left|\mathbb E[H_{q_n(t)}(nY_t)\mid\mathcal F_u]-\bar H_{q_n(t)}\right|
 \le C e^{-q_n(t)}(e^{-q_n(u)+q_n(t)}+\varepsilon).
$$
Indeed $H_r$ is Lipschitz with uniform constant $C e^{-r}$, so
the sum of the absolute values of its nonconstant Fourier
coefficients is at most $C e^{-r}$ by Cauchy–Schwarz with
$\sum_{k\ne0} k^{-2}<\infty$ and Parseval on its derivative.
For $u<v<T$, $Q=q_n(u)$ and $q=q_n(v)$, integration gives
$$
 \mathbb E[F_q(nY_v)\mid\mathcal F_u]
 \le\varepsilon B_\sigma(a)+
    C\left((1+Q)e^{-Q}+\varepsilon^2\right),\qquad
 B_\sigma(a)=\int_0^\infty\bar H_r\,dr .
 \tag{2}
$$
The same estimate holds from below with the error subtracted
and the further error $C\varepsilon q+\delta$ if the maximizing
sign rule is used on that interval, truncated at sufficiently
small and large radii depending on $n,\sigma,\delta>0$. Indeed
outside an annulus the absolute paired increment is bounded by
$C\min(n^2T^2 |w|^2,1)$, integrable against the base mark density.
Thus the integrated truncation error is uniformly as small as desired.
If $b=0$ on the interval the absolute conditional mean is simply
at most $(1+a)e^{-Q}$.

The circle mean of $[-\cos x-z\cos2x]_+$ equals
$1/\pi+z^2/(2\pi)+O(|z|^3)$ at zero. Indeed the two simple
roots vary smoothly there, the first derivative vanishes by
integration of $-\cos2x$ over the negative half of $\cos x$,
and the second derivative is the sum of
$\cos^2(2x)/|\sin x|$ at the two boundary points divided by
$2\pi$. Consequently
$$
 B_\sigma(a)=\frac1\pi+\frac{a^2}{2\pi}
 \left(1+\frac{3^\sigma}{2^{1+\sigma}-1}\right)+O(a^3).
 \tag{3}
$$
For the coefficient, integration in $r$ gives $1/(2L-1)$.
The second moment of $M$ under $\rho_\sigma$ is
$-1+2\cdot 2^\sigma+3^\sigma$, by
$$
 (1-\cos y)M(y)^2=2+\cos y-2\cos(2y)-\cos(3y).
$$
The coefficient in parentheses in (3) has its strict minimum
at $\sigma_\circ$. The sign of the derivative is that of
$2^{1+\sigma}\log(3/2)-\log3$.

## 2. Repeating the test in disjoint late intervals

Fix $a$ so small that
$$
 \Delta=\min(B_{\sigma_1}(a),B_{\sigma_3}(a))-B_{\sigma_\circ}(a)>0 .
$$
Take $\varepsilon>0$ small enough that the $C\varepsilon^2$
errors in (2) are at most $\varepsilon\Delta/16$.
Write $m=\varepsilon B_{\sigma_\circ}(a)$ and
$\eta=\varepsilon\Delta$.

For any fixed $0<\tau<T$ choose $2N$ deterministic disjoint
consecutive intervals $[u_j,v_j]$ in $[T-\tau,T)$ and increasing
positive integer frequencies $n_j$. For each of the three orders
make $Q_j=q_{n_j}(u_j)$ so large that all initial terms and
exponential errors in (2) are at most $\eta/16$,
and $q_j=q_{n_j}(v_j)$ so small that
$C\varepsilon q_j\le\eta/16$ and $q_j\le N^{-4}$.
Indeed first set $u_1=T-\tau$, then choose $n_j$ large and
$v_j<T$ close to $T$, taking $u_{j+1}=v_j$. Use truncation
errors at most $\eta/16$ in the sign rule. All finitely many
controls have a common annulus after enlargement.

Split the indices into two groups $I_1,I_3$ of $N$ each. In
group $I_i$ form
$$
 S_i(x)=\frac1N\sum_{j\in I_i}\phi(n_j x),\qquad
 A_i(x)=\chi(S_i(x)),
$$
where $\chi$ is a smooth $[0,1]$-valued function zero below
$m+\eta/3$ and one above $m+2\eta/3$.
At the middle order every individual conditional mean of
$F_{q_j}(n_jY_{v_j})$ is at most $m+\eta/4$, under every rule.
At order $\sigma_i$ use its truncated sign rule in group $I_i$
and the constant background in the other group. In its own
group each conditional mean is at least $m+3\eta/4$.
In the other each is at most $\eta/16$. These estimates hold
for either start regardless of the rule before $T-\tau$.
The average deviation from the conditional means within a group
is $O(N^{-1/2})$ in $L^2$ by orthogonality of bounded martingale
differences.

One can replace each sample by $\phi(n_jY_T)$ with $O(N^{-2})$
error in $L^2$. In fact for $k=1,2$,
$$
 \mathbb E|e^{ikn_jY_T}-e^{ikn_jY_{v_j}}|^2
 \le 2(1+\varepsilon)|k|^\sigma q_j
$$
by conditioning at $v_j$ and integrating the generator for the
real part relative to the starting phase. Also
$\|F_{q_j}-\phi\|_\infty\le C q_j$.
Chebyshev's inequality thus gives the following conclusions
uniformly over the earlier rules and both starts.

* At $\sigma_\circ$, under every continuation,
  $\mathbb E(A_1+A_3)(X_T^{(1)})=o_N(1)$.
* At $\sigma_i$, under the indicated continuation,
  $\mathbb E(1-A_i+A_{4-i})(X_T^{(1)})=o_N(1)$.

## 3. Inserting the outer near optimizers

Take arbitrary $\alpha>0$ and choose smooth compact phase masks
$0\le f_1,f_3\le1$ and annular rules at the two outer orders
with contrast at least $D_{\sigma_i}^*-\alpha$ for each.
Keep those rules up to $T-\tau$. Choosing $\tau$ sufficiently
small, replacing either continuation by any other changes
the contrast evaluated on $f_i$ by at most $\alpha$.
Indeed the generator and transport derivative of this fixed
smooth compact mask are bounded by a constant independent of
the rule. The two values at time $T$ for one start can each be
compared to the identical value at $T-\tau$ with error $O_{f_i}(\tau)$.

Use the intervals in §2, and set
$$
 g(x,v)=A_1(x^{(1)})f_1(x,v)
       +(1-A_1(x^{(1)}))A_3(x^{(1)})f_3(x,v).
$$
This function is smooth, compactly supported and between zero
and one. It is dominated by $A_1+A_3$, and
$|g-f_i|\le 1-A_i+A_{4-i}$. The conclusions of §2 imply
$D_{\sigma_i}(g)\ge D_{\sigma_i}^*-2\alpha-o_N(1)$
while the expectation is $o_N(1)$ uniformly at the middle order.
Take a diagonal sequence with $\alpha\downarrow0$.
The outer optima are positive already under the constant rule,
since the two laws are translates by a nonzero spatial vector.
This proves the proposition.

The same argument works with position-only terminal tests and
the corresponding optimum. It uses a single terminal time.
Its last-interval modifications do not control an average over
a fixed positive length window. A three-order estimate that
reoptimizes the terminal data in the middle, or works directly
with time-position occupation, remains an open route.
