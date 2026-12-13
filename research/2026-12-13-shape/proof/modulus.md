# A uniform constant as the exponent goes to zero

Applications of [B, Lemma 2](rate.tex) and
[O, §§1–3](../../2026-12-13-characterization/proof/overlap.tex).
Use $b=2s$, $p=1+b$ and $P$ for terminal phase common mass
minimized over all annular rules as in B. Here $P$ uses the actual
bounds. Its value can depend on their absolute size.

**Corollary.** Fix $d$ and the compact block of B. There are
$C<\infty$ and $\kappa>0$, uniform on the entire block, such that
at every good tuple
$$
 \|f\|_{C^{\kappa P/p}(Q_*)}
 \le C\left(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\right)
$$
for the full measurable class of the target. In particular no
blowup of the constant is needed on approach to a bad tuple if
the exponent decreases in this way.

**Proof.** Put $\gamma=\kappa P$, with $\kappa$ from B decreased
below $\min(1,a)/4$ where $b\ge a>0$. At fixed annular rule send
$N$ to infinity in B, Lemma 2 with fixed support bound $M$.
Since $P_N\ge P$ and common mass is nonnegative, using the trivial
bound for distances above one gives, for launches at a common time,
$$
 \|\mu^z_{t+h}-\mu^{z'}_{t+h}\|_{\rm var}
 \le C h^{-\gamma/b}d_b(z,z')^\gamma \qquad(h>0).
$$
Here $d_b$ is the equal-time distance in B, and the factor two for
variation is included in $C$. This uses dilation with velocity scale
$h^{1/b}$ and time translation, preserving the annular class.
Coincident starts give identical laws.

Use the variable-pair test of O, with time lag $0\le u\le l<1/8$
and displaced launch $(y,w)$ at $u$, $|y|,|w|\le l$. For the first
path started at zero, B's excursion bound, or [C, (1)](certificate.tex),
gives
$$
 \mathbb E d_b(Z_u,(y,w))^\gamma
 \le C(l^{\gamma/p}+u^{\gamma/b})\le C' l^{\gamma/p}.
$$
Indeed the velocity supremum divided by $u^{1/b}$ has tail bounded
by $C r^{-a}$ above one when $u>0$. Its moments of orders
$\gamma,\gamma/p$ are uniformly bounded. The position has the
additional factor $u$ before taking the power $\gamma/p$.
At $u=0$ the bound is immediate. Condition on the first state at
time $u$ and use the preceding comparison over duration $t-u$.
Integration gives
$$
 M_{\mathrm O}(l)\le l+C l^{\gamma/p}
           \int_u^1(t-u)^{-\gamma/b}\,dt\le C' l^{\gamma/p},
$$
because $\gamma/b\le1/4$.

Finally the comparison $\omega(l)\le C M_{\mathrm O}(K l)$
for $K l<1/8$ in O §3 has block-uniform $C,K$. For the initial
change of variables take a single sufficiently small radius with
$r^a\le1/8$ and $8r\le1/8$, reducing it further for the fixed
boxes as necessary. Both the affine inverse and transformed source
factor are bounded on the block. The cutoff cost uses only the
upper intensity and an integrable tail beyond a fixed positive
radius. The individual small-increment tolerances in the annular
selection can be chosen separately for each solution, with the
residual price at most one. The step and exit bounds use the same
excursion estimate, and the smooth cutoff charging discarded mass
uses only the integrals of $|w|^2$ below one and of one above one.
Thus the finite-time iteration has a uniform exponential bound.
The remaining distances and the supremum norm use boundedness.
This proves the assertion.

A consequence for order comparisons is that the inverse constant
estimate (13) of [the controlled-profile note](../../2026-12-13-characterization/notes/connected.md)
can now be used at an exponent proportional to the actual overlap
with a common constant. It gives the same linear loss in order at
fixed positive contrast slack as B, Theorem 1. B also handles the
individual finite annuli directly.
