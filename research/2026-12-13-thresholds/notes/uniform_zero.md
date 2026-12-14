# A dimension-free lower positive interval in the order

**13 December 2026.** Let $R=\Lambda/\lambda$.

**Proposition.** The original estimate holds in every dimension whenever

$$
                            0<s\le\frac{1}{8192 R}.
                            \tag{A}
$$

This is a sufficient condition. The Hölder exponent and norm constant may depend on the full fixed tuple, including dimension. No optimality is claimed.

This note also records my review of the small-order argument. I checked the exact target in the root checkpoint and the following complete sources under research/2026-12-11-kinetic-continuation/notes, including their Git blob hashes.

| Source | Git blob |
|---|---|
| kinetic_occupation_compactness.md (KOC39) | 468ce0fb22a01da028b84de90ea0b6638959d55a |
| positive_pair_duhamel_linear_sector.md (PPD39) | 8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc |
| broad_flight_original_holder.md (BFO39) | c7537e36a06818053277ed0b7b95f4f158860832 |

The proof below replaces the absorption estimates of KOC39 and PPD39. It uses KOC39 §§3,5 and BFO39 §§1–3 for the projection and classical transfer. In particular, no unspecified dimensional smallness constant is needed after the new absorption step.

## 1. Normalization, positive energies and the starting bound

Write $\sigma=2s,\ p=1+\sigma,\ L=\sigma R,\ \kappa=|\mathbb S^{d-1}|,\ B=2\sqrt d$ and assume $L\le 1/4096$. In particular $\sigma\le1/2$. Multiply physical time and position by $\kappa\lambda/(\sigma B^\sigma)$, retaining the velocity. The new velocity jump compensator has density $q_t(w)|w|^{-d-\sigma}$ with

$$
 \frac{\sigma B^\sigma}{\kappa}\le q_t(w)\le\frac{L B^\sigma}{\kappa}.
$$

We need only the processes constructed in BFO39. They have $X'=V$, a full additive stable background with the lower multiplier, and excess jumps selected by thinning an independent homogeneous finite-rate Poisson proposal on a finite symmetric annulus. The rows are increment-even. Use the uncompensated finite-variation convention, possible since $\sigma<1$. The finite rate is allowed to vary without bound among the processes. The starting law is arbitrary, independent of the future drivers. We make no additional claim here about all history-dependent laws.

Let independent copies at the same time have differences $Y,W$ in position and velocity. The difference law has nonnegative Fourier transform $|\widehat\mu_t|^2$, where $\mu_t$ denotes the phase law. Write $G_a$ for the centered $d$-dimensional probability Gaussian of covariance $a^2 I$. Define

$$
 \mathcal K_{\tau,a,b}(Y,W)=G_a(Y+\tau W)G_b(W),
 \quad e_t(a,b)=\mathbb E\mathcal K_{0,a,b}(Y_t,W_t),
 \quad E(a,b)=\int_0^1 t^{2N}e_t(a,b)\,dt
$$

with $N\sigma>(p+1)d+3$. The expectation of the sheared Gaussian is the integral of

$$
 e^{-D_{\tau,a,b}/2},\qquad D_{\tau,a,b}=a^2|\xi|^2+b^2|\eta-\tau\xi|^2
$$

against $(2\pi)^{-2d}|\widehat\mu_t(\xi,\eta)|^2d\xi\,d\eta$. It decreases with either width at fixed shear. For each $r>0$ use $A=8,\ a=Ar^p$, and put

$$
 F(r)=E(a,r),\quad S(r)=\sum_{j\ge0}2^{-j\sigma}E(a,2^j r),
 \quad M_F=\sup_{r>0} r^{1/4}F(r),\quad M_S=\sup_{r>0} r^{1/4}S(r).
$$

**Finiteness before absorption.** For an individual process with finite proposal rate, both suprema are finite. Indeed free flight with just the additive background for duration $u>0$ has a phase transition density bounded by $C_* u^{-(p+1)d/\sigma}$. To see this, the characteristic function of the additive phase increment after subtracting the initial flight is

$$
 \exp\Big[-c_{d,\sigma}\int_0^u|\eta+l\xi|^\sigma dl\Big]
$$

by the Poisson formula and the radial stable intensity (the integral of $1-\cos(w_1)$ against that intensity is finite and positive). The exponent integral is at least $c' u(|\eta|^\sigma+|u\xi|^\sigma)$ by scaling and compactness on the unit sphere in $(\eta,u\xi)$. Fourier inversion gives the claimed bound. Conditional on $m$ proposal times and marks up to $t$, a gap of length at least $t/(m+1)$ is available, with background increments still independent. After this gap, free flight with additive background contracts the density supremum by the determinant-one shear and convolution. Each proposal at most doubles the bound since each submeasure retained or translated by its fixed mark is dominated before translation by the incoming law. Hence the phase density bound is at most

$$
 C_* t^{-(p+1)d/\sigma}
 \mathbb E[2^m(m+1)^{(p+1)d/\sigma}].
$$

The last expectation is bounded for $0<t\le1$ at each fixed proposal rate. This suffices since $e_t$ is at most the density supremum and $N$ is large. For $r\ge1$ use instead $F(r)\le C_* r^{-(p+1)d}$. Finally $S(r)\le F(r)/(1-2^{-\sigma})$.

Below $C_*$ can depend on the fixed tuple and $N$, independently of scale, proposal rate, annulus, starting law and thinning rule. The proof uses the finiteness just established to allow smaller radii on the right side of estimates, and absorbs them uniformly. Only explicit constants multiply the quantities requiring absorption.

## 2. Dimension-free control of the paired generator

Take $b\ge r,\ 0\le\tau\le r^\sigma$. Write $\mathcal K=\mathcal K_{\tau,a,b}=\Gamma*\Gamma$ where $\Gamma=\mathcal K_{\tau,a/\sqrt2,b/\sqrt2}$ is even under simultaneous reflection. At a fixed clock suppress $t$ and put $m=\Gamma*\mu$. For the first copy let $\mu_w$ denote its law weighted by its actual row $q_t(w)$ at the pre-state. Then $0\le\Gamma*\mu_w\le (LB^\sigma/\kappa)m$. The sender-weighted increment for the jump $w$ in the two-copy formula is exactly

$$
 \int(\Gamma*\mu_w)(z)\,[m(z+(0,w))-m(z)]\,dz .
$$

Indeed one convolves one Gaussian factor against each copy using independence. Its absolute value is bounded by
$(LB^\sigma/\kappa)\|m\|_2\|m(\cdot+(0,w))-m\|_2$.
The other copy obeys the same estimate. For $w=\rho\omega$, average the squared second norm over uniform directions $\omega$. By Plancherel and $|e^{ix}-1|\le |x|$ this is at most

$$
 \frac{\rho^2}{d}\int |\eta|^2 e^{-D_{\tau,a,b}/2}
          |\widehat\mu|^2\frac{d\xi\,d\eta}{(2\pi)^{2d}}
 \le \frac{4\rho^2}{d r^2}
       \mathbb E\mathcal K_{\tau,a/2,b/2}.
$$

Here $r^2|\eta|^2\le2D_{\tau,a,b}$ and $2x e^{-3x/8}\le4$ for $x\ge0$. Also $\|m\|_2^2=\mathbb E\mathcal K\le\mathbb E\mathcal K_{\tau,a/2,b/2}$. Cauchy–Schwarz in direction gives for one copy on $|w|\le Br$ the upper bound

$$
 \frac{2LB^\sigma}{r\sqrt d}\int_0^{Br}\rho^{-\sigma}d\rho\,
 \mathbb E\mathcal K_{\tau,a/2,b/2}
 \le8 L r^{-\sigma}\mathbb E\mathcal K_{\tau,a/2,b/2}.
$$

Thus both copies together cost at most $16L r^{-\sigma}$ times the smaller-width expectation. The directional averaging was applied only after bounding the actual multiplier by its pointwise upper bound.

On the outer region use the positive mixture

$$
 \frac{B^\sigma\mathbf1_{\{|w|\ge Br\}}}{\kappa}|w|^{-d-\sigma}
 \le 4 \int_r^\infty G_t(w)\frac{dt}{t^{1+\sigma}}.
 \tag{B}
$$

For completeness, with $z=d/2,\ u=\sigma/2$, substitution $y=|w|^2/(2t^2)$ shows that the full radial density on the left at nonzero $w$ equals the integral from zero to infinity on the right without the factor $4$, multiplied by $2^\sigma z^u\Gamma(z)/\Gamma(z+u)$. This multiplier is at most $\sqrt2(1+u/z)^{1-u}\le 3\sqrt2/2$. Indeed for a unit-rate Gamma variable of shape $z+u$, Jensen's inequality applied to its $(1-u)$ power gives $\Gamma(z+1)/\Gamma(z+u)\le (z+u)^{1-u}$. When $|w|\ge Br$, retaining $t\ge r$ retains at least the probability of $y\le2d$ for that Gamma law. By Markov's inequality the probability is at least $1-(z+u)/(2d)\ge5/8$. These bounds give (B).

After majorizing the gain by (B), convolution acts on $W$ with $Y$ fixed. The extra Fourier factor is $e^{-t^2|\eta|^2/2}$ for $\eta$ dual to $W$. Its averaged contribution decreases as $t$ increases. Integrating over $[2^k r,2^{k+1}r]$ and using $\log 2<1$ gives the following upper bound on the total outer gain for both copies, where $R_k=2^k r$:

$$
 8L r^{-\sigma}\sum_{k\ge0}2^{-k\sigma}
 \mathbb E[(\mathcal K_{\tau,a,b}*_{W} G_{R_k})(Y,W)] .
 \tag{C}
$$

The outer loss has magnitude at least $2r^{-\sigma}\mathbb E\mathcal K_{\tau,a,b}$, from the normalized lower bound on both rows.

## 3. Dissipation at matching velocity width

Take $b=r,\ \tau=0,\ 0<r\le1$. In the expectation of the transport term $W\cdot\nabla_Y\mathcal K_{0,a,r}$ its Fourier multiplier has absolute value $r^2|\xi\cdot\eta|e^{-D/2}$, where $D=D_{0,a,r}$. This follows by transforming the test and requires no velocity moments. Since

$$
 r^2|\xi\cdot\eta|e^{-D/2}
 \le \frac{r}{2a}D e^{-D/2}\le\frac{r^{-\sigma}}{2A}e^{-D/8}
$$

by $\sup_{x\ge0}x e^{-3x/8}<1$, the cost is at most $r^{-\sigma}/(2A)$ times the expectation at half widths.

Now integrate the two-copy jump formula against $t^{2N}$. The relative transport term is bounded at each fixed width, and the jump terms are integrable by finite variation on small marks and finite rate on large ones. Independent copies almost surely have no simultaneous marks, by restriction to annuli. These bounds also justify applying the formula without initial moment conditions. On multiplying by $r^\sigma$, the differentiated time weight costs at most $C_*+\tfrac14 F(r)$. Indeed above time $r^{\sigma/2}$ it costs $2N r^{\sigma/2}F(r)$, absorbed for sufficiently small $r$, and the earlier part follows from $e_t\le C_*r^{-(p+1)d}$. For $r$ away from zero the entire bound is trivial by this estimate.

In (C) the resulting width in $W$ is at least $R_k=2^kr$. Both half-width terms are controlled after time integration by $F(r/2)$, since $A(r/2)^p\le a/2$. Dropping the nonnegative terminal term gives

$$
 \tfrac74 F(r)\le C_*+\big(\tfrac1{2A}+16L\big)F(r/2)+8L S(r).
$$

As $2^{1/4}(1/(2A)+16L)<1/4$, multiplying by $r^{1/4}$, taking suprema and using the trivial bound for $r\ge1$ proves

$$
                    M_F\le C_*+8L M_S .
                    \tag{D}
$$

## 4. Transport and the off-scale widths

For $j\ge1$ take $b=2^j r$ and $h=r^\sigma$, $0<r\le1$. For any $M\ge0$ define $T_M$ by weighting the expectation of $\mathcal K_{\tau,a/2,b/2}*_{W} G_M$ by $t^{2N}$, integrating the observation of $(Y_t,W_t)$ over $[0,1]$, and averaging $\tau$ uniformly over $[0,h]$. Take $G_0$ to be the unit atom at zero.

At terminal time $t>2r^{\sigma/2}$ apply the jump formula from $t-l$ to $t$, with $l$ uniform in $[0,h]$ and the test at clock $u$ given by $\mathcal K_{t-u,a,b}$. Its transport derivative is zero. Use §2, discarding the negative loss. The earlier times cost $C_*$ by the trivial terminal estimate. For small enough $r$, $t^{2N}\le2(t-\tau)^{2N}$ on the later part, and for larger $r$ one can use the trivial estimate throughout. Averaging in $l$ gives weight $1-\tau/h\le1$ for the accumulated jump bounds. Thus translating the time variable and extending the positive upper bounds, then decreasing both widths to half their values when necessary by Fourier monotonicity, gives

$$
 E(a,b)\le C_*+2(1+16L)T_0+16L\sum_{k\ge0}2^{-k\sigma}T_{R_k}.
 \tag{E}
$$

The Fourier multiplier in $T_M$ is the average of

$$
 \exp\big[-(D_{\tau,a,b}/4+M^2|\eta|^2)/2\big]
$$

against the common nonnegative measure $(2\pi)^{-2d} t^{2N}|\widehat\mu_t|^2\,dt\,d\xi\,d\eta$. Set
$\beta=2^{-j/2}$, $r'=r2^{j/(2p)}$, $a'=A(r')^p=a/\beta$,
$m_j=\min(1,8A2^{-j/2})$. Then

$$
 T_M\le2E(a'/4,\max(r'/4,M))+2m_j E(a/4,\max(r/4,M)).
 \tag{F}
$$

Indeed on $|\xi|\le\beta/a$ we have $a'|\xi|\le1$ and $r'\tau|\xi|\le1/A$. It follows that

$$
 (a'^2|\xi|^2+r'^2|\eta|^2)/16
 \le D_{\tau,a,b}/4+(1+2/A^2)/16.
$$

Hence the first term suffices since $e^{(1+2/A^2)/32}<2$. On $|\xi|>\beta/a$, we have $r^2|\eta|^2\le2b^2|\eta-\tau\xi|^2+2 A^{-2}a^2|\xi|^2$. Thus

$$
 D_{\tau,a,b}/4\ge
 (a^2|\xi|^2+r^2|\eta|^2)/16+b^2|\eta-\tau\xi|^2/8.
$$

The average of $e^{-b^2|\eta-\tau\xi|^2/16}$ is at most $\min(1,4\sqrt\pi/(hb|\xi|))\le m_j$ by integration in the direction of $\xi$. This proves (F).

In (F) reduce the two spatial widths further to $A(r'/4)^p,\ A(r/4)^p$ by monotonicity. In (E) for $k<j$ ignore the width $R_k$, and for $k\ge j$ it is at least $2^{k-j}r'/4$ and $2^{k-j}r/4$. Consequently

$$
\begin{aligned}
 E(a,b)\le C_*&
 +[4(1+16L)+32Lj](F(r'/4)+m_j F(r/4))\\
 &+32L(S(r'/4)+m_j S(r/4)).
\end{aligned}
\tag{G}
$$

## 5. Absorption

We have $(r/r')^{1/4}\le2^{-j/12}$ since $p\le3/2$. For $u_j=2^{-j/12}$,

$$
 \sum_{j\ge1}(u_j+m_j)\le36,\qquad
 \sum_{j\ge1} j(u_j+m_j)\le36^2.
$$

Indeed $\sum u_j<18$, $\sum j u_j<320$ by the geometric formulas. The choice of $A$ gives $m_{12+l}=2^{-l/2}$ for $l\ge1$, so $\sum m_j\le15$ and $\sum j m_j\le78+36+9$.

Multiply (G) by $r^{1/4}2^{-j\sigma}$ and sum over $j\ge1$, retaining the full geometric decay on $C_*$. The term at $j=0$ is just $r^{1/4}F(r)$. The change from $r$ to $r/4$ costs $\sqrt2$ in the weighted norm. The range $r\ge1$ contributes only to $C_*$. By (G),

$$
\begin{aligned}
 M_S &\le C_*+
 \big[1+\sqrt2\big(4(1+16L)\cdot36+32L\cdot36^2\big)\big] M_F
 +32\sqrt2\cdot36 L M_S\\
 &\le C_*+240 M_F+1800 L M_S .
\end{aligned}
$$

Substituting (D) gives a combined coefficient at most $3720L\le3720/4096<1$. The finiteness in §1 justifies absorption. We obtain $F(r)\le C_* r^{-1/4}$ uniformly over the processes specified in §1. This is the instance of KOC39 (7) needed in BFO39, with the explicit sufficient condition (A).

## 6. Application and independent check of the supporting chain

I reconstructed the remaining implications as follows. The bound just proved is the last step requiring any smallness. Changing the clock normalization contributes only constants depending on the fixed tuple in what follows.

1. **Projection.** In KOC39 §§3,5 a transported exponential avoids any assumption on velocity moments. The Fourier equation for $t^N\widehat\mu_t$ has source from the differentiated weight and the collision operator. For each $w$, the measure weighted by its predictable row is dominated by $(LB^\sigma/\kappa)\mu_t$. Gaussian majorization in frequency and positivity in physical space bound its squared transform on $|\xi|\le1/a$, $|\eta|\le3/r$ by a fixed multiple of $e_t(a,r)$. Evenness permits the factor $\min(2,C|w|^2/r^2)$, giving a source norm after multiplication by $r^\sigma$ bounded by $C_*(1+\sqrt{F(r)})$ by Minkowski and the same time split as in §3. For $1/(2a)\le|\xi|\le1/a$ the characteristic interval of length $r^\sigma$ intersects $|\eta|\le r^{-1/4}$ in length at most $4ar^{-1/4}$ at fixed translated frequency. The resulting factor $4A r^{3/4}$ times $1+F(r)$ gives summable $O_*(r^{1/2})$ squared norms. The high velocity frequency remainder for smooth compactly supported velocity weights is summable by rapid decay. Thus these weighted spatial marginals have uniformly bounded $L^2$ densities on positive-age bands. Bounded frequencies have uniform time continuity by the jump formula, and uniform frequency continuity by spatial tightness for tight starts. The required conditional maximal bound follows by counting jumps above a threshold and bounding the absolute variation below, using $\sigma<1$. This yields strong $L^2$ compactness, and tightness and velocity truncation give strong $L^1$ compactness for the unweighted spatial occupations.
2. **Positive limits.** BFO39 §1 uses actual full stable background plus finite-rate excess, exactly the laws needed in its later reduction. A broad background jump from bounded pre-states may be thinned to a uniform absolute velocity in $B_{D_0/h}$ for a fixed large $D_0$ at rate $c h^\sigma$. The first selected jump gives a submeasure with lower time intensity by the bounded pre-state probability and the $O_*(h^\sigma)$ chance of prior selection. No future conditioning enters the selection. The event of remaining within $B_0 h^{1/\sigma}$ of the new velocity for time $2h$ has conditional probability at least $1/2$ for $B_0$ large. Dividing the recorded mass by $c h^\sigma$ and averaging flight durations over $[h,2h]$ gives measures dominated by the actual spatial occupations times $(c h^{1+\sigma})^{-1}$. Their densities have $L^2$ norm bounded independently of $h$. Indeed in cubes of velocity side $r=h^{1/\sigma}$ each launch mass is $O_*((hr)^d)$ and the rescaled velocity-weighted occupation bound costs $(hr)^{-d/2}$ per conditional law. The retained tubes have bounded overlap at normalized times $1\le\tau\le2$. Summing squared masses and changing launch times to observation times gives the stated uniform bound. The uniform velocity gives the lower test bound on each trimmed finite box with an error controlled by a modulus at $2B_0hr$. Approximate an arbitrary positive-measure set by a continuous test in $L^2$ and $L^1$ before fixing $h$. This order makes the lower occupation bound uniform over the sequence, even for sets with empty interior. Two strong limits must then overlap.
3. **Classical transfer.** In BFO39 §2 local classical regularity and $\sigma<1$ allow continuous inner extremal inequalities after trimming the true tail. Fubini handles essential exterior and source bounds before continuity extends the buffered inequalities. The characteristic penalties with $\alpha<q<\sigma$ cost $O_*(r^{\alpha-\sigma})$ at the winning points, with integrable outer growth. Their time integration over $r^\sigma$ converts any equal-time exponent into the requested Euclidean one. The failure sequence can consequently maximize a buffered slice quotient. The ratio $b_n^{1/\sigma}/r_n$ of buffered to actual scale diverges, and the normalized squared exit cost $A_n^{-2}R_n^{-\sigma}$ vanishes since $2\alpha_n<\sigma/2$. The inner smooth cutoff at each stage does not require a uniform derivative bound. The sign of transport after reversing time and reflecting position is correct. Interpolating the two paired annular extrema supplies an actual measurable even row with the full stable background and finite-rate excess. The approximation error tends to zero on the box.
4. **Stopping.** BFO39 §3 applies the jump formula up to the actual exit, retaining the overshoot. The terminal squared gap has upper limit one by the equal-time quotient and uniform integrability from the maximal tail bound. The mean gap tends to one by the drift estimate. Independence forces both variances to zero. Isometry thus bounds all stopped jump squares, and the stable lower bound on a common postvelocity ball forces the same clipped spatial average to approach zero and one under the respective full spatial occupations. Sending the velocity cutoff to infinity after the sequence limit contradicts their overlap.

**Review verdict on KOC39, PPD39, BFO39 — NO_GAP_FOUND.** I checked the three notes in full, including PPD39's positivity before Fourier restriction, fixed-tuple stellar constants and dyadic reindexing. The earlier qualitative result with unspecified dimensional constant follows as stated. The numerical bound in (A) uses the new estimates §§1–5 above. This is a written AI review of the prior work and a self-check of the new bound. No formal or external verification is implied. The original definition is used with interior classical regularity as in BFO39. No extra regularity of the kernel is imposed.
