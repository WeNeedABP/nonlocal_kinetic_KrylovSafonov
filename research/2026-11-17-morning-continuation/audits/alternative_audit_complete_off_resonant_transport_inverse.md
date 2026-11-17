# Independent audit of the complete off-resonant transport inverse

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Result: **NO_GAP_FOUND**, with the bounded-splitting gate retained.

## Frozen statement and inputs

ORT27 v1 is
`../notes/joint_current_complete_off_resonant_transport_inverse.md`,
blob **fc2ff97a8dadd6f6cef87078defedcb2150c31f6**. I read the complete
note and independently reconstructed the multiplier, all derivative
bounds, the signed forward test, and its single full-function tail
payment. The full natural Cb2 bound was previously reconstructed in my
PFM audit, blob **7e1ce017bc4b59ef5a9839bd1750ff13ce6fec32**. NML's
full-law velocity moment theorem was read in full, as were BFM's complete
sum and its fixed-age scope.

## 1. The whole-cone inverse and its kernel norm

On the support of the velocity cutoff, `|v|<=2R`; on the frequency
cutoff, `R|xi|<=|omega|/8`. Thus
`|xi.Pv|<=|omega|/4`, and the denominator cannot vanish. In the
larger velocity ball of radius 3R the lower bound is still
`5|omega|/8`, so the stated smooth zero extension is valid. On the
ACTUAL support of H, both frequency cutoffs equal one, including the
boundary values. Applying the full transport multiplier therefore
gives exactly `chi(v/R)H`, with the displayed sign convention.

For a temporal dyadic piece of size lambda, the variables
`alpha=omega/lambda`, `zeta=R xi/lambda`, and `u=v/R` confine the
normalized multiplier to a fixed compact annulus/cone. Its denominator
is bounded away from zero uniformly in u on the relevant cutoff.
All required frequency derivatives have size C/lambda. Each velocity
derivative costs R^-1, including derivatives of chi, and R>=1 makes
that harmless. The low transition pieces of b have the same uniform
bounds; at higher pieces b is constant.

Applying enough normalized frequency derivatives gives an L1 inverse
kernel of size C/lambda in dimension m+1. The anisotropic rescaling
changes the kernel density and integration Jacobian by reciprocal
factors, so no additional R or lambda factor survives in its L1 norm.
Summation of the dyadic C/(2^j N) bounds proves C/N for the whole
function and for both velocity derivatives. This is a genuine
L-infinity operator bound and contains no count of modes or Fourier
coefficient l1 norm. The argument also handles both temporal signs.

## 2. The actual signed weak equation and all tails

The bit is immutable, all original births precede the testing strip,
and the source equation used in ORT7 is therefore exactly the ordinary
signed forward equation. The time cutoff removes the temporal endpoint
faces. Its derivative and the complete natural collision are precisely
the two terms on the right of ORT7. Their signs agree with the forward
test identity.

For finite exponential sums the test is smooth and compactly supported
in V. Spatial cutoff errors vanish using the bounded transport velocity
on that support. The collision at incoming velocities OUTSIDE the
cutoff is not zero in general, but is paid by the GLOBAL Cb2 natural
bound; thus no outside-to-inside receiver is omitted. The convergent
kernel construction and smooth spectral approximation retain the same
uniform estimates for the extended decoder class. No phase density
or projected natural Markov process is required.

The high-velocity part of the complete H is bounded once by
`A P(|V|>R)`, giving exactly `A M_p R^-p`. It is not paid separately
for each frequency or dyadic piece. Combining this with the inverse
bound yields ORT10. For a normalized nonnegative time cutoff and
real |H|<=1, the nearbit identity gives ORT11 and its stated fixed-age
deficit lower bound after choosing R and then N.

## Scope retained

The estimate applies when the ENTIRE bounded H has its spectrum in
the displayed fast temporal cone. It does not construct a bounded
projection of an arbitrary native H into that cone. The inverse has
order minus one and summable kernel norms; the associated angular
projection has order zero, so the same proof would not give a uniform
L-infinity split. The resonant part and a bounded split retaining the
complete deficit remain separate obligations. The note correctly
does not infer spatial absolute continuity, original-color overlap,
or the unrestricted Hölder theorem.
