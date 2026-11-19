# CBF32: a nonstable causal birth-profile observer

Date: 2026-11-19 UTC. Author: `/root`.
Status: exact auxiliary construction and the initial record of a convolution-factor question. **Follow-up:** NQF32, `alternative_nonstable_causal_exact_convolution_factor.md`, now proves the hard-cap factor for sufficiently large structural horizon ratio and normalized intensity, with two independent audits. Sections 3–5 below preserve the original exploratory question and its numerical provenance; their unresolved label refers to that stage. The polynomial-profile factor, global bounded scores, and the original regularity problem are not established by this note.

## 1. Definition and exact transport payment

Write `sigma=2s`, `nu(dw)=|w|^(-d-sigma)dw`, and `D_u w=(u w,w)` in phase space. Choose `0<a<=lambda` and a measurable profile

`b(r,w)=a phi(|w|/(c r^(1/sigma)))`, `r>0`,

where `0<=phi<=1` is nonincreasing, `phi(0+)=1`, and `phi(+infinity)=0`. Put `b(0,w)=0` for `w!=0`. The hard-cap example is `phi(q)=1_{q<=1}`. Define the symmetric phase Lévy measure

`M_h = integral_0^h (D_(r-h))_* [b(r,w) nu(dw)] dr`,

and let `S_h` be convolution with its infinitely divisible probability law `K_h`. Its exponent is

`F_h(xi,eta)=integral_0^h integral [1-cos(w dot(eta+(r-h)xi))] b(r,w) nu(dw) dr`.

For fixed positive h, the Lévy integrability follows from `b<=a` and the bounded slope interval. The measure is increment symmetric and has zero drift. Also `M_h` tends vaguely to zero away from the origin as h tends to zero.

The distributional derivative `partial_r b` is nonnegative. The age derivative is the positive symmetric Lévy generator with measure

`A_h = integral_(-h)^0 (D_u)_* [partial_r b(h+u,w) nu(dw)] du`.

The boundary generator `B_h` has vertical Lévy measure `b(h,w)nu(dw)`. Direct differentiation of the exponent, or integration by parts first for smooth profiles and then monotone approximation, gives

`partial_h S_h = A_h S_h`,

`[v dot grad_x, S_h] = (A_h-B_h) S_h`.                 (CBF1)

Here the same symbols `A_h,B_h` denote their generators, with Fourier symbol minus their nonnegative Lévy exponent. The sign in the commutator can be checked from the Fourier representation of transport, `-xi dot partial_eta`.

Consequently the physical lower row pays the complete age generator:

`G_h := (lambda L_0-B_h)+A_h >= A_h`,                 (CBF2)

where the inequality means nonnegativity of the difference of Lévy measures, not an ordering on arbitrary signed test functions. This identity has no shrinking amplitude factor. The profile's dependence on the birth time r is essential.

For the hard cap, the age measure is particularly explicit:

`A_h = a integral_{0<|w|<c h^(1/sigma)} delta_(D_((|w|/c)^sigma-h)w) nu(dw)`.  (CBF3)

It is a curved family of directions, with the boundary radius represented exactly. It is not an isotropic phase generator and is not being replaced by one.

## 2. Ordinary kinetic scaling, with no amplitude deterioration

Let `Delta_h(x,v)=(h^(1+1/sigma)x,h^(1/sigma)v)`. The substitutions `r=h r'`, `w=h^(1/sigma)w'` give

`M_h = (Delta_h)_* M_1`, `K_h=(Delta_h)_* K_1`.       (CBF4)

The amplitude a and cap parameter c are fixed throughout the age interval. This is ordinary kinetic scaling, rather than the extra small-scale amplitude in HAT32. It does not contradict CPO32: these phase measures are not homogeneous stable Lévy measures.

For the hard cap, let `gamma=(2-sigma)/sigma` and `c_dsigma=|S^(d-1)|/[d(2-sigma)]`. Its covariance is

`Sigma_h = a c_dsigma c^(2-sigma) integral_0^h r^gamma [[(r-h)^2 I,(r-h)I],[(r-h)I,I]] dr`.

The three scalar blocks of the integral are respectively

`2 h^(gamma+3)/[(gamma+1)(gamma+2)(gamma+3)]`,

`-h^(gamma+2)/[(gamma+1)(gamma+2)]`,

`h^(gamma+1)/(gamma+1)`.

They give a strictly positive phase covariance. In dimension one and order one, this reduces to

`Sigma_h = a c [[h^4/6,-h^3/3],[-h^3/3,h^2]]`.       (CBF5)

After dividing phase coordinates by `sqrt(a)c^(1-sigma/2)`, the hard-cap laws converge to the corresponding nondegenerate Gaussian family as c tends to zero at fixed a. Indeed the normalized largest jump tends to zero like `c^(sigma/2)/sqrt(a)`, while the displayed covariance stays fixed; Taylor's formula in the Lévy exponent gives the convergence directly. This convergence alone does not prove the convolution-factor property below.

## 3. The exact unresolved probability-factor question

For a fixed amplification `kappa>1`, can one choose finite L and positive c, structurally, so that

`K_(Lh) = K_h^(convolution kappa) * J_h`              (CBF6)

with a probability measure `J_h` for every h? The convolution power of `K_h` exists because `K_h` is infinitely divisible. By (CBF4), it suffices to decide h=1. The only candidate factor has characteristic function

`jhat(xi,eta)=exp[-F_L(xi,eta)+kappa F_1(xi,eta)]`.   (CBF7)

For the hard cap and sufficiently small marks on a shared open slope interval, the signed Lévy measure `M_L-kappa M_1` is negative. Hence this candidate cannot be an infinitely divisible law. The stable homogeneity argument in CPO32 cannot infer nonexistence of an arbitrary probability factor here: the exponent is not homogeneous.

There is a useful exact reparametrization. At h=1, scaling both phase coordinates by c gives

`M_1^(a,c)=a c^(-sigma) (dilation_c)_* M_1^(1,1)`.

Thus small c asks whether the signed convolution generator with exponent `F_L^(1,1)-kappa F_1^(1,1)` has a positive probability kernel at sufficiently **large** time `a c^(-sigma)`. Small-amplitude Lévy negativity is not a disproof of this question. Conversely, a Gaussian limit on bounded Fourier sets is not a proof of it. Global positivity, including arbitrarily remote phase points, remains necessary.

## 4. Two profile choices and their separate remaining obligations

The hard cap permits exponential tilts, a fully explicit bounded-jump measure, and direct sine-integral numerics at order one. Its light tails do not provide a bounded global logarithmic score; the relative derivative input used for stable observers cannot be imported unchanged.

A possible alternative is

`phi(q)=1/(1+q^k)`, with `k>2-sigma`.

It retains (CBF1)–(CBF4), has finite covariance, and has polynomial tails. On the shared slope interval, the coarse to fine birth-time ratio is at least L. Once `L^(k/sigma)>kappa`, the signed Lévy measure `M_L-kappa M_1` is nonnegative outside a bounded mark ball of radius `C(L,k,kappa)c`. Its negative part is confined to small marks. Positivity of the probability factor and the exact relative derivative estimates are still unproved for this profile.

For `d=sigma=1`, `k=2`, the radial symbol of the polynomial profile is elementary:

`psi_R(q)=pi [|q|-(1-exp(-R|q|))/R]`, `R=c r`.

This follows from `1/[w^2(1+w^2/R^2)]=1/w^2-1/(w^2+R^2)`. It is available for a separate exact-symbol numerical probe.

## 5. Executed hard-cap probes and their scope

The script `../experiments/tempered_causal_convolution_factor.py` evaluates the exact truncated-Cauchy radial symbol, integrates birth times by Gauss–Legendre quadrature, and computes a periodized inverse FFT of (CBF7). Each JSON output records the actual grid, frequency cutoff, quadrature order, parameters, run time, mass, imaginary residue, and negative part. The tested factor is kappa=2.

- `../outputs/tempered_causal_factor_initial.json`: L=2 and 3, c=1, .3, .1, .03. Most candidates already fail the necessary modulus test on the sampled Fourier square. The c=.03, L=3 grid does not detect that failure, illustrating why a bounded grid is insufficient.
- `../outputs/tempered_causal_factor_large_horizon.json`: L=5 and 8, c=1, .1, .03, grid512, frequency halfwidth40, quadrature order160. The computed periodized densities are positive on this grid, with negligible imaginary residues.
- `../outputs/tempered_causal_factor_period_refinement.json`: enlarged phase period, including larger c. Its entries and cutoff residues must be read before interpreting any negative values. A negative value comparable to a frequency-boundary error is not a certified sign.

These are exploratory calculations, not positive-definiteness certificates or counterexamples. A finite period can conceal remote negative tails. The next mathematical action is to prove or refute (CBF7) as a Euclidean characteristic function, followed by a compatible full-tail score estimate if it passes. Even both auxiliary statements would leave the native signed covariance and the original-target proof to be completed.
