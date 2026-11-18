# VHP30 — Three-slot shifted powers: exact envelope and a sharp first-moment barrier

**Version 1, 18 November 2026.** This note assesses the proposed growing-power replacement of the raw geometric-risk variational formula. The variational identities, ordinary-source bound, pure-color negative-height baseline, and a sharp static first-moment obstruction are proved. No retained-Fisher theorem or complete native jump comparison is asserted for the modified risk.

The proposal is from /root. The calculations and countertest here are by /root/communication. The native height, whenever used dynamically, is CPB's FOLDED height, including its true receivers; a raw own-height substitution at an opposite receiver is not allowed.

## 1. The three-slot variational formula

Fix \(0<p<1/2\), \(a=1-2p\), and write
\[
 R_p(P_0,P_1)=P^aP_0^pP_1^p,\qquad P=P_0+P_1.
\]
Weighted arithmetic-geometric mean gives the exact representation
\[
 R_p(P_0,P_1)=
 \inf_{\substack{c_*,c_0,c_1>0\\c_*^a c_0^p c_1^p=1}}
 [a c_*P+p c_0P_0+p c_1P_1].
 \tag{1}
\]
At positive masses, the unique minimizing coefficients are
\(c_*=R_p/P\), \(c_i=R_p/P_i\).

Let \(\mu_i\) be finite measures of native height \(H\), with masses \(P_i\). These can be the actual conditional input measures at one observation output. Put \(r_j=c_j^{1/m}\), so the coefficient constraint is
\[
 r_*^a r_0^p r_1^p=1.
 \tag{2}
\]
The fully shifted proposed risk is
\[
 {\cal V}_{m,g}(\mu_0,\mu_1)=
 \inf_{(2)}
 \left\{
 a\sum_i\int(r_*-H/g)_+^m\,d\mu_i
 +p\sum_i\int(r_i-H/g)_+^m\,d\mu_i
 \right\}.
 \tag{3}
\]
The alternative leaving the star slot fixed is
\[
 {\cal V}^{\,*}_{m,g}=
 \inf_{(2)}
 \left\{
 a r_*^m P+
 p\sum_i\int(r_i-H/g)_+^m\,d\mu_i
 \right\}.
 \tag{4}
\]
Both are nonnegative, concave, and degree one in the two input measures, as infima of nonnegative linear functionals. They agree with \(R_p\) when every height is zero.

These are not bounded decision intervals. The constraint permits coefficients tending to zero or infinity. Boundary infima must therefore be retained rather than replaced by an assumed interior optimizer.

## 2. Interior KKT and an ordinary source bound

For (3), set \(P_*=P_0+P_1\), and use \(\mu_*=\mu_0+\mu_1\). At every interior optimizer,
\[
 r_j\int(r_j-H/g)_+^{m-1}\,d\mu_j=\lambda,
 \qquad j=*,0,1,
 \tag{5}
\]
with the same \(\lambda\). This follows by differentiating in
\(\log c_j\) and dividing by its constraint weight \(a,p,p\).
No factor \(m\) is missing: \(d(r_j-H/g)^m/d\log c_j
=r_j(r_j-H/g)^{m-1}\).

Let \(\ell\) be the held minimizing loss. Its aggregate negative height derivative obeys
\[
 \begin{split}
 \int -\partial_H\ell\,d\mu
 &=\frac m g\sum_{j=*,0,1}\beta_j
       \int(r_j-H/g)_+^{m-1}\,d\mu_j\\
 &\le \frac m g\,{\cal V}_{m,g}^{\,1-1/m}\,P^{1/m},
 \qquad(\beta_*,\beta_0,\beta_1)=(a,p,p).
 \end{split}                                                \tag{6}
\]
Indeed weighted Hölder applies on the disjoint union of the three slots, and
\(\sum_j\beta_jP_j=(1-p)P\le P\).
The analogous estimate holds for (4), omitting the star contribution to the derivative.

After integration over observation output, another Hölder inequality gives
\[
 \int dy\int-\partial_H\ell\,d\mu_y
 \le\frac m g E^{1-1/m}M^{1/m},
 \tag{7}
\]
where \(E\) is the total optimized risk and \(M\) the total original mass.
Thus the original ordinary source \(e_jdt\), uniformly bounded in the native semimartingale, costs at most \(e_j\) times (7). With
\[
 g=\alpha A,\qquad m/A\longrightarrow c>0,\qquad e_j=O(\alpha^2)
 \tag{8}
\]
after the fixed-\(\alpha\) classical limit, this is \(O(c\alpha)\) on uniformly bounded-risk populations.

This is an ORDINARY source estimate. It is not an estimate of the same coefficient on a native curvature measure or at a true stopping receiver. Those measures need their own exact comparison.

## 3. The pure-color negative-height baseline is exponentially small

Suppose only color 0 is present. In (2), let \(r_*,r_0\downarrow0\) and \(r_1\uparrow\infty\) along the constraint. Then
\[
 {\cal V}_{m,g}\le(1-p)\int((-H)_+/g)^m\,d\mu_0,
 \qquad
 {\cal V}^{\,*}_{m,g}\le p\int((-H)_+/g)^m\,d\mu_0 .
 \tag{9}
\]
This is an upper bound sufficient for a pure-color fine face; no finite minimizing coefficient is asserted.

If the genuine raw negative overshoot has
\[
 \mathbb E O_*^m\le(C\alpha m)^m,
\]
the integrated bound is
\[
 \boxed{\quad (Cm/A)^m. \quad}                               \tag{10}
\]
For \(m\sim cA\) and \(Cc<1\), this is
\[
 \exp\{-cA\log(1/(Cc))+o(A)\}.
 \tag{11}
\]
The exact \(m\)-dependence of the raw moment is retained.

Restoring bad input/noise mass to a pure-color population is a separate issue: the unused coefficient in (9) tends to infinity. One cannot price bad inputs by that boundary decision without a finite coefficient choice and its full receiving loss.

## 4. Exact exponential-weight limit of the proposal

The large-power risk has a useful explicit limit. Fix positive finite masses \(P_i\), fixed nonnegative numbers \(h_i\), and let every input of color \(i\) have height
\[
 H_i/g=h_i/m.
 \tag{12}
\]
Write \(x_j=\log c_j=m\log r_j\); the constraint is
\(a x_*+p x_0+p x_1=0\).
For every bounded \(x_j\),
\[
 (e^{x_j/m}-h_i/m)_+^m\longrightarrow e^{x_j-h_i}
 \tag{13}
\]
uniformly on compact \(x\)-sets.

The minimizing \(x\)-vectors remain in a fixed compact set. To see this, evaluating at \(x=0\) gives a uniform finite upper bound. For any \(x_j\ge0\), its positive-mass slot has cost at least
\[
 C_j(e^{x_j/m}-h_{\max}/m)^m
 \ge C_j e^{x_j}(1-h_{\max}/m)^m
 \ge c_j e^{x_j}
\]
for all sufficiently large \(m\). Thus all \(x_j\) are bounded above; the weighted zero-sum constraint bounds them below. This also proves existence of an interior minimizer for all sufficiently large \(m\) in this finite positive-data setting. Consequently uniform convergence on the compact set permits passage of the infimum.

Let \(A_i=P_i e^{-h_i}\). The exact limits are
\[
 \boxed{\quad
 {\cal V}_{m,g}\longrightarrow R_p(A_0,A_1),
 \quad}                                                     \tag{14}
\]
and
\[
 \boxed{\quad
 {\cal V}^{\,*}_{m,g}\longrightarrow
 P^a(P_0e^{-h_0})^p(P_1e^{-h_1})^p.
 \quad}                                                     \tag{15}
\]
Thus the growing-power shift acts, in this regime, as exponential height weighting of the input populations. The small raw exponent \(p\) is retained, but conditional rare-color sensitivity is retained as well.

## 5. A first-moment height budget alone incurs the c-to-the-p scale

Take \(0<c<1\), \(0<p<1/2\), and set
\[
 \varepsilon=cp<1/2,\quad
 P_0=1-\varepsilon,\quad P_1=\varepsilon,\quad
 H_0=0,\quad H_1=\frac{\alpha}{cp}.
 \tag{16}
\]
These data satisfy the native-sized first-moment bound
\[
 P_0H_0+P_1H_1=\alpha,
 \tag{17}
\]
and have no negative overshoot.
Let \(g=\alpha A\), \(m/A\to c\). For large \(A\), \(H_1<g\), and
\[
 mH_1/g\longrightarrow1/p.
\]
Apply (14)--(15) with \(h_0=0,h_1=1/p\). Relative to the raw zero-height risk
\(R_p(P_0,P_1)=(1-\varepsilon)^p\varepsilon^p\), the limiting ratios are
\[
 \frac{{\cal V}_{m,g}}{R_p(P_0,P_1)}
 \longrightarrow
 e^{-1}[1-\varepsilon+\varepsilon e^{-1/p}]^a
 \le e^{-1},
 \tag{18}
\]
\[
 \frac{{\cal V}^{\,*}_{m,g}}{R_p(P_0,P_1)}
 \longrightarrow e^{-1}.
 \tag{19}
\]
Therefore either proposal can lose at least a fixed positive multiple of
\[
 (cp)^p                                                        \tag{20}
\]
under the height budget (17). For fixed \(p<1\), this is not \(O(c)\) as \(c\downarrow0\). For small \(p\), it is close to order one unless \(c\) is exponentially small in \(1/p\).

This is a STATIC countertest to an estimate inferred solely from the ordinary height first moment. It is not a target counterexample or a construction of the full native sharp field. Any improvement must use an additional conditional-height, field-geometric, or signed-current property that excludes or pays these rare-output configurations.

The scale is natural. In the limit (14), the total removed weighted mass is at most
\[
 \sum_iP_i(1-e^{-cH_i/\alpha})
 \le c\,\mathbb EH/\alpha\le c.
\]
Raw-power risk has a \(p\)-Hölder small-mass modulus, giving an upper control of order \(c^p\). Example (16) realizes that order up to its explicit \(p^p\) factor. It is not merely a loose use of Hölder.

## 6. Parameter and dynamic consequences

The pure-color baseline (11) can be exponentially small in \(A\). The ordinary source (7) can be small with \(m/A\sim c\). These are valid favorable features of the proposal.

They do not justify an \(O(c)\) height/native-work perturbation estimate. If one tries to make the worst-case loss (20) uniformly tiny as \(p\downarrow0\), one needs \(\log(1/c)\) of order at least \(1/p\). Then
\(c\log(1/(Cc))\) is far smaller than \(p\), so the baseline exponent (11) cannot automatically dominate a fixed multiple of the DFG age exponent \(pA\). This is a real asymptotic tradeoff for an argument using only those budgets, not a proof that every field-dependent modification fails.

Further obligations remain:

1. Prove an actual retained-Fisher frozen current for (3) or (4), with all coefficient dependence and any additive baseline error explicit. Equality with raw risk only at \(H=0\) does not supply it.
2. Price the optimized height derivatives on the true native curvature measure, rather than only on \(e_jdt\).
3. Keep full stopping receivers, including native folded opposite-color values, and choose finite decisions on bad fine inputs.
4. If stronger conditional native information is used to improve (20), state and prove that information on the original law.

The original unrestricted Hölder problem is not resolved by these static identities.
