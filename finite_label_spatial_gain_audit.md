# Review of the position-independent spatial and binary-flux gain

CANDIDATE_VERSION: complete FLS1–FLS5 in `finite_label_spatial_gain.md`, frozen Git blob `878f9c833ae51078c0323d983532a1ac859bdb07`.

DEPENDENCY_VERSIONS: the workspace hashes of `spatially_homogeneous_fourier.md` and its separate audit were verified as `e9de79a9fab9997e16dfa03e76c0e0ac93eed51e` and `5390dd238389ffc1d1f07faf90875a9381ce8fb4`. The binary Fisher inequality is FLA2 in `finite_label_amplitude.md`, `644af9dca82f6e1b816723983c8a9a0a300454cf`, separately reconstructed by this reviewer.

PROVENANCE: `/root/theorem_interface` assigned the amplitude-sensitive question to the latent-Bessel worker, discussed the centered three-block conjugation and Banach-valued Fourier tail argument before the freeze, and then read and reconstructed all of the frozen candidate. The reviewer also read the SHF operator statement and its construction and separate audit to verify the exact input class and norm. This is a separate-worker review with prior discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for the displayed position-independent finite-perturbation class, `d=1`, `1<sigma<2`, with arbitrary independent initial probability law. The new conclusions are spatial derivative total-variation bounds and an absolute binary-flux amplitude bound. No uniform velocity density or velocity Fisher estimate is asserted, and the unrestricted position-dependent target is not resolved.

## Centering and the retained Fourier factor

On the three blocks, summing the displayed `Y_j` cancels the intermediate endpoint velocities exactly and leaves `integral_0^1 V_r dr-v_0`. The operator conjugation has left multiplier `exp(-i xi(1-b_j)v)` and right multiplier `exp(i xi(1-e_j)v')`. Both have modulus one, so the previously checked SHF bound applies to each centered block, uniformly over every starting velocity, starting time, and microscopic cutoff. This is an operator bound for arbitrary complex bounded Borel terminal functions; a characteristic-function estimate with terminal function one would not suffice here.

Evenness and the uniform upper Lévy bound give the stated maximal excursion tail. The probability of any proposed jump above a fixed multiple of `R` is at most `C R^(-sigma)`; the remaining compensated martingale has expected bracket at most `C R^(2-sigma)`, and its maximal inequality gives the same tail order. Thus every conditional block moment of order `p_0<sigma` is bounded uniformly in its starting velocity. These are centered excursions, so an unbounded initial velocity creates no missing moment term.

The phase representation and uniform `p_0` moment, with `p_0>1`, justify operator-norm differentiation. The derivative increment is bounded by `C |u|^(p_0-1)`, and the ordinary first difference is bounded even by `C|u|`. A derivative of the three-factor product uses one factor. A difference of that derivative uses at most one additional factor. At least one undifferentiated, undifferenced block therefore retains the SHF exponential Fourier decay. The same estimate holds at `xi+u` for `|u|<=1` after altering structural constants. This proves the total-variation estimates in FLS2.5 without assuming any endpoint convolution independence or differentiability of the kernel.

## Banach-valued inversion and global spatial derivative mass

Multiplication by any fixed polynomial in `xi`, followed by one derivative and one first difference, preserves the integrability and Hölder-increment estimates: the remaining polynomial factors are absorbed by the exponential Fourier decay. The complex terminal-velocity measures vary continuously in total variation, so their images are separable and their Fourier integrals are legitimate Bochner integrals in the Banach space of finite complex measures.

For each spatial derivative order, integration by parts expresses `i x H_j(x)` through the inverse transform of `F_j'`. The boundary term vanishes by the Fourier decay. Shifting the latter integrand by `u=pi/x` produces a multiplier of modulus two. The L1-in-frequency increment bound then gives `||H_j(x)||_TV<=C_j |x|^(-p_0)` for large `|x|`. Because `p_0>1`, this is globally integrable in the spatial variable. Testing the resulting measure-valued density against bounded terminal-velocity functions and using scalar Fourier uniqueness identifies it with the actual joint law and its distributional spatial derivatives. No velocity density is presupposed.

Kinetic scaling multiplies a spatial derivative of order `j` by `t^(-j(1+1/sigma))`. The rescaled coefficient remains position independent, even, in the same ellipticity interval, and constant below the rescaled cutoff. Mixture over initial states preserves the total-variation estimate because the bound is uniform in each starting position and velocity. This checks FLS1.2, including arbitrary initial laws without a moment assumption.

## Nonnegative Fisher interpolation

For a nonnegative smooth one-dimensional function, the local Taylor argument is correct in both cases. If `|f'|<=r M_x`, the displacement `|f'|/M_x` gives `|f'|^2/f<=2 M_x`; otherwise the displacement `r` gives `|f'|<=2 f/r`. Integration of the local supremum of `|f''|` is bounded by `||f''||_1+2r||f'''||_1`. The mollifier identity bounds `||f''||_1` by `C r^(-2)||f||_1+C r||f'''||_1`. It also establishes the needed finiteness of that intermediate norm: the difference of `f''` and its mollification is L1 by the L1 third derivative, while the mollified second derivative equals convolution of `f` with the mollifier's second derivative and is L1. Optimizing the radius gives FLS4.1.

After Gaussian convolution, the slice hypotheses hold almost everywhere in velocity, and the third spatial derivative has L1 norm bounded by the total variation in FLS1.2. Hölder's inequality in velocity yields `F_x(g_h(t))<=C t^(-2-2/sigma)`. The two separate Gaussian bounds follow from its inverse covariance entries. Thus spatial Fisher information is controlled without importing an invalid velocity Fisher bound for the concentrating radial-shell examples.

## Amplitude integration and remaining interface

The binary Cauchy–Schwarz and square-root translation estimate gives

    |I_h(t)| <= C min(a,a^2 h^(-1/2))
                    min(t^(-1-1/sigma),h^(-3/2)).

The only physical crossover needed is `t=h^(3sigma/(2sigma+2))`. Its two time integrals give the factor `h^(-3/(2sigma+2))`. Integrating below `h=a^2` with the linear amplitude and above it with the quadratic amplitude gives the same power `a^(3sigma/(sigma+1))`. The time integral to infinity converges, so the statement genuinely has no hidden finite-horizon constant. All these estimates are absolute-value estimates, not a favorable signed cancellation assertion.

The proof uses spatial independence exactly where SHF closes on terminal velocity functions after velocity paths have met. For arbitrary position-dependent kernels that closure is unavailable. The candidate does not replace it by an independent-baseline assertion. It also does not sum binary label identities after other labels have been added, whose transport would contain extra posterior covariances. Those limitations are necessary and explicitly retained.
