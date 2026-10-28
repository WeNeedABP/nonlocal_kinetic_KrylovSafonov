# Independent audit of whole-block and dimension-independent shell responses

Date: 2026-10-28. Reviewer: `/root/entropy_approximation`.
Candidates read in full:

- `counterexample_probe_multifrequency_shell_response.md`, blob
  `ee1cb24a5cbd4df993f16b96a77ae64e1b2b029a` (MFR1--MFR5).
- `counterexample_probe_multifrequency_dimension_extension.md`, blob
  `cb3be2c6e891d5c9c121f8275df24b026087d8d2` (MFD1--MFD4).

Verdict: **NO_GAP_FOUND** for the stated forced-response operator estimates
and their conditional nonlinear use. No analytic invariant-density expansion
or uniform nonlinear source norm is supplied or claimed.

## 1. Characteristic probability and its uniform density

The forward OU Fourier operator is (gamma eta-n)partial_eta+a|eta|^sigma.
At eta=0 its characteristic increases from zero to n/gamma. The resolvent
change of variables therefore has denominator n-gamma u and exactly the
sign in MFR2.1. Defining q_n=a u^sigma/(n-gamma u) makes q_n S_n a probability
density, since the integrated hazard diverges at the terminal characteristic
frequency. Dividing the shell multiplier by a u^sigma gives the displayed
continuous zero limit and the two power bounds.

On [u/2,u], lower-bounding z^sigma gives precisely
(a/gamma)(u/2)^sigma log[(D+gamma u/2)/D], D=n-gamma u. For A>1, the maximum
of D^(-1)[D/(D+B)]^A occurs at D=(A-1)B and is at most 1/(AB).
Thus the constant 2^(sigma+1)/u is correct. Requiring u>=U makes A>=2
uniformly, without a false density claim at small terminal frequencies.
This is a uniform-in-n bound, not a fixed-n asymptotic.

## 2. The whole first-response row and mode multiplicity

The bounded-u contribution is at most
C m^(sigma-2)exp(-c|k|^sigma), using only total probability mass.
For u>=U the hazard bound gives the scalar kernel
min(m^(sigma-2)u^(1-sigma),m^sigma u^(-1-sigma)). Partitioning into unit
intervals and comparing their powers yields a discrete convolution with
an l1 stretched-exponential sequence. Young's inequality gives exactly the
row square-sum in MFR4.2.

Splitting its power series at j~m gives m^-1 below sigma=3/2, m^-1 log m
at sigma=3/2, and m^(2sigma-4) above. The low-u square contribution is no
larger. The bounded range of small m is harmless; equivalently Minkowski
and the uniformly bounded lattice sum of phat0(u-k)^2 give a constant row
bound there. Cauchy--Schwarz in k and Parseval in n then prove the whole-block
operator bound with no factor for the number of frequencies.

For k=+m, on u in [m/2,2m] the hazard density is O(1/m), the multiplier ratio
is bounded, and the phat0 convolution has bounded integral. Outside this
interval phat0 is exponentially small and the probability mass pays the
remainder. For k=-m the exponential smallness is immediate for u>=0.
Reflection handles negative n. The stronger single-carrier C/m bound and
the cosine normalization are consequently correct.

## 3. General sources and all velocity dimensions

For spatial vector n the characteristic lies on its unit direction e and
has precisely the same scalar hazard with N=|n|. Isotropy of the stable OU
baseline makes its projected velocity characteristic function independent
of e. Its integrability supplies a uniform bound on the one-dimensional
marginal p_(0,e).

Weighted Cauchy--Schwarz on each transverse fiber is valid and, after
integration, gives the asserted L2 bound for H_(n,e), while ordinary
weighted Cauchy gives ||H_n||1<=||H_n||_(L2(1/p0)). Fubini identifies its
one-dimensional Fourier transform with the ray restriction Hhat_n(u e).
The low-u term uses that L1 norm. The high-u term uses the proved scalar
L2 kernel, one-dimensional Plancherel, and the fiber bound. This proves
MFD2.2 without treating an arbitrary L2 Fourier function's restriction to
a measure-zero ray as automatically meaningful. Summing spatial modes
proves MFD2.3.

For periodic coefficient modes, both Schur bounds are uniform in the ray
direction: lattice counting pays the first, and
|u e-k|>=|u-e.dot k| pays the second. The resulting continuous-to-discrete
L2 operator norm bounds the whole velocity-lattice row. The bounded-u
lattice tail is summable. Hence no m^(d/2) multiplicity appears, and the
rates are the same as in one dimension.

## 4. Scope retained

For an actual stationary correction with H=b rho, the nonzero-mode
stationary equation and bounded Fourier uniqueness do yield the conditional
estimate MFD4.1 if that weighted L2 source norm is finite. The fixed kernel
bounds do not ensure it; entropy must not be upgraded to weighted L2.
No uniform control through an increasing shell cascade follows from these
linear estimates. The square-Dini/Hilbert-class statements concern the
original coefficient family and its established classical estimates; the
OU diagnostic remains explicitly an additional confined model.

These results rule out frequency multiplicity as a repair of the vanishing
FIRST response from the smooth baseline. They leave nonlinear source
concentration, actual construction/limits, and removal of confinement open.

## 5. Fresh audit of the arbitrary-increment extension

The expanded MFD source was reread at blob
`bec9a461dfbdbb29d8dec397199cc522ace7be6b`; the new section is MFD4
and the former nonlinear-scope section is now MFD5. Verdict for the new
section: **NO_GAP_FOUND**.

For each fixed w, integration by parts in v in the finite-annulus gain/loss
identity gives the adjoint second difference of the WHOLE product p0 B_w.
Evenness in w is exactly what permits the factor 1/2; no evenness in the
base velocity is needed. The Fourier multiplier of one half of that
second difference is -(1-cos(eta dot w)). Uniformly on the shell this is
bounded by C min((u/m)^2,1) along eta=u e, without an angular lower bound.
Dividing by a u^sigma, the low-frequency probability estimate and the
high-frequency density estimate in MFD2 are therefore precisely
m^(-sigma) times their shell-multiplier counterparts. Both arguments
use an upper bound only, so arbitrary directional degeneracy is harmless.
The per-mark bound is uniform in w, n, and e.

Since ||p0 B_w||_(L2(1/p0))<=||B||infinity, Minkowski over a finite shell
of stable mass C m^sigma proves MFD4.2. For measurable B, spatial Fourier
truncation may be taken by uniformly bounded Fejer averages, with joint
weighted L2 convergence on the finite product measure; thus the stated
approximation passage does not require pointwise Fourier convergence or
uniform bounds on Dirichlet partial sums. No separation or finite-rank
representation has entered the estimate. It remains a forced first
response at the smooth OU baseline, exactly as stated.
