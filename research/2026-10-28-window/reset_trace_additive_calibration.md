# Additive-kernel calibration of the projected entropy criterion

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: auxiliary proper-class proof, awaiting independent reconstruction.
This is a calibration of the new projected-entropy mechanism, not a new
unrestricted Hölder theorem. Time-dependent additive kernels are already
within established proper classes in the repository.

## AEC1. The additional hypothesis and conclusion

Assume the original jump compensator is a **deterministic** measurable
$K_t(w)$, even in $w$, with the fixed stable bounds
$\lambda|w|^{-d-\sigma}\le K_t(w)\le\Lambda|w|^{-d-\sigma}$.
Assume $|X_0|+|V_0|\le R_0$ almost surely. Use the actual FGR receiving resets
of rate $q$ and density $N(0,qI_d)$, for every $q\ge1$. Fix $0<t_0<T$.

For $U$ uniform on $[t_0,T]$, set
$\mu=\mathcal L_P(U,X_U)$ and $\mu_q=\mathcal L_{Q_q}(U,X_U)$.
Then

$$ \sup_{q\ge1}D(\mu_q\Vert\mu)<\infty.              \tag{AEC1.1} $$

The constant depends only on the displayed structural and geometric data.
Thus this class satisfies PET's sufficient projected-entropy criterion.

## AEC2. Conditioning on the genuine reset clock is justified in this class

After FGR's marking, both the original-jump compensator $K_t(w)dw,dt$
and the receiving-reset compensator $q\gamma_q(u)du,dt$ are deterministic.
Their joint exponential counting identities show that they are independent
Poisson random measures; infinite activity is recovered by truncating the
original marks away from zero. This is the special fact used below.

Condition on reset times up to $t$, with flight lengths
$\ell_0,\ldots,\ell_N$, summing to $t$. Then the actual position is

$$ X_t=X_0+\ell_0V_0+G_B+Y_A,\qquad
B=q\sum_{j=1}^N\ell_j^2,\qquad
A=\frac1{1+\sigma}\sum_{j=0}^N\ell_j^{1+\sigma}.     \tag{AEC2.1} $$

Here $G_B$ is a centered Gaussian of covariance $BI_d$, independent of the
original-jump contribution $Y_A$ and the initial state. The latter is an
additive infinitely divisible vector with even Lévy density between
$\lambda A|y|^{-d-\sigma}$ and $\Lambda A|y|^{-d-\sigma}$.
Indeed an original velocity jump at time $s$ contributes its increment
times the duration until the next reset (or $t$); integrating this weight
to the power $\sigma$ gives exactly $A$.

Splitting off the isotropic stable lower component gives
$\|p_{Y_A}\|_\infty\le CA^{-d/\sigma}$. This elementary density bound follows
from the characteristic function bound $e^{-cA|\xi|^\sigma}$ and Fourier
inversion; convolution with the independent residual cannot increase its
supremum. Whenever $B>0$, Gaussian convolution alternatively gives
$\|p_{X_t\mid\mathrm{clock}}\|_\infty\le CB^{-d/2}$.

## AEC3. Uniform actual projected density and moment bounds

Split according to the first reset time $S$.
If $S\ge t/2$, including no reset, then $\ell_0\ge t/2$ and
$A\ge(t/2)^{1+\sigma}/(1+\sigma)$; hence the conditional density is
bounded by a constant uniform for $t\in[t_0,T]$.

If $S<t/2$, write $u=t-S\ge t/2$ and let $M$ be the number of subsequent
resets in that interval. The receiving-flight lengths sum to $u$, so
$B\ge qu^2/(M+1)$. Conditional on $S$, $M$ is Poisson with mean $qu$.
Thus

$$
E[B^{-d/2}\mid S]
\le q^{-d/2}u^{-d}E(M+1)^{d/2}\le C_{d,t_0,T},
$$

using the elementary Poisson moment bound
$E(M+1)^a\le C_a(1+(qu)^a)$. Averaging both branches proves

$$ \sup_{q\ge1,\,t\in[t_0,T]}\|p_q(t,\cdot)\|_\infty\le C. \tag{AEC3.1} $$

For one $0<\beta<\min(1,\sigma)$, the stable upper bound and
$A\le T^{1+\sigma}/(1+\sigma)$ bound $E|Y_A|^\beta$ uniformly. This can
also be seen directly by splitting the original jumps at radius $r$ and
using the small-jump second moment and large-jump rate to bound its tail.
For the Gaussian part,

$$
E B\le qE\sum_{j=0}^N\ell_j^2
=2q\int_{0\le a\le b\le t}e^{-q(b-a)},da,db\le2t.
$$

Concavity then bounds $E|G_B|^\beta$. The bounded initial data give

$$ \sup_{q\ge1,\,t\in[t_0,T]}E_{Q_q}|X_t|^\beta\le C.       \tag{AEC3.2} $$

## AEC4. The base projected density has a uniform polynomial lower bound

Without resets the effective original-jump Lévy density has $A=t^{1+\sigma}/
(1+\sigma)$, bounded above and below by positive constants on $[t_0,T]$.
It follows that the base position density obeys

$$ p(t,x)\ge c(1+|x|)^{-d-\sigma},\qquad t\in[t_0,T].       \tag{AEC4.1} $$

Here is a direct proof of the lower bound. Split off a fixed, positive
isotropic channel $c_0|y|^{-d-\sigma}1_{|y|>1}$ from the effective Lévy
density. Its finite-rate compound Poisson law has a uniformly positive
probability of exactly two jumps. The convolution of its normalized jump
density with itself is bounded below by
$c(1+|x|)^{-d-\sigma}$: for $|x|$ large integrate one jump over $2<|y|<3$;
for $x$ in a fixed compact ball integrate over a sufficiently distant
fixed shell, so both jump densities have a positive lower bound there.
The residual original law has a uniformly bounded $\beta$ moment and thus
uniformly positive probability in one fixed ball. Its convolution with
this two-jump density retains the polynomial lower bound. Bounded initial
shifts do also. Existence of the full base density follows by splitting
off an isotropic stable small-jump component, whose Fourier transform has
integrable decay. Thus the argument concerns the full base density, not
merely a formal lower density for a singular law.

## AEC5. Entropy and the exact scope of the calculation

Since physical time is observed with the same uniform distribution, its
density cancels in the relative entropy. By (AEC3.1), (AEC4.1), and Jensen,

$$
D(\mu_q\Vert\mu)
\le\log C+\log(1/c)+(d+\sigma)E_{Q_q}\log(1+|X_U|)
\le C,
$$

where (AEC3.2) bounds the logarithmic moment. This proves (AEC1.1).

The calculation uses the **retained original stable noise** on the
late-first-reset branch. A free random flight with a singular initial
spatial law would not have that branch's density bound.
Its failure point for the unrestricted predictable kernel is equally exact:
conditioning on reset times and receiving marks no longer leaves an
independent additive original noise with the conditional characteristic
function used in (AEC2.1). The coefficient may read the actual history.
Neither the conditional density bound nor the resulting entropy bound is
claimed in that setting. FSD's free backward tests and PFS5's score covariance
remain valid there precisely because they do not make this conditioning step.
