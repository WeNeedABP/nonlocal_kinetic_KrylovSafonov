# Positive two-copy transport gives the linear small-order sector

**PPD39, v1, 11 December 2026.** This note removes the logarithmic loss from
KOC39 version 1 (`kinetic_occupation_compactness.md`, Git blob
`468ce0fb22a01da028b84de90ea0b6638959d55a`). Use precisely its setup, with
the weakened requirement
$$
  0<\sigma\le1/2,\qquad L=\sigma/\theta\le c_d.
$$
The same occupation and compactness conclusions follow. Hence BFO39 v1
(`broad_flight_original_holder.md`, Git blob
`c7537e36a06818053277ed0b7b95f4f158860832`) gives the exact target in all
dimensions for $0<\sigma\le c_d\lambda/\Lambda$, after decreasing $c_d$.
This is a restricted parameter theorem. It does not resolve all orders.

## 1. A positive transport comparison for whole velocity boxes

Use KOC39 §§1–2, $a=A r^p$, $p=1+\sigma$, $0<r\le1$, $b=2^j r$, $j\ge0$,
$h=r^\sigma$, $A$ a large fixed dimensional number. Extend $E$, $F$
in KOC39 to every positive radius. Write
$$
 S(r)=\sum_{k\ge0}2^{-k\sigma} E(A r^p,2^k r).
$$
The first conclusion there, KOC39 (3), reads
$$
                  F(r)\le C_*+C_d L S(r).                        \tag{P1}
$$
A star permits any fixed-tuple dependence. The input to (P1) is small
$L$, unrelated to a logarithm. We estimate $S$ by transporting the
**positive kernel on two independent copies** before any frequency
split. This allows discarding the full large-mark loss. The gain then
comes with its actual mark width in the unsheared velocity Fourier
variable.

Let $Y,W$ denote the position and velocity differences of the copies.
For $t>h$ and $0\le l\le h$ apply the time-dependent jump formula from
$t-l$ to $t$ to
$$
 K_{s,a,b}(Y,W)=G_{a,b}(Y+sW,W),\qquad s=t-u
$$
at physical clock $u$. The transport derivative is exactly zero.
The expectation at the starting time is the expectation of $K_{l,a,b}$.
The terminal expectation is $e_t(a,b)$. These tests have bounded derivatives
and transport derivative at each fixed set of widths, so localization or
the direct finite-variation formula suffices. The two contributions from
the jump laws are estimated identically by evenness.

* On $|w|\le r$, use the paired Hessian bound $C_d r^{-2}K_{s,2a,2b}$,
  since $s r/a\le1$ and $r/b\le1$, including all intervening shifts.
  The integrated cost is at most $C_d L r^{-\sigma}K_{s,2a,2b}$.
* On $R<|w|\le2R$, $R=2^k r$, $k\ge0$, discard the nonpositive
  subtraction at the sender. Majorize the remaining row by
  $C_d L R^{-\sigma}G_R(w)$, using a centered Gaussian of width $R$.
  Thus the gain is at most $C_d L R^{-\sigma}$ times
  $(K_{s,a,b}*_{W}G_R)(Y,W)$.

These inequalities hold at fixed senders, even when their rows depend
on their entire pasts. Average the formula over $l$ uniform in $[0,h]$.
The resulting right side contains the uniform average of the first term
and, using positivity, at most $h$ times the uniform averages of each
jump upper bound above. In each average the argument is $(Y_{t-s},W_{t-s})$.
No signed loss is discarded *after* Fourier restriction.

Integrate in $t$ with the weight $t^{2N}$. For $t\le 2r^{\sigma/2}$
bound the original terminal energy by $C_d r^{-d(p+1)}$, giving $C_*$
after integration with $N$ as in KOC39. For larger $t$ and sufficiently
small $r$, $t^{2N}\le 2(t-s)^{2N}$ throughout the averaging interval.
Hence after time translation one can integrate the upper bounds on the
whole $[0,1]$ with the usual weight and a factor two. Larger $r$ lie in
a bounded-away-from-zero range where the terminal estimate suffices.

## 2. Fourier estimates for these positive upper bounds

Each averaged expectation, before the coefficients just specified, is
bounded by a dimensional multiple of
$$
 \int_0^1 u^{2N}\!\int |\widehat\mu_u(\xi,\eta)|^2
 \fint_0^h e^{-c(a^2|\xi|^2+b^2|\eta-s\xi|^2+R^2|\eta|^2)}
                          ds\,d\xi d\eta\,du.                   \tag{P2}
$$
Set $R=0$ for the homogeneous and inner-mark terms. The Fourier formula
uses independence at the **same** clock $u$ after the upper bounds
have removed dependence on the actual rows. The sign of the shear is
irrelevant.

Take $\beta=2^{-j/2}$, $r'=r2^{j/(2p)}$, so $a'=A(r')^p=a/\beta$.
For $|\xi|\le\beta/a$, $s|\xi|\le\beta/(Ar)\le1/r'$ and $b\ge r'$.
Thus (P2) in this region is bounded by
$C_d E(a',\max(r',R))$. Indeed keep a Gaussian of width $c' r'$ in
$\eta$ using the displayed translation bound, and one of width $c'a'$
in $\xi$ by the restriction. Fixed width changes cost only dimensional
factors, by physical-space Gaussian comparison or KOC39 (2).

For $|\xi|>\beta/a$ reserve half the exponent in the first two
terms. Since $r|\eta|\le b|\eta-s\xi|+a|\xi|$, that half gives
a product Gaussian with widths $c'a,c'r$. The remaining shear
average is at most
$$
 \frac{C}{h b|\xi|}\le C A 2^{-j/2}
$$
by integration of a one-dimensional Gaussian. The $R$ term remains.
This part of (P2) is bounded by $C_d 2^{-j/2}E(a,\max(r,R))$.

The homogeneous and inner terms together therefore cost
$C_d(1+L)(F(r')+2^{-j/2}F(r))$. For $k\le j$ the $R$ factors may be
ignored, giving at most $C_d L(j+1)$ times the same sum of $F$'s.
For $k>j$ one uses
$$
 \sum_{k>j} 2^{-k\sigma} E(a',2^k r)\le S(r').
$$
Indeed compare with the indices $k-\lceil j/(2p)\rceil\ge0$ using
monotonicity in width. In the high part the analogous sum is bounded
by $S(r)$. Combining gives
$$
 E(a,2^j r)\le C_*+
 C_d(1+L(j+1))[F(r')+2^{-j/2}F(r)]
 + C_d L[S(r')+2^{-j/2}S(r)].                                  \tag{P3}
$$
The star is independent of $j$.

## 3. Absorption and projection

Fix $\delta=1/4$, $0<r_0\le1$, and write $M_F,M_S$ for the suprema
of $r^\delta F(r),r^\delta S(r)$ on $[r_0,\infty)$. Both are finite
by the trivial Gaussian bounds. For $r\ge1$ they are bounded by $C_*$
independently of $r_0$. Multiply (P3) by $2^{-j\sigma}r^\delta$
and sum. Since $p\le3/2$, both $2^{-j/2}$ and
$(r/r')^\delta=2^{-j\delta/(2p)}$ are summable even with factor $j+1$,
uniformly in the stated range. The additive star may use the full
geometric sum depending on $\sigma$. Consequently
$$
 M_S\le C_*+C_d(1+L)M_F+C_d L M_S,
 \qquad M_F\le C_*+C_d L M_S,
$$
where the second inequality follows from (P1). A sufficiently small
dimensional bound on $L$ absorbs these terms. Let $r_0\downarrow0$.
This proves KOC39 (7) with the desired sector.

For the final projection, KOC39 (4) and (5) still hold with their
fixed-tuple constants, independently of any logarithmic absorption.
The only use there is (5) with $b=r^{1/4}$, $\beta=1/2$ and (7) on
the right. The decay $C_*r^{1/2}$ on dyadic spatial frequency shells,
strong compactness, and all of BFO39 then follow verbatim. No gain
in (P3) relies on an unsmoothed phase density.

**Self-check.** The width $R$ in (P2) multiplies $\eta$, not
$\eta-s\xi$, since an added jump is made *before* the remaining
flight. Bounding its shifted pointwise density by a Gaussian is
legitimate only on the positive test. The additive term $C_*$ in
(P3) is paid by the fixed-parameter geometric series, while every
term multiplying an unknown supremum is summed with a uniform decay.
