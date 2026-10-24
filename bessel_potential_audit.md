# Audit of the Bessel positive-potential reduction

CANDIDATE_VERSION: `bessel_potential_bridge.md`, frozen Git blob `20323c8f04403ec76bd4fae17aba71c7fe21afc2`, read completely and hash-checked during the 2026-10-24 continuation.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction by `/root/theorem_interface/small_contrast_probe`, requested by the author `/root/theorem_interface`. The root proposed this Bessel route; the reviewer did not author BP1–BP3. The reviewer read SUMMARY, the exact target and the complete research procedure earlier, and reconstructed the kernel integrals and the complete transform directly. It also inspected the compact-potential and stopped-law interfaces. This is a separate model-worker mathematical check with shared project context, not formal verification or a blinded expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: BP1–BP3 and the stated final fixed-reference-kernel interface, in d=1, `1<sigma<2`, `beta=2-sigma`. Checked the positive mixture, probability normalization, Levy density and exponent, uniform stable comparison, positive triangular potential, changed-tail measure source, exact linear commutator, posterior variance bound and projected-mass implication. No absorption, projected occupation theorem or near-local/full-target Holder theorem is proved.

VERDICT: **NO_GAP_FOUND within the stated auxiliary scope.**

ISSUES: No material gap found. For a killed law whose stopping time includes the fixed horizon, include the horizon-killing atom in the exit measure, or equivalently use the left terminal trace and exclude that atom; the first convention is the repaired PP3 convention in `projected_potential_bridge.md` at `97f18f53ff0425574eb01974ecea36dc177a4be7`. The exit mass remains at most one. The small prefactor beta is not an absorption estimate, and the candidate expressly leaves that step open.

## BP1: positive mixture and exact Fourier normalization

Put `b=beta/2` and `c_b=sin(pi b)/pi`. The Stieltjes formula follows by substituting `t=(1+eta^2)u` into

\[
 \int_0^\infty\frac{u^{-b}}{1+u}du=\frac\pi{\sin(\pi b)}.
\]

The inverse Fourier kernel of `(q^2+eta^2)^(-1)` is `e^(-q|y|)/(2q)` under the stated convention. With `t=q^2-1`, the differential `dt=2q dq` gives exactly

\[
 j_\beta(y)=c_b\int_1^\infty(q^2-1)^{-b}e^{-q|y|}dq.
\]

The integrand is positive and even. Its mass can also be checked without invoking a distributional value: integrating in y gives

\[
 2c_b\int_1^\infty\frac{(q^2-1)^{-b}}q\,dq
 =c_b\int_0^\infty\frac{t^{-b}}{1+t}dt=1.
\]

Twice differentiating away from zero gives the candidate's positive K_beta. For its characteristic exponent, use

\[
 \int_{\mathbb R}(1-\cos(\eta w))e^{-q|w|}dw
 =\frac{2\eta^2}{q(q^2+\eta^2)}.
\]

Multiplication by the mixture weight in K_beta and the same substitution yield

\[
 \int(1-\cos(\eta w))K_\beta(w)dw
 =\frac{c_b\eta^2}{\beta}
   \int_0^\infty\frac{t^{-b}}{1+t+\eta^2}dt
 =\frac{\eta^2}{\beta}(1+\eta^2)^{-\beta/2}.
\]

Thus both the factor 1/beta and the sign of the distributional generator `A_beta=(1/beta) partial_vv J_beta` are correct. The distributional second derivative includes the singular compensation at zero; it is not being equated with its positive off-zero density as an ordinary function.

## Uniform stable comparison and tails

The factor c_b/beta stays between positive numerical constants on beta in (0,1). For `a=|w|<=1`, changing variables z=qa gives

\[
 K_\beta(w)=\frac{c_b}{\beta}a^{\beta-3}
       \int_a^\infty z^2(z^2-a^2)^{-\beta/2}e^{-z}dz.
\]

On z in [2,3], the latter integral has a uniform positive lower bound. On z>=2a, the integrand is at most `C z^(2-beta)e^(-z)`, with uniformly bounded integral. On a<z<2a, it is at most

\[
 4a^{2-\beta/2}(z-a)^{-\beta/2},
\]

whose integral is at most `8a^(3-beta)<=8`. Since `beta-3=-1-sigma`, this proves the two-sided small-increment comparison with constants uniform in beta.

The exterior-rate formula follows by integrating the exponential in w. Its q=1 endpoint is bounded by a fixed multiple of `(q-1)^(-1/2)`, and the remainder has exponential decay, giving a uniform rate bound. The stronger bound used at the end is also valid: for |w|>=1,

\[
 e^{-q|w|}\leq e^{-|w|/2}e^{-q/2},
\]

so the remaining q integral is uniformly finite and `K_beta(w)<=C e^(-|w|/2)`. These estimates verify the Levy integrability condition.

For a>0 the two integrations by parts in BP1.5 are legitimate because j_beta and its derivative have exponential decay at infinity. They give

\[
 \int_a^\infty(r-a)K_\beta(r)dr=j_\beta(a)/\beta.
\]

Near zero j_beta has the locally integrable order `|y|^(beta-1)`, consistent with the mixture and the small-increment comparison. Thus the positive potential is a finite measure for every finite prior, even when that prior has atoms.

## BP2: full radial compression and the finite source

On increments below one, the original stable comparison and BP1.4 imply

\[
 (\lambda/C_0)K_\beta\leq K\leq(\Lambda/c_0)K_\beta.
\]

Above one the changed coefficient is exactly lambda*K_beta. Choosing constants to include both regimes proves BP2.1. Positive triangular integration then compares N with `(1/beta) J_beta mu`, yielding the Radon–Nikodym coefficient a in the asserted fixed interval. This remains valid on singular spatial fibers; no Lebesgue density of mu is assumed.

The changed-tail operator has total variation bounded by twice its total jump-rate difference bound. Bounding that difference by the sum of the two rates gives

\[
 2\left(2\Lambda/\sigma+
     \lambda\int_{|w|>1}K_\beta(w)dw\right)
\]

per unit time and unit mass. Adding the exit-state measure of mass at most one gives BP2.3. Velocity overshoots do not alter this mass calculation. No first moment of the exit distribution is needed.

## BP3: exact linear flux and its sign

Since `m_beta'/m_beta=-beta eta/(1+eta^2)`, the Fourier transform of the noise flux is

\[
 \widehat F=i m_\beta'\widehat\mu
 =-\beta\frac{i\eta}{1+\eta^2}\widehat g.
\]

Hence `F=-beta partial_v Rg` and `H=beta Rg` with R the positive exponential probability convolution. The transport commutator is `T(J_beta mu)=J_beta(Tmu)+partial_x F`. Inserting the positive potential and using the generator identity gives exactly BP3.2. The mixed term has Fourier symbol `+beta xi eta/(1+eta^2)`; there is no sign reversal.

These weak identities need no first velocity moment of mu. When testing a compactly supported smooth function, its Bessel convolution and the relevant derivatives have decaying velocity tails; the commutator uses the integrable kernel y*j_beta. Equivalently, the physical posterior formula directly uses the finite first moment of the added noise rather than of the original prior. Standard compact cutoffs then pass by boundedness and those tails.

The multiplier expansion at zero gives `E Y^2=beta`. The conditional-expectation representation `F/g=E[Y|observed state]` and Jensen therefore give BP3.3, including after any probability convolution. For the projected-mass estimate, each original velocity in U has probability p0 of an added displacement lying in [-R0,R0], proving BP3.4. The constant is positive. If a beta-uniform convenient choice is wanted, R0=2 gives p0>=3/4 by the variance bound and beta<1, though that improvement is not needed in the candidate.

## Final reference-kernel interface and exact remaining gap

Adding the pure stable Levy density on |w|>1 to K_beta produces a positive fixed profile comparable to the full stable density. On the large increments, its normalized upper bound follows from

\[
 |w|^{1+\sigma}K_\beta(w)\leq C|w|^3e^{-|w|/2}\leq C'.
\]

The lower bound is supplied by the added stable tail. Subtracting that added generator applied to ag costs only a finite signed measure, because a is uniformly bounded and g has finite mass. The resulting scalar-base/fixed-increment-profile structure is exactly the one-term RF2 case. Thus the advertised existing entropy machinery does apply to the collision and finite-source portions, with the mixed linear term retained separately.

No estimate for the signed mixed entropy integral is proved here. In particular the uniform comparison constants for the reference Levy density do not imply that every constant in an eventual entropy absorption is favorable as beta tends to zero. The audit certifies the positive reformulation and this reference interface only, not a near-local regularity theorem.

## Independent second reconstruction and explicit stopping convention

SECOND_REVIEWER: `/root/proof_route`, requested separately by root on
2026-10-24. The reviewer did not author BP1–BP3. The positive-collision
and earlier scalar-entropy routes were already in the reviewer's
context; the Bessel calculation itself was independently reconstructed
before reading the first report above. This is another written worker
check, not formal verification or blinded expert review.

FROZEN_VERSION_CHECKED: Initial BP source
`20323c8f04403ec76bd4fae17aba71c7fe21afc2`; final source
`ec1a7315d199f68aac831d57d81caf6d6eebdcc7`, which changes only the
explicit killed-law convention in BP2. The repaired PP3 dependency was
checked at `97f18f53ff0425574eb01974ecea36dc177a4be7`.

VERDICT: **NO_GAP_FOUND in BP1–BP3 and the stated fixed-reference
collision/source interface at the final frozen version.** No entropy
absorption or target conclusion is included.

The second reconstruction independently verifies the Stieltjes
normalization, the factor \(1/\beta\) in the Lévy exponent, both
uniform small-increment comparison bounds, the uniformly finite
exterior rate, and the triangular potential identity. In addition,
the symbol has a direct Bernstein check. For
\(f(z)=z(1+z)^{-b}\), \(0<b<1/2\),
\[
 f'(z)=(1-b)(1+z)^{-b}+b(1+z)^{-b-1}.
\]
Both summands are completely monotone. Thus \(f\) is a Bernstein
function with \(f(0)=0\), consistent with the explicit positive Lévy
density. The distributional second derivative at zero is retained;
only its off-zero density is positive.

For BP2 the two-sided triangular comparison gives a Radon–Nikodym
coefficient even for singular projected measures. The changed large
jumps contribute at most twice the sum of the original and replacement
rates, exactly as in BP2.3. The initial frozen wording left its
terminal convention implicit. At this reviewer's request, the final
version now explicitly takes \(\tau=\tau_{\rm exit}\wedge T\),
\(\mu_t=\mathbb E[\mathbf1_{t<\tau}\delta_{Z_t}]\), and zero
extension after \(T\). The stopping-state measure includes the
surviving horizon atom and all overshoots. The distributional equation
is on \(t>0\); its initial trace is separate. This agrees with repaired
PP3 and keeps the source mass bound equal to one.

For BP3, the identity
\(\widehat F=i m_\beta'\widehat\mu
=-\beta i\eta(1+\eta^2)^{-1}\widehat g\)
checks the exact linear flux and mixed-term sign. The variance bound
is \(\beta\mu_t(\mathbb R^2)\le\beta\) for the killed law, so its
stated normalization is valid. The enlarged-strip mass comparison
uses only a positive Bessel-noise probability and the bounded original
velocity support. Finally the fixed reference profile obtained by
adding the stable tail is bounded above and below after normalization
by \(|w|^{-1-\sigma}\). Its coefficient is one scalar field, giving
the one-term RF2 interface; subtraction of that tail on \(ag\) is a
finite signed source of mass at most \(4C_1\Lambda T/\sigma\).
The mixed linear term is still present and still unestimated.
