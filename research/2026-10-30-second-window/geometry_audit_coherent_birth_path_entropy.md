# Independent reconstruction of coherent Gaussian birth-path entropy

CANDIDATE_VERSION: root_coherent_birth_path_entropy.md, Git blob
9cbdc20252c7be089166c798917e5d3c5f89b687.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: /root/label_geometry, a separate live
agent, read the complete frozen candidate and reconstructed its jump
likelihood, weighted Brownian shift and exponent calculation. This is
mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: CBP1--CBP3 for existing conservative actual
laws with the stated predictable even stable characteristics and retained
initial histories; both directions of entire-observation-path relative
entropy; birth-kernel integration. No unobserved path equivalence, source
trace, classifier stability, phase density or unrestricted Holder theorem
is checked or inferred.

VERDICT: NO_GAP_FOUND in the stated auxiliary theorem.

## 1. Time-dependent finite-rate change of measure

For r(t)=rho t^kappa, kappa sigma<1 gives

    integral_0^T integral_(|w|>r(t))nu(dw)dt
       =C rho^(-sigma)T^(1-kappa sigma)/(1-kappa sigma)<infinity.

Thus the active jump count is finite almost surely under either bounded
multiplier. The density ratio a0/k is bounded above and away from zero,
so the finite-point exponential likelihood is strictly positive and true,
with exponential count moments. Applying its logarithm in either
direction gives the claimed structural bound for both entropies.

There is no hidden large-jump first moment. The sum on the active region
has finitely many finite marks. Only annular compensation between r(t)
and one must be justified. For sigma>1 its absolute time integral near
zero is bounded by integral t^[-kappa(sigma-1)]dt, finite since
kappa(sigma-1)<kappa sigma<1. For sigma=1 a logarithm is integrable, and
for sigma<1 the bound is uniform. Evenness then makes that compensation
zero. If r(t)>1 on part of the interval, its upper bound on [0,T] is finite
and the same annular argument applies. Symmetric drift is unchanged.

If hidden retained controls are not measurable from the bare phase path,
P and Q here are understood on the underlying filtered probability space
including those controls. The likelihood is defined there; data processing
later takes the phase/observation marginal. The proof uses exactly this
augmented interpretation and does not require phase-path measurability
of the original predictable multiplier.

## 2. The scalar proxy is correctly identified under Q

The large-mark random measure has deterministic compensator a0 nu dt on
the deterministic set |w|>r(t). Its finite-point exponential formula gives
Poisson increments relative to the retained filtration, hence independence
from the initial information. This does not give independence from the
original future small-mark martingale, and the proof does not use it.

The fresh scalar small-mark noise is independent of the complete original
probability space. The P-to-Q density does not use that noise, so the
independence persists under Q. Combining the two deterministic-region
Poisson measures therefore gives the free scalar process under Q, with
the original joint initial law (J,X0,V0) and independent scalar noise.

The actual and proxy positions share their initial state and every active
large jump. Their difference is exactly the time integral of the two
small compensated martingales. Put c=kappa(2-sigma). The small-jump
isometry gives E|D'_t|^2<=C rho^(2-sigma)t^(1+c). Integrating that
martingale once gives E|D_t|^2<=C rho^(2-sigma)t^(3+c). These estimates
hold under P and Q, and no initial velocity moment enters.

## 3. The endpoint of the Brownian shift is paid

For beta=H-1/2 and g(t)=epsilon t^beta,

    F'=epsilon^(-1)[t^(-beta)D'
                                  -beta t^(-beta-1)D].

Both squared terms have expected integrand bounded by a constant times
epsilon^(-2)rho^(2-sigma)t^(1+c-2beta). Hence the derivative energy is
finite exactly under the strict condition 2+c-2beta>0 used in CBP4.
Almost-sure finite energy implies an integrable derivative near zero and
a finite trace of the locally absolutely continuous F. The estimate
E|F_t|^2<=C t^(3+c-2beta), whose exponent is greater than one, makes that
trace zero. Thus F is genuinely in H0^1; a formal derivative expression
without a zero trace would not have sufficed.

Conditional on the augmented actual/proxy paths, the Brownian observation
is independent and the shift is deterministic. The candidate's elementary
Gaussian increment derivation yields equivalent Wiener translations with
entropy equal to half the derivative energy in each direction. The map
B -> gB is injective on the continuous Brownian path space, with g(t)>0
for t>0 and g(0)=0, so the same conditional entropy applies to the stated
weighted observation law.

## 4. The two entropy costs add by an exact chain rule

The comparison is on one augmented space: original paths, independent
scalar small-mark noise, and the observed path. The reference has path
measure Q and conditional observation centered at X*; the actual side
has path measure P and conditional observation centered at X. The
conditional translation is D/g, so the entropy chain rule gives exactly
the two expressions in CBP10. No entropy triangle or unjustified
independence between actual large and small future noise is present.

Marginalizing to (J,Y) produces the theorem's actual and free-scalar
observed laws. Data processing therefore proves both inequalities, and
mutual absolute continuity also follows directly from the equivalent
augmented measures.

## 5. Exponent range and optimization reconstructed

The two cutoff requirements are

    kappa<1/sigma,
    kappa>2(beta-1)/(2-sigma) when beta>=1.

They are compatible precisely when beta<1/2+1/sigma, equivalently
H<1+1/sigma. For beta<1, kappa=0 is admissible; at beta=1 any sufficiently
small positive kappa works. The lower theorem bound H>1 ensures that
the observation noise is o(t) at the initial endpoint.

Substitute rho=epsilon T^(beta-1/2-kappa). The finite-rate cost becomes

    epsilon^(-sigma)T^(1+sigma/2-sigma beta).

The Brownian energy cost has exactly the same power, because

    (2-sigma)(beta-1/2-kappa)
        +2+kappa(2-sigma)-2beta
                    =1+sigma/2-sigma beta.

Since beta=H-1/2, this is 1+sigma-sigma H>0. This verifies CBP2.
Cadlag V gives the initial right derivative of X. The standard dyadic
Gaussian maximal bound gives B_t=o(t^(1/2-zeta)) for any zeta>0; choosing
zeta<H-1 proves that the added observation does not change that derivative.

## 6. Sources, birth histories and remaining mathematical interface

The constant is independent of the initial state and retained history.
Conditioning an actual stopped martingale identity at a birth and then
disintegrating its original future therefore meets the theorem's
hypotheses; the source kernel may retain arbitrary old histories. The
argument never replaces those kernels with a Markov transition family.

The source application retains one coherent observed path and its initial
right derivative. At every positive age the Brownian observation remains
nonzero and rough. A Borel label at raw X is not thereby a label at Y,
and an arbitrary raw normal graph is not an observable graph of Y.
Consequently the explicitly stated source-trace and classifier-stability
gates are still open. No material correction to the frozen theorem was
needed for this scope.
