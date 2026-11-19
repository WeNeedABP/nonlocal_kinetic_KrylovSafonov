# Independent audit of Gaussian posterior Stein birth payment

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `../notes/root_gaussian_posterior_stein_birth_payment.md`, blob `cad5458f4a16e48daa8c27e8ccce0d8fb85a44bb`. The candidate's mathematical text G1-G18 is unchanged from frozen `78c8ad5cc29c69a956bffe379c759ae8b85d3830`; the revision corrects the inherited SDK path. I read the entire current candidate and reconstructed the claims below. The complete SDK secant source and EWB/WIC sources had been read for the current work; their exact identities were reopened as needed rather than relying on their status headings.

**Result: NO_GAP_FOUND in the stated auxiliary Gaussian-observer and smooth/form-domain bridge scope.** This does not audit an unasserted physical rectangle, a varying Student observer, or a full target theorem.

## 1. The posterior secant tensor

The change of variables `(z,D)->(x,y)=(z+(1-t)D,z-tD)` has determinant one. Applying it to one half of `E[(Z-Z')(phi(Z)-phi(Z'))]` proves `div M_p=-(z-E_p Z)p`, including a comparator Gaussian whose mean differs from the actual posterior mean.

The secant Gaussian tensor is not generally the constant Stein tensor `G H`. The candidate correctly uses only its upper bound. In standard Gaussian coordinates, its ratio to G is bounded by an integral of

    C_d [I+(1-2t)^2 z z^T] exp(-c t(1-t)|z|^2),

up to factors uniformly bounded because `(1-t)^2+t^2` lies in [1/2,1]. Splitting t at 1/2 bounds the radial term by `C |z|^2 int_0^(1/2) exp(-ct|z|^2)dt<=C`; the other term is uniformly bounded as well. An affine transformation proves the displayed matrix upper bound with H. Positivity of the secant integrand then gives G3 by direct density comparison. No posterior symmetry or lower Stein ellipticity is needed.

Integration by parts in G2 gives G4. Cauchy-Schwarz in the actual h-squared carrier proves G5, with zero quotients handled by form-domain approximation. Multiplying the Gaussian prior and Gaussian observation gives exactly the covariance G6; normalization of its bounded tilt keeps the structural comparison constants uniform. This reconstructs the pointwise G7 without any conditional-posterior regularity assumption.

## 2. Square-root martingale equation and half factors

For a conditional martingale h, `partial_s h=-(1/2)C:D^2 h`, while `partial_s p=(1/2)D^2:(C p)`. Expanding `partial_s(p h^2)` against compact smooth tests gives

    partial_s(p h^2)=(1/2)D^2:(C p h^2)
                   -div(2p h C grad h)+p|grad h|_C^2.

Thus G8's current factor two and birth factor one are correct. The inherited Stein divergence is `div(C p)=-w p/s`, so `div(C p h^2)=-w p h^2/s+J`. This leaves **one half** of J in G9, not the full weighted forward current. Differentiating the decreasing Gaussian observation gives the negative heat operator in G10. These signs were checked independently.

## 3. Payment in the actual feature carrier

For each component, G7 followed by the lower bound `C_j>=c_1 q I` gives

    p_j^O |Cov(W,h_i^2|O)|^2/E(h_i^2|O)
                         <=C q s^2 (p_j|grad h_i|_(C_j)^2)^O.

The quadratic perspective then proves G12 after mixing histories. Conditional Cauchy-Schwarz gives G13, since `C_j^2<=C_1 q C_j`. Neither step divides by the feature's total mass. In particular, the estimates remain valid as one or both feature carriers become arbitrarily small.

The second perspective in Section 5 uses the literal denominator `N=n_0+n_1`. Its weights are exactly u^2 for the zero feature and (1-u)^2 for the one feature, matching the first derivatives of the homogeneous risk. It therefore bounds the combined within-component and added current by `C_* q B`, as in G15.

## 4. Both homogeneous Brier orientations

The derivatives of `n_0 n_1/(n_0+n_1)` are u^2 and (1-u)^2. The drift/current terms in G10 therefore give the two negative centered-current terms in G14; common heat would increase this concave risk, so the candidate's anti-heat term is indeed `-c_obs q F`. The birth action is the positive weighted B.

Cauchy-Schwarz and Young yield G16. In the lower orientation, retaining `-current>=-eta B-C_*qF/(4eta)` proves G17. In the upper-Fisher orientation the current is instead a cost, and solving for F proves G18 with its positive `[1+C_*/(4 epsilon c_obs)]B`. The candidate explicitly retains the distinction; adding the two inequalities or calling B cancelled in G18 would be invalid.

## 5. Scope retained

Positive covariance and compact fraction intervals support the initial calculations. The form-domain and mixture passages use the displayed nonnegative gradient/current controls. Endpoint traces and complete physical-clock integrations are expressly deferred to a separate chronology theorem. The across-history current has not been paid by the posterior secant lemma. All of those restrictions are material and remain in the audited version.
