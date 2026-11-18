# A uniform cap interval and an exponentially small error in the full Gaussian current

**UPC29 v1.** Auxiliary theorem for the actual SAC28 bounded normalized
hinges. The feature power is an integer $n\ge2$. All constants below
are independent of $n$, the Gaussian covariance and the classical
approximation. The final weighted propagation condition remains open.

## Physical variables and full current

Use the actual common law, strip, stops and true exit values of SAC28.
Write $u_i=a_i/\delta\in[0,1]$. The live generator acting on either
coordinate obeys $b u_i\ge(\ell/2)\int|\delta_w^2u_i|\,d\nu$,
where $\ell=\lambda/2$, $\ell\le q\le U=\Lambda+\lambda/2$ and
$d\nu=|w|^{-d-\sigma}dw$. All receiving values beyond the stop are zero.
In free coordinates let $L$ be the physical jump injection and $G$
the Gaussian observation of covariance $\Gamma>0$. Put

$$
A=L^T\Gamma^{-1}L,\quad \kappa^2=\operatorname{tr}A,\quad
a=L^T\Gamma^{-1}(Y-z),\quad b=w^TAw,\quad \xi=a\cdot w.
$$

Use $Q_i(Y)=\int G(Y-z)u_i(z)^n\,d\mu(z)$ and the harmonic-mean
risk $E=\int Q_0Q_1/(Q_0+Q_1)\,dY$ of FLC28. Write
$\beta_i=\partial_{Q_i}[Q_0Q_1/(Q_0+Q_1)]\in[0,1]$;
$d\omega=\sum_i\beta_iG u_i^n\,d\mu\,dY$ has mass $E$.
Let $M_\sigma=\int|a|^\sigma d\omega$. The total alive mass is at
most one. The complete physical derivative $J$ at frozen covariance satisfies

$$
J\ \ge\ c n^{1-\sigma}M_\sigma
       -C n^{1-\sigma/2}\kappa^\sigma E
       -C e^{-c_1 n} n^{1-\sigma/2}\kappa^\sigma.                 \tag{1}
$$

The last term is an absolute source cost. It applies with the actual current
optimizer because its two first variations are bounded. Equation (1)
includes all positive and low senders on the same population.

## An interval uniform in the power

At a positive sender $u$, let $x=u_+/u, y=u_-/u, D=x+y-2$.
NFS28's full paired generator, divided by $Gu^n/2$, has integrand
bounded below by

$$
T_b=q[e^{-b/2+\xi}x^n+e^{-b/2-\xi}y^n-2-nD]+\ell n|D|.
$$

This follows by adding the native drift $n u^{n-1}bu$ to the complete
power remainder. For $b=0$ let $H_{n,\eta}(s)$ be the infimum of
$T_0(q,x,y,ns)/n$ on $q\in[\ell,U]$ and $0\le x,y\le1+\eta$.
It is even. We prove structural $\eta>0,c>0$ such that

$$
\int_{\mathbb R} H_{n,\eta}(s)|s|^{-1-\sigma}ds\ge c
\qquad(n\ge2).                                                     \tag{2}
$$

At the exact cap $x,y\le1$, $D\le0$; the infimum separates.
For $t=n|s|\ge\log r$, $r=1+\ell/q$, its value before division by
$n$ is $q[nr-2+e^{-t}-(n-1)r^{n/(n-1)}e^{-t/(n-1)}]$.
For $t\le\log r$ it is $2q(\cosh t-1)$. On the large-argument branch the
derivative in $t$ of the large-$t$ expression is nonnegative.
These formulas follow by minimizing each convex one-dimensional power
on $[0,1]$. In particular $H_{n,0}\ge0$. Since $r\le2$,
$r\ge1+\ell/U$, the large-$t$ formula gives $H_{n,0}(s)\ge c_0>0$
for $|s|\ge s_0$ with $s_0\ge1$ structural, uniformly in $n$.

Clipping both receivers down to one only reduces their positive exponentials.
The remaining affine and absolute-value terms, after division by $n$,
change by at most $2(U+\ell)\eta$. Thus
$H_{n,\eta}\ge H_{n,0}-2(U+\ell)\eta$. For $|s|\le1$, dropping the
strict term and minimizing over all $x,y\ge0$ gives the independent bound
$$
H_{n,\eta}(s)\ge-2U(n-1)n^{-1}[\cosh(ns/(n-1))-1]\ge-C s^2 .
$$
Consequently the integrated negative part is at most
$C\int\min(s^2,\eta)|s|^{-1-\sigma}ds=C'\eta^{1-\sigma/2}$.
Choose $\eta\in(0,1)$ sufficiently small to retain half the positive
tail above $s_0$. This proves (2). The upper bound at small $s$
needed for fixed-$n$ integrability follows by taking $x=y=1$;
outside the unit interval take $x=y=0$.

The damping has a useful power normalization. Replace $x,y$ inside
$T_0$ by $e^{-b/(2n)}x,e^{-b/(2n)}y$. Their cap persists and their
sum changes by at most $2(1+\eta)\min(b/(2n),1)$. Hence
$$
T_b(q,x,y,\xi)\ge nH_{n,\eta}(\xi/n)-Cn\min(b/n,1).
$$
Scaling the even stable integral in $w$ and then projecting onto
$a/|a|$ in (2) gives
$$
\int T_b\,d\nu\ge c n^{1-\sigma}|a|^\sigma
                      -C n^{1-\sigma/2}\kappa^\sigma
$$
when $u\ge u_*=(1+\eta)^{-1}$. This single cap threshold works for
every power. If $a=0$, the first term vanishes.

## Every remaining source

For $|\xi|/n\le1,\ b/n\le1$, unrestricted scalar minimization
after dropping the nonnegative strict term gives
$$
T_b\ge-2q(n-1)
   [e^{b/(2(n-1))}\cosh(\xi/(n-1))-1]
\ge-Cn[(\xi/n)^2+b/n].
$$
Elsewhere positivity of both receiving powers and $u_\pm\le1$
give $u^n T_b\ge-Cn u^{n-1}$ at each mark. Thus on every $0<u<u_*$
the combined integrand is bounded below by
$$
-Cn u_*^{n-1}[\min((\xi/n)^2,1)+\min(b/n,1)].
$$
At $u=0$ the tangent vanishes and the receiving powers are nonnegative.
Both bounds are integrable in the paired convention. At fixed sender
$\int G(Y-z)|a|^\sigma dY\le\kappa^\sigma$ by Gaussian covariance
and Jensen. This pays the displayed low-source deficit and also the
missing positive score $c n^{1-\sigma}M_{\sigma,\mathrm{low}}$.
Multiplying the near bound by the actual $\beta_i$ and integrating
now proves (1), with $u_*^{n-1}\le C e^{-c_1 n}$.
All steps use finite annuli first and preserve the nonnegative corner
and true receiving contributions under the same localization as NFS/FLC.

## The remaining clock has a competing exponent

On FLC28's logarithmic Gramian with normalized size $b_0/n$,
write $z=\log(eT/(T-t))$. Its estimates give
$\kappa^\sigma\le C_{b_0}n^{\sigma/2}z^{2/\sigma-1}/(T-t)$.
The homogeneous clock in (1) therefore accumulates at most
$C_{b_0}n(z^{2/\sigma}-1)$. The absolute error supplied here is at
most $C_{b_0}e^{-c_1 n}n z^{2/\sigma-1}dt/(T-t)$.
The resulting upper bound after applying this integrating factor contains
the exponent $C_{b_0}n(z^{2/\sigma}-1)-c_1n$. Increasing $n$
alone does not make this certificate small at arbitrarily large $z$.
This is a boundary of the stated payment. It gives no lower bound on
the actual signed low-source debit. A source-relative payment or a
different propagation estimate is still required.

Source versions: SAC28 `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`,
NFS28 `9495f8d5f316ed7a139eb4075090b355b61a8dbe`, its review
`3ccfb17c7f494ee78616703d65bea6612d786e3b`, and FLC28
`293c164493fe52c2a5ad313c9d32cfc1dc6e42a0`.
