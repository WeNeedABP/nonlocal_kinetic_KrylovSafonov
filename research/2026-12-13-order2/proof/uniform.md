# Equally spaced attempts and a quantitative bound in dimension one

This modification of [the recovery proof](recovery.tex) (A) gives an
absolute $C<\infty$ such that
$$
    \log R_c(1,s)\le C\,s^{-4}\log(2/s),\qquad 0<s\le 10/19.
$$
Here $R_c$ is the critical ellipticity ratio in
[the threshold theorem](../../2026-12-13-thresholds/proof/thresholds.tex).
The proof gives whole-space examples and the same upper bound in every
higher dimension. There the [separate estimate](growth.md) is stronger
at low orders. No optimality of either exponent is asserted.

Use A with fixed $P=1/(2s)\ge0.95$. Set $U=P+2$. Retain
$\ell,\gamma,\chi,a,q,T,T_1$ of A. Replace its parameters by
$$
\begin{gathered}
 M=\lceil1000U\rceil,\quad L=M+100,\quad
 D=4U(L+10),\quad z=1/(25D),\quad k=(1+z)/T,\\
 B=\lceil10^6 U(M+20)\rceil,\quad F=100 L,\quad
 \lambda=b^{-10^7 U},\quad
 z'=\frac{z}{1+1/(2M)},\qquad \eta=(z-z')/20.
\end{gathered}
$$
Here $D$ denotes the cutoff for lengths, distinct from the velocity
offset in A. Use the integer $b=\lceil\exp(A_* U^3\log U)\rceil$
with a sufficiently large absolute $A_*$. We keep the three
inequalities in A §1, including $k(3T/4-P-0.04)>0.20$.
In fact $1-k(2P+0.001)\ge0.0003/U$.

## Replacement for the long strings in A §5

Use $2m$ windows as in A §2 but take the second half of each
of the $2m$ equal subintervals of the slot. Thus each length
and each intervening gap is at least $b^{-L}\tau_i/(4m)$ at
level $i$. The clocks, potential times, signs and schedule are
as in A. The independent age estimates in A (5) apply verbatim.
Preserve A's erasures at $i$ and $i+m_i+1$ when $m_i>M$.

For $M<m_i\le D$ take
$$
                  g=\lfloor M/(2U)\rfloor
$$
and keep all levels $j=i+l$, $1\le l\le g$. If the most recent
time defining the age is a marker there has been no jump in
the cell. Otherwise the cell start has age at most
$4b^{-m_i}\tau_i+b^{-L}\tau_i$. This is less than
$b^{-3}\tau_j/2$ on the entire kept band. By separation the
whole source slot is after the latest slot at $j$. The list
subtracts $(0,w)$ where $w$ rounds the net of all actual jumps
in the source cell up to observation. The ignored position
error is at most
$$
 6m(4b^{-m_i}+b^{-L})\ell_i
              \le b^{-a-0.02g-4}\ell_{i+g},
$$
since $(P+1.02)g\le M/2$ and $M/2>a+6$.

For $m_i>D$ take $g=\lfloor m_i/U\rfloor$ and keep the band
$\lceil g/4\rceil\le l\le g$. Here $g\ge4(L+10)$.
If the latest time is a potential ring, every earlier window's first ring
is at least $b^{-L}\tau_i/(4m)>H\tau_j$ older. The latest
time itself has age at most $4b^{-m_i}\tau_i$, placing it
after the latest slot at any tested $j$ by A (6), since
$m_i\ge Ug>g+M+3$. Subtract $(0,w)$ with $w$ rounding this
one jump if used, or zero otherwise, also using zero for a
latest marker. The position error is at most
$$
            12 b^{-m_i}\ell_i\le b^{-a-0.02g-4}\ell_{i+g},
$$
as $(U-P-1.02)g=0.98g>a+5$.

In each case erase the remainder of $(i,i+m_i]$. Use the
same velocity mesh and price $Pg+a+0.04g+6$ as in A §5.
Offer each distinct band just once. The excess weight in the
list sum per source is at most $2\sum_{g\ge500} b^{-0.02g}$,
and the error sum over sources at a fixed level still uses
$g\ge j-i$. The charge bound in A §5, times $k$ less $m_i$,
is at most $z m_i+7-0.20g$. In the first range this is negative
since $zD=0.04$ and $g\ge500$. In the second range it is at
most $-0.1m_i/U$. Thus after extracting the same $b^{z'n}$
from the full intervals, the age sum in A §7 is bounded by
$$
     b^{z'n}\left[C(\log b)
       \left(1+D+\sum_{p>D} b^{-0.1p/U}\right)\right]^n .
$$

## Absolute constants

The following checks justify the dependence on $U$ in choosing
$b$. Here $C,c$ are absolute and can change from line to line.
All fixed polynomials in $U,\log b$ times a fixed strictly
negative power of $b$ are uniformly small for large $A_*$.

* In A §3 there are $O(1)$ pulse types and the normalized
  recovery cost per initialization stays $C(\log b)^2$.
  The initial count $D_0$ is now at most $C U\log b$.
  For a line array, the expected cap-square bound follows by
  splitting the geometric sum at $a\log_2 b$, with absolute
  constant and jitter absorbed by $F=100L$. In the conditional
  moment of the refinement count the multiplier
  $C(e-1)p_0\log b$ can still be bounded by $1/2$. The line
  run mean is at most $C b^{-0.0005}$. Thus A's block estimate
  gives $\log\mathbb E e^{vW}\le C v U(\log b)^3$ for
  $0\le v\le c/(\log b)^2$. The geometric coefficient sums
  are uniform since $2P-1\ge0.9$. At $u=C_1\log b$ in the
  normalized martingale estimate choose $C_1=30/\eta=O(U^3)$.
  The largest block coefficient times $u^2$ is at most
  $C u^2 b^{-0.106}$, and the log moment cost per selected cell
  from pulses at most $C u^2 U(\log b)^3 b^{-0.001}$.
  The background bound uses $1/(2-\sigma)\le 2$.
  Hence the same exceptional probability follows. The control
  of the forecasts uses only absolute geometric constants,
  $K\le2b^\gamma$, the margins $q-a=0.001$, $\chi=0.0005$,
  and $m(b^{-L}+b^{-F})=o(b^{-q})$ uniformly.
* In A §6 take $C_0=4(P+10)$. The fixed-mesh estimate is
  uniform by the displayed mesh widths there. The mean count
  per bin and length is at most $C U\lambda H b^{2-r}$ from
  integrating the density. For $r\le B$, $z r<11000$.
  For $r>B$, $kD_r\le(1-0.0001/U)r$, since the additive
  charge $k(T(M+8)+C_0)$ is below $2(M+20)$.
  Thus the logarithmic moment per bin is at most
  $C U\lambda H b^2(B b^{11000}+\sum_{r>B}b^{-0.0001r/U})$,
  uniformly small.
* In A §7 the signs, flags, initial cells and separation all cost
  bounded factors per level by the same strict exponents, and
  the test and list factors are absolute. Since
  $z-z'=z/(2M+1)\ge c/U^3$, the log of their product with
  the age factor per level (excluding $b^{z'}$) is at most
  $C+\log((1+D)\log b)$, below
  $(z-z')(\log b)/2$ for large absolute $A_*$.
  The time and small disturbance omissions use at most
  $2\eta(1+z)$ in the exponent per level, apart from
  $O(1/n)$. We still have an error $o(b^{-n})$ at each
  fixed $P$.

Finally the instantaneous extra rate at a level is at most
$C m(\log b)b^{j+L}$. The density per jump is at most
$C b^F/r_j$ and vanishes beyond $3r_j$. Summing gives an
excess multiplier at most $C m(\log b)b^{L+F}$, since the
geometric ratio is $b^{1+P}$ and $3^{1+\sigma}$ is bounded.
The large background costs $2P\lambda<1/8$. Apply A §8 at
fixed $P$. The logarithm of the required contrast is at most
$C U\log b\le C U^4\log U$, which gives the stated bound.
