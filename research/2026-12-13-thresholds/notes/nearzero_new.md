# An explicit lower positive interval in the order

**13 December 2026.** Let $R=\Lambda/\lambda$ and set

$$
 K=\lceil 2\log_2(32d)\rceil,\qquad H_d=24+K.
$$

**Proposition.** The original estimate holds whenever

$$
                     0<s\le\frac{1}{256 R H_d}.
                     \tag{A}
$$

This is a sufficient condition. The Hölder exponent and norm constant may depend on the full fixed tuple. No optimality is claimed. The dependence on dimension in (A) is logarithmic.

This note also records my review of the small-order argument. I checked the exact target in the root checkpoint and the following complete sources under research/2026-12-11-kinetic-continuation/notes, including their Git blob hashes.

| Source | Git blob |
|---|---|
| kinetic_occupation_compactness.md (KOC39) | 468ce0fb22a01da028b84de90ea0b6638959d55a |
| positive_pair_duhamel_linear_sector.md (PPD39) | 8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc |
| broad_flight_original_holder.md (BFO39) | c7537e36a06818053277ed0b7b95f4f158860832 |

The proof below replaces the absorption estimates of KOC39 and PPD39. It uses KOC39 §§3,5 and BFO39 §§1–3 for the projection and classical transfer. In particular, no unspecified dimensional smallness constant is needed after the new absorption step.

## 1. Normalization and energies

Write $\sigma=2s,\ p=1+\sigma,\ L=\sigma R,\ \kappa=|\mathbb S^{d-1}|$ and assume $L H_d\le 1/128$. In particular $\sigma\le1/2$. Multiply physical time and position by $\kappa\lambda/\sigma$, retaining the velocity. The new velocity jump compensator has density $q_t(w)|w|^{-d-\sigma}$ with

$$
 \frac{\sigma}{\kappa}\le q_t(w)\le\frac{L}{\kappa}.
$$

Use the finite-variation pure jump laws of KOC39 with this normalization, zero uncompensated drift, $X'=V$ and predictable increment-even rows. Consider independent copies at the same time, with differences $Y,W$ in position and velocity. At any fixed time the difference law has nonnegative Fourier transform $|\widehat\mu|^2$, where $\mu$ denotes the phase law. Write $G_a$ for the centered $d$-dimensional probability Gaussian of covariance $a^2 I$. Define

$$
 \mathcal K_{\tau,a,b}(Y,W)=G_a(Y+\tau W)G_b(W),
 \quad e_t(a,b)=\mathbb E\mathcal K_{0,a,b}(Y_t,W_t),
 \quad E(a,b)=\int_0^1 t^{2N}e_t(a,b)\,dt
$$

with $N\sigma>(p+1)d+3$. We use Gaussian energies throughout, including positive shears. At fixed shear, translating any such Gaussian can only decrease its expectation compared with the centered one, by the Fourier formula. Adding a positive semidefinite matrix to the covariance of a centered Gaussian likewise decreases the expectation. These facts hold for any probability law, without a density assumption.

For each $r>0$ use $A=8d,\ a=Ar^p$ and put

$$
 F(r)=E(a,r),\qquad S(r)=\sum_{j\ge0}2^{-j\sigma}E(a,2^j r),
 \qquad D=\lceil\log_2(2\sqrt d)\rceil\le K .
$$

Below $C_*$ may depend arbitrarily on the fixed tuple and $N$, independently of scale and process. Only explicit constants multiply quantities requiring absorption.

## 2. Dimension control for the paired generator

First take $b\ge r$ and $0\le\tau\le r^\sigma$. For either copy pair opposite marks $w=\rho\omega$, $-w$ on $|w|\le r$. In the normalized coordinates $((Y+\tau W)/a,W/b)$ the derivative direction is $e=(\tau\omega/a,\omega/b)$, up to sign, with $|e|^2\le 2/r^2$. At an arbitrary intermediate shift the absolute second directional derivative is bounded by $3|e|^2$ times the Gaussian at that shift with **only the variance parallel to $e$ doubled** in these coordinates. Indeed if $u$ denotes the shifted component in that direction, the ratio after dividing by $|e|^2$ is bounded by $\sqrt 2(1+u^2)e^{-u^2/4}\le3$. Its expectation can therefore be bounded using the two covariance and translation comparisons in §1. We first take the absolute value and use $q\le L/\kappa$, before using the Fourier comparisons. Taylor's factor $1/2$ gives the upper bound for one copy

$$
 \frac{3L}{\kappa r^2}\int_{|w|\le r}|w|^2 |w|^{-d-\sigma}dw
 \ \mathbb E\mathcal K_{\tau,a,b}
 \le 2L r^{-\sigma}\mathbb E\mathcal K_{\tau,a,b}.
$$

Thus the two copies together cost at most $4L r^{-\sigma}$ times the original expectation.

On the outer region use the positive mixture

$$
 \frac{\mathbf1_{\{|w|\ge r\}}}{\kappa}|w|^{-d-\sigma}
 \le 4 \int_r^\infty G_{t/(2\sqrt d)}(w)\frac{dt}{t^{1+\sigma}}.
 \tag{B}
$$

For completeness, with $z=d/2,\ u=\sigma/2$, substitution $y=2d|w|^2/t^2$ shows that the full radial density on the left at nonzero $w$ equals the integral from zero to infinity on the right without the factor $4$, multiplied by $2^\sigma z^u\Gamma(z)/\Gamma(z+u)$. This multiplier is at most $\sqrt2(1+u/z)^{1-u}\le 3\sqrt2/2$. Indeed for a unit-rate Gamma variable of shape $z+u$, Jensen's inequality applied to its $(1-u)$ power gives $\Gamma(z+1)/\Gamma(z+u)\le (z+u)^{1-u}$. When $|w|\ge r$, retaining $t\ge r$ retains at least the probability of $y\le2d$ for that Gamma law. By Markov's inequality the probability is at least $1-(z+u)/(2d)\ge5/8$. These bounds give (B).

After majorizing the gain by (B), convolution acts on $W$ with $Y$ fixed. The extra Fourier factor is $e^{-t^2|\eta|^2/(8d)}$ for $\eta$ dual to $W$. Its averaged contribution decreases as $t$ increases. Integrating over $[2^k r,2^{k+1}r]$ and using $\log 2<1$ gives the following upper bound on the total outer gain for both copies, where $R_k=2^k r/(2\sqrt d)$:

$$
 8L r^{-\sigma}\sum_{k\ge0}2^{-k\sigma}
 \mathbb E[(\mathcal K_{\tau,a,b}*_{W} G_{R_k})(Y,W)] .
 \tag{C}
$$

The outer loss has magnitude at least $2r^{-\sigma}\mathbb E\mathcal K_{\tau,a,b}$, from the normalized lower bound on both rows.

## 3. Dissipation at matching velocity width

Take $b=r$, $\tau=0$, $0<r\le1$. For $G=\mathcal K_{0,a,r}$ one has $\mathbb E(|Y|^2G/a^2)\le d\,\mathbb E G$ by differentiating the decreasing energy in $a$. The velocity analogue holds in $r$. Cauchy–Schwarz gives
$\mathbb E|W\cdot\nabla_YG|\le(rd/a)\mathbb E G=\tfrac18 r^{-\sigma}\mathbb E G$.

Now integrate the two-copy jump formula against $t^{2N}$. The relative transport term is bounded at each fixed width, and the jump terms are integrable by finite variation on small marks and finite rate on large ones. Independent copies almost surely have no simultaneous marks, by restriction to annuli. These bounds also justify applying the formula without initial moment conditions. On multiplying by $r^\sigma$, the differentiated time weight costs at most $C_*+\tfrac14 F(r)$. Indeed above time $r^{\sigma/2}$ it costs $2N r^{\sigma/2}F(r)$, absorbed for sufficiently small $r$, and the earlier part follows from $e_t\le C_*r^{-(p+1)d}$. For $r$ away from zero the entire bound is trivial by this estimate.

In (C) the resulting width in $W$ is at least $\max(r,R_k)$. For $k<D$ use $F(r)$, and for $k\ge D$ use $R_k\ge 2^{k-D}r$. The total sum after time integration is bounded by $DF(r)+S(r)$ before its factor $8L r^{-\sigma}$. Dropping the nonnegative terminal term yields

$$
 \big(2-\tfrac18-\tfrac14-4L-8LD\big)F(r)\le C_*+8L S(r).
$$

The left coefficient exceeds one under $LH_d\le1/128$. Thus

$$
                  F(r)\le C_*+8L S(r).
                  \tag{D}
$$

## 4. Transport and the off-scale widths

For $j\ge1$ take $b=2^j r$ and $h=r^\sigma$, $0<r\le1$. For any $M\ge0$ define $T_M$ by weighting the expectation of $\mathcal K_{\tau,a,b}*_{W} G_M$ by $t^{2N}$, integrating the observation of $(Y_t,W_t)$ over $[0,1]$, and averaging $\tau$ uniformly over $[0,h]$. Take $G_0$ to be the unit atom at zero.

At terminal time $t>2r^{\sigma/2}$ apply the jump formula from $t-l$ to $t$, with $l$ uniform in $[0,h]$ and the test at clock $u$ given by $\mathcal K_{t-u,a,b}$. Its transport derivative is zero. Use §2, discarding the negative loss. The earlier times cost $C_*$ by the trivial terminal estimate. For small enough $r$, $t^{2N}\le2(t-\tau)^{2N}$ on the later part, and for larger $r$ one can use the trivial estimate throughout. Averaging in $l$ gives weight $1-\tau/h\le1$ for the accumulated jump bounds. Thus translating the time variable and extending the positive upper bounds gives

$$
 E(a,b)\le C_*+2(1+4L)T_0+16L\sum_{k\ge0}2^{-k\sigma}T_{R_k}.
 \tag{E}
$$

The Fourier multiplier in $T_M$ is the average of

$$
 \exp\big[-(a^2|\xi|^2+b^2|\eta-\tau\xi|^2+M^2|\eta|^2)/2\big]
$$

against the common nonnegative measure $(2\pi)^{-2d} t^{2N}|\widehat\mu_t|^2\,dt\,d\xi\,d\eta$. Set
$\beta=2^{-j/2}$, $r'=r2^{j/(2p)}$, $a'=A(r')^p=a/\beta$,
$\delta=1/A$ and $m_j=\min(1,4A2^{-j/2})$. Then

$$
 T_M\le2E(a',\max(r',M))+2m_j E(a,\max(r,M)).
 \tag{F}
$$

To see this, on $|\xi|\le\beta/a$ we have $a'|\xi|\le1$ and $r'\tau|\xi|\le1/A$. It follows that

$$
 (1-\delta)r'^2|\eta|^2\le b^2|\eta-\tau\xi|^2+\delta.
$$

Hence the exponent yields widths $a',\sqrt{1-\delta}\max(r',M)$ at cost $e^{(1+\delta)/2}$. Changing the second width to $\max(r',M)$ costs at most $(1-\delta)^{-d/2}$, by pointwise Gaussian comparison in physical space after extending the frequency range. The product is at most $e^{9/16+1/14}<2$.

For $|\xi|>\beta/a$, using $b\ge2r$ and $2/A^2\le\delta$ gives

$$
 r^2|\eta|^2\le\tfrac12 b^2|\eta-\tau\xi|^2+\delta a^2|\xi|^2 .
$$

Reserve $e^{-b^2|\eta-\tau\xi|^2/4}$, whose average is at most $\min(1,2\sqrt\pi/(hb|\xi|))\le m_j$ by integration in the direction of $\xi$. The remaining Gaussian has widths at least $\sqrt{1-\delta}\,a$ and $\max(r,M)$. The same width comparison costs at most $e^{1/14}$. This proves (F).

Use (F) in (E). For the sum over $k<j+D$ we may ignore the width $R_k$ and for $k\ge j+D$ it is at least $2^{k-j-D}r'$ and $2^{k-j-D}r$. Therefore

$$
\begin{aligned}
 E(a,b)\le C_*&
 +[4(1+4L)+32L(j+D)](F(r')+m_j F(r))\\
 &+32L(S(r')+m_j S(r)).
\end{aligned}
\tag{G}
$$

## 5. Absorption

On $[r_0,\infty)$, $0<r_0<1$, let $M_F,M_S$ be the suprema of $r^{1/4}F(r),r^{1/4}S(r)$ respectively. They are finite by the trivial bounds, and the parts on $r\ge1$ are bounded by $C_*$ independently of $r_0$. We have $(r/r')^{1/4}\le2^{-j/12}$ since $p\le3/2$. For $u_j=2^{-j/12}$,

$$
 \sum_{j\ge1}(u_j+m_j)\le H_d,\qquad
 \sum_{j\ge1} j(u_j+m_j)\le H_d^2.
$$

Indeed $\sum u_j<18$, $\sum j u_j<320$ by the geometric formulas. The choice of $K$ gives $m_{K+l}\le2^{-l/2}$ for $l\ge1$, so $\sum m_j\le K+3$ and $\sum j m_j\le K(K+1)/2+3K+9$.

Multiply (G) by $r^{1/4}2^{-j\sigma}$ and sum over $j\ge1$, retaining the full geometric decay on $C_*$. The term at $j=0$ is just $r^{1/4}F(r)$. By (D) and (G),

$$
\begin{aligned}
 M_F &\le C_*+8L M_S,\\
 M_S &\le C_*+
 \big[1+4(1+4L)H_d+64L H_d^2\big] M_F+32LH_d M_S\\
 &\le C_*+6H_d M_F+32LH_d M_S .
\end{aligned}
$$

The combined coefficient of $M_S$ is at most $80LH_d\le80/128<1$. Sending $r_0$ to zero gives $F(r)\le C_* r^{-1/4}$. This is KOC39 (7), with the explicit sufficient condition (A).

## 6. Application and independent check of the supporting chain

I reconstructed the remaining implications as follows. The bound just proved is the last step requiring any smallness. Changing the clock normalization contributes only constants depending on the fixed tuple in what follows.

1. **Projection.** In KOC39 §§3,5 a transported exponential avoids any assumption on velocity moments. The Fourier equation for $t^N\widehat\mu_t$ has source from the differentiated weight and the collision operator. For each $w$, the measure weighted by its predictable row is dominated by $(L/\kappa)\mu_t$. Gaussian majorization in frequency and positivity in physical space bound its squared transform on $|\xi|\le1/a$, $|\eta|\le3/r$ by a fixed multiple of $e_t(a,r)$. Evenness permits the factor $\min(2,C|w|^2/r^2)$, giving a source norm after multiplication by $r^\sigma$ bounded by $C_*(1+\sqrt{F(r)})$ by Minkowski and the same time split as in §3. For $1/(2a)\le|\xi|\le1/a$ the characteristic interval of length $r^\sigma$ intersects $|\eta|\le r^{-1/4}$ in length at most $4ar^{-1/4}$ at fixed translated frequency. The resulting factor $4A r^{3/4}$ times $1+F(r)$ gives summable $O_*(r^{1/2})$ squared norms. The high velocity frequency remainder for smooth compactly supported velocity weights is summable by rapid decay. Thus these weighted spatial marginals have uniformly bounded $L^2$ densities on positive-age bands. Bounded frequencies have uniform time continuity by the jump formula, and uniform frequency continuity by spatial tightness for tight starts. The required conditional maximal bound follows by counting jumps above a threshold and bounding the absolute variation below, using $\sigma<1$. This yields strong $L^2$ compactness, and tightness and velocity truncation give strong $L^1$ compactness for the unweighted spatial occupations.
2. **Positive limits.** BFO39 §1 uses actual full stable background plus finite-rate excess, exactly the laws needed in its later reduction. A broad background jump from bounded pre-states may be thinned to a uniform absolute velocity in $B_{D_0/h}$ for a fixed large $D_0$ at rate $c h^\sigma$. The first selected jump gives a submeasure with lower time intensity by the bounded pre-state probability and the $O_*(h^\sigma)$ chance of prior selection. No future conditioning enters the selection. The event of remaining within $B_0 h^{1/\sigma}$ of the new velocity for time $2h$ has conditional probability at least $1/2$ for $B_0$ large. Dividing the recorded mass by $c h^\sigma$ and averaging flight durations over $[h,2h]$ gives measures dominated by the actual spatial occupations times $(c h^{1+\sigma})^{-1}$. Their densities have $L^2$ norm bounded independently of $h$. Indeed in cubes of velocity side $r=h^{1/\sigma}$ each launch mass is $O_*((hr)^d)$ and the rescaled velocity-weighted occupation bound costs $(hr)^{-d/2}$ per conditional law. The retained tubes have bounded overlap at normalized times $1\le\tau\le2$. Summing squared masses and changing launch times to observation times gives the stated uniform bound. The uniform velocity gives the lower test bound on each trimmed finite box with an error controlled by a modulus at $2B_0hr$. Approximate an arbitrary positive-measure set by a continuous test in $L^2$ and $L^1$ before fixing $h$. This order makes the lower occupation bound uniform over the sequence, even for sets with empty interior. Two strong limits must then overlap.
3. **Classical transfer.** In BFO39 §2 local classical regularity and $\sigma<1$ allow continuous inner extremal inequalities after trimming the true tail. Fubini handles essential exterior and source bounds before continuity extends the buffered inequalities. The characteristic penalties with $\alpha<q<\sigma$ cost $O_*(r^{\alpha-\sigma})$ at the winning points, with integrable outer growth. Their time integration over $r^\sigma$ converts any equal-time exponent into the requested Euclidean one. The failure sequence can consequently maximize a buffered slice quotient. The ratio $b_n^{1/\sigma}/r_n$ of buffered to actual scale diverges, and the normalized squared exit cost $A_n^{-2}R_n^{-\sigma}$ vanishes since $2\alpha_n<\sigma/2$. The inner smooth cutoff at each stage does not require a uniform derivative bound. The sign of transport after reversing time and reflecting position is correct. Interpolating the two paired annular extrema supplies an actual measurable even row with the full stable background and finite-rate excess. The approximation error tends to zero on the box.
4. **Stopping.** BFO39 §3 applies the jump formula up to the actual exit, retaining the overshoot. The terminal squared gap has upper limit one by the equal-time quotient and uniform integrability from the maximal tail bound. The mean gap tends to one by the drift estimate. Independence forces both variances to zero. Isometry thus bounds all stopped jump squares, and the stable lower bound on a common postvelocity ball forces the same clipped spatial average to approach zero and one under the respective full spatial occupations. Sending the velocity cutoff to infinity after the sequence limit contradicts their overlap.

**Review verdict on KOC39, PPD39, BFO39 — NO_GAP_FOUND.** I checked the three notes in full, including PPD39's positivity before Fourier restriction, fixed-tuple stellar constants and dyadic reindexing. The earlier qualitative result with unspecified dimensional constant follows as stated. The numerical bound in (A) uses the new estimates §§1–5 above. This is a written AI review of the prior work and a self-check of the new bound. No formal or external verification is implied. The original definition is used with interior classical regularity as in BFO39. No extra regularity of the kernel is imposed.
