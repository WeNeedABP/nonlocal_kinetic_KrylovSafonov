# Root audit of source-paid kinetic carré-current regularisation

Date: 20 November 2026. Reviewer: root.

CANDIDATE_VERSION: notes/mollification_source_paid_carre_current_transfer.md,
Git blob 1d7ef4aedf913034ef121127d760a5788049864f.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent complete read and independent
reconstruction of the kernel, same-source Cauchy inequality, time convolution,
translation exponents, inverse-power source and coloured product identity.
Written mathematical review only; no formal verification.

VERDICT: NO_GAP_FOUND in the auxiliary scope stated.

SCOPE_CHECKED_AND_NOT_CHECKED: S1--S18 for the declared original mass-bounded
law, actual energy and classical/stopped product identity. No regularity of
the raw row residual R_g, no generic original occupation density and no
target Hölder conclusion are established.

## Fragile transfer reconstructed

At reference age tau, kinetic scaling has spatial scale tau^(1+1/sigma),
velocity scale tau^(1/sigma), and phase-volume exponent Q=d(1+2/sigma).
The original receiving shift is (tau w,w). Thus its standardized size is
C |w| tau^(-1/sigma). The four mixed derivative bounds give the product
of the two minima in S5 and S6; neither the sending velocity nor the
transported part tau w is removed.

The conditional Gaussian covariance is nondegenerate on two separated
clock intervals. Both independent positive stable increments have every
negative moment, from their Laplace transform and the Gamma identity.
Consequently all fixed-order time-one Gaussian-mixture derivative L1
and Linfinity bounds used in S4--S6 are finite. This is a direct proof for
the constant reference kernel, not an imported theorem for rough q.

Radial integration of min(1, |w|tau^(-1/sigma))^2 is exactly a structural
constant times tau^(-1). At EACH physical source time r, Minkowski and
Cauchy--Schwarz on the original source measure give

    ||C_g(t)||_p <= C sqrt(M) int_0^t sqrt(e(r))
                                 (t-r)^(-Q(1-1/p)-1/2) dr.

The second Cauchy factor uses only q<=Lambda and the ordinary-time mass
bound M. The source and receiver have not been independently selected.

The time kernel is in L1 precisely when Q(1-1/p)<1/2. Young L2 time then
gives H^(1/2-Q(1-1/p)), as in S10. Hölder from L2 time to Lp time contributes
H^(1/p-1/2), giving H^([1-Q(p-1)]/p), as in S11. In particular the L1
spacetime norm is at most C H sqrt(M E_g), not C sqrt(H M E_g).
Annular exhaustion converges by the same bound applied to the omitted
energy, which tends to zero; this justifies the actual density statement.

For spatial output translation the age kernel is

    tau^(-1/2) min(1, |h|tau^(-1-1/sigma)).

Splitting at tau=|h|^(sigma/(1+sigma)) gives its L1 norm bounded by
C min(H^(1/2), |h|^(sigma/[2(1+sigma)]).
The velocity split tau=|b|^sigma gives exponent sigma/2.
The projected spatial argument changes Q to Q_X=d(1+1/sigma), while
keeping these translation exponents. This independently confirms the
weak kinetic gain s in velocity and s/(1+2s) in position.

## Source-weight and inverse-power checks

For a passive output label y, integrate the per-y source Cauchy inequality
over y and use Cauchy once more. The assumption int W dy<=B bounds the
second factor by B M times the same reference mark integral. This gives
sqrt(B M E_W) in L1_y Lp_phase. Minkowski gives the stated reversed order
Lp_phase L1_y as a weaker norm. This does not license replacing a passive
source weight with an arbitrary multiplier depending on the convolved
output. The candidate expressly retains that distinction.

For F_p(u)=u^(-p), the exact scalar difference between D_Fp(u',u)
and |sqrt(F_p(u'))-sqrt(F_p(u))|^2, divided by F_p(u), equals

    p(a-1)+2(a^(-p/2)-1),    a=u'/u.

It is nonnegative by the supporting line for a^(-p/2). The constant one
is valid for every p>0, with no p<=2 restriction. This is the applicable
inverse-power interface to the current native source.

## Product identity and surviving obstruction

The actual jump product rule has the additional compensator
q delta g delta phi. Splitting the original generator into the constant
reference and q-u gives four exact mild terms: reference initial data,
literal feature drift, signed carré current, and coloured row remainder.
Evenness converts the latter into its centered second difference at the
SENDING coefficient, with factor one-half. It does not move q to a receiver.

Only the carré-current term is controlled by E_g. The factor g(q-u) is
not small merely because delta g has small energy. True stopped or
post-exit feature values must be retained in the product identity.
These are material limits, not cosmetic qualifications. The unrestricted
Hölder problem still needs the separate row/transport or relative-entropy
argument in addition to this source-paid regularisation.
