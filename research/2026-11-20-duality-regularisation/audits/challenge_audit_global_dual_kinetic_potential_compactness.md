# Independent audit of the paid global dual kinetic potential

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/mollification_global_dual_kinetic_potential_compactness.md`,
exact Git blob **8389b2011f5979d20aa244dada5a10901b317f41** (KPC34).
The complete candidate was read. CHR34 and its native/source hypotheses
had previously been read and independently audited. The primary
Hou--Zhang source was reopened directly:
<https://arxiv.org/html/2410.18614v2>, Theorem 1.1(ii), equation (1.14),
and Remark 1.6. Its fixed derivative L1 estimates are used only for the
constant isotropic reference row, as required by the candidate.

**Verdict: NO_GAP_FOUND in the stated global-reference, locally finite
paid-source and subcritical full-receiver-growth scope.**

## 1. The cutoff identity really supplies two small-mark factors

On a finite symmetric annulus,

    [L,chi]u(y)=ell integral[chi(y+w)-chi(y)]u(y+w)nu(dw).

Change variable y+w to y after applying P_r. Splitting
p_r(z,y-w) into its difference from p_r(z,y) and the latter term gives
exactly K5, including the MINUS p_r L chi term. Thus no derivative of u
is needed and no sigma>=1 integral of |w| is asserted to be finite.

The small-mark L1 norm is bounded by

    C integral_0^1 min(1,rho r^(-1/sigma))rho^(-sigma)drho.

Splitting at rho=r^(1/sigma) gives precisely the three J_sigma regimes.
For large marks the cutoff forces y or y-w into a fixed velocity compact
and keeps x compact. The true receiver growth contributes |w|^beta;
beta<sigma pays this tail. The u L chi term is also globally integrable
with that same strict exponent. Start derivatives of the reference
kernel, including the start-velocity shear term r grad_x, have the stated
kinetic scale. The second mixed derivative supplies the same second
small-mark factor after one derivative. This verifies K6--8.

## 2. Product equation and the full potential

The distributional product rule gives K9 with both its transport cutoff
and the complete [L,chi]u remainder. The time cutoff removes the terminal
face. Testing with the adjoint constant semigroup yields K10 with the
displayed minus sign. A measure-valued B is a space-time potential, not
a selected time density. The integrable J_sigma bound makes the second
potential an honest L1 function before any unsmoothed commutator is
declared integrable.

The young-lag part of the first potential costs epsilon times the total
source variation by contraction and Fubini. The commutator young-lag
part costs integral_0^epsilon J_sigma. At positive lags, compact source
parameters give a compact family of L1 space-time kernels; a finite
kernel net proves compactness for bounded source measures. For the
commutator, truncating y first leaves a tail O(R^(beta-sigma)); on the
remaining compact y set K5 has the required L1-continuity, with its two
small-mark factors as domination. This also supplies time-translation
compactness. No uncontrolled boundary potential or initial density is
introduced.

## 3. Translation exponents

For velocity shifts, the integrand is
min(1,|h|r^(-1/sigma))J_sigma(r); splitting at r=|h|^sigma gives
|h|^sigma for sigma<1, |h|log^2(1/|h|) for sigma=1, and
|h|log(1/|h|) for sigma>1, up to harmless bounded-lag terms.

For position shifts the split is r=|h|^(sigma/(1+sigma)). It gives
|h|^(sigma/(1+sigma)) for sigma<1, the stated logarithmic half-power
at sigma=1, and |h|^(1/(1+sigma)) for sigma>1. The measure potential
is no worse. Taking gamma<min(sigma,1) proves K3 without hiding an
endpoint logarithm.

## 4. Application and limits

CHR supplies a true local measure bound on the nonnegative reference
penalty; it is not inferred from the original rough adjoint. Together
with the full receiving growth this permits the stated strong local
space-time L1 conclusion for the finite global costates. The theorem
does not change the original physical row, assert a generic phase Lq
density, permit testing a Lebesgue L1 limit against an arbitrary
concentrating source, or eliminate the remaining time-only value level.
Those distinctions are correctly maintained.
