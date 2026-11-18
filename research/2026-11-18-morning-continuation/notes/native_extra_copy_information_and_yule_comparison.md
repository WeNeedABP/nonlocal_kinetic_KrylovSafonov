# An extra original copy pays Brier loss at separated one-block scales

**ECI29 v1.** This is a same-law hierarchy for BRC28. The parameter
counts physical paths conditional on one immutable initial bit. The
result concerns the number of copies at a fixed observation width,
whereas AIG26 tests two different observation widths.

At fixed $(t,h)$ let $p_i$ be the normalized one-block conditional
output densities of KPF28, with the original nonzero prior masses.
Let $d(t,h)=\|p_0-p_1\|_{\rm TV}$ in the probability convention.
For $j\ge1$ set $S_j=H(I\mid Y^j)$ and $B_j=\mathbb E[u(1-u)]$,
$u=\mathbb P(I=1\mid Y^j)$. The same original conditional path is
copied independently only after conditioning on that single bit.
The entropy chain rule and probability Pinsker give
$$
 S_j-S_{j+1}=I(I;Y_{j+1}\mid Y^j)\ge 2d(t,h)^2 B_j.                \tag{1}
$$
Indeed the next observation has density $(1-u)p_0+up_1$. Its total
variation distances from $p_0,p_1$ are $u d$ and $(1-u)d$,
respectively. The conditional divergence to the mixture is therefore
at least $2[(1-u)u^2+u(1-u)^2]d^2$. Average at the unmodified prior.
A classifier with both conditional errors at most $e$ implies
$d\ge1-2e$. Thus KPF gives $d\ge d_*>0$ on each sufficiently fine
declared strip, uniformly in its original approximation convention.
No positive $d_*$ is assumed on an arbitrary coarse strip.

By BRC28, on such a strip,
$$
 (\partial_t-\partial_h)S_j
      \ge \frac{Cj}{2d_*^2 h}(S_{j+1}-S_j).                          \tag{2}
$$
Both physical time edges of the original rectangle remain in place.
For $1\le j\le N$ summing (2) with weights $1/j$ telescopes the
right side to $(C/2d_*^2h)(S_{N+1}-S_1)$. In particular the
coefficient in the resulting entropy debit does not grow with $N$.
There is a matching limitation on this same separated strip.
Writing $A=\int\sqrt{p_0p_1}$, Cauchy--Schwarz gives
$d\le\sqrt{1-A^2}$. The Bayes error after $j$ copies is at most
$\sqrt{\pi_0\pi_1}A^j$ by the pointwise geometric-mean bound.
Fano's elementary binary inequality gives
$S_j\le C_{d_*}(1+j)(1-d_*^2)^{j/2}$ for $d_*<1$.
Consequently $\sum_{j\le N}S_j/j$ is bounded uniformly in $N$ on
that strip. For $d_*=1$ the two laws are already disjoint and the
conditional entropies vanish. A large harmonic coarse-face gain
cannot be inferred on the strip where (2) has this fixed coefficient.

A scalar consequence keeps the actual copy-number cost explicit.
Along a positive-floor characteristic ending at $(t_1,h_0)$ from
$(t_0,H)$ with $t_1-t_0=H-h_0$, write $a=C/(2d_*^2)$ and assume
the lower bound on $d$ throughout. Then
$$
 S_j(t_1,h_0)\ge
 \sum_{n=j}^\infty \binom{n-1}{j-1}q^j(1-q)^{n-j} S_n(t_0,H),
 \qquad q=(h_0/H)^a.                                                \tag{3}
$$
To verify the direction, set logarithmic clock
$\tau=a\log[H/(H-t+t_0)]$; the system becomes
$S_j'\ge j(S_{j+1}-S_j)$. First truncate at $N$ with zero
cemetery value and solve by its positive, finite upper-triangular
matrix exponential. The comparison holds because $S_{N+1}\ge0$.
Its entries are the pure-birth probabilities on states $n\le N$,
equal to $\binom{n-1}{j-1}e^{-j\tau}(1-e^{-\tau})^{n-j}$ by direct
substitution into the forward equations, with the omitted mass at
the cemetery. Increase $N$ and use nonnegativity. Distributional
characteristics and individual interior endpoints follow by the
positive-floor continuity argument of NPR29. When used for
prelimits requiring classical errors, establish each finite truncation
at its predeclared family before taking the count limit; no k-uniform
KPF fine-face error is used in (3).

The expected copy count on the right is $j/q$. Thus a statement that
keeps a fixed positive lower bound for every coarse $S_n$ up to that
count would be additional evidence. KPF's coarse positivity is for a
fixed finite count, and (1) itself shows the distinction in the
separated regime. Neither (2) nor (3) proves the target.

**Inputs.** BRC28 `ea7e5c9007b96aa5216c747a94e20e286222abe1`;
KPF28 `ce168742b3c4957b4f800b1abd6619c019708412`;
NPR29 `9889d57a85e475c02d8b62979a72dc1c8681baa8`.
