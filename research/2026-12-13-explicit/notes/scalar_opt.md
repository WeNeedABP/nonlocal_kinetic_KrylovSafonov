# A moment refinement and an exact scalar certificate

13 December 2026. The conclusion here is a scalar inequality for the Gaussian energy test. The existence and limiting properties of an optimizer for that test are separate.

Let $0<s<1$, $k=1/(4+4s)$, $L(t)=1-(1+t)^{-k}$, and
$$
 B=\int_0^\infty L(t)\frac{dt}{t^{1+s}},\qquad
 M=sB=\frac{\Gamma(1-s)\Gamma(k+s)}{\Gamma(k)}.
$$
The identity follows from integration by parts and the beta integral. Suppose a nonnegative random variable $Y$ satisfies
$$
 \mathbb E Y=k,\qquad \mathbb E Y^2\le k(1+k),\qquad
 a(t)=1-\mathbb E e^{-tY}\ge L(t)\quad(t>0).
$$
Assume the nonnegative excess cost $C(t)$ is bounded by both
$$
 1-a(t),\qquad \frac12\left(\sqrt{2a(t)-a(4t)/2}-a(t)\right).
 \tag{1}
$$
Then
$$
 \int_0^\infty C(t)\frac{dt}{t^{1+s}}+\frac1{200}
 \le \frac{\sqrt{27}-1}{2}\, M .
 \tag{2}
$$
In particular the associated sufficient ratio for $s(R-1)$ is **$2/(\sqrt{27}-1)$**, greater than $0.47662$. The slack is strict for each $s$. No optimization of the PDE threshold is asserted.

## Improving the small and medium scales

Set $g(y)=3/2-2e^{-y}+e^{-4y}/2$. Then $\mathbb E g(tY)=2a(t)-a(4t)/2$. We use
$$
 g(y)\le \frac{3y^2}{1+5y/3+y^2}\qquad(y\ge0).
$$
Indeed multiplying through by $6e^{4y}$ after clearing the denominator, the difference is
$$
 (9y^2-15y-9)e^{4y}+(12y^2+20y+12)e^{3y}-(3y^2+5y+3).
$$
The coefficients through degree three vanish. From degree four through nine the coefficients times their factorials are $12,600,7164,60312,427020,2716920$. For $n\ge10$ already the first term has a nonnegative coefficient by $9n(n-1)-60n-144\ge0$.

Write $f(y)=3u/(1+5u/3+u^2)$, $u=\min(y,1)$. It is nondecreasing and concave because its derivative on $[0,1]$ is $3(1-y^2)/(1+5y/3+y^2)^2$, decreasing to zero. The untruncated rational function decreases past one. Applying Jensen with probability weight $Y/k$ yields
$$
 \mathbb E g(tY)\le kt f(t(1+k)).
$$
For $y\le5/4$, we also have $f(y)\le 3y/(1+5y/6)^2$, by direct comparison below one and $1-2y+25y^2/36\le0$ on $[1,5/4]$. For every $y$ we have $f(y)\le9/11$.

Put $A=\sqrt{3k(1+k)}$, $\rho=5(1+k)/6$ and $m=3\sqrt{k/11}$. Equations (1) give the usable piecewise majorant
$$
 C(t)\le
 \begin{cases}
 (At/(1+\rho t)-L(t))/2 & 0<t\le1,\\
 (m\sqrt t-L(t))/2 & 1<t\le2,\\
 (1+(4t)^{-k})/8 & 2<t\le 2^{11},\\
 t^{-k} & t>2^{11}.
 \end{cases}                                                    \tag{3}
$$
For the third line maximize $(\sqrt{2a-L(4t)/2}-a)/2$ in $a$, giving $(2-L(4t))/8$. The fourth uses $1-a(t)\le(1+t)^{-k}$.

## Removing the pole

Write $c=(\sqrt{27}-1)/2$, $z=s+k$ and
$$
 V(z)=\begin{cases}1/z-1&z\le1,\\-5(z-1)/3&z\ge1.\end{cases}
$$
Then $M/k=\int_0^1 u^{-s}(1-u)^{z-1}du\ge 1/(1-s)+V(z)$. Indeed for $z\le1$ the integrand is at least the sum of its two factors minus one. For $z>1$ use $(1-u)^{z-1}\ge1+(z-1)\log(1-u)$ and
$\int_0^1 -\log(1-u)u^{-s}du\le\sum_{n\ge1}1/n^2<5/3$ (sum through $n=6$ and bound the remainder by $1/6$).

Let $P_0(s)=\int_1^2 t^{-1-s}dt$, $P_1(s)=\int_1^2 t^{-s}dt$. Define
$$
\begin{aligned}
 D_1&=-\frac{A}{2(2-s)(1/\rho+(2-s)/(3-s))}
          +\frac{k(1+k)}{4(2-s)},\\
 D_2&=\frac12\big[(m-1+2^{-k})P_0(s)
               +(m/2-k/4)(P_1(s)-P_0(s))\big],\\
 D_3&=\frac18\left[\frac{2^{-s}-2^{-11s}}s+
            4^{-k}\frac{2^{-z}-2^{-11z}}z\right],\qquad
 D_4=\frac{2^{-11z}}{z}.
\end{aligned}
$$
The cost integral in (2) is bounded above by $(A-k)/(2(1-s))+\sum_{i=1}^4 D_i$. For the first piece use $L(t)\ge kt-k(k+1)t^2/2$ and Jensen for $1/(1/\rho+t)$ under the probability density $(2-s)t^{1-s}$. Its mean argument is $(2-s)/(3-s)$. For the second piece use $\sqrt t\le 1+(t-1)/2$ and $L(t)\ge 1-2^{-k}+(k/4)(t-1)$ from $L'(t)\ge k3^{-5/4}>k/4$ there. Both displayed coefficients of $P_0$ and $P_1-P_0$ are positive. The last pieces integrate directly.

The exact cancellation
$$
 \frac{ck-(A-k)/2}{1-s}
       =\frac{6k}{\sqrt{27}+\sqrt{15+12s}}
$$
shows that it suffices to check
$$
 \frac{6k}{\sqrt{27}+\sqrt{15+12s}}+ckV(s+k)-\sum_{i=1}^4 D_i>1/200.
 \tag{4}
$$

## Finite rational check

Run `python3 -B scalar_verify.py` in the directory of this note. The script is self-contained with no floating point calculations. On the 2048 closed subintervals $[l,r]$ of equal length in $[0,1]$, it gives the smallest certified lower bound for the left side of (4) at index zero (counted from zero). Rounded down to $10^{-11}$, this bound is $607231603/50000000000=0.01214463206$.

Here are details of the enclosures. The variable $k$ decreases, $s+k$ increases, $V$ decreases. For $kV$ use $V$ at the right endpoint with the smaller $k$ for nonnegative $V$ and the larger $k$ otherwise. For the negative term in $D_1$ use the smallest numerator magnitude and largest denominator. The positive integrals $P_0$ and $P_1-P_0$ decrease with $s$, so both are bounded at $l$ with each coefficient separately majorized. Use $P_0(l)=(1-2^{-l})/l$ for $l>0$, $P_0(0)=\log 2$ and $P_1(l)=(2^{1-l}-1)/(1-l)$. The two integrals on $[2,2^{11}]$ decrease in their exponents, with the zero exponent quotient interpreted as $10\log 2$, and $D_4$ decreases in $z$.

The script rounds square roots down by integer square root after scaling, and adds one unit for an upper bound. To bound $\log 2$ it sums $2\sum_{j=0}^{14}3^{-2j-1}/(2j+1)$ and bounds the tail by a geometric sum. The powers $2^{-x}$ for $0\le x\le2$ use the Taylor polynomials of degrees 19 and 18 of $\exp(-u)$ with $u=x\log 2$ evaluated at the upper and lower argument bounds respectively. The remainder signs follow by Taylor's theorem, and the lower polynomial is positive since $u\le 1.4$ and the remainder is at most $1.4^{20}/20!$. All remaining operations are on exact fractions. The displayed piecewise bound and interval enclosures prove (2) even though neither endpoint $s=0,1$ belongs to the PDE question.

The coefficient $2/(\sqrt{27}-1)$ is sharp for the scalar inputs (1) alone. Take $Y$ with Gamma density $y^{k-1}e^{-y}/\Gamma(k)$ and the cost equal to the minimum of the two bounds in (1). This realizes $a=L$ and both moments. Near zero $2L(t)-L(4t)/2=3k(k+1)t^2+O(t^3)$, hence $C(t)=(A-k)t/2+O(t^2)$ uniformly over $k\in[1/8,1/4]$. The cost is nonnegative since $g(y)\ge(1-e^{-y})^2$ and Jensen applies. The large-$t$ tail is uniformly bounded in the integral for $s\ge1/2$. Since $(1-s)M\to1/8$ as $s\uparrow1$, the ratio of $M$ to the cost integral tends to $2/(\sqrt{27}-1)$.
