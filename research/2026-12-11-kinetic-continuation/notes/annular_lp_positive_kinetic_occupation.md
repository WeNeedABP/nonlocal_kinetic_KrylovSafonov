# Kinetic averaging with an annular multiplier moment

**APO39 v1, 11 December 2026. Restricted target theorem.**
This is a one-copy $L^p$ variant of PPD39's positive transport argument.
It replaces the pointwise upper multiplier in the order condition by an
annular moment. The pointwise upper bound of the original problem is
still assumed. In particular, the constant in the conclusion may still
depend on it.

Fix $1<p\le2$, $\gamma=(p-1)/p$, $\sigma=2s$, $P=1+\sigma$.
At almost every physical sender write
$k(w)=|w|^{d+\sigma}K(t,x,v,v+w)$. Assume, in addition to the problem's
hypotheses, that
$$
 \sup_{R>0}\big(\fint_{R<|w|\le2R}k(w)^p\,dw\big)^{1/p}\le M.
                                                               \tag{1}
$$
The same restriction can instead hold only for $0<R\le R_0$, with
an additional fixed dependence on $R_0>0$. There is $c_d>0$ such that
the desired Euclidean interior Hölder conclusion holds if
$$
                   \sigma M/\lambda\le c_d\gamma.              \tag{2}
$$
Constants may depend on $p,M$ and the fixed parameters of the problem.
At $p=2$, $M=\Lambda$ this also gives an independent linear-sector
derivation. As a second corollary, normalize $\theta=\lambda/\Lambda$,
and assume only the annular **mean** of $k/\Lambda$ is at most
$m\in[\theta,1]$. Then one may take
$$
              \sigma\le c'_d\frac{\theta}{m\log(e/m)}.         \tag{3}
$$
Indeed take $p=1+1/\log(e/m)$, for which $M=\Lambda m^{1/p}\le e\Lambda m$,
$\gamma\ge1/(2\log(e/m))$. All uses here are uniform as $p\downarrow1$
in the order criterion only. Neither (2) nor (3) needs a coherent
choice of the rough regions across senders or scales.

Dependencies: KOC39 v1, Git `468ce0fb22a01da028b84de90ea0b6638959d55a`;
BFO39 v1, Git `c7537e36a06818053277ed0b7b95f4f158860832`;
PPD39 v1, Git `8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc`.
Only the KOC39 normalization, elementary bounded-start tightness and
the BFO39 positivity and contradiction argument are needed below.
The averaging and absorption estimates are proved here.

## 1. Occupation setting and annular gain

Use KOC39's flight $X'=V$ and its predictable, increment-even, pure-jump
laws with multiplier $\sigma\le q\le\sigma\Lambda/\lambda$.
The normalizing multiplication of time and position by $\lambda/\sigma$
makes the bound (1) become $L=\sigma M/\lambda$. Assume throughout this
occupation proof that the bound holds at every scale and almost every
sender history. We take $c_d$ small so $\sigma\le1/2$. Denote the phase
law by $\mu_t$ and the product probability Gaussian of width $a$ in
position and $b$ in velocity by $G_{a,b}$. A single-width Gaussian on
$\mathbb R^d$ is $G_b$. Put
$$
 H(a,b)=\|t^N G_{a,b}*\mu_t\|_{L^p(dt\,dx\,dv)},\quad
 F(r)=H(A r^P,r),\quad S(r)=\sum_{k\ge0}2^{-k\sigma}H(A r^P,2^k r)
$$
on $0<t<1$, with $A\ge1$ fixed large dimensionally and $N$ a large
fixed integer depending on the tuple. Increasing a width decreases
the norm by Gaussian convolution. Decreasing either by a fixed factor
costs at most a dimensional factor by pointwise Gaussian comparison.
The same observations apply without the time weight at each time.

Let $J_R(t)$ be the positive received phase measure from jumps on
$R<|w|\le2R$, namely the expectation of the pushforward by
$(X_{t-},V_{t-}+w)$ of $q_t(w)|w|^{-d-\sigma}dw$ on that annulus.
For all widths,
$$
 \|G_{a,b}*J_R(t)\|_p\le C_d L R^{-\sigma}
                  \|G_{a,\max(b,R)}*\mu_t\|_p.                 \tag{4}
$$
Here and in such deterministic-time formulae it suffices to work for
almost every $t$. If $b\ge R$, use the total annular bound and
pointwise Gaussian enlargement. Otherwise first smooth in $x$ only.
At each $x$ partition sending velocities into cubes $Q$ of side $R$
and put $m_Q(x)=\int G_a(x-y)1_Q(u)\,d\mu_t(y,u)$.
The received velocity density from this cube is supported in $5Q$
(up to its null boundary), and has $L^p_v$ norm at most
$C_d L R^{-\sigma-d\gamma}m_Q(x)$ by Minkowski and (1).
The cubes $5Q$ have bounded overlap, while on $Q$ the $G_R$
velocity convolution of the sending measure is at least
$c_d R^{-d}m_Q(x)$. Raising to $p$, summing and integrating in $x$
proves (4) before any final velocity smoothing. That smoothing is an
$L^p$ contraction. No source-receiver symmetry has been assumed.

## 2. Loss at the fine scale

Write $a=A r^P$, $0<r\le1$, $f=G_{a,r}*\mu_t$, $D=\partial_t+v\cdot\nabla_x$.
In distribution form the jump formula gives
$$
 D f\le -c_d r^{-\sigma} f
    +C_d(A^{-1}+L)r^{-\sigma} G_{2a,2r}*\mu_t
    +\sum_{k\ge0}G_{a,r}*J_{2^k r}.                            \tag{5}
$$
Indeed the loss is the sender rate for $|w|>r$, bounded below by
$|\mathbb S^{d-1}|r^{-\sigma}$. Transport of the difference costs $C_d r/a$
times the enlarged Gaussian. Evenness and the Hessian estimate on
$|w|\le r$ give $C_d L r^{-\sigma}$ times that Gaussian by summing
the annular first moments of $q$ against $|w|^2$.

For clarity, at fixed widths the equality preceding (5) with its exact
signed right side holds distributionally with that side in $L^p$.
This follows by testing the jump equation against a Gaussian convolution,
or by spatial truncation and passage to the limit. For the latter,
the transport difference is bounded by the Gaussian estimate above,
and $v$ multiplying any fixed compactly supported observation test is
bounded. Inner and outer jump terms have the indicated absolute bounds
after pairing, including a finite upper bound on the sender rate. Upon
changing variables $x\mapsto x+tv$ the equation is a time derivative
with $L^p$ right side. The time chain rule for $\|f\|_p^p$ thus follows
by the ordinary integral formula on almost every characteristic and
Hölder's inequality. No velocity moment is needed.

Multiply (5) by $t^{Np} f^{p-1}$ and integrate. Discard the nonnegative
final term. For $t\ge r^{\sigma/2}$ the time-weight derivative, after
multiplication by $r^\sigma$, costs at most $N r^{\sigma/2}F(r)^p$,
absorbable for small $r$. For earlier times use
$\|f\|_p^p\le C_d r^{-d(P+1)(p-1)}$ and choose for instance
$N\sigma>10(d+1)$. Throughout, a star allows dependence on all fixed
parameters. After using (4) the inequality reads
$$
 c_d F(r)^p\le C_*+C_d(A^{-1}+L)F(r)^p+C_d L F(r)^{p-1}S(r).
$$
Choose $A$ large dimensionally and $L$ sufficiently small. If $F(r)<1$
nothing further is required, and otherwise divide by $F(r)^{p-1}$.
The bounded-away-from-zero radii use the trivial Gaussian estimate. Thus
$$
                    F(r)\le C_*+C_d L S(r).                    \tag{6}
$$

## 3. A free-transport averaging estimate in $L^p$

Write $b=2^j r$, $j\ge0$, $h=r^\sigma$, $\beta=2^{-j/2}$,
$r'=r2^{j/(2P)}$, $a'=A(r')^P=a/\beta$.
Let $T_s$ shift a phase measure forward by $(x,v)\mapsto(x+sv,v)$.
For a time-indexed measure $g$, extended by zero off $[0,1]$, define
$$
 \mathcal A_{a,b}g(t)=\fint_0^h G_{a,b}*T_s g(t-s)\,ds.
$$
For fixed dimensional $0<c\ll1$,
$$
 \|\mathcal A_{a,b}g\|_p\le C_d\|G_{c a',c r'}*g\|_p+
            C_d 2^{-j\gamma/2}\|G_{c a,c r}*g\|_p.             \tag{7}
$$
All convolutions on the right are only in phase. The estimate is
unchanged if the integrand has a scalar weight bounded by one
depending on $s$, or if the two output Gaussian widths are enlarged
by a factor two.

To check (7), use a smooth position-frequency cutoff equal to one on
$|\xi|\le\beta/a$ and zero on $|\xi|\ge2\beta/a$. For the low part
factor out the first input smoothing on the right. In Fourier variables
the residual multiplier acting after the shear is
$$
 \chi(a'\xi)\exp[-(a^2|\xi|^2+b^2|\eta|^2)/2
                +c^2((a')^2|\xi|^2+(r')^2|\eta+s\xi|^2)/2].
$$
Its convolution kernel has uniformly bounded $L^1$ norm, since in
variables $a'\xi,b\eta$ the spatial support is fixed, $r'/b\le1$,
$r'h/a'\le1$, and every fixed-order derivative has uniform Gaussian
decay in the second variable. For example, integrate by parts to
order $2d+2$ in the inverse Fourier formula. Time translations and
free transport preserve all the norms. For the high part factor the
second input smoothing and first omit the high cutoff. The same
argument in variables $a\xi,b\eta$, now with Gaussian decay in both,
gives uniform $L^1$ operator norm. Restoring $1-\chi(a'\xi)$ costs
a fixed factor. This establishes the required high-part endpoint at one.

At exponent two the high multiplier has bound
$C_d1_{|\xi|\ge\beta/a}\exp(-c_d b^2|\eta|^2)$.
Use Jensen in $s$, change to $\eta'=\eta+s\xi$ and translate time.
The average of the Gaussian for fixed $\xi,\eta'$ is at most
$C_d/(hb|\xi|)\le C_d A 2^{-j/2}$. This bounds the **squared**
operator norm by Plancherel. Interpolation of these linear operators
between one and two gives the factor $C_d 2^{-j\gamma/2}$ in (7).
The operator is acting on the already smoothed input, with the
displayed compensating factors built into its kernel, so this
interpolation requires no interpolation of spaces of measures.

## 4. Positive Duhamel and summation

For $t>h$ use the positive test
$G_{a,b}(x-X_u-(t-u)V_u,v-V_u)$ on $t-l\le u\le t$.
Average $l$ uniformly over $[0,h]$. The transport cancels. The
large-mark subtractions are nonpositive and can be dropped. The
inner paired Hessian estimate is valid at every lag $s=t-u\le h$
because $sr\le a$, $r\le b$. Thus the result is bounded above by
$$
 \mathcal A_{a,b}\mu+C_d L\mathcal A_{2a,2b}\mu+
                 h\sum_{k\ge0}\mathcal A_{a,b}J_{2^k r}.      \tag{8}
$$
The left side is $G_{a,b}*\mu_t$. To include $t^N$, bound the left
side trivially until $t=2r^{\sigma/2}$. Thereafter replace inputs on
the right by their own weighted versions at $t-s$, with an outer
factor two for all sufficiently small $r$. This uses positivity
**before** applying the frequency projection. Apply (7) and then
(4) to each input. For the low frequencies, $R=2^k r\le r'$ costs
at most $C_d L R^{-\sigma} F(r')$ before the time factor by (4);
there are at most $j+1$ such terms. For $R>r'$ sum by shifting
the index downward by $\lceil j/(2P)\rceil$, as in PPD39.
For high frequencies the analogous sum uses $S(r)$ directly.
Fixed changes of input widths cost only dimensional factors. Hence
$$
 H(a,2^j r)\le C_*+ C_d(1+L(j+1))F(r')+C_d L S(r')
       + C_d 2^{-j\gamma/2}\big((1+L) F(r)+L S(r)\big).       \tag{9}
$$
The additive star is independent of $j$.

Put $\delta=\gamma/4$ and let $M_F,M_S$ be the suprema of
$r^\delta F(r),r^\delta S(r)$ over $r\ge r_0>0$. These are finite
by Gaussian bounds, and the large radii are uniformly bounded.
Multiply (9) by $2^{-j\sigma}r^\delta$ and sum. The series of
$2^{-j\gamma/2}$ and of $2^{-j\delta/(2P)}$ cost $C_d/\gamma$,
or $C_d/\gamma^2$ with a factor $j+1$. Equations (6) and (9) give
$$
 M_S\le C_*+C_d(\gamma^{-1}+L\gamma^{-2})M_F
             + C_d L\gamma^{-1} M_S,\qquad
 M_F\le C_*+C_d L M_S .
$$
Condition (2), with $c_d$ sufficiently small, yields
$$
                      F(r)\le C_* r^{-\delta}.                \tag{10}
$$
All bounds on coefficients of unknowns here are dimensional. A
factor depending on $p$ other than those shown is harmless only in
the additive star or in the deductions after absorption.

## 5. Strong compactness of spatial occupations

For this step return to the full signed jump equation, using the fixed
upper bound. Let $J$ be its distributional jump right side, including
the sender subtraction. Directly by the paired Taylor estimate on
$|w|\le r$ and (4) plus the departure bound above $r$,
$$
 \|t^N G_{ca,cr}*J\|_p\le C_*r^{-\sigma} F(r).
$$
Here $c$ is the fixed number of (7). A frequency cutoff to
$1/(2a)\le|\xi|\le2/a$ with uniformly scaled smooth symbol gives
the high-part proof of (7) with gain $C_d (r/b)^\gamma$ at $b=1$
and fixed lower relative frequency $1/2$. This is exactly the
same proof with $2^{-j/2}$ in the **squared** $L^2$ estimate
replaced by $C_d r/b$. Apply it to the exact free-transport
Duhamel equation for $t^N\mu_t$, extended by zero at negative times,
with inputs $t^N\mu_t$ and
$h(t^N J+Nt^{N-1}\mu_t)$, the second with averaging weight $1-s/h$.
There is no initial atom because $N>0$. The differentiated weight
costs $C_*+C_*F(r)$ after multiplication by $h$, by splitting at
$r^{\sigma/2}$ as earlier. Negative-time extension avoids any
terminal-time boundary term for $0<t<1$. The formula follows directly
from testing the transported Gaussian. For the distributional input
$J$ the Gaussian factorization in (7) holds by testing first at each
time against Schwartz functions, or by finite inner truncation and
the paired Taylor bound for convergence after smoothing.

It follows that the $L^p$ norm of this spatial frequency band of
$t^NG_{a,1}*\mu_t$ is at most $C_*r^{\gamma-\delta}$.
Removing $G_a$ in position costs a constant by smooth compact
frequency localization. Average in $v$ against $1_{B_D}(v)$ for a
fixed $D$. The resulting spatial transform is that of
$t^N\int \psi_D(v)\mu_t(dx,dv)$ with $\psi_D=G_1*1_{B_D}$.
The resulting dyadic spatial-frequency bounds are summable in
$L^p(dt\,dx)$, since $a=A r^P$. The low-frequency piece is bounded
by mass. Thus on each positive time band these weighted projections
have uniform $L^p$ density bounds, and uniformly small high-pass tails.

For tight starts the low-frequency smooth cutoffs form a relatively
compact family in $L^p$ on that band. Indeed their spatial translates
are uniformly continuous in the supremum norm and their time
derivatives are uniformly bounded by the test equation, since
$|v|\psi_D$ is bounded and its smooth velocity weight has bounded
derivatives. The spatial tails are uniformly small by tightness of the
laws, the integrable rapid decay of the cutoff kernels and the uniform
supremum bound. This proves strong $L^p$ compactness and hence strong
$L^1$ compactness by tightness. Since $\psi_D\uparrow1$ as $D\to\infty$,
the full spatial occupations have densities and are relatively compact
in $L^1$. For velocities in any specified compact one may use a fixed
multiple of $\psi_D$ as a majorant, so the required positive-age
$L^p$ bound is available there as well.

## 6. Return to original classical solutions

BFO39 §1 applies to these densities. In its uniform velocity launch
of radius $D/h$ over duration $h$, write $r=h^{1/\sigma}$ and split
into cubes of side $r$ with masses $m_j\le C(hr)^d$. The lower and
annular upper assumptions survive the kinetic dilation on each cube.
For the quiet submeasure supported on tubes of bounded overlap, the
integral of the $p$th power in scaled time and physical space costs
at most $C_* (hr)^{-d(p-1)}\sum m_j^p\le C_*$. Averaging over
launches again uses Jensen. Thus BFO39's $L^2$ test approximation is
replaced by $L^{p/(p-1)}$ approximation of the bounded set indicator
together with $L^1$ approximation. This costs a fixed, possibly very
large constant, which is legitimate before choosing the flight age.
Every strong spatial limit has positive density almost everywhere,
so the spatial overlap cannot tend to zero.

One further change to BFO39 §§2–3 is necessary. The unconstrained
paired extremizers there need not satisfy (1). On each finite classical
stage, keep the original rescaled row on the selected finite annulus
and replace it by the lower constant elsewhere for the almost-everywhere
estimate. This decreases all the row moments. If the original bound
holds only to $R_0$, shorten the outer cutoff to, for example,
$\min(cR_n/4,R_0/(4r_n))$ in BFO39 notation. This is still at least
a fixed multiple of $R_n$ since $r_nR_n\le1$. Every annulus meeting
the retained marks then has original inner radius less than $R_0$.
There is no change to the vanishing tail argument. The small marks
are again approximated by the lower row with a vanishing error using
classical first derivatives at the fixed stage.

For pointwise realization use the set of even multipliers on the
retained annulus between the fixed bounds, extended by the floor,
satisfying all annular moment bounds. It is nonempty and weak-star
compact metrizable in bounded $L^\infty$: the moment restrictions
are intersections of weak-star closed constraints by $L^p$ duality.
Choose a countable dense list. The infimum of the absolute equation
residual over this list equals the infimum over the set by continuity
in the row. It is continuous in the sender because on the fixed finite
annulus the integrals have a common modulus of continuity for that
classical stage, and the exterior floor integral is also continuous
by the cutoff and first derivative bounds. Thus the almost-everywhere
error bound extends everywhere. Selecting the first listed row within
$1/n$ of the infimum gives a measurable deterministic finite-rate
adaptive remainder with all constraints intact. Outside the test
region take the floor. No continuity of the original row is needed.

The independent stopped laws, sharp weighted equal-time comparison,
vanishing energy, common spatial test and contradiction in BFO39
§§2–3 now apply without any further change. In particular the full
exterior of the original solutions entered before the tail cutoff,
and actual postjump exits remain present in the energy estimate.

**Status.** Written derivation and author self-check. The smallness in
(2) is used in two places, (6) and (9)–(10). The proof does not provide
the unrestricted target at arbitrary intermediate order and contrast.
