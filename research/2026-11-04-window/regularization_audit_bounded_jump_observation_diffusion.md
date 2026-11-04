# Independent audit of the exact observed diffusion representation

Date: 2026-11-04. Reviewer: `/root/kinetic_regularization`.
Candidate: `root_bounded_jump_observation_diffusion.md`, frozen Git blob
`7a1983df2bb73ede502710dac10c5643bdd7f475` (BOD).
Review provenance: independent reconstruction of BOD1--6 from the actual
jump compensator, followed by a direct primary-source check of the cited
local density theorem. BMK was read to distinguish inherited conclusions.
Verdict: **NO GAP FOUND** in the auxiliary theorem and its compact-initial
application. One minor initial-moment qualification is recorded below.
The exact unrestricted target and the decoder-transfer problem remain open.

## 1. The chord matrix is positive and has the stated normalization

For the characteristic coordinate Z=(X-tV,V), the deterministic linear map
is L_t w=(-tw,w). The velocity martingale assumption removes the linear
term in the compensated jump formula; increment evenness is unnecessary
at this step. The integral Taylor formula has weight 1-theta and no
remainder. Against a compact test, its absolute value is bounded by
C|w|^2, so the uniformly bounded covariance justifies expectation and all
integrations.

Convolution with p_delta then puts the shifted density
p_delta(z-Z-theta L_t w) inside the matrix integral, exactly as in BOD3.
For every vector e, the scalar weight (e.w)^2 is nonnegative. Since
|theta L_t w|<=sqrt(2)epsilon, bounded logarithmic gradient gives a
fixed-factor comparison with p_delta(z-Z) whenever delta>=epsilon.
The theta weight integrates to 1/2, giving

    E[p_delta(z-Z) A_t]

as the unshifted matrix. Applying lambda_0 I<=A_t<=Lambda_0 I INSIDE
that expectation proves BOD5 without independence of state and covariance.
In particular no factor of two has been lost.

The same density ratio and derivative bounds give
|D^j G|<=C_j delta^(-j)rho. Since rho>0, repeated quotient differentiation
gives bounded spatial derivatives of a_delta=G/rho. All bounds are for
fixed positive delta. They are not claimed uniform as delta tends to zero.

## 2. Identification with a continuous local diffusion is legitimate

The symmetric square root sqrt(2a_delta) has bounded spatial derivatives
on the fixed elliptic matrix range. Its multiplication by L_t is bounded,
measurable in time and globally Lipschitz in state. Picard iteration
therefore gives the characteristic-coordinate diffusion with a unique
strong law for its stated initial distribution.

The forward uniqueness argument in BOD3 supplies the additional step
needed to identify rho, rather than merely writing down a formal
Fokker--Planck equation. In more detail, rho is absolutely continuous
in time with values in L1 because the second derivatives of G have
L1 norm at most C delta^(-2). For a smooth compact terminal test, the
diffusion flow and its first several spatial derivatives have finite
uniform moment bounds on this finite strip. Thus its backward expectation
is bounded, spatially C2 (in fact smooth), and satisfies the backward
integral equation with merely measurable time coefficients. One can
pair that equation with the L1 absolutely continuous rho curve, first
using space cutoffs and time smoothing. The integral equations and the
bounded spatial derivatives justify removal of the time smoothing; the
finite second moments justify removal of spatial cutoffs. The terminal
pairing equals the initial pairing. This is enough for the uniqueness
class asserted in the candidate.

The physical shear x=y+tv has determinant one and sends the resulting
diffusion to dXtilde=Vtilde dt with the displayed elliptic velocity
covariance. A single-time observation of the original law has exactly
the same density. No equality of complete path laws, stopped laws,
conditional future laws, or decoded colors follows from this identity.
The candidate retains that distinction.

## 3. The external local theorem matches this particular process

Primary source reopened on 2026-11-04:
https://arxiv.org/html/2609.15534v1, Hao--Zhang, Theorem 2.7 and (2.19),
with Section 2.1's continuous kinetic Ito hypotheses.
It gives an exponent gamma strictly between 1 and 1+1/(2d) and the
integrated density estimate for bounded progressive uniformly elliptic
velocity diffusion. BOD's realized continuous process meets this scope.
The estimate is independent of derivatives of the covariance.

Conditioning on the initial point and then using convexity of the
gamma power proves the mixture version. Together with the unit
Jacobian shear, this gives BOD9 for its specified observation. It does
not apply directly to the original jump process.

BMK/CGL already establish a Gaussian observation density theorem above
the bounded-jump floor, at a different anisotropic spatial width. BOD7
correctly restricts the additional contribution here to the exact
positive chord-matrix representation; no first-observation estimate
or better Gaussian resolution is claimed.

## 4. Deletion is a one-directional paid change of population

For the finite-rate tail count N^R, the Doléans exponential with multiplier
-1 is

    M_t=1_{N_t^R=0} exp(int_0^t q_s^R ds).

The intensity has a deterministic finite upper bound on [0,T]. Thus M
is a bounded local martingale and is a true martingale of mean one,
including conditionally on the initial sigma-field. The changed law
preserves the initial tagged distribution and kills all tail jumps.
Martingales supported on the disjoint small-mark channel have zero
jump covariation with M and retain their compensators. Evenness
removes the finite-annulus truncation drift. The quadratic variation
of the remaining increments is finite and uniformly bounded in mean.

Minor qualification: BOD5's phrase that the remaining velocity is
square-integrable requires a finite second moment of V0 if it refers
to V itself. Its increments have the asserted property without that
initial assumption, and conditioning on a starting point also suffices.
The compact initial laws used in BOD6 satisfy the stronger assumption.

The density bound dQ/dP<=exp(C T R^(-sigma)) has exactly the stated
direction. No reverse comparison or equivalence survives deletion.
The normalization b=sqrt(T R^(2-sigma)) makes covariance elliptic
with structural constants and maximum normalized jump
epsilon=R/b=(T/R^sigma)^(-1/2). The displayed covariance integral has
the correct dimensional factor and power.

## 5. The surviving gap is mathematical, not a missing likelihood factor

Taking R=1 and T=c log(1/alpha) legitimately transfers the old nonnegative
TSC/AHB path budgets when c is small enough. The transferred budgets
then vanish, and the observed phase density has a uniform L^gamma
bound. This is a real simultaneous statement on the changed law.

It still supplies no faithful spatial decoder. The observation in
physical variables moves X by order TR, whereas the paid centered
curvature is a velocity-receiver quantity at the same X. Both the
unchanged path distinction and this spatial displacement are retained
in BOD6. The audit certifies no inference across that remaining gap.


## Integrator scope receipt

Root narrowed BOD5 explicitly to finite-second-moment initial phase, matching
BOD1 and the compact-initial scope already checked above. Corrected source
blob: `199e9398e258129e9e82cacc5b7d6aa37d68dfe5`. This assumption clarification makes no change to the proof or
application. The independent review above refers to its stated frozen version;
this final narrowing was checked by root during integration.
