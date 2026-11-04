# Root audit: observed compactness, diffusive scaling and temporal sources

Date: 2026-11-04. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scopes.**

Sources read completely:

- MOC, `regularization_mesoscopic_observed_spatial_compactness.md`,
  frozen `144d4dfa77570745e19fa5cde302164c9e5f5119`.
- ODS, `regularization_upper_core_diffusive_scale_ledger.md`,
  frozen `5f3181810a6b43f859860d95a1d8a2bb438e4f04`.
- LSCN, `challenge_log_source_cancellation_and_ancient_face.md`,
  frozen `6b8723cabae2535fc6af18317536c9523584d038`.

The source-time Gaussian identities, radial scaling and capped barrier
estimate were reconstructed separately. This receipt is not formal
verification and does not assert the unrestricted target.

## 1. MOC preserves the actual source-time position

In characteristic coordinates, a velocity jump at time s has direction
(-s w,w). Mapping a future reference covariance back at the SAME
source time t changes (-s,I) to (-(s-t),I). Thus MOC2 is the correct
physical-source covariance. Its spatial marginal is centered at X_t;
an outgoing h V_t displacement would be a different experiment.

The exact Taylor segment formula gives the positive matrix measure G,
with the factor 1-theta and total matrix mass E A_t. The transport
commutator has precisely div_x B with B=E[(v-V_t)p_Q]. Since
(0,w)^T Q_h^(-1)(0,w)=2|w|^2/(a_*h), the maximum-jump hypothesis
and h>=c epsilon^2 allow one fixed broader Gaussian to dominate every
segment shift. Taking the conditional covariance bound before the
source expectation gives G<=C(mu*p_(2Q_h))I. The coordinate Gaussian
bound gives |B|<=C sqrt(h)(mu*p_(2Q_h)). BMK therefore pays both
G in Lp and B tending strongly to zero in Lp.

This is stronger than a small action norm and does not invoke the
false HQC implication. The source measure reduction in TSCM handles
the remaining cutoff terms; the compact B data already have the
full spatial derivative format allowed by the averaging theorem.
The fixed-cutoff velocity averages are locally strongly compact.
Second moments and unit time-marginal mass pay velocity, position and
time-face cutoffs, giving global total-variation spatial compactness.

Actual path/bracket limits retain X'=V and the uniform elliptic
continuous velocity martingale. The observation tends to zero in
second moment, so the strong occupation limit is the spatial
occupation of that same actual diffusion. UDR supplies the positive
overlap floor. The added initial-mixture paragraph is valid: condition
on the time-zero phase, apply the deterministic compact-start bound,
and use concavity of min(density_0,density_1) under the two mixtures.

For the OEG transfer, position semiconvexity of the HIGH envelope and
semiconcavity of the LOW envelope have the useful opposite Jensen
directions. Apply these to the UNCUT envelopes, average raw receiving
values first, and pay both old and observed overshoots before restoring
clipping. The resulting additional term is b E|eta|^2/D_b, hence
b epsilon^6/D_b at MOC's scale. No arbitrary Borel decoder is assumed
stable under weak path convergence.

**Scope:** the theorem is about observed spatial occupation for all
stated bounded-jump controls. It does not give unobserved spatial TV
compactness, phase densities, or a full-stable-tail theorem.

## 2. ODS keeps the three scaling costs on the same experiment

With kappa=2-sigma, T=R^(-kappa/3) and S=R^(kappa/3), TS=1 and
T R^kappa=S^2. Therefore normalized transport is exact, the initial
spatial separation stays bounded, and after conditioning on the
common receiving velocity both normalized initial velocities are zero.
The common-mark averaging is legitimate because the lower risk floor
is uniform for every conditional pair. The upper native budgets need
only be averaged over that common mark.

The identities N=R^(-2(1+sigma)/3), epsilon=N^(-1/2), and
A_N=N^((2-sigma)/2) follow directly. Normalized Galilean shifts have
physical velocity S w and physical spatial shift a+tau w. Thus the
anisotropic penalty removes an unnecessary T^2 loss, and the core
price is exactly alpha b beta^(2-sigma). This check does not change
the native unit amplitude or the source limit order.

AHB's range factor is retained as
(1+log(2+N)) N^((2-sigma)alpha/(2(1+sigma)sigma)). The envelope
optimization splits at the center gauge; subtracting the quadratic
outside it avoids inventing an extra power of log N. The normalized
tail rate is q_N=u|S^(d-1)|N/sigma. The source overshoot in ODS10 is
necessary because Y can be negative; with that term included, the
upper-rate replacement has the correct sign.

Multiplying the own-law raw-deficit inequality by exp(-q_N tau)
pays the tail source through the weighted integral. It also gives
the stated 1/N improvement in the core contribution. Removing the
weight introduces exp(CN). The complete curvature term is retained;
its prefactor A_N can improve that term but not the separate raw
near-bit contribution. This explains why it cannot silently remove
the displayed exponential in the decoder estimate.

For UDR the SAME beta must satisfy its onset N>=N_*(beta) and the
decoder upper estimate. Pointwise convergence for fixed beta supplies
no such diagonal. For MOC the onset is structural, but
b/(N^3 log b) small implies log b=O(log N), whereas the present tail
bound asks that log b dominate exp(CN). This excludes a large-N
closure using those particular sufficient estimates only. It is not
a lower bound on the actual decoder risk or the true onset.

## 3. LSCN retains the exact source sign and temporal limitation

In native actual time, T W+L W=g gives
T(-log u)=L W/u-g/u-(barrier transport)/u. Thus the original
L Psi cancels before estimation. The pointwise minimum in LSCN7
uses both the exponential receiving contact and the original lower
range for W. Multiplication by the original nonnegative row preserves
that minimum; no new row is being selected there.

For S=<x-sv>+<v>, the local product expansion yields
|delta^2 Psi|/Psi <= C[(|w|/<v>)^2+(s|w|/S)^M]. The cross term
is controlled separately when s|w|/S is below or above one. Since
sigma<M<2, capping before radial integration gives
C[<v>^(-sigma)+(s/S)^sigma]. The original range terms have an
integrable tail because alpha<sigma; the factor
S^(alpha-beta)(1+log S) is bounded. This verifies the horizon-explicit
capped estimate without reintroducing the canceled absolute source.

For the normalized coordinate (x-sv)/(1+s), the velocity shift
coefficient is at most one. The generator bound is therefore
horizon-independent. Its transport derivative is NONPOSITIVE,
so its contribution to the lower native logarithmic inequality is
favorable and has the displayed fraction chi f. This sign must be
retained or dropped favorably, not charged as an absolute source.

The near-characteristic region x approximately s v makes that
fraction small and permits score growth C_0 log s-2 log ell_alpha(s).
At fixed alpha, C_0<2alpha/sigma really gives time coercivity, but
does not bound the collision cost at the eventual maximum. The
moving-center derivative B'E-2BA'Q.e is exact; the explicit small
relative error in LSCN21 produces a positive loss of order
log A times A'/A. These are scoped restrictions on the tested
temporal repairs, not counterexamples to a native geometric theorem.

**Remaining obligation:** preserve the stable tail while proving
enough overlap, exploit a sharper native tail cancellation, or force
high contacts away from the cheap ancient characteristic geometry.
None of the three audited notes pays this final step.
