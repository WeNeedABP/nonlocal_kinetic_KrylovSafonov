# A full-mark conditional score bound and a sublinear coarse copy clock

**OPS29 v1, 18 November 2026.** Auxiliary theorem for the original
common-bit product and FRA's two-oblique stable kernel. No loss of
original receiver marks and no upper bound on a rough-row heat kernel
are needed. This result sharpens the coarse copy-count dependence in
BRC28; it does not settle the signed rectangle comparison.

## 1. A tilted original-mark first variation

Use BRC28 and KPF28's genuine conservative original path population.
Write $p_i=K_h*\mu_i$ for the normalized conditional densities at the
chosen time, $0<h\le1$. Let $a_2=\lambda/4$, $D_b(h)w=(-bhw,w)$.
FRA3.2, FRA3.4 give
$$
 (T-\partial_h)p_i=G_i,\quad
 G_i=L^*_{A_i^w-\lambda/2,D_0}p_i
                 +(\lambda/4)(1-b_1)L_{D_{b_1}(h)}p_i .               \tag{1}
$$
All coefficients in (1) are nonnegative and structurally bounded.
The first is the convolution of the corresponding original marked
measure, with the structural constant subtracted; it remains even
in its original increment. The second is a constant mark row. Use
the true variables in (1), without conditioning on future selection.

Let $r_i=hG_i/p_i$. For the genuine law with density $p_i$,
$$
 \mathbb E_i r_i=0,\qquad r_i\ge-C,\qquad
 \mathbb P_i(r_i>R)\le C(1+R)^{-(1+\sigma)}
 \quad(R\ge0).                                                       \tag{2}
$$
All constants are independent of the conditional source measure and
of $0<b_1<1/2$. The result also holds for a single such generator in
any direction $D_b(h)$, $0\le b\le1$, with an arbitrary bounded
nonnegative increment-even sender multiplier.

## 2. Proof of the tail estimate

Dilate by $S_h=\operatorname{diag}(h^{1+1/\sigma},h^{1/\sigma})$.
The paired Lévy integral gains the factor $h^{-1}$. It suffices to
prove (2) at $h=1$ for the positive kernel $K=K_1$. For $|w|\le1$,
the centered second difference of the translated source kernel is
bounded in absolute value by $C|w|^2K(y-z)$ uniformly in $b$.
Indeed $D_b=(1-b)D_0+bD_1$, where $D_1 w=(-w,w)$ denotes the
fixed second family at the unit scale in this paragraph. SKR's
relative first and second derivatives and its bounded-segment
translation comparison apply. After integration in the source
and in the small marks, this contributes at most $Cp_i$ in
absolute value. The outgoing contribution from $|w|>1$ has the
same bound. Thus the score is bounded below, while its unbounded
positive part can come only from
$$
 M_b(y)=\int_{|w|>1}p_i(y-D_b w)\,\nu(dw).
$$
The true incoming marked density is dominated by the original
upper multiplier times $M_b$. Paired integration and translation
also give $\int G_i=0$. These exchanges hold in $L^1$ by the
small-mark bound and finite outer rate.

The fixed second noise family in $K$ is the sum of a small-jump
component and independent Poisson jumps $(s,w)$ with $0<s<1$,
$|w|>1$, intensity $a_2\,ds\,\nu(dw)$ and increment $D_s w$.
The first-family noise and original source can be retained
independently when forming the output $Y$ in this auxiliary
experiment. This statement concerns the fixed observation noise.
It does not split the original rough-row physical path into
independent motions.

For $|w|>1$, put $I_{b,w}=[0,1]\cap[b-|w|^{-1},b+|w|^{-1}]$.
Its length lies between $|w|^{-1}$ and $2|w|^{-1}$.
For $s$ in this interval, $D_b w-D_s w$ is horizontal with
magnitude at most one. The relative horizontal derivative bound
follows by subtracting the $D_0,D_1$ derivatives in SKR; hence
$p_i(y-D_b w)\le C p_i(y-D_s w)$. In particular
$$
 M_b(y)\le C\int_{|w|>1}\int_0^1 |w|\,
       {\bf1}_{s\in I_{b,w}}\,p_i(y-D_s w)\,ds\,\nu(dw).
$$
The right side is at most $C p_i(y)\,\mathbb E[J_b\mid Y=y]$, where
$$
 J_b=\sum_{\text{actual auxiliary large jumps }(s,w)}
                          |w|\,{\bf1}_{s\in I_{b,w}}.
$$
To verify the formula, multiply by any nonnegative bounded function
of $y$ and integrate. Conditional on the finite Poisson count $n$,
exchangeability identifies the sum of $n$ equal integrals; the
identity $n\,\mathbb P(N=n)=\mathbb E N\,\mathbb P(N=n-1)$ leaves
one fresh $(s,w)$ with its intensity and an independent output with
the original law. The factor $1/a_2$ is included in $C$.

The intensity of summands greater than $R\ge1$ is at most
$C\int_R^\infty r^{-2-\sigma}dr=C'R^{-1-\sigma}$. Conditional on
the finite total large-jump count $n$, a union bound at $R/n$
and the trivial bound for thresholds below one give
$\mathbb P(J_b>R\mid N=n)\le C n^{2+\sigma}R^{-1-\sigma}$.
All count moments are finite. If $\beta=1+\sigma>1$, then
$$
 \mathbb P(\mathbb E[J_b\mid Y]>R)
 \le (2/R)\mathbb E[J_b{\bf1}_{J_b>R/2}]
 \le C R^{-\beta}.
$$
Combining the finite generator components proves (2).

## 3. Summing physical scores conditional on the original bit

With its unchanged priors $\pi_i>0$, take $k$ entire paths independently
conditional on that one initial bit, as in KPF. For their independent
observation outputs write $u_i(Y^k)$ for the posterior of $I=i$,
$\ell=-\log u_I(Y^k)$ and $S_k=\mathbb E\ell$ for the Shannon entropy.
The actual full first variation satisfies
$$
 (\partial_t-\partial_h)S_k
     =h^{-1}\,\mathbb E\!\left[\ell\,\sum_{j=1}^k r_I(Y_j)\right].
                                                                        \tag{3}
$$
The transport drops only after integration over full phase using BRC's
localization. Each original jump belongs to one coordinate. The
Shannon gradient with respect to the unnormalized color density is
$-\log u_i$, and the term with $r_i$ is the full difference of physical
and auxiliary generators in (1). Thus no adverse or favorable oblique
term was dropped to obtain (3). At fixed positive observation floors
its individual normalized pairings are integrable by (2), Hölder and
the posterior exponential moment below; approximation by bounded
gradients and the fixed-floor FRA/BRC transport justification give the
distributional identity with a locally integrable right side.

For $0<z\le1$, (2) implies
$$
 \log\mathbb E_i e^{-zr_i}\le C f_\sigma(z),\qquad
 f_\sigma(z)=
 \begin{cases}
 z^{1+\sigma}&\sigma<1,\\
 z^2\log(e/z)&\sigma=1,\\
 z^2&\sigma>1 .
 \end{cases}                                                        \tag{4}
$$
Indeed subtract the centered linear term in the exponential. On the
bounded negative half-line the Taylor remainder is at most $Cz^2$.
On $0<r_i\le1/z$ use $Cz^2r_i^2$, and on $r_i>1/z$ use $zr_i$.
The weak $(1+\sigma)$ bound in (2) yields the three cases by elementary
tail integration. Conditional independence and the uniformity in $i$
give $\log\mathbb E\exp(-z\sum_j r_I(Y_j))\le Ck f_\sigma(z)$.

Let $Q$ have density $\ell/S_k$ on the original colored experiment,
and put $L=\log(e/S_k)$. Directly from the posterior,
$\mathbb E e^\ell=2$ because both conditional densities are positive.
For $b=2+\log(2/S_k)$ the contribution of $\ell\le2b$ to
$\mathbb E\ell^2$ is at most $2bS_k$; the other contribution is at
most $C(1+b)^2e^{-2b}\le C S_k$ by the exponential tail.
Jensen with measure $Q$ now gives
$D(Q\Vert\mathbb P)\le\log(\mathbb E\ell^2/S_k^2)\le C L$.
The elementary change-of-density exponential inequality (Jensen after
inserting $d\mathbb P/dQ$) yields
$$
 \mathbb E_Q[-\textstyle\sum_j r_I(Y_j)]
       \le [CL+Ck f_\sigma(z)]/z .
$$
The lower bound on each score separately also gives $Ck$. Optimizing
and inserting (3) proves
$$
 (\partial_t-\partial_h)S_k\ge -(C/h)S_k\min(k,\Psi_\sigma(k,L)),
 \quad
 \Psi_\sigma(k,L)=
 \begin{cases}
 k^{1/(1+\sigma)}L^{\sigma/(1+\sigma)} &\sigma<1,\\
 \sqrt{kL\log(e+k/L)} &\sigma=1,\\
 \sqrt{kL} &\sigma>1 .
 \end{cases}                                                        \tag{5}
$$
For $L\le k$ the choices in (4) are $(L/k)^{1/(1+\sigma)}$ for
$\sigma<1$, $\sqrt{L/[k\log(e+k/L)]}$ for $\sigma=1$, and
$\sqrt{L/k}$ otherwise. If $L>k$, use the bounded negative part.
Constants in (2)--(5) do not grow with $k$. On a genuine coarse face
with $S_k\ge c>0$, the loss exponent is sublinear in $k$ uniformly
over all original marks. At order $\sigma=1$ this permits CCG28's
square-root-in-$k$ lower example. That example alone does not decide
whether (5)'s logarithm is necessary for this particular oblique
kernel.

## 4. What remains

The same rectangle as BRC16 can now use the smaller of the nonnegative
debit bounds $CkB_k/h$ and $CS_k\min(k,\Psi_\sigma(k,L))/h$,
retaining **both** physical time edges. This improves the copy dependence
in the regime of nonvanishing entropy. When a one-block signal is strong
enough to make $S_k$ exponentially small in $k$, the second bound allows
the full linear loss. No inequality comparing the integrated loss with
the coarse face and the two time faces has been assumed.

**Sources.** BRC28 v1, blob `ea7e5c9007b96aa5216c747a94e20e286222abe1`,
audit `91800df81c7a70cc0e01a22c98bc671728cacfcf`; SKR28 v2,
`d6d1362764f835a282ded962c6af64925e17fe31`; FRA3.1--3.4,
`2f510031b18ab0f23d485fe1b806a6c45185c454`; KPF28 v1,
`ce168742b3c4957b4f800b1abd6619c019708412`.
