# Independent audit: classical energy and velocity-product commutators

Date: 27 October 2026.

Reviewed Sections 2–6 of `work/full_analytic_push.md` and the scope qualifications immediately following them.

## Verdict

**No substantive gap found.** The stopped full-kernel energy identity, residual discounted square identity, maximal color bounds, velocity-product formula, discounted and unweighted commutator estimates, and square-integrable generator-perturbation estimate are correct under the stated classical-function and receiving-strip hypotheses. The initial bounds with source coefficient $3$ were safe; the author has now adopted the sharper coefficient $1$ verified below. The explicit pointwise-equation hypothesis is appropriate: an almost-everywhere identity cannot silently be evaluated along arbitrary singular occupation laws.

## 1. Full process and actual exits

For the backward process the generator is $-T+L_K$. For the selected deficit $G$, it equals $-\widetilde H$. Since $0\le G\le1$ on all actual receiving velocities, including overshoots, the stopped martingale is square integrable. Local derivative bounds for the individual classical function and bounded exterior values make the jump bracket finite. No uniform derivative estimate is used.

The carré du champ has exactly the stated normalization:

$$

L_K(G^2)-2G L_KG=\int(\Delta_wG)^2K\,dw=\Gamma_KF.

$$

Its expected bracket identity therefore includes all jump radii, with no omitted factor of two or discarded exit term. Assigning a cemetery value at an exit before applying Itô would alter the formula; the draft expressly avoids that operation.

Optional stopping gives the first-moment estimate. The process
$G(Z_{s\wedge\tau})+\varepsilon(T_0-s\wedge\tau)$
is nonnegative and supermartingale, giving the maximal probability estimate. Integrating its tail gives the logarithmic maximal expectation bound. The distinction between original-filtration stopping times and stopping times in an arbitrary coupled filtration is correctly retained.

## 2. Residual square identity

For a finite even reserved channel, $L_JG=\int JG(\cdot+w)-qG$. Thus

$$

(-T+L_K-L_J-q)G=-\widetilde H-\int JG(\cdot+w),

$$

and, crucially,

$$

(-T+L_K-L_J-q)(G^2)
=\Gamma_KF-2G\widetilde H-\int JG(\cdot+w)^2.

$$

This is the full original $\Gamma_K$, not merely $\Gamma_{K-J}$. Rearranging the discounted Dynkin identity gives exactly (4.5). Bounding squares by first powers and using the corresponding discounted first-moment identity proves the claimed bound. All endpoint values are actual residual terminal or exit values.

The optional sharper source bound follows by combining the terms before taking absolute values: the source integrand is $(2G-1)\widetilde H$. Hence both full and discounted residual energy are at most

$$

E[G(Z_0)(1-G(Z_0))]+\varepsilon T_0.

$$

The author's revised $\delta+\varepsilon T_0$ bound is therefore valid. More precisely, the full-process formula also subtracts the terminal Bernoulli variance; the discounted residual formula subtracts both the actual discounted terminal variance and the nonnegative $J$-receiver variance. These are exact rearrangements of the two displayed Dynkin identities.

The product-source estimate uses absolute receiving velocities and follows directly by the substitution $a=v+w$. It supplies receiving values, not an equation region for a restarted path. The draft's separate enlargement requirement is necessary and correct.

## 3. Velocity-product commutator

The bounded test estimates follow by splitting at $|w|=1$. For $\Gamma_K\psi$, the small-jump numerator is at most $\|\nabla\psi\|_\infty^2|w|^2$, and the tail numerator is at most $4\|\psi\|_\infty^2$. The radial constants in (5.2) follow. The centered second difference gives the additional factor one half in the small-jump term of (5.3), while its large-jump contribution is $2\|\psi\|_\infty/\sigma$, as stated.

The product identity is exact because $T\psi=0$, and gradient compensations cancel in the jump product rule. Cauchy–Schwarz first in the jump measure and then in path-time occupation proves (5.5). For a discounted residual occupation the same calculation uses its discounted full-kernel energy. For the unweighted residual occupation, the energy costs at most $e^{qT_0}$, so the commutator bound costs only $e^{qT_0/2}$. This factor is correct.

Bounded cutoffs agreeing with velocity polynomials on the live ball are permitted. Their true values at overshoots must be retained, as the draft specifies. No large-jump polynomial moment is implicitly introduced.

## 4. Generator perturbations and exact limits

Finite integrated $b^2K$-mass makes the first-difference perturbation integrable by Cauchy–Schwarz against $\Gamma_KF$. The small-jump linear compensation is absolutely integrable under the same assumption and has zero integral by evenness. Integrated Cauchy–Schwarz proves (6.2).

This is an estimate under the original law. It does not transfer its own occupation measure to a changed law, and the draft correctly says so. An unrestricted relative change at infinitely many small scales can have infinite $b^2K$-mass. The cutoff bound of order $r_n^{-\sigma}$, and hence the error $\sqrt{\alpha_n r_n^{-\sigma}}$, is valid. No relation forcing that product to vanish has been established by the classical approximation.

The controlled product operation is multiplication by a fixed velocity test. It is not velocity differentiation or velocity translation, and it does not close the kinetic transport bracket or a rough measure-valued chain rule. The note's conclusions remain properly limited to the classical near-extremal sequence and its actual laws.
