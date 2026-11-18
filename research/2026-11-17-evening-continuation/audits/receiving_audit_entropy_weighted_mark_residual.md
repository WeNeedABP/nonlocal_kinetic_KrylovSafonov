# Independent audit of entropy-weighted observed mark residuals

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **EWR28-AUDIT**, version 2.
Version 2 audits EWR28 v2's explicit fixed-floor legality addition;
the mathematical estimate and the audit verdict are unchanged.
Verdict: **NO_GAP_FOUND** in the stated same-law source-approximation
theorem. The finite-factor binary current remains a separate unproved
obligation.

## Frozen sources inspected

Audited `notes/root_entropy_weighted_mark_residual_without_inverse_power.md`,
EWR28 v2, blob `387989a2fc5d9c5fca1d5302bcd87f450345bf3a`.
I checked its complete difference from exact v1
`03fe3e52fef89881215b191b9a3d433ff8e573dd`: it adds only the
fixed-delta/floor source legality stated in audit Section 6 and
version provenance. Exact audit v1 is preserved under versions.

I read the complete CSP28 v2, JOP28 v1 and RQP28 v1 notes, FRA's
stable Gaussian-mixture derivative justification and its surrounding
kernel/weak-law scope, and PEA Sections 1--6 at the factor and exponent
use-points. The exact local hashes match the cited dependencies:

- CSP28 v2: `63c7990674ab58bf8a66cecf64aeb09c3c618a56`.
- JOP28 v1: `b3c4e22e051f5b4007fa0949dd7400471ae1ae3b`.
- RQP28 v1: `62246ec1d8e1772094cf98426f5eef508fa34f3b`.
- FRA: `2f510031b18ab0f23d485fe1b806a6c45185c454`.
- PEA: `6b070a27abe74cc07f319026ce1036ddfd7f0b54`.

## 1. Actual monotone gradient and Euler defect

The density bound M_den and exponent delta are declared once for
the whole physical-time and auxiliary-h family. The linear repair
is therefore fixed under every differentiation.

Writing r=1+delta, the exact derivative is

    beta_i=c_delta r M_den^delta
             +(r/delta)[2^{-delta}P^delta-P_i^delta].

On P<=M_den it is nonnegative. Dropping only the negative
(2^{-delta}-1)P^delta term and using

    (P^delta-P_i^delta)/delta<=P^delta log(P/P_i)

gives beta_i<=C[1+log(P/P_i)] under delta log M_den<=C0.
The constant is uniform in delta; this is stronger than the
crude global finite-floor gradient bound, but is not a global
supremum estimate.

The Euler relation is the nonhomogeneous one:

    Htilde-sum_i P_i beta_i
         =P0^r+P1^r-2^{-delta}P^r>=0.

Together with monotonicity and Htilde<=(c_delta+a)P this verifies
every sign and normalization in EWR2. Degree-one homogeneity is
not used.

## 2. Stable-mixture inverse moments

After the exact kinetic dilation S_h, the second oblique family
has a covariance distribution independent of h and of the small
first-family leg. On its two separated time intervals, the
direction vectors span the entire phase space uniformly:
for each phase covector, the sum of the minimum squared
projections on those intervals bounds its norm squared below.

Consequently the random covariance is bounded below by a
structural multiple of the smaller of two positive stable-clock
masses. Every inverse moment of those masses follows from their
Laplace transforms and the inverse-power integral formula.
Adding the positive first-family covariance can only improve
this lower bound. Thus E||C^{-1}||^j is uniformly finite for
every fixed j, as needed in EWR4.

No positive covariance moment is needed for the particular
derivative/entropy estimate, since only Gaussian standardized
polynomials and inverse covariance norms enter.

## 3. Joint weighted Gaussian-shift entropy

For k<=2, Gaussian differentiation in normalized bounded
directions gives the stated dominating weight

    W_k<=C(1+||C^{-1}||^{k/2})(1+|G|^k),

after increasing its constant so W_k>=1. This weight is even
in G. Its expectation, W_k log W_k expectation, and
W_k||C^{-1}|| expectation are finite by the preceding inverse
moments and ordinary Gaussian polynomial moments.

The base probability space must retain the normalized latent
source and the random covariance, as EWR does. Under the
shifted weighted probability, write the output as

    Y=Z+Lw+S_h C^{1/2}G.

Its log density relative to the base joint measure is

    log(W_k/A_k)
      +G dot C^{-1/2}S_h^{-1}Lw
      +(1/2)|C^{-1/2}S_h^{-1}Lw|^2.

The W_k-weighted expectation of the linear term is exactly
zero by evenness. The remaining terms give the stated bound
C[1+|S_h^{-1}Lw|^2]. The latent physical center cancels from
the likelihood ratio, so neither a density nor a moment of
the source phase has been presumed.

For ell_i=log(P/P_i), the base output density P_i/m_i gives
E exp(ell_i)=m/m_i exactly. Entropy duality therefore yields
the weighted derivative bound with the extra
m_i log(m/m_i). Summing the two colors costs at most m log2,
including arbitrarily rare colors. The estimate is a
domination of the absolute derivative by a weighted joint
measure; it does not normalize the absolute derivative as
though it were a probability.

This reconstructs EWR3, uniformly in delta and the first
stable leg. The shift in the derivative kernel has the
correct sign; changing w to -w leaves the quadratic
estimate unchanged.

## 4. Fixed latent dictionary and varying active mark mask

The shell dictionary is fixed from r_min to 4B before varying h.
The sender vector b contains every shell's actual Jackson
coefficients and the baseline lambda. Only c_h selects the
active whole shells.

Thus the auxiliary posterior P_h(b mu)/P_h(mu) really uses
one fixed latent b. Its h derivative does not differentiate
the active mask. At each fixed h, the physical multiplier
qhat_h=<b,c_h> is in [lambda,Lambda], and the exact observed
equation is the unchanged q-law term rewritten as this
factor term plus its literal residual. No h-dependent new
path law is constructed.

The active union ends at a radius comparable to B/kappa_h.
The smallest shell is active because
kappa_h r_min<=tau^{1/(2-sigma)}<B. The fixed outer endpoint
4B is sufficiently large for the entire declared h range.
The feature norms and rank are precisely the JOP Hilbert
bounds; positive scalar-channel factorization is not assumed.

## 5. Weighted small-core and active-shell errors

The paired first mark derivative vanishes at zero. EWR3
with k=2 along a mark segment gives

    weighted |D_w J_w K_h|
       <=C kappa_h^2 |w|(1+kappa_h^2|w|^2),

and the second mark derivative has bound
C kappa_h^2(1+kappa_h^2|w|^2).

On each radial shell the coordinate derivatives contribute
the appropriate a_j or a_j^2 factors. Both the smooth second
derivative and the reflected endpoint jumps consequently
have weighted size

    C(kappa_h a_j)^2[1+(kappa_h a_j)^2].

The same bound includes the great-circle acceleration term
in the angular Taylor formula. All these are valid in the
Banach L1 norm over the ACTUAL colored latent/output measure
weighted by beta_i. That measure is independent of the mark
parameter. Tonelli and positivity justify this order of
integration; a false senderwise likelihood bound is not used.

Self-adjointness moves the rough row through the shell
projection exactly. The even Jackson kernel's second moment
then gives the N^{-2} factor. Geometric summation over
active shells yields

    C kappa_h^sigma N^{-2} B^{4-sigma}.

Both powers 2-sigma and 4-sigma in this sum are positive
throughout 0<sigma<2. Arbitrary mark roughness of q is harmless
because q is not differentiated.

For the core, kappa_h r_min<=1 permits the paired quadratic
bound. Its integral is

    C kappa_h^2 r_min^{2-sigma}
       <=C tau kappa_h^sigma,

since kappa_h<=kappa_max. No first-order divergent integral
has been introduced.

## 6. True large-mark sign and legality

On every inactive large mark, qhat_h=lambda, so q-qhat_h>=0.
Both TRUE receiving kernels multiplied by beta_i>=0 are
nonnegative. Retaining the sender loss gives

    source_tail>=-Lambda nu(|w|>=cB/kappa_h)
                         sum_i int beta_i P_i
               >=-C kappa_h^sigma B^{-sigma} E.

The sign is therefore correct even with sender-dependent q.
This is a lower estimate of the literal residual, not an
absolute deletion of the tails or a new prior.

At each fixed delta>0 and h0>0 the earlier CSP finite-floor
bound still gives a global finite supremum of beta_i.
Together with the unweighted L1 generator bounds, this
makes the complete source pairing and its large-mark part
absolutely integrable. That crude bound is needed only for
legality; it does not enter the delta-uniform quantitative
estimate. In particular one need not integrate the
quadratic-in-w bound EWR3 over the entire stable tail.

The source theorem therefore has no hidden infinity-minus-
infinity or unpriced receiver term.

## 7. Time/scale integration and factor feedback

The total adverse source is bounded by

    C_T Z0[tau+N^{-2}B^{4-sigma}+B^{-sigma}],

using E<=C and integral kappa_h^sigma dh=log(1/h0).
With B=Z0^b, N=ceil(Z0^{a0}), tau=Z0^{-s0}, the three
exponents are negative exactly under the displayed choices
b>1/sigma, 2a0>1+b(4-sigma), and s0>1.

The shell count is O(Z0), since log B, log N and log(1/tau)
are only O(log Z0). Hence R_H^2<=C Z0^{1+a0 d}.
The safe PEA calibration then gives
delta=c Z0^{-(1+a0 d)(1+1/sigma)}. It has delta Z0->0
in every stated dimension and order, so the density
condition and CSP small correction are consistent.

The proof no longer divides a crude absolute residual by
delta: the actual logarithmic gradient was used before
estimating the residual. This resolves the particular
RQP approximation/exponent feedback at the source
interface. It does not create a binary physical current
from unpolarized PEA inequalities.

## Conclusion

The weighted joint KL calculation, stable inverse moments,
fixed-label active-shell construction, genuine tail sign,
and full parameter calibration all check. No substantive
repair is requested. The remaining finite-factor signed
binary current and its auxiliary/endpoint terms remain
explicitly unproved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
