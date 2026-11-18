# COM-GMR30-A1 — Independent review of the rare-label Gaussian remainder norm

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND in GMR30's stated actual-law theorem.**

The frozen source reviewed in full is
`root_rare_label_gaussian_remainder_occupation.md`, blob
`fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447`.
I also read its exact predecessor GHR30,
`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2`, to check the coefficient
decomposition and the use of the actual horizon/amplitude current.
HAO's main current, covariance telescope, cascade and moment-free
faces were independently reconstructed in my earlier audit
`d784e19ede76506a6a8596913c6940d22a74500a`. The anchored Hilbert
input used in HBP was separately reconstructed in HBS30 Section 2.

The conclusion is an occupation estimate subject to the displayed
actual remainder norm. This audit does not show that unrestricted
ellipticity or the native folded-height budget supplies that norm.

## 1. The deterministic displacement bridge

For delta=h e, write the rank-one Gaussian on each perpendicular
fiber. Multiply the fixed-endpoint quantity

`min(p(x),p(x+delta)) |A(x)-A(x+delta)|^2`

by the common Gaussian overlap. Insert the ONE posterior `A_s(y)`
between the two endpoint posteriors. In the first resulting term,
bound the product of the two minima by `p(x)G_s(y-x)`; in the second,
bound it by `p(x+delta)G_s(y-x-delta)`. Each integrates to the exact
conditional-variance gap. This gives the factor four in (3).

For `s=h^2`, the overlap of the two one-dimensional Gaussians with
variance `2h^2` is a fixed strictly positive number. Thus the
deterministic displacement is controlled by a heat variance gap with
no dependence on dimension, latent location, or feature rarity. The
case h=0 is separate and trivial. No isotropic full-rank overlap or
pointwise Gaussian density ratio is being assumed.

The unconditional conditional-variance identity (2) is exact for a
bounded label and an arbitrary prior. It is valid on each fiber and
can be integrated in the remaining coordinates by Tonelli.

## 2. The rare-label Fisher factor and its constants

Under covariance parameter `Q_s=Q+s ee^T`, the actual observation
noise has covariance `2Q_s`. Its directional score is

`S_s=-(1/2)e^T Q_s^(-1)(Y-m(z))`,

so its unconditional law is centered Gaussian with variance
`v_s=(1/2)e^T Q_s^(-1)e`. This variance is independent of the
latent center even when that center has no moment.

Differentiating the actual posterior gives
`partial_e A_s=Cov(f,S_s|Y)`. Conditional Cauchy--Schwarz therefore
gives (4), because both conditional variances are bounded by their
conditional second moments. It is important that the proof retains
the product of those conditional moments.

The density
`R_s=E[f^2|Y]/M`
has p_s-mean one, is nonnegative, and is at most `E_0^2/M`. Therefore
its relative entropy is at most `log(E_0^2/M)`. Conditional Jensen
and the one-dimensional Gaussian formula give exactly

`E_(p_s) exp(E[S_s^2|Y]/(4v_s)) <= sqrt(2)`.

The entropy variational inequality applied to this positive random
variable yields

`E_(Pi_s) E[S_s^2|Y]
 <=4v_s[log(E_0^2/M)+(1/2)log 2]`.

Combining this with (4) gives the asserted bound by
`C M v_s[1+log(E_0^2/M)]`. Matrix order gives
`v_s<= (1/2)e^T Q^(-1)e`. This reconstructs (5), including the
logarithm and covariance convention. The case M=0 has zero label
almost surely and is correctly defined separately.

The heat identity has the correct factor and sign:

`-d_s integral p_s A_s^2 =2 integral p_s |partial_e A_s|^2`.

One direct justification uses the heat equations for p_s and p_s A_s
and a spatial cutoff. Their first and second derivatives have finite
L1 norms inherited from the positive initial Gaussian; the label is
bounded. The posterior Fisher bound above controls the remaining
quadratic term. Boundary errors vanish as the cutoff expands. This
uses Gaussian-noise derivatives only and introduces no latent moment.
Integrating to h^2 proves the small-displacement estimate. The bound
`J_delta<=4M` follows by bounding each endpoint with its own density
and conditional Jensen. Taking the minimum proves (1).

## 3. Same-law coefficient application

For every fixed physical time and original mark w, the remainder
`e_t(w)` is a bounded latent label in the SAME current observation.
Its second moment `M_t(w)` is taken under that actual path law,
including any original history. As the observation age varies at
that fixed physical time, this moment does not change. The proof
does not introduce a copied physical mark or a different prior.

The scalar full row remains elliptic before the feature/remainder
split. HAO's endpoint inequality therefore retains the same native
stable coercivity. Only its nonnegative row-contrast debit is split.
For the remainder, pointwise

`min(p,p_delta)^gamma
 <=||p||_infinity^(gamma-1)min(p,p_delta)`.

The Gaussian maximum contributes
`C theta^(-d(gamma-1))r^(-kappa)`, and the exact leverage identity
contributes `C|w|^2/(theta r^(2/sigma))`. Applying (1) therefore
gives exactly the remainder term displayed in Section 4 of GMR.
This remains valid for singular initial laws and arbitrary rare
correlation between the remainder label and the latent phase.

## 4. Complete age integration and monotonicity

Put `a=2/sigma>1` and
`x=|w|^2[1+log(E_0^2/M)]`. For M>0 the crossover age is a
structural multiple of `(x/theta)^(1/a)`. Splitting there gives

`integral_0^T r^(-kappa) min(1,C x/(theta r^a))dr
 <= C min(T^(1-kappa),theta^(-xi_kappa)x^xi_kappa)`,

where `xi_kappa=(1-kappa)/a`. The two integrals converge because
`kappa<1` and `a+kappa>1`. The constants are uniform for
`0<kappa<=1/2` at fixed sigma. Using `theta<=1` and `T<=1` then
gives the capped bound in (8), including all large marks.

For `0<x<1`, `min(1,x^xi_kappa)` increases as kappa increases;
for x>=1 it is identically one. Hence `kappa<=kappa_0` bounds that
mark factor by the one in the assumed norm. The amplitude factor
`theta^(-xi_kappa)` need not have the same monotonicity and is not
replaced by a nonexistent monotone bound: it stays in the actual
super-exponentially summable amplitude sequence. The source proof
uses precisely this valid separation.

The integration is over the real triangle of physical time and age.
The fixed-time estimate is first integrated in age, then its exact
`M_t(w)` is integrated in original physical time and mark. This
produces the quantity `A_(kappa_0)(T)` in (6), not a norm on an
independent observation history.

## 5. Cascade, fine face, and the examples

The native copy is absorbed by the next amplitude exactly as in
HAO. The Hilbert feature debit is still a multiple of the identical
fine-face entropy and is absorbed by choosing gamma sufficiently
close to one. The remainder is an additive paid term, with amplitude
factor

`theta_n^(-d(gamma-1)-xi_kappa)`.

HAO's weights dominate this fixed power. The choice of gamma is
independent of the size of the remainder norm. The initial Gaussian
face costs `C T^(1-kappa)` for an arbitrary probability law, and the
fine covariance tends to zero. Thus the same approximate-identity
duality proves (7). Boundedness of the FULL actual row supplies the
moment-free entropy chain rule, regardless of how its summands are
represented.

For the stated mean-square power example, on sufficiently small
marks use

`d/dM {M[1+log(E_0^2/M)]^xi}
 =[1+log(E_0^2/M)]^(xi-1)
       [1+log(E_0^2/M)-xi]>0`

for `0<xi<1`. The upper power envelope can therefore be inserted
even when the actual M is much rarer. The remaining radial exponent
relative to logarithmic measure is `2 beta-sigma kappa_0`, with
only a logarithmic factor. Its positivity gives the asserted finite
norm. Larger marks use the cap and the bounded error.

Finally, subtracting `E e_t(w)` into the deterministic profile is
an algebraic operation on the same law. It preserves the full row
and endpoint contrasts, replaces the second moment by the variance,
and needs the declared `2E_0` bound. It is not a change of measure.

The unrestricted error norm and the actual native graph/communication
gate remain unproved. No further closure is certified by this audit.
