# An exact scale obstruction to a separate conditional-Fisher absorption

Version CIS1, 2026-10-24. Written diagnostic, self-checked; separate review pending. This proves a failure of one proposed pointwise comparison by explicit smooth positive priors. It is not a counterexample to the target, to a physical-time signed cancellation, or to an estimate retaining the complete Gaussian commutator matrix.

## CIS1 — Smooth periodic priors and a fixed continuous Gaussian label

Use the velocity torus of period `2pi`, with normalized Lebesgue measure, solely for this diagnostic. The periodized stable generator is defined by applying the raw real-line even kernel to periodic functions. It satisfies

    L_sigma cos(nv)=-c_sigma n^sigma cos(nv),
    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw>0,
    0<sigma<2.

Fix `0<epsilon<=1/4` and the smooth probability prior

    mu_n(v)=1+epsilon cos(nv),   n=1,2,... .

The prior is strictly positive. Let the independent static label `eta` have the fixed centered Gaussian law of variance one on the real line, and add it modulo `2pi`. Its Fourier coefficient at frequency `n` is `rho_n=exp(-n^2/2)`.

Let the Gaussian observation have velocity Fourier multiplier `exp(-h^a eta_frequency^2)`, where `a>0`. This is also the velocity marginal of any of the adapted kinetic Gaussians with that vertical multiplier when the prior is uniform in position. Write

    r_(n,h)(v)=1+b_(n,h) cos(nv),
    b_(n,h)=epsilon exp(-h^a n^2),
    p_(n,h)(v)=1+b_(n,h) rho_n cos(nv).

The joint label/observation density is

    F_(n,h)(eta,v)=j(eta) r_(n,h)(v-eta),

and its observation marginal is `p_(n,h)`. All relevant functions are smooth and positive; the label law is fixed independently of `n,h`.

## CIS2 — The two conditional dissipations can be computed exactly

Let

    I_v(f)=integral |f'|^2/f,
    E_sigma(f)=-integral log(f) L_sigma f.

The conditional vertical Fisher information of the label is

    D_v(F)=integral F |partial_v log(F/(j p))|^2
          =I_v(r)-I_v(p).                              (CIS2.1)

The identity follows by expanding the square and using that the marginal score is the conditional expectation of the joint score. The conditional entropy dissipation under common stable velocity noise is likewise

    D_sigma(F)=E_sigma(r)-E_sigma(p).                  (CIS2.2)

Indeed the joint density is a mixture of translations of `r`, with the fixed factor `j(eta)`; the constant label logarithm has zero collision contribution. These differences are the exact joint-minus-marginal quantities, rather than the Fisher information of either marginal alone.

For `f(v)=1+b cos(nv)`, `0<b<=1/4`,

    I_v(f)=n^2 b^2 integral sin^2(nv)/(1+b cos(nv)),
    E_sigma(f)=c_sigma n^sigma b integral
                               cos(nv) log(1+b cos(nv)).

Both dimensionless factors are comparable to `b^2`, uniformly in this range. More precisely,

    b^2/[2(1+b)] <= I_v(f)/n^2 <= b^2/[2(1-b)],
    b^2/[2(1+b)] <= E_sigma(f)/(c_sigma n^sigma)
                                      <= b^2/[2(1-b)]. (CIS2.3)

The first estimate is immediate. For the second, differentiate the integral of `cos(nv) log(1+b cos(nv))` with respect to `b`; its derivative is the integral of `cos^2(nv)/(1+b cos(nv))`, between `1/[2(1+b)]` and `1/[2(1-b)]`, and its value at zero is zero.

For all sufficiently large `n`, `rho_n<=1/2`. Apply CIS2.3 to amplitudes `b` and `b rho_n`. Subtracting gives fixed positive constants `c,C`, independent of `n,h`, such that

    c b_(n,h)^2 n^2 <=D_v(F_(n,h))<=C b_(n,h)^2 n^2,
    c c_sigma b_(n,h)^2 n^sigma <=D_sigma(F_(n,h))
                                  <=C c_sigma b_(n,h)^2 n^sigma.
                                                               (CIS2.4)

For example, the lower factor before subtraction is at least `2b^2/5`, while the marginal upper factor is at most `b^2/6`; their difference is positive uniformly. Thus no cancellation between the two conditional dissipations changes their displayed orders.

## CIS3 — The comparison factor and its exact limitation

Set `h_n=n^(-2/a)`. Then `b_(n,h_n)=epsilon exp(-1)` is a fixed positive number. CIS2.4 gives

    h_n^(a-1) D_v(F_(n,h_n))/D_sigma(F_(n,h_n))
       comparable to h_n^(a sigma/2-1)
       =n^(2/a-sigma).                               (CIS3.1)

Consequently, if `a<2/sigma`, there is no constant uniform over smooth positive priors and small auxiliary scales for the inequality

    h^(a-1) D_v <= C D_sigma.

The same conclusion holds with any fixed positive constant multiplying the stable generator; it only changes the comparison constant. The example uses a fixed continuous Gaussian label, not an increasingly complicated label distribution.

This can also be placed at positive physical times of an actual constant-coefficient **periodic velocity** evolution: evolve `mu_n` under `lambda L_sigma` and take `t_n=(lambda c_sigma n^sigma)^(-1)`. Its cosine amplitude is then multiplied by `exp(-1)` and every calculation above is unchanged up to fixed constants. This statement is only about that periodic diagnostic. It is not a probability-law example on the full real kinetic phase space and is not presented as a target counterexample.

For context, the elementary Gaussian log-loss estimate in FLF splits jumps at the observation velocity scale `h^(a/2)`. Its small-jump majorant is `C w^2 h^(-a)` and its large-jump entropy majorant is constant for a fixed finite label. Integrating the stable jump measure gives the upper majorant `C h^(-a sigma/2)`. The integral of this particular majorant over `0<h<1` is finite exactly when `a<2/sigma`; multiplying it by a nonnegative power of `1+|log h|` does not relax that threshold.

Thus a strategy using that generic positive-collision majorant together with a separate domination of the negative vertical conditional Fisher term by stable conditional dissipation faces incompatible exponents. At `a=2/sigma` the comparison no longer diverges, but the displayed collision majorant has a logarithmically divergent auxiliary integral. For `a>2/sigma` its power integral also diverges. This does **not** assert that the actual signed collision contribution diverges in those regimes, nor does it supply an unproved continuous-label collision majorant. It diagnoses only the combination of those two coarse estimates.

The complete physical Gaussian commutator has spatial and mixed terms as well as the negative vertical term. For priors uniform in position, these full transport terms cancel while the separate conditional vertical Fisher information can be large. Any successful full-class argument may use precisely that additional structure or physical-time cancellation; neither possibility is ruled out here.
