# Spatial compactness for kinetic occupations at small order

**KOC39, version 1.** Auxiliary theorem toward the exact target. This
argument estimates the genuine law, with no regularity of the multiplier
in any variable. It uses neither a phase density nor a common Markov
selection. All constants called dimensional may change from line to line.

## 1. Statement

Let $0<\sigma\le1/2$, $0<\theta\le1$, and suppose
$$
                 (\sigma/\theta)\log(e/\theta)\le c_d.       \tag{1}
$$
Consider any probability law on $[0,1]$ with $X'=V$ and pure jump
velocity, predictable compensator $q_t(w)|w|^{-d-\sigma}dw\,dt$,
$q_t(w)=q_t(-w)$, $\sigma\le q\le\sigma/\theta$, and zero drift
in the uncompensated finite variation convention. Initial conditions
can have any distribution. Write $\mu_t$ for its phase marginals.
The same estimates hold for deterministic starts at any translated time
and in any Galilean frame.

For every smooth compactly supported velocity weight $\psi$ and $a_0>0$,
the spatial occupation
$$
                dt\int \psi(v)\mu_t(dx,dv)
$$
has a density bounded uniformly in $L^2([a_0,1]\times\mathbb R^d)$.
With tight starts, these densities form a relatively compact family in
that space. In particular for bounded deterministic starts the full
spatial occupations (weight one) are relatively compact in $L^1$ on
that time band. Bounds may depend on the fixed parameters, weight and
time band. The estimates do not assert an unweighted full-phase density.

The normalization entails no restriction. For physical multipliers
in $[\lambda,\Lambda]$ set $\theta=\lambda/\Lambda$ and multiply
time and position by $\lambda/\sigma$. Reflection of position
converts backward flight to forward flight.

## 2. A paired energy inequality

Set $p=1+\sigma$, $a=A r^p$, with $A\ge1$ a large dimensional
constant, and $0<r\le1$. Use the product probability Gaussian $G_{a,b}$
in $(x,v)$ of widths $(a,b)$. Put
$$
 e_t(a,b)=\iint G_{a,b}(z-z')d\mu_t(z)d\mu_t(z'),\qquad
 E(a,b)=\int_0^1 t^{2N} e_t(a,b)dt,\qquad F(r)=E(A r^p,r).
$$
Here $N$ is an integer sufficiently large depending on $d,\sigma$.
By Fourier transformation $e$ is the integral of
$|\widehat\mu_t(\xi,\eta)|^2\exp[-(a^2|\xi|^2+b^2|\eta|^2)/2]$
up to the fixed Fourier constant. Thus it decreases with either width.
Another useful fact is
$$
 e_t(a,b)\asymp_d \int_{|\xi|\le1/a,\ |\eta|\le1/b}
                             |\widehat\mu_t|^2\,d\xi d\eta.    \tag{2}
$$
For the nontrivial upper bound cover frequency space by boxes of
widths comparable with $1/a,1/b$. The integral on each is bounded
by a dimensional multiple of the one at the origin. Indeed majorize
a small box by a translated product of triangular tents supported,
before translation, inside the displayed balls. Its inverse transform
before translation is nonnegative, so the integral against the transform
of the positive difference measure $\mu_t*\check\mu_t$ is largest
at zero. Sum with Gaussian weights. This also bounds integrals on
any fixed dilation of the frequency box. The latter upper bounds hold
for transforms of complex measures dominated by $C\mu_t$ with a
factor $C^2$, directly by Gaussian majorization in frequency and
positivity in physical space.

Apply the jump formula to two independent copies, testing their
difference by $G_{a,r}$. On taking expectations the transport term
is at most $C_d(r/a)e_t(a,r)$ by Gaussian enlargement and monotonicity.
For either jump term, the paired Taylor estimate on $|w|\le r$
costs at most $C_d(\sigma/\theta)r^{-\sigma} e_t(a,r)$, since
shifted Hessians are bounded by $C_d r^{-2}G_{a,2r}$.
The loss on $|w|>r$ is at least $|\mathbb S^{d-1}|r^{-\sigma}e_t(a,r)$.
On $b<|w|\le2b$, $b=2^j r$, $j\ge0$, the gain is at most
$$
                 C_d(\sigma/\theta)b^{-\sigma} e_t(a,b).
$$
Indeed the annular convolution with the velocity Gaussian of width
$r$ is bounded by $C_d b^{-\sigma}$ times the Gaussian of width
$4b$ before multiplying by the upper row bound. This follows from
the unit integral near the annulus and Gaussian decay outside $4b$.
All estimates use full marks. The derivatives and the relative
transport term are bounded at fixed widths, so localization removes
any initial moment requirement. Independent copies have no simultaneous
jumps, as follows first for each finite annular count.

Take $A$ large and $\sigma/\theta$ small dimensionally. Integrate
the differential inequality against $t^{2N}$ and discard the nonnegative
terminal energy. The initial end vanishes. For $t\ge r^{\sigma/2}$
the differentiated weight after multiplication by $r^\sigma$ costs
$2N r^{\sigma/2} F(r)$ and can be absorbed for sufficiently small $r$.
On the other part use $e_t(a,r)\le C_d r^{-(p+1)d}$ and take
$N\sigma>(p+1)d+3$. For the remaining bounded range of $r$ use
the same trivial estimate with a parameter-dependent constant. Hence
$$
 F(r)\le C_*+ C_d(\sigma/\theta)\sum_{j\ge0}
                      2^{-j\sigma} E(a,2^j r).                \tag{3}
$$
A star permits dependence on the fixed tuple. Only the dimensional
constant multiplies the scale sum.

## 3. Averaging with a finite time interval

Let $f(t,\xi,\eta)=t^N\widehat\mu_t(\xi,\eta)$ on $[0,1]$, zero at
negative times. In Fourier variables the equation is
$(\partial_t-\xi\cdot\nabla_\eta)f=g$, where
$$
 g=Nt^{N-1}\widehat\mu_t+
 t^N\int(\cos(\eta\cdot w)-1)
  \widehat{q_t(w)\mu_t}(\xi,\eta)|w|^{-d-\sigma}dw .
$$
Here the weighted measure means expectation of $q_t(w)$ against the
state, with the predictable left state at jump times. The formula
along characteristics follows directly by testing against the
transported exponential. This avoids differentiating a transform
of a measure without moments. Set $g=0$ for negative times.

For $|\xi|\le1/a,\ |\eta|\le 3/r$ the squared space-frequency and
time norm of $f$ is at most $C_d F(r)$ by (2). On that same box
$$
 r^{2\sigma}\|g\|_2^2\le C_d\theta^{-2}F(r)+C_* .           \tag{4}
$$
In fact for each $w$ use domination by $(\sigma/\theta)\mu_t$,
Minkowski, and integrate $C\min(1,|w|^2/r^2)$ against the stable
measure to get $C_d\theta^{-1}r^{-\sigma}$. For the differentiated
time weight split at $r^{\sigma/2}$ as above. The later portion costs
$C_d N^2 r^\sigma F(r)$ after the indicated multiplication, at most
$C_d F(r)$ for small $r$. Earlier times are bounded by the chosen
$N$ and the volume of the box. All larger $r$ are covered by $C_*$.

Take $b\ge r$ and $0<\beta\le1$. On
$\beta/a\le|\xi|\le1/a$, $|\eta|\le1/b$, use the characteristic
formula averaged over durations $0\le s\le h=r^\sigma$:
$$
 |f(t,\xi,\eta)|^2\le
 {2\over h}\int_0^h (|f|^2+h^2|g|^2)(t-s,\xi,\eta+s\xi)ds .
$$
Indeed average the squared two-term Duhamel estimate and apply
Cauchy--Schwarz on the integral term. The translated box stays in
$|\eta|\le3/r$. At fixed translated frequency the allowed $s$ have
length at most $2/(b|\xi|)$. Integrating in $t,\xi,\eta$ and using
(4) gives
$$
 \int_0^1\int_{\beta/a\le|\xi|\le1/a,\ |\eta|\le1/b}|f|^2
 \le C_d {A r\over b\beta}\{\theta^{-2} F(r)+C_*\}.         \tag{5}
$$
In particular the time integration gives a gain in just one direction
even in high dimension. No density in the other directions is needed.

## 4. Summation

For $b=2^j r$ split the box (2) at $\beta=2^{-j/2}$.
The low part is bounded by $C_d F(r2^{j/(2p)})$ by monotonicity,
using the same definition of $F$ for larger radii. The high part uses
(5) or the trivial box bound. Thus
$$
 E(a,2^j r)\le C_d F(r2^{j/(2p)})
 + C_d\min(1,\theta^{-2}2^{-j/2})F(r)+C_*2^{-j/2}.        \tag{6}
$$
Fix $\delta=1/4$. For $r_0>0$ take the finite supremum of
$r^\delta F(r)$ over $r\ge r_0$ (bounded also at infinity).
Multiply (3) by $r^\delta$ and use (6). The coefficient of this
supremum is at most
$$
 C_d {\sigma\over\theta}
 \sum_{j\ge0}\big(2^{-j\delta/(2p)}
                      +\min(1,\theta^{-2}2^{-j/2})\big)
 \le C'_d{\sigma\over\theta}\log(e/\theta).
$$
Choose $c_d$ small enough that this is at most $1/2$.
The part $r\ge1$ is bounded trivially. Sending $r_0$ down gives
$$
                            F(r)\le C_*r^{-1/4}.               \tag{7}
$$

## 5. Projection and compactness

For a fixed smooth compactly supported velocity weight, take its Fourier
transform and apply Cauchy--Schwarz with measure $|\widehat\psi|d\eta$.
On $|\eta|\le r^{-1/4}$ use (5) with $b=r^{1/4}$, $\beta=1/2$,
and (7). On the complement use $|f|\le1$ and rapid decay, paying
also the spatial box volume $C_d a^{-d}$. This bounds the integrated
squared transform of the weighted spatial projection on
$1/(2a)\le|\xi|\le1/a$ by $C_* r^{1/2}$, summable over dyadic
spatial frequencies. Low frequencies are bounded by mass. Plancherel
proves the claimed density bound after division by $t^N$ on the band.

At bounded spatial frequencies, the unweighted-in-time transforms of
these projections are uniformly Lipschitz in time by testing with
$e^{-i x\cdot\xi}\psi(v)$, whose transport and collision terms are
bounded there. Tight starts give uniform spatial tightness by the
maximal bound
$$
 \Pr(\sup_{s\le h}|V_s-V_0|>R)\le C_*hR^{-\sigma}.          \tag{8}
$$
Count marks larger than $R$ and bound the expected total variation of
smaller marks. The same argument holds conditionally after any stop.
This proves equicontinuity in frequency. Compactness on bounded
frequency sets and the summable tail give strong $L^2$ compactness.
Use tightness once more for strong $L^1$ compactness. For the full
spatial law, nonnegative compact velocity cutoffs increasing to one
give densities by monotone convergence and a uniform $L^1$ remainder
by (8) and tight starts.

This resolves a restricted occupation estimate. Without the smallness
in (1), absorption in (3)--(6) is missing. Positivity of limiting
occupations is a separate question handled in the companion argument.
