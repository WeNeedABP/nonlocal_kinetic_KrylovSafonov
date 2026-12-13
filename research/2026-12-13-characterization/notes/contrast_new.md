# A numerical all-order contrast in every dimension

**13 December 2026.** For every $d\ge1$ and $0<s<1$, the exact estimate in the saved target holds if

$$
                         \Lambda/\lambda\le 257/256 .
                         \tag{A}
$$

The exponent and norm constant may depend on the full fixed tuple. In the notation of the order-threshold theorem this gives $R_c(d,s)>257/256$ by relative openness. No optimality is claimed.

I use the transfer lemma and its construction in §§2–4 of [T], and adapt the projection and flight arguments of KOC39 and BFO39. The main estimate below uses the free **backward** stable evolution of a terminal Gaussian. Positivity of the half-kernel, pairing before taking absolute values, and Gaussian mixing of the jump measure give a numerical error bound up to order two. The small-order restrictions of the antecedent occupation results are not used.

| Source relative to research/ | Git blob |
|---|---|
| 2026-12-13-thresholds/proof/thresholds.tex [T] | 50b7746bb5cd83f07008a261c2822928fb35a93c |
| 2026-12-13-thresholds/notes/uniform_zero.md | e4df0045c02b4c87aa8b1fbf388376201ff881ff |
| 2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md (KOC39) | 468ce0fb22a01da028b84de90ea0b6638959d55a |
| 2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md (BFO39) | c7537e36a06818053277ed0b7b95f4f158860832 |

## 1. Normalization and processes

Put $\sigma=2s$, $p=1+\sigma$, $\varepsilon=\Lambda/\lambda-1$. Write $G_z$ for the probability Gaussian of covariance $z^2 I$ in dimension $d$. Let $Q(dw)=c_{d,\sigma}|w|^{-d-\sigma}dw$ be normalized by

$$
 \int(1-\cos(\eta\cdot w))Q(dw)=|\eta|^\sigma .
$$

This is well defined by radial scaling and quadratic cancellation. We will use
$$
 Q(dw)=\int_0^\infty G_z(w)dw\,\nu(dz),\qquad
 \nu(dz)=C_\sigma z^{-1-\sigma}dz,\qquad
 \int_0^\infty(1-e^{-z^2 a^2/2})\nu(dz)=a^\sigma\quad(a\ge0).
$$
Choose $C_\sigma$ by the last identity at $a=1$. The mixture is radial and homogeneous of the required degree and has the prescribed normalization by Tonelli.

Consider $X'=V$ with a full additive background of velocity Lévy measure $Q$ plus an independent homogeneous proposal of intensity $\varepsilon 1_{|w|>e}Q(dw)dt$, $e>0$. Thin it predictably to the actual excess $q(t,X,V,w)Q(dw)dt$ with $0\le q\le\varepsilon$, even in $w$, vanishing for $|w|\le e$. Rows are measurable deterministic functions of the displayed arguments, evaluated at pre-states. Initial laws are arbitrary and independent of future drivers. The equations are constructed between successive finite-rate proposals. Compensate the background below one, equivalently sum over symmetric small annuli in $L^2$. For the excess the compensating drift on every bounded annulus vanishes by evenness. We need only this class, with no common restriction on the rate.

After any deterministic or stopping launch the conditional estimate
$$
 \Pr\left(\sup_{0\le l\le h}|V_l-V_0|>b\right)
                  \le C_* h b^{-\sigma}
                  \tag{1}
$$
uses elapsed time. Count jumps larger than $b$ and apply the martingale maximal inequality to those at most $b$, whose second moment is bounded by $h(1+\varepsilon)\int_{|w|\le b}|w|^2 Q(dw)$. No moment of the initial law or large jumps is required. Throughout, $C_*$ may depend on $d,\sigma$ and fixed auxiliary choices, independently of the rate, thinning and starts.

Let $\mu_t$ be the phase law and $(Y,W)$ the position and velocity differences of independent copies. Use $a=10 r^p$, $h=10 r^\sigma$ and write
$$
 e_t(r)=\mathbb E [G_a(Y_t)G_r(W_t)],\qquad
 F(r)=\int_0^1t^{2N}e_t(r)dt,\quad
 M=\sup_{r>0}r^{7/8}F(r),
$$
where $N\sigma>(p+1)d+3$ and $N$ is an integer. In frequency variables $(\xi,\eta)$ set $P=a\xi$, $H=r\eta$,
$$
 D_l(r)=|P|^2+|H-(l/h)P|^2 .
$$
Then $e_t(r)$ integrates $\exp(-D_0(r)/2)$ against $(2\pi)^{-2d}|\widehat\mu_t|^2d\xi\,d\eta$.

**Initial finiteness.** The free background over duration $u$ has a phase density bounded by $C_*u^{-(p+1)d/\sigma}$. Indeed its noise characteristic function is $\exp(-\int_0^u|\eta+l\xi|^\sigma dl)$ by independent increments, and the integral is at least $c u(|\eta|^\sigma+|u\xi|^\sigma)$ by compactness on the unit sphere. Use Fourier inversion. Conditional on $m$ proposal times and marks up to $t$, a free gap of length at least $t/(m+1)$ is available. Background increments remain independent since no decisions are conditioned on. Subsequent free intervals contract the density supremum by shear and convolution. Each proposal at most doubles the bound by splitting the incoming measure and translating one piece by a fixed mark. The Poisson expectation of $2^m(m+1)^{(p+1)d/\sigma}$ is bounded for $t\le1$ at each fixed rate. Thus $e_t(r)$ is bounded by a process-dependent constant times $t^{-(p+1)d/\sigma}$. Together with the Gaussian supremum $C_*r^{-(p+1)d}$ at large $r$, this gives $M<\infty$ for each process before absorption.

## 2. Backward evolution and the error from excess jumps

Let $K_l$ be the free expectation of $G_a(Y_l)G_r(W_l)$ starting at a given difference. The two independent backgrounds give
$$
 \widehat K_l(\xi,\eta)=
 \exp\left(-D_l(r)/2-2\int_0^l|\eta-u\xi|^\sigma du\right).
 \tag{2}
$$
Indeed the initial flight shifts $Y$ by $lW$, so the Fourier variable of terminal velocity is $\eta-l\xi$. Importantly, $K_l=\Gamma_l*\Gamma_l$ with $\Gamma_l$ an even nonnegative probability density. Its transform is the positive square root in (2), obtained by dividing the terminal Gaussian widths by $\sqrt2$ and using one additive background.

For $t\ge h$,
$$
 e_t(r)=\mathbb E K_h(Y_{t-h},W_{t-h})
        +\int_0^h \mathcal E_{t-l}(K_l)\,dl,                 \tag{3}
$$
where $\mathcal E_u$ denotes the expected sum of the two excess generators on the difference. Between proposal times the backward free expectation is a bounded martingale. Telescoping through proposals and using their compensator gives (3). This argument works unchanged for the compensated background.

At clock $u$ set $m=\Gamma_l*\mu_u$ and $\mu_w=q(u,\cdot,w)\mu_u$. For a velocity translation $\tau_w$ put $\delta_w=(\tau_w+\tau_{-w})/2-I$. By evenness and convolution, the contribution from one copy integrated against $Q(dw)$ has integrand
$$
              \int(\Gamma_l*\mu_w)\,\delta_w m .
$$
The other copy contributes equally. We have $0\le\Gamma_l*\mu_w\le\varepsilon m$ and $\int m\,\delta_w m\le0$. Subtracting $\varepsilon m/2$ from the first factor therefore gives the upper bound $(\varepsilon/2)\|m\|_2\|\delta_w m\|_2$. This one-sided estimate is essential for the numerical constant.

Write $b=l/r^\sigma\in[0,10]$, $\beta=b/10$. For $r'=r/2$,
$$
 D_0(r')\le D_0(r)/4,\qquad D_l(r)-D_0(r')\ge
           k(b)|H|^2,\qquad
 k(b)=\frac34-\frac{\beta^2}{3/4+\beta^2}>0 ,
$$
by completing the square in $P$. Thus $\|m\|_2\le e_u(r')^{1/2}$. For $w$ distributed as $G_z$, put $B=e^{-z^2|\eta|^2/2}$. Then
$$
 \mathbb E (1-\cos(\eta\cdot w))^2
   =(1-B)^2(B^2+2B+3)/2\le3(1-B)^2,\qquad
 1-B\le \max(1,|H|^2)(1-e^{-z^2/(2r^2)}).
$$
For $|H|>1$ we have
$$
 \int_0^l|\eta-u\xi|^\sigma du
     = b\int_0^1 |H-v\beta P|^\sigma dv\ge b/4.
$$
In fact divide both endpoint vectors of this affine path by their maximum norm, at least one. The normalized norm is at most one so its $\sigma$-power dominates its square. For endpoints $A,B'$ with $|A|=1$, the square integral is $(1+A\cdot B'+|B'|^2)/3\ge1/4$, and one may reverse the path.

Consequently
$$
 \max(1,|H|^2)\widehat\Gamma_l\, e^{D_0(r')/4}\le
 L(b):=\max\left(1,\frac{4e^{-1-b/4}}{k(b)}\right).
$$
Here $\sup_{x\ge0}x e^{-k x/4}=4/(ek)$. By Cauchy–Schwarz in the Gaussian mark, then Plancherel,
$$
 \int \|\delta_w m\|_2 G_z(w)dw
 \le\sqrt3 L(b)(1-e^{-z^2/(2r^2)})e_u(r')^{1/2}.
$$
Integrating against $\nu$ and summing the copies gives
$$
          \mathcal E_u(K_l)\le
          \sqrt3\,\varepsilon r^{-\sigma} L(b)e_u(r/2).      \tag{4}
$$
All mark integrals of the bounds converge also for $1\le\sigma<2$.

For clarity, $\int_0^{10}L(b)db\le25/2$. Indeed $1/k=(12+16\beta^2)/(9-4\beta^2)$ is log-convex on $0\le\beta\le1$. The second derivative of the log numerator is at least $-128/12^2$, and that of minus the log denominator is at least $8/9$. Thus $L$ is convex. Its values at $0,5,10$ are bounded by $2,1,1$, respectively. Integrate the two secants.

## 3. Free improvement and absorption

For $l=h$, if either $|H|$ or $|H-P|$ is at least one, the preceding endpoint argument gives damping at most $e^{-5}$ in (2), and $D_h(r)\ge D_0(r/2)$. Otherwise the $\sigma$-power dominates the square along the path. We have
$$
 D_h(r)+40\int_0^1|H-vP|^2dv\ge
         (5/4)^6|P|^2+(5/4)^2|H|^2\ge D_0(5r/4).
$$
Indeed after subtraction the diagonal entries are $2+40/3-(5/4)^6$ and $41-(5/4)^2$, with product greater than $21^2$, and the off-diagonal entry is $-21$. The second inequality uses $p\le3$. Nonnegative Fourier weights therefore give
$$
       \mathbb E K_h(Y_{t-h},W_{t-h})
         \le e_{t-h}(5r/4)+e^{-5}e_{t-h}(r/2).               \tag{5}
$$

For small $r$ integrate (3) over $2r^{\sigma/2}\le t\le1$ with weight $t^{2N}$. For all $l\le h$, $t^{2N}\le1.001(t-l)^{2N}$ once $r$ is small enough. The omitted interval costs $C_*$ by the Gaussian supremum and the choice of $N$. Radii bounded away from zero cost $C_*$ in $M$ by the same supremum. Inserting (4)–(5), changing clocks and taking the supremum gives
$$
 M\le C_*+1.001\left[(5/4)^{-7/8}
        +2^{7/8}\big(e^{-5}+(25/2)\sqrt3\,\varepsilon\big)\right]M .
$$
At $\varepsilon\le1/256$ the coefficient is below $0.994$ (use $0.823,1.84,0.007,1.733$ as upper bounds for the two powers, $e^{-5}$ and $\sqrt3$). This proves
$$
                        F(r)\le C_*r^{-7/8}.                  \tag{6}
$$

## 4. Spatial projection in the compensated setting

Here and below the occupation refers to the time-parametrized law integrated against Lebesgue time. We detail the variant of KOC39 needed for (6). Set $f=t^N\widehat\mu_t$, with the negative sign convention in the Fourier transform. Along characteristics,
$$
 (\partial_t-\xi\cdot\nabla_\eta)f=g,\qquad
 g=Nt^{N-1}\widehat\mu_t+
 t^N\int(\cos(\eta\cdot w)-1)\widehat{(1+q(t,\cdot,w))\mu_t}\,Q(dw).
$$
Apply the jump formula to the exponential with frequency $\eta$ transported at speed $-\xi$, so the transport derivative vanishes. The paired drift is integrable by quadratic cancellation and the compensated small-jump integrand is square integrable. This proves the integrated characteristic identity even without a first velocity moment. Extend $f,g$ by zero for negative times, using $f(0)=0$.

On $0<t\le1$, $|\xi|\le1/a$, $|\eta|\le3/r$, for $0<r\le1$,
$$
           \int (|f|^2+r^{2\sigma}|g|^2)\,dt\,d\xi\,d\eta
                  \le C_*(1+F(r)).                           \tag{7}
$$
The Gaussian Fourier weight dominates a positive constant there. For the integral term in $g$ use Minkowski, $|\cos(\eta\cdot w)-1|\le C\min(1,|w|^2/r^2)$, and the bound on Gaussian pair energies of weighted laws by $(1+\varepsilon)^2 e_t(r)$ from positivity of the physical Gaussian. The mark integral costs $C_*r^{-\sigma}$. For the time-weight derivative use $r^\sigma/t\le1$ when $t\ge r^{\sigma/2}$, and otherwise use the frequency volume and $|\widehat\mu_t|\le1$ with the choice of $N$.

Restrict to $1/(2a)\le|\xi|\le1/a$, $|\eta|\le r^{-1/16}$. Average the backward characteristic identity over durations in $[0,r^\sigma]$ and apply Cauchy–Schwarz. Pointwise $|f|^2$ is bounded by twice the duration average of $(|f|^2+r^{2\sigma}|g|^2)(t-u,\xi,\eta+u\xi)$. These frequencies lie in (7). After changing variables, a fixed translated frequency is counted for a duration at most $2r^{-1/16}/|\xi|\le4ar^{-1/16}$. Thus the squared norm on this shell is at most $C_*r^{15/16}(1+F(r))\le C_*r^{1/16}$.

For each fixed nonnegative smooth compact velocity cutoff $\psi$, Fourier inversion in velocity integrates $f$ against $(2\pi)^{-d}\widehat\psi(-\eta)$. On the restricted region Cauchy–Schwarz gives the same squared bound for the resulting function of $(t,\xi)$. Outside $|\eta|\le r^{-1/16}$ use rapid decay and $|f|\le1$, absorbing the polynomial shell volume. Summing over dyadic $a$ and dividing by $t^N$ on $I=[1/2,1]$ gives a uniform $L^2(dt\,dx)$ density bound for the cutoff spatial occupation and a uniformly vanishing high spatial frequency tail. For tight starting laws, (1) and integration of $X'=V$ give tightness. This gives spatial frequency equicontinuity, and time equicontinuity on bounded frequencies follows by the generator on $e^{-ix\cdot\xi}\psi(v)$, bounded there by compact velocity support and evenness. Arzelà–Ascoli and Plancherel yield strong $L^2$ precompactness. Tightness in space then gives strong $L^1$ precompactness. Taking cutoffs increasing to one and using velocity tightness gives strong $L^1$ precompactness of the full spatial occupations. The same conclusions hold on $[H_0/2,H_0]$ for any fixed $H_0>0$ by dividing time, velocity and space by $H_0,H_0^{1/\sigma},H_0^{1+1/\sigma}$ respectively. Cutoff compensation changes by zero through symmetry.

## 5. Why the limits overlap

We record the flight step of BFO39 §1 for these processes. For tight starts, every strong spatial limit is positive almost everywhere on $I\times\mathbb R^d$. Fix a positive-measure Borel set $E$ inside $(1/2,1)\times B_M$, trimming a little at the time endpoints while retaining positive measure. Take $R_0$ so $|X|+|V|\le R_0$ with probability at least $1/2$ at each deterministic time. For small $h>0$ mark background jumps from such pre-states at $s\in[1/2,1-2h]$ so their absolute postvelocity $u$ is uniform on $B_{D/h}$, at total rate $c h^\sigma$, where $D>2(M+R_0+1)$. Indeed the jump density on that ball dominates $c' h^{d+\sigma}$. Marks are used only for observation and leave compensation unchanged. Use only the first selection. The probability of earlier selection is at most $c h^\sigma$ by compensation, so its time law is between $(c/4)h^\sigma ds$ and $c h^\sigma ds$ there. This calculation uses only predictable eligibility, with independent future increments at the selected jump. Equivalently one can insert the marked jump by Poisson compensation, with the earlier no-selection indicator. Omitting $|w|\le\delta$ in the selection and then sending $\delta$ to zero is legitimate since the omitted selected intensity is at most $C h^{d+\sigma}\delta^d$.

Average observations $t=s+h\tau$ for uniform $1\le\tau\le2$, retaining the event $\sup_{[s,s+2h]}|V-u|\le B r$ with $r=h^{1/\sigma}$, conditionally of probability at least $1/2$ by (1) for fixed large $B$. Divide this submeasure on $(t,x)$ by $c h^\sigma$ and call it $\zeta_h$. The actual occupation dominates $c h^{1+\sigma}\zeta_h$ by the single selection and window density $1/h$.

For fixed launch time and prehistory, partition the postvelocity ball into pieces of grid cubes of side $r$, centers $u_j$, masses $p_j\le C(hr)^d$. On a piece subtract the flight from $X_s$ at velocity $u_j$ and divide elapsed time, velocity and space by $h,r,hr$. The row remains admissible since $h r^{-\sigma}=1$, and on the retained event the scaled velocities stay in a fixed ball. The restricted occupation is dominated by the unrestricted one with a smooth cutoff equal to one there. Section 4 on $[1,2]$ bounds its conditional $L^2$ norm by a fixed constant. Scaling back to $(\tau,x)$ costs $(hr)^{-d/2}$. The tubes $|x-X_s-h\tau u_j|\le C hr$ have bounded overlap at each $\tau$. Hence the squared norm after summation is at most $C(hr)^{-d}\sum p_j^2\le C$. Average in prehistory including the normalized time density factor at most one to get densities $g_s(\tau,x)$, zero outside the launch interval. Jointly measurable versions follow by differentiation of the measure kernels. Then $\zeta_h$ has density $\int_1^2 g_{t-h\tau}(\tau,x)d\tau$, uniformly bounded in $L^2$ by Cauchy–Schwarz and change of variables.

For nonnegative continuous tests $\phi$ supported compactly in $(1/2,1)\times B_{M+1}$ and sufficiently small $h$,
$$
            \int\phi\,d\zeta_h\ge c_1\int\phi\,dt\,dx
                               -C\omega_\phi(2Bhr).
$$
Indeed $X_s+h\tau u$ has density bounded below on $B_{M+1}$, the retained event has probability at least half for each launch, and the position error is at most $2Bhr$. Use the lower launch rate and the trimmed time margins. Approximate $1_E$ in $L^1$ and $L^2$ by one such test, using the uniform $L^2$ bound, then fix $h$ small enough. This gives $\zeta_h(E)\ge c_1|E|/2$ uniformly. The original occupations therefore give $E$ uniformly positive mass. This proves the positivity claim, and two such sequences cannot have $\int\min(m_0,m_1)dt\,dx\to0$ for their spatial densities on a common band, by simultaneous strong subsequential limits.

## 6. Transfer to the original problem

Suppose the target estimate fails at a tuple satisfying (A). By [T] §2 normalization and its transfer lemma, there are whole-space classical solutions $w_n$ in $[0,1]$ with zero source, values tending to $i=0,1$ at respective anchors $(t_i,x_i,v_i)$ in the open core, and lower measure $Q$. Here and below suppress anchor dependence on $n$. As at the end of the transfer proof in [T], evaluate each solution with both phase variables multiplied by $c_{d,\sigma}^{-1/\sigma}$. The multiplier gains the factor $c_{d,\sigma}$ and the anchors still approach $(1,0,0)$. More precisely, the construction (10) and its following multiplier in [T] give full lower background plus even measurable excess supported on $|w|>e_n$ for some $e_n>0$. This property survives the dilations and normalization of values. The approximating solutions have bounded phase derivatives on each strip at each stage. The transfer argument is independent of the positive sectors.

Set $t_*=\min(t_0,t_1)$, $H_0=1/4$. Launch process $i$ from $(-x_i,v_i)$ with row evaluated at $(t_i-\tau,-X,V)$ for elapsed time $0\le\tau\le t_i-t_*+H_0$. Then
$$
                w_n(t_i-\tau,-X_\tau,V_\tau)
$$
is a bounded martingale. Indeed the drift is minus the transport derivative plus the velocity generator, zero by the equation. The small compensated integrand is $O_n(|w|)$, the paired drift is $O_n(|w|^2)$, and large jumps have finite rate. Localization and the jump isometry therefore show that the expected integrated squared jumps are bounded by the initial value times one minus that value, tending to zero. At every time the expected square distance from $i$ also tends to zero uniformly by boundedness and the martingale mean.

Restart at elapsed time $t_i-t_*$ to synchronize both processes at physical time $t_*$. Starts are tight by (1) and bounded anchors. On $H_0/2\le u\le H_0$ write $m_i(u,x)$ for their spatial densities, and put
$$
               b_n(u,x)=\fint_{B_1} w_n(t_*-u,-x,v')\,dv' .
$$
For prevelocities $|V|\le D_0$ the true jump density into $B_1$ is at least $c_{d,\sigma}(1+D_0)^{-d-\sigma}$. Thus Jensen and the squared jump estimate give $\int |b_n-i|^2m_i\,du\,dx\to0$ for each $i$, first restricting the expectation to these prevelocities and then taking $D_0\to\infty$ by tightness. Since $b^2+(1-b)^2\ge1/2$, the overlap would tend to zero. This contradicts §5 on the dilated common band and proves (A).
