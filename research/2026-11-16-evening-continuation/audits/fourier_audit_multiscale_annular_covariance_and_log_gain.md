# Audit of the multiscale annular covariance floor and critical logarithm

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Verdict: **NO_GAP_FOUND at the stated complete actual smooth-stage scope.**

Target: MAL26 v1,
`notes/native_multiscale_annular_covariance_and_critical_log_gain.md`,
exact GitHub blob `4bd95f84378fc3ca3fcc761321a4869808fe7cfd`.

I read and reconstructed the complete frozen proof. The single-window
dependency KCS26 v2 was already fully checked in
`audits/fourier_audit_last_large_mark_conditional_velocity_spread.md`,
blob `c40af7e3809d6893c7e5f3b6e03eeb3dffb03697`,
and its v2 supplement
`audits/fourier_audit_last_large_mark_v2_provenance_and_color_mixture.md`,
blob `cf31c1b80bf42db6d327fb801689a5a6395e7100`.

The multiscale proposal and its pointwise remainder substitution were
discussed among the author, parent and reviewers before the freeze.
I independently derived the general-order sum from the same scalar-loss
identity. This participation is disclosed; the verdict below is a
separate reconstruction of the exact frozen statement, not a claim
of blind review or independent discovery.

## 1. Two-scale single-window extension

The KCS proof indeed uses the two distinct small parameters

    h r^(-sigma) and h r/epsilon.

The first controls the small compensated jump quadratic variation,
scaled exponential supremum moments, canonical drift and no-large
killing. The second controls the Student spatial likelihood after
the exact kinetic displacement. Their simultaneous smallness is
sufficient; no step requires equality h=c r^sigma or
epsilon=r^(1+sigma).

The canonical drift is still O(r^(2-sigma)), from cancellation of
the ORIGINAL even row. Its displacement over h, divided by r, is
O((h r^(-sigma))r). Full receiving marks larger than r remain in
the exact last-mark decomposition. Their state-dependent killing
has not been replaced by a constant survival probability.

Therefore the full last->r component has the affine lower bound
MAL5 for every xi and EVERY affine constant b_0. Its measure is a
positive submeasure of the same full law, so MAL6 follows with the
same complete affine loss L. Finiteness follows from the assumed
actual second moment at positive Student observation width.

The use of a positive-part square before lowering kernel weights
is fully correct. It explicitly avoids multiplying a potentially
negative algebraic lower bound by an inequality in the wrong
direction. This clarifies the equivalent KCS transfer without
changing its estimate.

## 2. The annular component is proved separately

MAL does not apply the full exterior-hole lemma to a truncated annulus.
It uses the actual annular marks r<|w|<2r and the radial reference
measure directly. On this annulus the original q, the ground ratio,
and the good-path Student likelihood are uniformly comparable to
fixed positive multiples of their baseline factors.

For every prefix velocity v_s and center b_0,

    int_ann (xi dot(v_s+w)-b_0)^2 nu_d(dw)

equals the nonnegative constant-square term plus
int_ann (xi dot w)^2nu_d(dw), because the cross term is odd under
the REFERENCE annular measure. That last integral is
c_(d,sigma) r^(2-sigma)|xi|^2. No receiving symmetry of Q is asserted:
its positive lower bound is used BEFORE this radial calculation.

Applying the nonnegative positive-part loss and then
(|z|-e)_+^2>=z^2/2-e^2 leaves the same lower bound when delta is
chosen sufficiently small. The error is proportional to
delta^2 r^2 times the annular mass C r^(-sigma), with exactly the
same radial scale as the main term.

Good prefix/suffix probabilities and both no-large killing factors
remain uniform at every actual state. The kinetic displacement
MAL7 cancels the possibly unbounded original parent velocity.
These facts prove both the component-mass estimate MAL8 and the
affine-loss estimate MAL10.

The no-large component from that SAME parent has output at most
C K_free. Integrating over the same mu_(t-h) therefore gives MAL11.
No comparison with an unrelated recent population, no change of
prior, and no independence of a future coefficient path is used.

## 3. Actual disjointness across scales

For j<k, h_k<=h_j/8. The middle-third E_j mark occurs by
t-h_j/3, while the E_k mark occurs at or after
t-2h_k/3>=t-h_j/12. Thus they are distinct times in the longer
window [t-h_j,t]. The E_k mark exceeds r_k>=8r_j>r_j, so it would
be a second >r_j mark in the E_j window, which E_j forbids.

This proves genuine pairwise disjointness of actual path events.
The good-segment restrictions only shrink them. The positive
Duhamel representations are consistent descriptions of those
events in the SAME full law; they are not separately resampled
processes whose losses could not be summed.

It follows that sum_j L_j<=L with no multiplicity factor depending
on the number of scales.

## 4. Same-loss absorption and exact geometric powers

The annular lower bound and disjointness give

    L>=c epsilon |xi|^2
                  sum_j r_j^(1-sigma)(m-m_big,j).

For xi!=0, each full last-large component obeys

    m_big,j<=C L/(r_j^2|xi|^2)

with the SAME L and the SAME arbitrary b_0. Substitution yields

    [1+C epsilon sum_j r_j^(-1-sigma)]L
          >=c epsilon |xi|^2 m sum_j r_j^(1-sigma).

The coefficient moved to the left is nonnegative and uniformly
bounded because r_min^(1+sigma)=epsilon and the ratio is eight:

    epsilon sum_j r_j^(-1-sigma)
                      <=1/[1-8^(-1-sigma)].

No contraction or smallness requirement is hidden in this step.
The xi=0 case of the final affine inequality is trivial.

The positive sum has the exact three stated orders:

- sigma<1: its largest-radius terms give a quantity comparable to
  epsilon, with constants depending on the fixed outer radius.
- sigma=1: each scale contributes epsilon and the number of scales
  is comparable to log(1/epsilon).
- sigma>1: the smallest-radius term dominates and gives
  epsilon^(2/(1+sigma)).

The floor of the logarithmic definition of J causes no loss: the
largest radius lies in (r_*/8,r_*], and epsilon is chosen small enough
that at least one scale is present and the largest time window fits
inside the elapsed-time buffer.

Therefore MAL18 holds for every affine center. Minimizing that
center after the complete sum gives the EVERY-OUTPUT covariance
floor MAL2, without a discarded bad-output set. The inverse-pressure
estimate MAL3 is an immediate matrix-order consequence.

For sigma<1 the proof's separate single-fixed-annulus explanation
also checks: the small annular component pays the no-large output,
and the full last-large affine bound absorbs the rest. Its
pointwise epsilon floor is stronger than merely an integrated
epsilon-inverse estimate.

## 5. Exact determinant consequence and its limits

The un-ridged actual moment matrix has the positive NPB budget with
its complete natural force and physical endpoint measures. The
covariance floor gives

    (det Sigma)^(1/d)>=c Phi_sigma(epsilon),

hence the strong regularized exponent 1+1/d in MAL19.

For a spatial epsilon-ball, the Student noise has a fixed positive
probability of displacement at most epsilon. The actual ball
occupation is therefore bounded by a fixed multiple of the output
mass on the doubled ball. Holder on that time-space cylinder gives

    [epsilon/Phi_sigma(epsilon)]^(d/(d+1)).

This verifies MAL20, the critical logarithm MAL21, and the sigma>1
power exactly. At sigma<1 this particular determinant consequence
is critical and has no decaying modulus.

The bound diverges as observation width decreases and does not
establish an unsmoothed L^p density or uniform integrability.
The covariance gain is the central new conclusion; the derived
ball bounds are not asserted to supersede every inherited spatial
concentration estimate.

## 6. Immutable colors and source scope

All component inequalities are homogeneous in the actual initial
mass. An original birth-measurable color restriction therefore
obeys the same floor, with no lower bound on that color's mass.
Future-event conditioning is explicitly excluded.

The reversed weights p and 1-p of the normalized squared-immutable-
error mixture were checked in the KCS v2 audit. Applying the new
floor to its two color covariance matrices and retaining the positive
between-means matrix gives MAL22. This does not apply automatically
to a live harmonic error, nor does it pay an old-parent source term.

## 7. Verdict

No mathematical gap was found in the frozen proof at its declared
constructed smooth full-natural scope. The generalized single-window
hypotheses, annular variance, canonical drift, full-tail killing,
actual event disjointness, same-loss absorption, three scale regimes,
and positive determinant consequences all reconstruct.

The unrestricted kinetic Hölder problem, any unsmoothed spatial
density assertion, and native two-color communication remain open.
The proof does not assert an additional rough-row existence or
uniqueness theorem.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
