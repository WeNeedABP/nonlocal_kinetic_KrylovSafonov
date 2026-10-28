# Optional static Rényi diagnostic with nonatomic full-support measures

Date: 27 October 2026.

**Status: author-checked optional calculation; no independent audit.** This is not part of the audited manuscript. It is not a kinetic process construction or a counterexample to regularity. It shows only that nonatomicity, full support, power ball bounds, and the universal logarithmic coupling budget do not by themselves give the extreme-Rényi Dini bound missing in `segregation_renyi.md`.

## 1. The two measures

Let

$$

 a_n=(n+16)^{-1/2},\qquad p_n=\frac12+a_n,
 \qquad q_n=\frac12-a_n.

$$

Under $\nu^0$, take independent binary digits with probabilities $p_n$ of digit one; under $\nu^1$, use probabilities $q_n$. Map the digit sequence to $X=\sum_{n\ge1}2^{-n}B_n\in[0,1]$. Every finite cylinder has positive mass, so both measures have full support.

Let $\mathcal P_n$ be the dyadic partition at level $n$, and put

$$

 M_n=\sum_{C\in\mathcal P_n}\min\{\nu^0(C),\nu^1(C)\}.

$$

Since $\min(u,v)\le\sqrt{uv}$, the product structure gives

$$

 \begin{aligned}
 M_n&\le\sum_C\sqrt{\nu^0(C)\nu^1(C)}
      =\prod_{j=1}^n\sqrt{1-4a_j^2}\\
 &=\left[
   \frac{13\cdot14\cdot15\cdot16}
    {(n+13)(n+14)(n+15)(n+16)}
       \right]^{1/2}\le C(n+1)^{-2}.
 \end{aligned}
 \tag{1.1}

$$

At each level classify a cell by its larger color mass. The sum of the two classification errors is $M_n$. By (1.1) and Borel–Cantelli, the classifiers are eventually correct almost surely under each respective measure. The sets on which they are eventually zero and eventually one are disjoint full-measure carriers. Thus $\nu^0\perp\nu^1$, without invoking a product-measure singularity theorem.

## 2. Uniform power ball bounds

The mass of any level-$n$ cylinder under either measure is at most

$$

 \prod_{j=1}^n\left(\frac12+a_j\right)
 \le2^{-n}\exp\left(2\sum_{j=1}^na_j\right)
 \le2^{-n}e^{C\sqrt n+C}.

$$

For every fixed $\eta<1$, this is bounded by $C_\eta2^{-\eta n}$. Covering an interval by a bounded number of dyadic cells at the comparable scale gives

$$

 \nu^i(I)\le C_\eta |I|^\eta,
 \qquad i=0,1,
 \tag{2.1}

$$

for all intervals of length at most one. In particular both measures are nonatomic. We will use one $\eta>1/2$.

## 3. Every subcoupling has finite logarithmic cost

Let $\gamma$ have marginals dominated by $\nu^0,\nu^1$. For $r=2^{-n}$, take the coarser partition at level $m=\lfloor n/2\rfloor$. If $|x-y|<r$, either both points lie in the same level-$m$ cell or at least one is within distance $r$ of a level-$m$ boundary. Therefore

$$

 \gamma\{|x-y|<2^{-n}\}
 \le M_m+C2^m2^{-\eta n}
 \le C(n+1)^{-2}+C2^{-(\eta-1/2)n}.
 \tag{3.1}

$$

The boundary term follows from (2.1), with at most $2^m+1$ boundaries. The series in $n$ is summable. Layer-cake integration then yields

$$

 \sup_\gamma\int\log_+\frac1{|x-y|}\,d\gamma<\infty.
 \tag{3.2}

$$

Tensoring the two measures with Lebesgue time on a fixed finite interval gives the same universal same-time statement, with a multiplicative time factor.

## 4. Extreme Rényi affinities still have an infinite Dini sum

For $0<q<1$, the dyadic affinity is exactly

$$

 A_{q,n}=\sum_{C\in\mathcal P_n}
       \nu^0(C)^{1-q}\nu^1(C)^q
       =\prod_{j=1}^n F_q(a_j),

$$

$$

 F_q(a)=\left(\frac12+a\right)^{1-q}
             \left(\frac12-a\right)^q
       +\left(\frac12-a\right)^{1-q}
             \left(\frac12+a\right)^q.

$$

Taylor expansion on $|a|\le1/4$ gives

$$

 \log F_q(a)=-8q(1-q)a^2+O_q(a^4).

$$

Since $\sum_{j\le n}a_j^2=\log(n+1)+O(1)$ and $\sum_j a_j^4<\infty$,

$$

 A_{q,n}\asymp_q (n+1)^{-8q(1-q)}.
 \tag{4.1}

$$

Take, for example, $q=1/10$; the exponent is $0.72<1$, so this sequence is not summable.

This is also a statement about genuine spatial noise. Convolve both source measures with the common uniform density on $[-r,r]$. For $r=2^{-n}$, a source in a level-$n$ cell $C$ contributes $(2r)^{-1}$ at every point of that same cell. Thus their observed densities satisfy $p_r^i(x)\ge\nu^i(C)/(2r)$ for $x\in C$, and

$$

 \int(p_r^0)^{1-q}(p_r^1)^q\,dx\ge\frac12 A_{q,n}.
 \tag{4.2}

$$

For $2^{-n}\le r\le2^{-n+1}$, the same proof gives the lower bound $A_{q,n}/4$. Hence, for $q=1/10$,

$$

 \int_0^{1/2}\left[\int(p_r^0)^{1-q}(p_r^1)^qdx\right]
                         \frac{dr}{r}=\infty.
 \tag{4.3}

$$

The Bayes uncertainty does have a finite Dini integral, by (3.2) and the compact-noise posterior-coupling argument.

## Exact limitation

These measures have no kinetic time evolution. They are not asserted to satisfy the forward equation, the actual moment-pressure identities, or the actual Fourier estimates. In particular, making a time-independent product with a broad smooth velocity law would not repair that missing dynamical condition. The construction excludes only an inference from the stated static measure properties to extreme-Rényi Dini control.
