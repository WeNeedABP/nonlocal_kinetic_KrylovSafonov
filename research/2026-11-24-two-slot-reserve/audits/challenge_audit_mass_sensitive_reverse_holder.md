# Audit of the mass-sensitive relaxed Gaussian reserve

Date: 24 November 2026 UTC. Auditor: /root/challenge.
Source: ../notes/transfer_mass_sensitive_reverse_holder_reserve.md.
Exact source blob: 774d5341a6747356b1fb72a362e40ad206cc705b.
Identifier: audit of **MSB38**, version 1.

CANDIDATE_VERSION: 774d5341a6747356b1fb72a362e40ad206cc705b
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate collaborating-agent
written reconstruction; the auditor did not author MSB38.
SCOPE_CHECKED_AND_NOT_CHECKED: the new bounded-density base-noise
moment, the exact colored conditional entropy interface, constants
in the Fisher comparison, full stable density domination and the
Moreau specialization. The saved BRH37 theorem is the inherited
load-bearing input; no independent full re-proof of its external
Gaussian reverse-Hölder theorem is claimed.
VERDICT: **NO_GAP_FOUND** in the corollary and its declared scope.
This is a written mathematical review, not formal verification.

## 1. Exact inherited dependency

I read the complete saved BRH37 source,
research/2026-11-23-selected-repair/notes/root_reverse_holder_uniform_relaxed_gaussian_reserve.md,
blob 3f6f2d6eb3dfa164570f1538d93228dfdcc96fff, including its
sourcewise nonnegative representation, reverse-Hölder covariance
test, physical-fiber disintegration, Fisher comparison, and all-mark
stable domination. I also read its exact saved independent audit,
blob b86170073b4fb72033fa2e21451333051ef418ba.

The input retained from BRH is exactly

    E Bcal_r(LW)>=c_ent(d,b) r D_phys, b>=4,

where W has variance b/(r kappa^2), D_phys is the genuine physical
conditional Gaussian entropy with the original source/fiber
weight, and Bcal_r(h)>=0 for every mark. The new proof does not
replace D_phys by the larger full phase entropy.

A fresh attempt to open the primary arXiv PDF in this run returned
DisabledError. I therefore do not claim a new external-source
retrieval. The saved BRH source and prior exact-version source
check remain the declared dependency. Its covariance determinant
and exponent algebra were reconstructed from that complete text.

## 2. Most fragile new interface: which base moment is bounded

Let

    dZeta=mu(dz)K_Gamma(y-z)dy/M,
    dQ=mu(dz)K_Gamma(y-z)R(y)^r dy/I.

Both are probability measures. Their literal density ratio is
M R(y)^r/I, bounded by U/I because R<=F_max and U=F_max^r M.
Thus Ent(Q|Zeta)<=log(U/I). The upper bound is nonnegative since
I<=U.

For E=Gamma^(-1/2)L/kappa, the variable
X=E^T Gamma^(-1/2)(y-z) is standard Gaussian under Zeta.
This uses observation noise only and requires no source moment.
The entropy variational inequality with |X|^2/4 gives exactly

    I E_Q|X|^2<=4I log(U/I)+2d(log 2)I.

Disintegrating Q at y recovers the ORIGINAL BASE posterior,
weighted by P(y)R(y)^r. This is precisely the base-noise moment
appearing in BRH's score identity. It is not the colored posterior
and not an unweighted source law. This confirms the key new
interface without any change of prior or hidden marginal.

## 3. Fisher constants and retained entropy

The unchanged colored-fiber bound is
ColoredMoment<=4D_phys+2d(log 2)I. The score is kappa times the
difference of the colored and base posterior means of X.
Conditional Jensen and |a-b|^2<=2|a|^2+2|b|^2 therefore give

    V<=8r kappa^2 D_phys
          +8r kappa^2 I[log(U/I)+d log 2].

I obtain the same constants as MSB M10. Bounding 1-r by one is
legitimate uniformly on 0<r<=1/4. Solving for r D_phys and using
the inherited BRH entropy reserve proves M3 with coefficient
c_ent/8 on kappa^(-2)V. The dimensional constant multiplying
r I log(eU/I) absorbs both displayed finite terms.

No exponential estimate on a weighted posterior is inferred.
The exponential moment used here belongs to the original Gaussian
probability Zeta; its only consequence used is a second moment
under Q. This avoids a stronger, unjustified mass/log assertion
for exponential moments.

## 4. Full stable passage and the Moreau specialization

After rescaling w by sqrt(r)kappa, the stable-to-Gaussian density
ratio is a positive constant times
|w|^(-d-sigma) exp(|w|^2/(2b)). Its minimum is positive and occurs
at radius squared b(d+sigma). Thus the full stable measure
dominates a structural multiple of r^beta kappa^sigma times the
Gaussian mark law. Since Bcal_r is nonnegative at every mark,
multiplying the Gaussian bound gives M4 without deleting either
the singular small marks or the infinite tail.

For f=s^(2/r), F_max^r=(ess sup s)^2<=1, hence U<=M and replacing
log(eU/I) by the larger log(eM/I) is a valid weakening. Testing
the actual Moreau source program at s=0 gives
I+k int(b-s)^2<=k int b^2, so I<=k int b^2. The function
x log(eM/x) is increasing on [0,M] and has continuous value zero
at zero. Its truncation at M is therefore legitimate.

ISSUES: no material gap found in the new corollary. A rough-row
covariance payment or complete kinetic regularity conclusion is
outside its scope.

