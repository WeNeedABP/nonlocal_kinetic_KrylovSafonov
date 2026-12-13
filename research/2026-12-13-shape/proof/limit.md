# Uniform approximation of the full terminal optimum

Use O and the notation of [the finite tests](optimal.md). In
particular $b=2s$ is the full order, $K_N=\{N^{-1}\le|w|\le N\}$
and $P_N$ is the infimum of **terminal phase overlap** at time two
over all common even Borel rows with excess on $K_N$. Starts are at
rest at $0,e_1$. Write $P=\inf_N P_N$. Hence $1-P$ is the optimized
half variation and the estimate holds exactly when $P>0$. All bounds
are uniform in fixed dimension for
$$
 q=(b,\lambda,\Lambda),\qquad 0<a\le b\le c<2,\qquad
 0<\lambda_-\le\lambda\le\Lambda\le\Lambda_+ .
$$
The variation is optimized separately at each tuple. Neither the
payoff nor the rule has to work at two different orders.

**Theorem.** There are structural constants $C,\zeta>0$ such that
for $N\ge2$,
$$
 0\le P_N-P\le C N^{-\zeta P_N},\qquad
 \sup_q(P_N-P)\le C\,\frac{\log\log N}{\log N}\quad(N\ge 16).           \tag{1}
$$
The full $P$ is continuous in all three parameters. More precisely,
for $0<\Delta=|q-q'|\le 1/16$ and $m=\max(P(q),P(q'))$ one has,
after decreasing $\zeta$,
$$
 |P(q)-P(q')|\le C\Delta^{\zeta m},\qquad
 |P(q)-P(q')|\le C\,\frac{\log\log(1/\Delta)}{\log(1/\Delta)}.           \tag{2}
$$
In particular the full terminal optimum is locally Hölder continuous
on the good set. The constants in (1)–(2) are structural estimates,
with no numerical evaluation here.

The proof uses one smaller annulus to obtain regularity. It then
approximates *any* rule on a shorter time interval with the prescribed
larger annulus. The slight change of terminal time is absorbed at
launch, where the payoff has already been regularized.

## 1. Time trimming and annulus comparison

Use constants $B,C_0,C_1,\gamma_*$ from Theorem 4 of
[the finite tests](optimal.md), decreasing $\gamma_*$ below
$\min(a,1)/8$ if needed. Fix structural exponents
$$
 \eta=(2-c)/2,\qquad
 \kappa_2=\frac{a\eta}{8(1+c)},\qquad
 \kappa_1=\frac{\kappa_2}{2(1+c)},\qquad
 \xi=\min\left\{
    \frac{\eta}{2(1+c)}-\kappa_1-\frac{\kappa_2}{a},\
    \frac{\kappa_2}{1+c}-\kappa_1
 \right\}>0 .
$$
Take $M=N^{\kappa_1}$, $\tau=N^{-\kappa_2}$ and $T=2-\tau$.
All arguments below use sufficiently large structural $N$.
Suppose $0<\gamma<\gamma_*$ and
$$
 \log M\ge B\log(1/\gamma)/\gamma,\qquad P_M>C_0\gamma.                 \tag{3}
$$
We claim that
$$
       P_N\le P+C N^{-\theta\gamma},
       \qquad\theta=\tfrac12\min(\xi,\eta,a,1)>0.                      \tag{4}
$$

Let $u(t,x,v)$ be the backward payoff of a smooth compact excess
on any finite annulus, with terminal data at time two smooth,
compactly supported and in $[0,1]$. Thus $0\le u\le1$ and
$(\partial_t+v\cdot\nabla_x+L_{b,k})u=0$ by O §2.
Write $Z=(x,v)$ and $\alpha=\gamma/(1+b)$. By (3) and Theorem 4,
uniformly for $0\le t\le T$,
$$
 |u(t,Z)-u(t,Z')|\le
 C M^\gamma\tau^{-\gamma/a}|Z-Z'|^\alpha.                              \tag{5}
$$
Indeed map the original forward unit cylinder into the backward
strip by
$$
 (s,y,w)\mapsto\big(t+r^b(1-s),\
    x+r^b(1-s)v-r^{1+b}y,\ v+rw\big),\qquad r=\tau^{1/b}.
$$
The transported equation has exactly the allowed bounds.
At $s=1$ pass by continuity to the top of the core.
The second point is at Euclidean distance at most
$r^{-(1+b)}|Z-Z'|$ from its center. If that bound is at least
$1/2$, use $0\le u\le1$ instead. At $t=0$ we can take $r=1$,
so (5) then holds without the factor $\tau^{-\gamma/a}$.

Put $F(t,x,v)=u(T-t,-x,v)$ on $0\le t\le T$. This solves
$\mathcal T F=L_{b,\ell}F$ with $\mathcal T=\partial_t+v\cdot\nabla_x$
and an admissible row on an uncontrolled annulus. We approximate it
by a solution $W$ with excess on $K_{N/2}$ satisfying
$$
       |W(t,Z)-F(t,Z)|\le C N^{-\theta\gamma}\quad (|Z|\le2).            \tag{6}
$$
Only the bounded range and the equal-time modulus (5) are used.

Here are details of the comparison. Set
$\omega=N^{-\theta\gamma}$, $e=2/N$, $K=K_{N/2}$ and $k=N^\eta$.
Use the smoothed extremal feedback of §3 of
[the finite tests](optimal.md) with annulus $K$, smoothing
parameter $e^{1+b}$ under the integral, and switching width $e$.
Explicitly, for a smooth nondecreasing $d_0$ taking values in
$[0,1]$, zero on $(-\infty,0]$ and one on $[1,\infty)$, let
$p(r)=r d_0(r/e^{1+b})$ and
$$
 B^\pm w=\lambda L_b w\ \pm(\Lambda-\lambda)
                    \int_K p(\pm D_y w)J_b(dy).
$$
Take a smooth guide $G$ in $[0,1]$, compact in phase, within
$\omega$ of $F$ on a prescribed large ball through both time
endpoints. This needs no derivative bound. Use
$$
 \mathcal T W=\chi B^+W+(1-\chi) B^-W,\qquad
 \chi=d_0((G-W)/e),\qquad W(0)=G(0).
$$
As in §3 this has a bounded classical solution, solving a linear
equation at its current argument with the requisite row on $K$.
It lies in $[0,1]$ by the backward representation after reflection,
or comparison with constants using arbitrarily small growing
barriers.

For fixed $0<l<\min(1,a)$ let
$\Psi=\omega\exp(C_l t)\langle Z\rangle^l$ with $C_l$ large so that
$$
 \mathcal T\Psi\ge\omega+\Lambda\int |D_y\Psi| J_b(dy).
$$
Consider the maximum over $t\in[0,T]$ and both phases of
$$
       W(t,Z)-F(t,Z')-\Psi(t,Z)-k|Z-Z'|^2/2 .
$$
It is attained by the growing barrier and the penalty. A positive
maximum forces $|Z|\le\omega^{-1/l}$, $|Z-Z'|\le\sqrt{2/k}$, so
use the guide on $|Z|\le2+\omega^{-1/l}$. Comparing with $Z'=Z$
bounds the penalty by the value difference of $F$ there, which
by (5) is at most
$$
 C M^\gamma \tau^{-\gamma/a} k^{-\gamma/(2(1+c))}
                          \le C N^{-\xi\gamma}.                         \tag{7}
$$
In particular this is $o(\omega)$ uniformly under (3). Indeed
$\gamma\log M\ge B\log(1/\gamma)$ implies
$\gamma\log N\to\infty$ as $N\to\infty$ along such pairs, whether
$\gamma$ tends to zero or stays bounded below.

If the maximum exceeds $4\omega$, then $t>0$ and $W>G+e$
there, so the lower operator is active. Differentiating along
the two flights, including from the left at the final time,
charges the term $k(v-v')\cdot(x-x')$ with magnitude bounded by
(7). For $|y|\le e$ separate displacements give
$D_yW\le D_y\Psi+k|y|^2/2$, $D_yF\ge-k|y|^2/2$.
On $K$ simultaneous displacements give
$D_yW-D_y F\le D_y\Psi$. Compare the lower operator with the
multiplier $\ell$ of $F$ and charge at most
$(\Lambda-\lambda)e^{1+b}$ per mark for smoothing. For $|y|>N/2$
use boundedness of both solutions. The barrier inequality then gives
$$
 \omega\le C(N^{-\xi\gamma}+k e^{2-c}+e+N^{-a})
         \le C(N^{-\xi\gamma}+N^{-\eta}+N^{-1}+N^{-a}).
$$
This contradicts the choice of $\theta$ for large $N$ under (3).
The other sign follows on replacing $W,F,G$ by their negatives,
since at the corresponding maximum $W<G-e$ and the negative of
the upper operator is the lower operator on $-W$. On the diagonal
$|Z|\le2$ the barrier is at most $C\omega$, yielding (6).

Finally set $r=(T/2)^{1/b}$ and use the backward payoff
$$
     U(t,x,v)=W(T-r^b t,-r^{1+b} x,rv),\qquad 0\le t\le2.
$$
Its multiplier has excess on $r^{-1}K\subset K_N$ since
$1/2\le r\le1$ for large $N$. Its terminal data still belong
to $[0,1]$. At launch zero its value differs from $u(0,0,0)$
by at most $C\omega$. At launch $e_1$, the corresponding error
is at most
$$
 C\omega+C M^\gamma |1-r^{1+b}|^\alpha
        \le C\omega+C M^\gamma\tau^{\gamma/(1+c)}
        \le C\omega,
$$
using (5) at launch with $r=1$ in that estimate. Hence every
difference between the two original expected terminal payoffs
is at most $1-P_N+C\omega$. Taking the supremum over smooth rules
and terminal tests gives $1-P\le1-P_N+C\omega$ by O §2 and
regularity of finite Borel measures. This proves (4).

## 2. Uniform rates

Choose $0<c_4<\min(\gamma_*,1/(2C_0))$ and take
$\gamma=c_4P_N$ when $P_N>0$. Since $M\le N$,
$P_M\ge P_N>C_0\gamma$. If also the first inequality of (3)
holds, (4) gives $P_N-P\le C N^{-\theta c_4 P_N}$.
Otherwise
$$
 P_N\log N<\frac{B}{\kappa_1 c_4}\log(1/(c_4 P_N)).
$$
Thus for $\zeta\le\kappa_1 c_4/B$,
$N^{-\zeta P_N}\ge c_4P_N$, and the trivial error bound
$P_N-P\le P_N$ suffices. This proves the first part of (1)
by decreasing $\zeta$, including the case $P_N=0$ and absorbing
bounded $N$ in the constant. For the second part, use the trivial
bound if $P_N\le 2\log\log N/(\zeta\log N)$, and otherwise the
first bound is at most $C(\log N)^{-2}$.

## 3. Variation with the order and intensities

For clarity, at fixed $N$ we prove the following coarse modulus:
$$
 |P_N(q)-P_N(q')|\le C N^{2c+1}\Delta^{\nu/2},
       \qquad \nu=\frac{a}{a+2d+1}.                                    \tag{8}
$$

Start with the free kinetic law on a time slab of duration
$0<h\le2$. Its phase density, centered at the deterministic flight,
is the image of the unit-duration density $f_{b,\lambda}$ under
$(x,v)\mapsto (h^{1+1/b}x,h^{1/b}v)$. The unit densities have
uniformly bounded gradients and parameter derivatives in sup norm.
Indeed their Fourier transforms are
$$
 \exp\left\{-\lambda c_{d,b}
     \int_0^1|\zeta+(1-t)\xi|^b\,dt\right\},\qquad
 c_{d,b}=\int(1-\cos w_1)J_b(dw).
$$
The derivative of $c_{d,b}$ is bounded by inserting $|\log|w||$
under its absolutely convergent integral. The exponent is bounded
above by $-c_5|(\xi,\zeta)|^a$ for frequencies of norm at least
one, since the integral on the unit sphere has a positive minimum
on the compact order range. Its parameter derivatives have at
most polynomial growth by boundedness of $x^b\log x$ at zero.
Differentiation under the inverse Fourier integral gives the
bounds. The unit laws have tails $C L^{-a}$ at radius $L\ge1$
by O §2.

Let $D=\Delta(1+|\log h|)$. If $D\le1$ the relative dilation of
the two normalized phase laws is by the same factor
$h^{1/b'-1/b}$ in both coordinates, bounded above and below and
within $C D$ of one. Thus in one of the two normalized frames
the density difference on a ball of radius $L\ge1$ is pointwise
at most $C D(1+L)$, including the Jacobian. Outside the ball the
two tails cost at most $C L^{-a}$. Taking
$L=D^{-1/(a+2d+1)}$ proves that the free transition laws from
any common state differ in variation by at most
$C D^\nu$. This also holds trivially for $D>1$.

Represent a general row on $K_N$ by one common Borel even
acceptance function $p(t,z,w)\in[0,1]$ multiplying the excess
intensity $(\Lambda-\lambda)1_{K_N}J_b$. This representation
ranges over all rows at either parameter tuple, including equal
bounds. Dominate both excesses by the same proposal measure
$$
   \Lambda_+ 1_{K_N}(w)
   \max(|w|^{-d-a},|w|^{-d-c})\,dw\,dt
$$
of rate $H\le C N^c$, and thin by the corresponding densities
times $p$. The sum of the discrepancies of acceptance probabilities
at common states has expectation at most
$C \Delta(1+\log N)N^c$, by differentiating the two intensity
densities on the fixed annulus and integrating against the
proposal law. This bound uses $p\le1$ and no continuity of $p$.

The probability some free interval, including the first or last,
has duration below $\Delta$ is at most $C(1+H)^2\Delta$ by
counting proposals near an endpoint and ordered pairs of close
proposal times. On the other time lists the preceding free transition
bound is at most $C \Delta^\nu(1+\log(1/\Delta))^\nu$ per free
interval. Its sum costs at most $C(1+H)\Delta^{\nu/2}$ in
expectation. These errors bound the discrepancy of the terminal
laws by conditioning on the entire proposal list and telescoping
the alternating free transitions and acceptance kernels, each a
contraction in variation. For each proposal the difference of the
two acceptance kernels at a common state has variation at most
twice the absolute acceptance probability difference. Adding the
preceding errors gives (8) for the terminal overlap for each $p$
and then for the infima.

To pass to (2), choose $N=\Delta^{-\nu/(4(2c+1))}$, increasing
it to two if necessary. Then (8) is at most $C\Delta^{\nu/4}$.
Suppose without loss that $P(q)=m$. If
$m\le 2 C\Delta^{\nu/4}$ the first bound of (2) follows immediately
with a sufficiently small exponent constant. Else
$P_N(q')\ge P_N(q)-C\Delta^{\nu/4}\ge m/2$, and
$$
 P(q)-P(q')\le C\Delta^{\nu/4}+C N^{-\zeta m/2}
$$
by (1). Decreasing the exponent constant gives the first part
of (2). The second follows from (8) and the second part of (1),
adjusting constants away from $\Delta=0$.

## 4. Finite tests and scope

The fixed-annulus approximation of §§1–2 of
[the finite tests](optimal.md) works for $P_N$ with the following
changes. Replace the observed density by the terminal phase density.
Approximation by ignoring extra proposals in the last $\eta'$ time
units costs at most $2H\eta'$ in variation for each law, exactly
as in (4) of that note. Thus the terminal phase densities obey the
same phase translation and tail estimates, and are strongly
precompact in $L^1$. The signed occupation identity (3) there
now uses the expected signed terminal payoff in place of $\mu_k g$.
The same proof holds with terminal data by conditioning on the
first proposal. In the compactness proof, identify the terminal
limit for a bounded Borel test $g$ by
$$
 \mathbb E_i^k g(Z_2)=S_2g(z_i)
       +m_i C_k[S_{2-t}g],
$$
using the same occupation limit and strong times weak-star
passage as in (5) of that note. Here $m_i$ is the individual
spacetime occupation and the bracket is the function of time and
phase. The maximizing binary feedback and sign approximation
therefore remain valid, now using a terminal phase decision bit.

For the finite quadrature take $F_0(t)=S_{2-t}g$ and
$$
 F_{j+1}(t)= e^{-H(2-t)}S_{2-t}g+
   \int_t^2 e^{-H(r-t)} S_{r-t}
          [H F_j(r)+B_hF_j(r)]\,dr
$$
in the notation of that note. Trim also $r>2-\epsilon$ in the
integral at cost at most $H\epsilon$ per step, so all previous
iterates need continuous moduli only away from time two. For the
terminal term itself the absolute endpoint integration splits on
the finitely many faces of the terminal grid. This gives the same
finite approximation scheme and error bound at fixed $N$.

Consequently these finite tests approximate the full optimized
terminal variation uniformly on compact parameter ranges by (1),
with a power rate wherever the full overlap is bounded below.
The full **time-position** overlap is a different functional.
The proof of (1) removes a short terminal layer and uses regularity
of a homogeneous equation before that layer. It does not give an
identical convergence rate for the time-position functional.
The two overlaps $P,A_b$ vanish at precisely the same tuples by O.
The bad set is
the zero set of the continuous terminal optimum $P$, and these
bounds alone do not prove that its sections in the order variable
are intervals.
