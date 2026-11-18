# A sharp physical-direction ratio and the unmatched outer horizon term

**SAR29 v1.** 18 November 2026. The exponent in the physical-direction translation bound of the *exponential* horizon observation can be made arbitrarily close to its true instantaneous exponential taper. A polynomial prefactor is explicit. Both powers of a fractional Euler comparison are strictly below one, so an unmatched deterministic subtraction on the entire outer mark range has an integrable exponentially small tail. This is compatible with leaving the full exponential observer uncounted even when other auxiliary jumps share an actual failure cap.

## A physical-direction translation estimate

Use TKH29 v2 with full independent uncounted intensity
$c\exp[-b|w|/(T-t)^{1/\sigma}]\nu(dw)dt$ for fixed $b,c>0$ inside the physical floor. At current age $h=T-s$ normalize $u=(T-t)/h$, $v=w/h^{1/\sigma}$. In the terminal free chart a normalized future jump is $(uv,v)$ after reflection, and the current physical shift is $e=(w_*,w_*)$ with $\eta=|w_*|=h^{-1/\sigma}|w|$. Let $K$ be this kernel, also allowing any independent positive convolution. For $0<\delta\le\delta_*$,
$$
 K(y\pm e)\le G_\delta(\eta)K(y),\qquad
 G_\delta(\eta)=C\delta^{-M}\exp[b(1+C_0\delta)\eta],
 \quad M=d+\sigma+1.                                                \tag{1}
$$
Constants including $\delta_*$ depend only on the fixed observer and structural data. The bound concerns this physical slope, not an arbitrary phase shift with the same velocity magnitude.

Reserve half of the uncounted TKH intensity, which retains its already proved uniform local shift estimate in the entire standardized phase. From the rest split two independent finite packet channels. Choose $I_1=[1-\delta,1-\delta/2]$, $I_2=[1/2,3/5]$ in normalized $u$. In each bin prescribe a phase mark $L_uv=(uv,v)$ with packet density $\rho_{B_i}(v)=Z_{B_i}^{-1}\exp[-B_i\sqrt{1+|v|^2}]$. One may take $B_1=b(1+C_1\delta)$ and constant $B_2>b\,2^{1/\sigma}$, with structural $C_1$ ensuring $B_1-bu^{-1/\sigma}\ge c_b\delta$ throughout $I_1$. The Poisson rate parameter of the first bin can be taken at least $c'\delta^{d+\sigma+1}$, the second at least $c'>0$. Indeed after normalization the available density is $c'|v|^{-d-\sigma}e^{-b|v|u^{-1/\sigma}}dv\,du$. Its ratio to $\rho_{B_1}$ is bounded below by a constant times the infimum of $r^{-d-\sigma}e^{c_b\delta r}$, which is at least a constant times $\delta^{d+\sigma}$. The first time bin has length $\delta/2$; the second has a fixed strict exponent margin and fixed length. The packet mass in the unit ball stays bounded below in both bins.

Write $K_{\rm occ}$ for the subkernel on which both bins have at least one designated packet. A configuration with an empty bin can be promoted from count zero to exactly one at the cost of its Poisson rate parameter. Restrict the inserted packet to the unit ball, which still has a fixed probability, with the usual uniform time in its bin. The reserved TKH component gives a uniform lower comparison after the resulting bounded total translation. Promoting all missing bins and summing the three possible missing patterns (and the occupied contribution) proves
$$
                        K\le C\delta^{-M}K_{\rm occ}.                 \tag{2}
$$
This holds pointwise and survives every independent positive convolution. On an occupied configuration choose one packet per bin by its time record. Conditional on their times $u_1,u_2$ and all other marks, their independent amplitudes have the stated densities. Absorb $e$ by shifting them through
$$
  v_1={1-u_2\over u_1-u_2}w_*,
  \qquad v_2=-{1-u_1\over u_1-u_2}w_* .
$$
Their sum and time-weighted sum are both $w_*$. Since $u_1-u_2$ has a fixed positive lower bound, $|v_1|\le(1+C\delta)\eta$ and $|v_2|\le C\delta\eta$. The unit logarithmic Lipschitz bound of $\sqrt{1+|v|^2}$ gives the translation price $\exp[B_1|v_1|+B_2|v_2|]\le \exp[b(1+C_0\delta)\eta]$ on the occupied sublaw. Both orientations work. Combine with (2) to prove (1).

In particular, each kernel conditioned on a count in a *separate*, independent auxiliary channel has (1). Its positive convolutions and positive sums, including CFR29's neighboring-cap populations, have the same bound when this full exponential component is left uncounted.

## The true fractional outer operation

At one moving physical axis let $x,y$ be nonnegative positive-floor output densities with (1), with total masses at most one. For $0<\theta<1$ define $A=x^{1-\theta}y^\theta$, $r=y/x$ and $p=r(y_{\rm out}+e)/r(y_{\rm out})$, using $y_{\rm out}$ solely as an output variable. Primes below mean shifting both densities by $e$. For each fixed physical mark,
$$
 \int A p^\theta
 =\int (x/x')^\theta x^{1-\theta}(y')^\theta\le G_\delta(\eta)^\theta,
 \qquad
 \int A p^{\theta-1}
 =\int (y/y')^{1-\theta}(x')^{1-\theta}y^\theta
       \le G_\delta(\eta)^{1-\theta}.                               \tag{3}
$$
Both use Hölder and one physical translation ratio; a product of two worst-case ratios is unnecessary.

On an outer physical shell leave the actual coefficients and actual killed arrivals in DMC29's directed inequality. The extra term from the uncounted horizon subtraction there is exactly the negative of the common deterministic row times
$A[(1-\theta)p^\theta+\theta p^{\theta-1}-1]$ in the directed convention. Its integral is nonnegative before subtraction, by weighted AM--GM. With $\delta$ a sufficiently small structural multiple of $v_\theta=\min(\theta,1-\theta)$, (1)--(3) imply for every $L\ge1$
$$
 0\le {\rm debit}_{\eta>L}
 \le {C\over h}v_\theta^{-M}L^{-\sigma}
                    \exp[-c b v_\theta L].                           \tag{4}
$$
In fact each exterior radial integrand has exponential
$e^{-b\eta+\gamma b(1+C_0\delta)\eta}$ with $\gamma=\theta$ or $1-\theta$.
Both have strict margin at least $b v_\theta/2$. The radial tail mass above $L$ is $C h^{-1}L^{-\sigma}$ in these units. For $\theta\le1/2$ the term with smaller gap also retains its original prefactor $\theta$; one may use the sharper numerator $C\theta^{-M}[e^{-c b L}+\theta e^{-c b\theta L}]$ in (4). Constants do not use any bound on the target's original receiving velocities.

Thus, for an integrating factor $(h_0/h)^\Gamma$ at fixed positive $\theta$, putting $z=\log(h_0/h)$, a threshold of order
$v_\theta^{-1}[1+(\Gamma+1)z+M\log(1/v_\theta)+\log(1/\epsilon)]$
with a suitable structural multiple makes the normalized total subtraction on this outer range at most $C\epsilon$ per axis. Additional copy factors must be included if several axes move. The true physical arrivals still use DMC's/ CFR's declared cap formula with their actual remaining coefficients. Other auxiliary channels, moderate/inner marks, genuine continuous receipts and endpoint tests still require their own accounting. At exact logarithmic exponent zero the strict exponential margin of (4) disappears; the affine version alone does not justify that limit for a fixed outer threshold.

Inputs: TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e; DMC29's directed fractional formula and CFR29 371c7be7359aa8f99ec63236c334336db43aa5de. The near-current exponential packet slope, its occupied-bin prefactor, and (3)--(4) are proved here.
