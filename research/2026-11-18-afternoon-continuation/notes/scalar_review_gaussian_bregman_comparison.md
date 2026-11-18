# Independent audit of the decision-uniform Bregman Gaussian comparison

**SC-GBC30-A1. 18 November 2026.**
Reviewer: /root/repository_identity.

Verdict: **NO_GAP_FOUND in GBC30 version 1's stated auxiliary current
estimate and its conditional gamma<1 closure.** The unrestricted
gamma<1 premise remains unproved.

Audited source: GBC30 v1,
[forecast_gaussian_bregman_comparison_native_error.md](forecast_gaussian_bregman_comparison_native_error.md),
blob 75938f0c5391498ee283f78d9a18ec1b32963c8e.
The complete source was read. The reviewer had already read CPB v2,
RHI/FGH's native interface, FKG, and FLG v2 at the relevant use points.
The independent DTC30 truncated-work derivation, blob
df2d855408a27eff36a79821b439058ea22c5eb8, supplies a consistent
quadratic special case; it is not needed as an input to GBC.

## 1. The convex test and its true endpoint payment

For the fixed power q>=2, the source's Psi has second derivative
dominating every allowed own-color power hinge on the entire real
line. Above the hinge threshold every hinge second derivative is
zero; on the negative side the fixed polynomial overshoot weight is
large enough. Thus Psi-ell is convex, and full true-receiver Bregman
domination follows without restricting the jump size.

The normalization Psi(0)=Psi'(0)=0 makes Psi nonnegative. Its positive
continuation is affine after g, so

    E Psi(H_S)<=C_q[E H_S^+/delta
                          +E(O/delta)^2(1+O/delta)^(q-2)]
               <=C_q alpha/delta.

This is precisely why a positive terminal jump of order one does not
invalidate the estimate. Bounding it by the full stopped bracket
would be an error; GBC does not do so.

The positive derivative under the increasing native clock is bounded
by C_q/delta. The negative derivative multiplies only the small source
and is controlled by the true fixed-q negative overshoot moments.
The initial Psi term has the favorable sign. The resulting nonnegative
native Bregman measure has total mass C_q alpha/delta, with the original
fixed-alpha prelimit and true-box order preserved.

## 2. Product algebra

Writing A=sqrt(ell), q/2>=1 makes A convex. Direct expansion gives

    B_ell=(A'-A)^2+2A B_A.

For dG=G'-G and dA=A'-A, the full held-decision current is exactly

    G'ell'-Gell-G ell_h DeltaH
       =ell dG+2A dG dA+G'(dA)^2+2G A B_A.

Young's inequality with denominator G+G' gives GBC13. In particular,
the remaining negative Bregman error contains G+G', as it must.
No sender-only replacement is legitimate when G'/G is large.

## 3. All-mark Gaussian pairing

For the true opposite Gaussian ratios R_+,R_- with product e^(-b),

    j(R_+)+j(R_-)
      =R_++R_--2+
                  4(1-e^(-b))/(1+R_++R_-+e^(-b)),
    j(R)=(R-1)^2/(R+1).

The correction lies in [0,4 min(b,1)]. Pairing is legitimate because
the actual row is increment-even; no sender/receiver symmetry is
used. The factor one half in the paired generator gives exactly

    integral J(G,G')q nu
       <=L_q G+2G integral min(b,1)q nu.

The compatible Gramian makes b a fixed structural multiple of
r^(-2/sigma)|w|^2. Its stable integral is C/r. Consequently the
comparison retains (1-epsilon)L_q G and spends only C epsilon G/r.
This avoids every Gaussian inverse-power integrability issue.

## 4. Normalization really removes the additional age factor at p=1

The test Psi and its Bregman remainder do not depend on the output
decision. Both the sender and genuine receiving Gaussian integrate
to one over the output. Fubini therefore bounds the complete error by

    2 epsilon^(-1) dB_native(t),

with no age factor and no receiving-law refit. Varying the current
minimizer with output does not change this conclusion.

This statement specifically uses the outer power p=1. For p<1 the
actual output first variation multiplies both kernels, and their
unweighted normalization is insufficient. GBC explicitly keeps that
restriction.

The native -ell_h dK term is nonnegative. The adverse source and the
finite-removal secant retain the same genuine law, original tag, true
gray/box receiver, and held current decision. The positive common
middle is zero loss because g is the original RHI threshold, not an
early-gray threshold.

## 5. The conditional time integration and faces

If the full frozen comparison supplies gamma<1, then, against the
finite native measure,

    integral_(T1)^(T2) integral_0^(T-r_f)
              (T-t)^(-gamma)dB_native(t)dT
       <=C_(gamma,T2) B_native([0,T2]).

No time density is needed. The same original law for all horizons
is essential and is retained.

With delta=alpha A, A tending to infinity more slowly than
log(1/alpha), the error is O(1/A). Fixed q leaves a positive coarse
face. The Gaussian fine face uses phase localization exp(MA) and
noise localization exp((K-2)A), K>2. For the kinetic chart, the
velocity error is O(exp(-2A)); the position contribution has exponent

    K-(K-2)/(1+sigma)=(sigma K+2)/(1+sigma)>2,

so its kinetic distance is also O(exp(-2A)). This checks the
anisotropic part of the fine-face argument explicitly.

Increasing the fixed M pays the weighted phase tail. The source and
nonzero opposite receivers have a positive alpha power, which
dominates any exp(CA) because A=o(log(1/alpha)). Actual middle
receivers remain exactly zero and the box error is removed first.

## 6. Actual remaining obligation

For gamma>=1 the horizon-averaged kernel is not bounded on arbitrary
finite native measures, and GBC's proof does not pay that error.
Global powering of the integrated risk does not automatically fix
this: its factor E^(p-1) becomes singular as risk decreases and
cannot be discarded. Output powering likewise needs a new weighted
native estimate.

The audited gain is therefore the complete p=1 comparison with an
error measure of mass O(alpha/delta) and no additional age
singularity. The uniform full frozen clock below one, or a different
honest treatment of that clock/error interaction, remains open.
No unrestricted Holder conclusion is certified.
