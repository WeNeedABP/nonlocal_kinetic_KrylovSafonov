# Independent audit of the literal normal-cusp cost

Date: 2026-11-10 UTC. Reviewer: /root/transport_alternative.
Verdict: **NO_GAP_FOUND in the stated fixed-law auxiliary scope.**

Reviewed source: notes/native_normal_mismatch_cusp_curvature_and_literal_birth_cost.md,
version 2, exact blob 0b1e981f5258b62389557b2ea803902ea861cf8e.
Version 1 (9d9bccbba98e922c05f21c6d2860f2916e4b6ea0) was read first;
the version 2 addition was checked separately. DOP
998d6c31f1610640cf7a01d08b6c8466d52ad052 was read completely for the
natural transformed-row bounds. SRC's actual seeded equation had
previously been independently audited by this reviewer against
0902b10295b966c4f4f785e91f00b5370c97144e.

## 1. Cusp and stable floor

On the assumed ordinary carrier a+b.v=0, unit normalization implies
|b|>=(1+R^2)^(-1/2) when |v|<=R. The selected cone-annulus has stable
mass c|b|^sigma epsilon^(-sigma); its receivers remain in the region
chi_R=1 for sufficiently small epsilon depending only on R.
The cusp height there is at least (2^(p/2)-1)epsilon^p. This proves
the generator lower bound of order epsilon^(p-sigma).

At every ordinary phase, the Borel velocity function and its velocity
gradient vanish, so its full receiving generator is nonnegative.
At the selected phases it has the stated strictly positive lower bound.
The absolute symmetric curvature is exactly twice the nonnegative
receiving integral against the even reference measure. No spatial
derivative of the Borel normal is used in these calculations.

The range 0<p<sigma<2 is sufficient both for the divergent exponent
and for the elementary subadditivity estimate used in the reset-birth
lower bound. At fixed epsilon all velocity C2 bounds are finite.

## 2. Legal approximation and signs

The finite-Radon-measure approximation of the PSD contraction field
B=1_E n tensor n is legitimate: continuous approximants on compact
sets, projection to the closed convex set of PSD contractions, and
mollification preserve the required constraints. The fixed interior
cutoff does not disturb them. Passing to a subsequence gives the
specified m-almost-everywhere and L1(m) convergence.

At fixed epsilon, the formula for F_(epsilon,k) has velocity C2 bounds
uniform in k. Convergence of B_k at a given spacetime point gives
velocity C2 convergence on the entire fixed cutoff region. Small
marks are dominated by C|w|^2 and large marks by a constant. Hence the
generator and absolute-curvature integrals pass to the limit under
the ordinary finite occupation. No uniform spatial derivative bound
was required or asserted.

For compact time support the actual weak identity is
int(Tkin F+L F)dM=0. Thus the limiting signed transport work is the
NEGATIVE of the nonnegative velocity production. The absolute
transport lower bound follows from absolute value of the integral.
The time endpoint faces vanish because of the support, not by a
limiting zero-trace assumption. On a stopped box the stipulated
support makes the actual exiting receiver value zero.

## 3. Natural law and recent source

DOP supplies all bounds needed for compactly supported tests:
bounded small even row, odd part O(|w|), and bounded full large-mark
rate. Its compensated drift is bounded as well. Therefore the
natural transformed generator has the claimed uniform-in-k bound
for the fixed-epsilon tests. At their ordinary minima the gradient
vanishes, so the full generator is again a nonnegative receiving
integral. A compact-velocity small-mark stable floor gives the same
cusp lower bound with changed fixed constants.

The seeded recent weight is positive and contains e^(-t/h), hence
nu_h is absolutely continuous relative to M and dominates
e^(-T/h)M. The literal birth measure Gamma=m tensor eta uses the
same spacetime base. The integral of chi_R|a+b.v|^p eta(v) over
velocity is continuous and strictly positive on the compact sphere
of unit (a,b), so its minimum j_(R,p,eta) is positive.

The recent weak source equation gives
int(Tkin+L_g)F dnu_h=h^(-1)int F(dnu_h-dGamma).
After the fixed-h, fixed-epsilon approximation limit, F vanishes
nu_h-almost everywhere but has positive literal birth integral.
Therefore

\[
-\lim_k\int T_{\rm kin}F_{\epsilon,k}\,d\nu_h
=\int L_gF_\epsilon\,d\nu_h
 +h^{-1}\int F_\epsilon\,d\Gamma.
\]

Both terms have the source's stated nonnegative sign. The source
limit does not require any interchange h down to zero or any Borel
birth trace derived from positive-age right continuity.

Version 2 properly handles history-dependent rows: generator
pairings remain on the actual joint path/row record, or use the
conditional barycenter for the particular weighted occupation.
The ordinary M-barycenter is not transplanted to nu_h. Conditional
averaging preserves exactly the bounds used in this proof.

## 4. Scope

The proof is conditional on the normal-carrier premise NMC1 for one
fixed law. It does not establish that premise in a new class, nor
does it exclude a singular occupation without an independent upper
bound on the work of these approximants. The native field estimates
for f_j do not automatically apply to the unrelated matrix-normal
cusp tests. NMC explicitly identifies that missing bridge and does
not use L1 convergence to infer vanishing transport derivatives.

The result is a correct explicit cost theorem, including the
epsilon^(p-sigma) stable contribution and the literal 1/h reset
birth contribution. It is not a proof of the target regularity
theorem or of general occupation absolute continuity.

This audit was written through the functioning GitHub connector
after the local runtime outage; no local execution or source edit
is claimed.
