# Independent audit of the completed-clock source-current estimate

Date: 20 November 2026. Auditor: `/root/native_challenge`.

```
CANDIDATE_VERSION:
  notes/mollification_clock_native_source_current_transfer.md
  Git blob 3e57075fde0e92c2f4d89d4e52ba3076169c6988
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent reconstruction of the complete source, including its
  actual-law hypothesis, Palm calculation, short-lag completion, and
  newly added fully tagged rectangle estimate. Not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked C1--C23 and C27--C29 as an auxiliary theorem under its explicit
  original-source energy and conditional parent-mass hypotheses. Checked
  the KW current's source payment. Did not prove the complete native
  rectangle, weighted source cancellation, or strict coarse comparison.
VERDICT:
  NO_GAP_FOUND in the stated auxiliary theorem.
ISSUES:
  None requiring a correction in this version. The conditional mass bound
  is a real application hypothesis. An output posterior is not a passive
  source weight, and the theorem correctly does not make that substitution.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Cauchy--Schwarz on the complete ORIGINAL source before bare-clock Palm
  integration, including arbitrary clock-revealed bounded rectangle tests.
SOURCE_AND_HYPOTHESIS_CHECKS:
  Complete candidate version read, including the final KW revision.
  The actual semimartingale bridge at blob
  9609018ea770666e2d330fd9f267b8d08c76126e was previously read in full.
```

## 1. Which law is used

The source carrier is the actual original joint measure

    dP(clock) sum_(s,Q) dmu_(s,Q,eta) deta,

with the parent measure disintegrated over that clock. The output carrier
is physical lag dr. They cannot be interchanged. The theorem assumes
`mu_(s,Q,eta)(all)<=M` for each complete clock, atom and variance location.
This holds for an unweighted probability parent times a feature between
zero and one. A further source weight requires its own conditional bound.

The current source, its latent history, and j may depend on the future
clock. Such dependence is retained in the energy E_J. There is no
independence assertion about these source variables.

The reference Gamma excludes the current source atom. After the source
mass is bounded pointwise, its strict future therefore has the ordinary
stable law under Palm insertion of that atom. This is the exact reason
bare-clock Campbell integration is allowed. Including the current atom
inside Gamma would change this calculation and its endpoint bookkeeping.

## 2. Current variance, future variance, and the age singularity

For actual covariance `b[Gamma+zeta D D^T]`, isotropy gives
`D^T Gamma^(-1)D=ell I`. Woodbury yields the exact leverage

    b^(-1) ell/(1+zeta ell).

The Gaussian directional derivative has L1 norm at most a dimensional
constant times its square root. The candidate consistently uses actual
covariance b times the bracket; its explicit warning about the repository's
heat matrix convention prevents a factor-two ambiguity.

Changing from `(Q,eta)` to remaining variance `zeta=Q-eta` gives

    integral nu_a(dQ) integral_0^Q F(Q-eta)deta
      = (c_a/a) integral_0^infinity zeta^(-a)F(zeta)dzeta.

The original atom's infinite first moment has not been used. For squared
leverage, substitution `u=zeta ell` gives
`B(1-a,a)ell^a`; both zeta endpoints are integrable exactly because
`0<a<1`.

Kinetic scaling gives `ell_r=r^(-1/a)L`. All moments of `L` and the
other inverse-Gramian factors used here are finite. To verify the stated
two-interval lower bound, suppose the sum of the two infima of
`|(1-u)xi+eta|^2` vanished for a unit vector `(xi,eta)`. There would be
zeros of the same affine vector at two separated times, forcing
`xi=eta=0`, a contradiction. Compactness gives a uniform positive lower
bound. Multiplying by the smaller of the two stable increments bounds
the Gramian below. The Gamma-integral formula C11 then pays every
inverse moment, including determinant powers.

In particular `E ell_r^a=C/r`. Joint Cauchy--Schwarz over the SAME future
clock and zeta gives the cross-lag bound `C/sqrt(rr')`. It requires no
independence between the two future Gramians. The remaining physical-age
kernel is therefore `r^(-1/2)`, which is integrable at zero.

## 3. The order of the two Cauchy--Schwarz steps

For a deterministic terminal test with envelope f(t), source pairing is
bounded by

    integral |j| [integral k_(clock,Q,eta)(r) f(s+r)dr] d(source).

First apply Cauchy--Schwarz on the full original source. The first factor
is exactly `sqrt(E_J)`. In the second factor, the Gaussian derivative
norm is independent of the parent position, so the conditional mass
bound removes the parent and leaves M times the bare-clock functional
C7. Only at this stage use Palm and the cross-lag estimate.

The resulting dual bound is

    C b^(-1/2) sqrt(M E_J)
       || integral_0^(T-s) r^(-1/2) f(s+r)dr ||_(L2_s)
    <= C b^(-1/2) sqrt(M E_J T) ||f||_2.

This proves the stated annealed `L2_t L1_y` estimate. In particular the
clock is averaged before that density norm is taken. The argument never
proves a uniform conditioned-clock density estimate.

Energy tails give convergence when the original atom annuli enlarge.
For removed ages below epsilon, the age-kernel L1 norm is `2sqrt(epsilon)`;
the energy horizon stays T. This proves the claimed small-lag Cauchy
estimate without an infinite operational-time moment.

## 4. Arbitrary bounded tagged tests

The newly added theorem C27 is stronger than the preceding annealed
density pairing in a different norm, and its proof is valid. Retain all
source and clock labels and take a test with deterministic envelope
`|Psi|<=F(s,r)`. Absolute integration in receiving y bounds the current
by the same derivative L1 norm. The first source Cauchy--Schwarz then
gives the same E_J, while the second factor is bounded by

    C b^(-1) M integral ds
          [integral r^(-1/2)F(s,r)dr]^2.

No test/clock independence is needed: its deterministic envelope has
already removed the test before the bare-clock expectation. Thus C27
legitimately allows a bounded posterior depending on the entire original
clock, current bridge point and source history.

For F=1, the inner integral is `2sqrt(T-s)` and the squared outer integral
is `2T^2`, proving the order `T sqrt(M E_J/b)` in C28. Source support of
length L and lags at most H instead give the stated `sqrt(LH)` factor.
These bounds also prove total-variation completion of the tagged measure;
small-lag removal costs at most `C sqrt(M E_J T epsilon/b)`.

This is an L1 bound on the COMPLETE tagged rectangle. It does not imply
a fibrewise clock bound or a revealed-clock L2 density bound. It also
does not control the singular envelope `F=r^(-1/2)`, whose inner age
integral diverges logarithmically. All these restrictions are explicitly
preserved in the candidate.

## 5. Translation and integrability exponents

The mixed Gaussian derivative estimate retains the exact current
leverage `ell/(1+zeta ell)` and bounds only the second inverse length by
Gamma. Squaring and integrating zeta gives a factor

    C b^(-1) r^(-1)
      min(1, |h|^2 b^(-1)r^(-2-2/sigma))

for spatial translation. Indeed the relevant expectation is bounded by
the smaller of `E L^a` and `|h|^2 b^(-1)r^(-2-2/sigma)E[L^a X]`.
Both moments are finite. Its square-root age kernel has L1 norm bounded
by the minimum in C18, with exponent `sigma/[2(1+sigma)]`.
The velocity inverse length scales as `r^(-1/sigma)` and gives
exponent sigma/2. Retaining the tags and using the outer source support
of length T supplies the additional `sqrt(T)` in C29.

For Lp density, `det Gamma_r=r^(2Q) det Gamma_hat`, with
`Q=d(1+2/sigma)`. The squared Gaussian derivative/Palm moment is
`C b^(-2d beta-1)r^(-2Q beta-1)`, where `beta=1-1/p`.
The age kernel is integrable exactly when `Q beta<1/2`, which gives
the displayed strict p range and power of T. Spatial projection changes
Q to `d(1+1/sigma)` and phase dimension 2d to d; its source direction is
rI, so its leverage still scales as `r^(-2/sigma)`. These powers agree.

## 6. Actual arithmetic-height payment and application limits

The final revision correctly uses the KW vector h, with
`d<U,V>^c=A h deta` and `d<U>^c>=|h|_A^2 deta`. It does not require
the actual limiting bridge to be Markov. For
`dmu=F(U)d(parent)` and `j=(F'/F)A h`,

    integral |j|^2 dmu
      <= Lambda integral (F'^2/F)|h|_A^2 d(parent)
      <= 2Lambda [p0/(p0+1)] integral B_lat.

Orthogonal bracket and revelation jumps supply additional nonnegative
birth and do not increase the displayed current. This proves C23 on
the original operational source carrier.

The paid budget is the ORIGINAL unweighted birth. A future output
posterior multiplying that birth need not dominate it. Finite-k first
variations are bounded, so their exact tagged-current action may use
C27 once its actual lag weights are checked. This does not by itself
allow the resulting square-root energy debit to be absorbed by the
POSTERIOR-weighted favorable source of the overlap rectangle.

Likewise a passive additional source label may be carried through C23,
but the posterior inside the same receiving Gaussian cannot be relabeled
as that source label. The candidate states this distinction explicitly.
The actual matrix action, changing frame, signed physical cancellation,
true exits and strict common-component comparison remain outside this
audit. No complete target theorem follows from the checked estimate.
