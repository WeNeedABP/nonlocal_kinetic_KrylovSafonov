# Independent audit of the polynomial independent-inner density bound

Date: 18 November 2026 UTC. Reviewer: `/root/alternative`.
Candidate: PIR31 v1,
`notes/root_quantitative_inner_reference_density.md`,
blob `5c08a6f4877462ae0d4270f5af6f2e6c2ca60a5a`.

**Verdict: NO_GAP_FOUND** in PIR1--9, including the stated pointwise-sup
temporal-BV convention. These are quantitative independent-inner reference
estimates and a test-class consequence of AIR's primitive TV comparison.
They do not imply cutoff-uniform original-law joint spacetime density.

I read the complete candidate and the full TBI antecedent, and reconstructed
AIR's original-history coupling independently. No reference Markov property
or native source fidelity is used in this verification.

The exact truncated characteristic exponent has the lower bound
epsilon^(-sigma) min((epsilon|zeta|)^2,(epsilon|zeta|)^sigma): integrate
the quadratic part of 1-cos over the ball of radius
min(epsilon,c/|zeta|), and use the positive angular integral. The lower
bound on the original deterministic multiplier suffices in every
dimension.

For R=|eta|+t|xi|, one endpoint of eta+s xi has norm at least R/3.
On a relative interval of length t/6 at that endpoint its norm is at
least R/6. This proves the affine-frequency estimate used in PIR6.
After the change (z_x,z_v)=(epsilon t xi,epsilon eta), the prefactor
for derivatives of orders |A|,|B| is

    t^(-d-|A|) epsilon^(-2d-|A|-|B|).

The radial integral scales as A0^(-(2d+|A|+|B|)/sigma) for A0<=1,
and A0^(-(2d+|A|+|B|)/2) for A0>=1, where A0=t epsilon^(-sigma).
These give precisely the two scales in PIR1 and every time/cutoff
power in PIR2. The spatial marginal calculation has frequency dimension
d and prefactor (t epsilon)^(-d-|A|), proving PIR3. Polynomially
weighted characteristic functions are integrable, so all the claimed
derivatives follow by ordinary Fourier inversion.

For a scalar spatial projection of the d-dimensional law, the same
lower exponent applies directly to frequencies zeta e. It is unnecessary
and would be inaccurate to identify its projected mark measure with a
one-dimensional sharp-cutoff stable measure. The one-dimensional spatial
Fourier integral gives (t ell_epsilon(t))^(-1), hence
epsilon^(-(2-sigma)/2)t0^(-3/2) on the displayed positive-time strip.
Mixture over the complete original history preserves these pointwise
reference bounds, including the original initial weight and original
stopping indicator.

For PIR9, let F(t) be the signed measure-valued occupation primitive
from t0 to t. AIR bounds sup_t ||F(t)||_TV by C epsilon^theta. For a
time-step test, summation by parts bounds its pairing with the signed
occupation by this supremum times the terminal pointwise spatial sup
norm plus the total pointwise-sup variation. Norm-BV functions are
regulated; step approximation, with their countably many exceptional
times harmless for dt occupation, proves the same statement for the
candidate's exact Borel test class. No Lebesgue-equivalence-class norm
is substituted. In particular the moving-delta indicator is excluded
because its pointwise-sup temporal variation is infinite.

The reference term is bounded by C epsilon^(-a) G_g, a=(2-sigma)/2.
Optimizing against C epsilon^theta M_g gives the powers in PIR9.
When the optimizer exceeds the fixed allowed cutoff, the elementary
bound H||g||_infinity<=H M_g pays the remaining ratio regime. If G_g=0,
send epsilon to zero; if M_g=0, the test is identically zero under the
pointwise convention. Finally theta=a b/(1+b) gives
theta/(a+theta)=b/(1+2b), as stated.

The proof never inserts a general current q-weight into AIR's signed
comparison. Its immutable initial weight and single original stopping
rule are preserved. These scope restrictions are necessary and are
correctly retained in the candidate.
