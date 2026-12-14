# Independent review of the dimension-independent small-order interval

**Verdict — NO_GAP_FOUND.** The sufficient condition
$$
                 0<s\le \lambda/(8192\Lambda)
$$
gives the marked Euclidean Hölder estimate, including equality, under the usual interior classical convention made explicit below. The admissible interval is independent of dimension. Neither the exponent nor the norm bound is asserted uniform in dimension. This review makes no claim of necessity, sharpness, or extension to arbitrary laws.

**Signed by role** — Independent mathematical reviewer of the dimension-independent interval, 13 December 2026. This is a written AI review, without formal verification or external peer review.

## Version record

I computed the blob IDs from the file bytes. The three numbered sources are in `research/2026-12-11-kinetic-continuation/notes/`.

| Input | Blob ID |
|---|---|
| `uniform_zero.md`, 19,117 bytes | `e4df0045c02b4c87aa8b1fbf388376201ff881ff` |
| KOC39 v1, `kinetic_occupation_compactness.md` | `468ce0fb22a01da028b84de90ea0b6638959d55a` |
| PPD39 v1, `positive_pair_duhamel_linear_sector.md` | `8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc` |
| BFO39 v1, `broad_flight_original_holder.md` | `c7537e36a06818053277ed0b7b95f4f158860832` |
| Root `checkpoint.md` at review | `d779c8b0231a980265cfded2359f58b02c23e9ca` |

The new note has SHA-256 `e9aeb9ee0222c8aeadd4e6eb1acaeb90e4a39591e1b8ee5c7a97d270e07495b7`. The marked target including the two markers without trailing newline has SHA-256 `6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64`. I checked all four notes and the marked target. The numerical proof uses the new §§1–5, the projection in KOC39 §§3, 5 and the application in BFO39 §§1–3. The older absorption bounds have no role in the numerical restriction.

## Laws, normalization and finite suprema

Write $\sigma=2s$, $L=\sigma\Lambda/\lambda$, $p=1+\sigma$, $B=2\sqrt d$, $\kappa=|\mathbb S^{d-1}|$, $P=(p+1)d$. The endpoint gives $L\le 1/4096$, hence $\sigma\le1/2$. The common time and space multiplier $c=\kappa\lambda/(\sigma B^\sigma)$ divides the row by $c$ and preserves $X'=V$. On a unit observation interval one can equivalently multiply both $X$ and $V$ by $c^{-1/\sigma}$, with time unchanged. The jump density then transforms by exactly the same multiplier on the row. This preserves spatial overlap by change of variables. Denote the resulting bounds by $q_-=\sigma B^\sigma/\kappa$ and $q_+=LB^\sigma/\kappa$.

The proof needs a full additive stable background plus acceptance from an independent finite-rate proposal, with initial data independent of future drivers. For each fixed process, conditioning on all proposal times and proposed marks up to $t$ leaves the background independent on disjoint gaps. Do not condition on the resulting decisions. With $m$ proposals the longest gap has length at least $t/(m+1)$. Over any gap of length $u$, the background phase multiplier has modulus at most
$$
         \exp[-c_*u(|\eta|^\sigma+|u\xi|^\sigma)].
$$
Indeed the integral of $|\eta+\ell u\xi|^\sigma$ over $0<\ell<1$ is positive on the unit sphere in $(\eta,u\xi)$, by continuity and the impossibility of an identically zero nontrivial affine function. Integrating the multiplier gives the density bound $C_*u^{-P/\sigma}$. The incoming law can be arbitrary. Subsequent free gaps contract the density supremum. Each fixed proposal splits the incoming measure into two submeasures, one translated, costing at most a factor two. The Poisson expectation of $2^m(m+1)^{P/\sigma}$ is finite at each fixed rate, uniformly up to age one.

Thus the small-radius energies are bounded for each individual process by integration against $t^{2N}$, since $N\sigma>P+3$. At infinity $F(r)\le C_*r^{-P}$, and $S(r)\le F(r)/(1-2^{-\sigma})$ everywhere. Both full weighted suprema are finite before any absorption. This is crucial since $r/2$ and $r/4$ occur on the right. No rate-dependent estimate is used in the coefficients or additive constants after this finiteness check.

## Generator estimates with dimensions tracked

At the same deterministic clock the difference law of independent copies has transform $|\widehat\mu|^2$. Their left-state laws suffice since each compensator has no fixed-time atom. At fixed widths the test, relative transport and jump derivatives used in the formula are bounded. Small jumps have finite expected absolute variation and large jumps have finite expected count. Independent annular counts exclude simultaneous jumps by countable exhaustion. No velocity moment of the starting law enters.

Factor the sheared kernel as $\Gamma*\Gamma$ with half covariance. Central reflection preserves $\Gamma$. Convolving against each copy gives the displayed inner product in §2, with the mark translation in the second factor. A sender-weighted law satisfies $0\le\mu_w\le q_+\mu$, so the $L^2$ norm of the first factor is bounded by $q_+\|\Gamma*\mu\|_2$. This step removes the directional dependence of the row before averaging. For the squared translated difference, angular averaging of $|\eta\cdot\omega|^2$ yields $|\eta|^2/d$, including $d=1$. With $D=D_{\tau,a,b}$ the bounds
$$
 r^2|\eta|^2\le2D,\qquad \sup_{x\ge0}2xe^{-3x/8}=16/(3e)<4
$$
give the stated factor $4\rho^2/(dr^2)$ times the half-width expectation. The other squared norm is bounded by that expectation by Fourier monotonicity. Radial integration therefore costs, per copy in units of $r^{-\sigma}$,
$$
 \frac{2LB^\sigma}{\sqrt d}\frac{B^{1-\sigma}}{1-\sigma}
 =\frac{4L}{1-\sigma}\le8L .
$$

For the outer gain the integral of $G_t(w)t^{-1-\sigma}$ over all positive widths is
$$
  2^{\sigma/2-1}\pi^{-d/2}\Gamma((d+\sigma)/2)|w|^{-d-\sigma}.
$$
Putting $z=d/2$, $u=\sigma/2$ yields exactly the ratio $2^\sigma z^u\Gamma(z)/\Gamma(z+u)$ in (B). Concavity of the $(1-u)$ power under the gamma law of shape $z+u$ bounds this by $3\sqrt2/2$. For $|w|\ge Br$ the retained gamma cutoff is at least $2d$, hence the retained fraction is at least $1-(z+u)/(2d)\ge5/8$. The combined constant $12\sqrt2/5$ is below four. After this positive majorization, convolution at fixed $Y$ gives the factor $\exp(-t^2|\eta|^2/2)$ in the unsheared velocity frequency. Monotonicity and the bound $\log 2<1$ yield (C) with $8L$. The two losses give $2q_-\kappa (Br)^{-\sigma}/\sigma=2r^{-\sigma}$.

## Matching widths, transported widths and absorption

In §3 the Fourier transform of $W\cdot\nabla_Y\mathcal K$ has modulus bounded by $(r/(2a))D e^{-D/2}$. The maximum of $xe^{-3x/8}$ is $8/(3e)<1$. After multiplication by $r^\sigma$ this gives $1/(2A)$ at half widths, with $A=8$. The time-weight derivative below $r^{\sigma/2}$ costs $O_*(r^{(N+1)\sigma-P})$ and the rest costs at most $2Nr^{\sigma/2}F(r)$. The latter is at most $F(r)/4$ below a fixed cutoff. Larger radii use the trivial Gaussian bound. Dropping the nonnegative terminal term is valid, and $A(r/2)^p\le a/2$. The $M_F$ term charged back has coefficient
$$
            2^{1/4}(1/16+16L)\le 2^{1/4}17/256<1/4.
$$
The left coefficient before subtraction is $7/4$, so (D) follows with room to spare.

For §4 the test with remaining flight lag $t-u$ cancels transport. Averaging the initial lag gives weight $1-\tau/h$ on the jump integral, with $h=r^\sigma$ canceling its scale factor on passing to averages. The early terminal contribution is $O_*(r^{(N+1/2)\sigma-P})$ uniformly in $j$. On the late portion the weight ratio is at most $(1-r^{\sigma/2}/2)^{-2N}\le2$ for sufficiently small $r$. Extending the time interval of the positive upper bounds and decreasing widths gives $2(1+16L)$ and $16L$ in (E).

At low spatial frequency $a'|\xi|\le1$, $r'\le b$ and $r'\tau|\xi|\le1/A$, so $r'^2|\eta|^2\le2b^2|\eta-\tau\xi|^2+2/A^2$. The exponential cost is at most $\exp((1+2/A^2)/32)<2$. At high frequency one can retain both $(a^2|\xi|^2+r^2|\eta|^2)/16$ and $b^2|\eta-\tau\xi|^2/8$ from $D/4$ by the stated elementary square inequality. The second term gives the one-dimensional average at most $4\sqrt\pi/(hb|\xi|)\le8A2^{-j/2}$, also bounded by one. The extra $M^2|\eta|^2$ remains in both regions, proving (F). Reducing the spatial widths costs no factor by positivity. For $k\ge j$ one has $2^kr\ge2^{k-j}r'/4$ and $2^{-k\sigma}\le2^{-(k-j)\sigma}$. The same comparison holds for $r$ in place of $r'$. The other $j$ indices cost at most $j$, giving (G).

For $u=2^{-1/12}$ one has $u<17/18$ since $18^{12}<2\cdot17^{12}$. Hence $\sum_{j\ge1}u^j<17$ and $\sum_{j\ge1}ju^j<306$. The sequence $m_j$ is one through index 12 and then decays geometrically with ratio $2^{-1/2}$. Its sum is below 15 and first moment below 123. These estimates justify 36 and $36^2$. Counting $j=0$ once, charging $\sqrt2$ for the change to quarter radii, and retaining $2^{-j\sigma}$ on additive errors yields coefficients at most
$$
 1+\sqrt2\left(4(1+16/4096)36+32\cdot36^2/4096\right)<220,\qquad
 32\sqrt2\cdot36L<1630L.
$$
The author's looser 240 and $1800L$ give $(8\cdot240+1800)L\le3720/4096<1$. This proves the uniform estimate on $F$ even at equality.

## Projection and compactness

The transported exponential gives KOC39's Fourier equation along characteristics without taking velocity moments. With $q_+=LB^\sigma/\kappa$ as in the reviewed §6, Gaussian majorization of the box $|\xi|\le1/a$, $|\eta|\le3/r$ bounds the integrated squared transform of $\mu_w$ by $C_*q_+^2 e_t(a,r)$. This follows by inversion of a nonnegative Gaussian against the product measures. It requires no pointwise Fourier domination. Evenness gives a cosine difference bounded by $\min(2,9|w|^2/(2r^2))$. Minkowski thus bounds the collision part of $g$ by $C_*r^{-\sigma}\sqrt{F(r)}$ in this box. After multiplication by $r^{2\sigma}$ the early squared cost of differentiating $t^N$ is $O_*(r^{(N+3/2)\sigma-P})$ and the later cost is at most $N^2r^\sigma F(r)$. The initial trace vanishes.

For $1/(2a)\le|\xi|\le1/a$ the transported velocity-frequency window of radius $r^{-1/4}$ stays inside the preceding box over duration $h=r^\sigma$. Its intersection length at a fixed translated frequency is at most $4ar^{-1/4}$. Division by $h$ gives $4Ar^{3/4}$, so the squared estimate after averaging is $O_*(r^{1/2})$. The rapid Fourier decay of a smooth compact velocity cutoff covers the complementary frequencies even with the spatial volume factor $O_*(a^{-d})$. Dyadic spatial summation and Plancherel give uniform projected densities in $L^2$ away from age zero.

The conditional probability of a velocity excursion above $H$ in time $l$ is bounded by
$$
       q_+\kappa\left(\sigma^{-1}+(1-\sigma)^{-1}\right)lH^{-\sigma}.
$$
This follows by counting marks above $H$ and using expected absolute variation below. Tight starts imply tight positions and velocities. At bounded spatial frequencies tightness gives frequency equicontinuity, and the velocity cutoff makes the transport and jump terms bounded, giving time equicontinuity. Compactness there and the summable tails give strong $L^2$ compactness. Spatial truncation gives $L^1$ compactness, and increasing velocity cutoffs with uniformly small remainders yield the full spatial densities and strong $L^1$ compactness.

For comparison I checked the earlier routes. The centered frequency-box bound in KOC39 follows from the nonnegative inverse transforms of the unshifted product tents. The older small-mark Hessian and transport bounds incur dimensional factors, and the minimum in KOC39 (6) allows the logarithmic cost there. In PPD39 the pointwise annulus majorant acts on a positive test before any restriction. The added width is again in $\eta$. Fixed width reductions in (P2) can be restored at dimensional cost by physical Gaussian comparison. The index $k-\lceil j/(2p)\rceil$ in the large-$k$ sum is nonnegative and its weight is larger. Only radii at least the original $r$ occur in the older supremum argument. Its qualitative linear restriction follows independently of the new numerical bound.

## Positive limits

BFO39 §1 uses an auxiliary marking of the actual background. For bounded pre-states the multiplier $q_-$ allows a uniform absolute velocity on $B_{D_0/h}$ at rate $c_0h^\sigma$ with fixed $c_0>0$. Bounded pre-states have probability at least $1/2$ and earlier selections have probability at most $c_0h^\sigma$. Keeping the first selection gives intensity at least $c_0h^\sigma/4$ for small $h$. Eligibility is predictable. Conditional on the launch, future drivers are fresh and the excursion estimate gives probability at least $1/2$ of the retained event for a sufficiently large fixed multiple of $r=h^{1/\sigma}$.

Subtracting the velocity cube's central flight and dividing elapsed time, velocity and position by $h,r,hr$ preserves the row bounds because $hr^{-\sigma}=1$. The transformed law still has full additive background and finite independent proposals. A fixed further kinetic dilation covers ages $[1,2]$. The projection bound applies to the unrestricted future with a smooth cutoff dominating the retained event. Cube probabilities satisfy $p_j\le C_*(hr)^d$. Bounded overlap of the retained spatial tubes at normalized observation times $1\le\tau\le2$ makes the squared norm at most $C_*(hr)^{-d}\sum_jp_j^2\le C_*$. Averaging prehistories preserves this bound. Passing from launch time $s$ to $t=s+h\tau$ at fixed $\tau$ has unit Jacobian. The one-record rule and time averaging give the domination $c_0 h^{1+\sigma}\zeta_h\le m$.

The ideal flight endpoints have a uniform density lower bound on the trimmed test box. The retained endpoints differ by at most $2B_0hr$. The conditional retention probability applies for each ideal velocity. Approximate the indicator of a fixed positive-measure set in $L^1$ and $L^2$ first, choose $h$ for the continuous test next, then take the sequence limit with $h$ fixed. This order yields strict positivity almost everywhere for every limit. Two simultaneous strong limits consequently have positive overlap already on any finite box of positive measure.

## Transfer to the marked classical estimate

The target leaves the word “classical” undefined. I used the ordinary interior interpretation of BFO39, with local first derivative control for each input and continuous transport derivative. Local $C^1$ suffices here since $\sigma<1$. No uniform derivative bound or exterior continuity is needed. Absolute convergence at zero then agrees with the principal value. Interior continuity gives pointwise interior data bounds. Fubini gives the essential exterior and source bounds for almost every sender. Truncating at a buffered radius and passing to the continuous paired inner extremals extends the resulting inequalities to every interior sender. Only the given pointwise ellipticity and sender-wise increment evenness are used for the original row.

In the moving frame, $\alpha<q<\sigma$ localizes the phase-penalty winners at $|v|\lesssim r$ and $|x|\lesssim r^p$. At the winners transport costs $O(r^{1+\alpha-p})$ and the velocity integral costs $O(r^{\alpha-\sigma})$ by scaling and integrability at infinity. The actual tail outside a fixed inner ball is bounded separately. Integrating the extrema over $r^\sigma$ gives a characteristic modulus of exponent $\alpha/\sigma$. Comparing the remaining equal-time displacement, including the central flight, gives Euclidean exponent $\alpha/p$ on the requested open interior. Hence failure supplies the divergent slice quotients.

The capped time intervals stay strictly below one, with every individual buffered quotient finite. Near maximization and $A_n\le2$ imply $R_n\to\infty$ and
$$
 A_n^{-2}R_n^{-\sigma}\le (1-o(1))^{-2}S_n^{-2}R_n^{2\alpha_n-\sigma}\to0 .
$$
The backward time and central flight consume $O(b_nR_n^{-\sigma})$ of the buffer. For the small box coefficient $c_1$ in this step the velocity displacement is at most $c_1 b_n^{1/\sigma}\le c_1 b_n$ and the additional spatial displacement is smaller. The new slice factor is at most $2^{\alpha_n/\sigma}/(1-o(1))$. The reflected backward coordinates give transport multiplier $-r_n^\sigma/A_n$ and collision multiplier $+r_n^\sigma/A_n$. Both tails together cost $O(A_n^{-1}R_n^{-\sigma})$ and the source costs at most $r_n^\sigma/A_n$, all vanishing. Inner receivers remain in the unchanged region. A sufficiently small inner exclusion radius for each stage has uniformly negligible error on that stage. Interpolating the paired annular extremizers at the clipped desired value gives a measurable even row with full lower background. Finite proposals therefore suffice without constructing any process for the original measurable coefficient.

The stopped jump formula includes the actual overshoot. Either exit costs $O(A_n^{-2}R_n^{-\sigma})$ in the terminal second moment. Off exit the excursion estimate and flight give $\mathbb E(1+\rho)^{3\sigma/4}\le C_*$, hence $\mathbb E(1+\rho)^{2\alpha_n}\le C_*^{8\alpha_n/(3\sigma)}\to1$ as an upper bound. The mean terminal gap tends to one, forcing both independent variances to vanish. Isometry through the stop then controls all jump squares and the sender errors in BFO39 (6). For $|V|\le H$ the common postvelocity ball has density at least $\lambda(1+H)^{-d-\sigma}$ in physical units. Jensen and clipping bound the common spatial average's squared error by twice the sender error plus $2(1+H)^{d+\sigma}/(\lambda|B_1|)$ times the jump energy density. Prior exits and the omitted velocity tail cost $o(1)+O_*(H^{-\sigma})$. Taking the sequence limit before $H\to\infty$ forces zero spatial overlap, contradicting positivity. This proves the stated scoped verdict.

