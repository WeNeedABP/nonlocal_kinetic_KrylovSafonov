# Independent audit of SBE28 v2

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/receiving_signed_euler_boundary_full_mark_test.md.
Candidate git blob: 4cf65712b0477f56c25459337683a23b9e2e5d0d.
Verdict: **NO_GAP_FOUND in the version-2 complete first-variation
and full-annulus-limit scope.**

Version 1's wording was clarified following this auditor's question
about nonlinear right derivatives under untruncated stable flows.
The repaired scope is material and is retained in this audit.

## 1. Exact boundary derivative and covariance

For homogeneous degree-one R, D2R(P)P=0. At N=pP this cancels the
moving-gradient term in the full differential of
S=R-beta.N/p. The remaining differential is exactly
beta.dP-beta.dN/p. Since N(Gamma)=pP(Gamma) at every covariance
when the source features are frozen, the entire signed functional
is zero at every Gamma; its complete covariance derivative is zero,
not merely one selected interface term.

## 2. Actual Gaussian backprojection

For the two equal Gaussian atoms and p=1/2,
beta0=(1/2)exp(d.y), beta1=(1/2)exp(-d.y).
Gaussian integration gives the two G_i and their common source
value E=(1/2)exp(-|d|^2/2). Translation in the actual velocity
direction changes their ratio by exp(plus or minus a h), with
a=d.L. The spatial slices are distinct, so the two actual receiving
profiles can be realized by one common smooth raw field.

## 3. Full-mark profile and paired cost

Direct substitution in

    x(t)=exp(2t)[cosh(t)/cosh(2t)]^2

gives

    x(t)+x(-t)=1+sech(2t),
    exp(t)(1-sqrt(x(t)))=-sinh(t)/cosh(2t).

The latter is bounded and odd, and is smooth at zero. Thus every
complete paired supporting cost is zero for every increment-even
row on every finite annulus. The deficit curvature is
-(1-sech(2t)), which is quadratic at zero and bounded at infinity.
Its stable integral is strictly positive and scales as a^sigma.
All receivers remain strictly before the stated cap stop.

## 4. Actual original tangent and the coefficient

The raw deficit has original material derivative
(k d0/2) I_sigma(a), with positive sign. Differentiating
J=(d/eta)^theta in the raw coordinate gives
T J=(theta p/d0)T d. Therefore the signed material current is

    -(k theta/2) E I_sigma(a)=-(k/4) E I_sigma(a).

This is the claimed negative value. It does not replace the actual
raw jet by a fictitious linear equation for J. Taking q_high>k
makes the own coordinate's actual source drift a positive multiple
of its complete absolute paired curvature, as stated.

The general constrained minimization also checks: concavity of
x^theta gives the minimizing ratio
x_plus/x_minus=(G_plus/G_minus)^(1/(1-theta)).
The feasible equal pair has sum two, while unequal G values give
strictly smaller sum. The explicit theta=1/2 formulas verify the
stable tails without relying solely on this abstract minimization.

## 5. Essential analytic scope

The original Euler gradients have exponentially growing Gaussian
backprojections. Their separate full-stable pairings need not be
integrable. Version 2 correctly combines the supporting terms
before the mark limit: the resulting cost is bounded and its
paired physical generator is exactly zero on every annulus; the
material paired integral is absolutely finite. The full-annulus
limit of that COMPLETE current is therefore rigorous.

A literal nonlinear right derivative of the signed functional
along an untruncated stable evolution requires an additional
combined remainder or uniform-integrability argument. The source
does not claim that argument. In particular this audit does not
infer it from the finite supporting-cost identity.

The test also lacks the small initial reservoir and a bounded
original-PDE solution on a fixed future strip. It excludes the
specified instantaneous supporting-current shortcut, not the
authoritative regularity target or all possible integrated
native arguments.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
