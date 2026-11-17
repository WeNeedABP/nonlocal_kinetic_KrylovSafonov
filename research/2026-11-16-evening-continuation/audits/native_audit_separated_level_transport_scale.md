# Audit of the all-velocity separated-level transport-scale estimate

Date: 2026-11-17 UTC. Reviewer: /root/native_information.
Verdict: **NO_GAP_FOUND** at the stated proper-class source scope.
This is a written reconstruction, not formal verification or external
expert certification.

## Frozen candidate and review independence

Reviewed completely: SLT26 v1,
`../notes/challenge_separated_level_crossing_trace_and_transport_scale.md`,
Git blob **bf8d3ecb9d5f9e8ef817074fa25319f244a02393**.

This is NOT a blind or author-independent discovery review. The reviewer
independently suggested the same uniform-center cutoff and supplied the
adaptive radius r=(1+kappa)^(-1/sigma) before this written version. The
reviewer also authored SLB's fixed-cutoff source payment. Those contributions
are disclosed in the frozen candidate. Here the complete written proof,
all constants/scalings, the original-vs-natural operator convention, the
external theorem hypotheses, and the precise source scope are reconstructed.

The primary source was independently opened and read for this audit:
Caffarelli and Silvestre, *Regularity Theory for Fully Nonlinear
Integro-Differential Equations*, CPAM 62 (2009), 597--638,
Theorem 12.1, printed page 631, PDF page 35:
https://www.math.uchicago.edu/~luis/preprints/Regularity%20theory%20for%20nonlocal.pdf

## 1. The full Student estimates

For small physical marks of length at most one, the Student ratio
g(v+w)/g(v) is uniformly bounded. Integrating the stable kernel above
r gives C r^(-sigma). On the large tail and at |v|>=4, the split
1<|w|<=|v|/2 and |w|>|v|/2 is valid. In the first part the receiving
ground is comparable from above with g(v). In the second, the kernel
is at most C<v>^(-d-sigma), and the full receiving ground is integrable.
This proves the complete natural tail bound uniformly over v. Bounded
v is handled directly with a positive lower bound for the sender ground.

Pairing the original even q at small marks yields the relative
quadratic Student difference, bounded by C g(v)|w|^2. Together
with the full-tail estimate this gives |L_q g|<=C g. No derivative
of q or endpoint symmetry has been used.

The receiving exchange under eta is exact before the coefficient
upper bound: eta(v)Q(v,w)=q(v,w)g(v)g(v+w)/Z. After u=v+w, division
by eta(u) leaves q(u-w,w)g(u-w)/g(u). Bounding this q by Lambda and
using the same complete Student estimate proves SLT6. In particular,
the proof never identifies q(u-w,w) with q(u,-w). This is a domination
after exchange, not a reversibility assertion.

## 2. Ground localization at every velocity center

At fixed (t,x), let kappa bound the complete canonical L_q^g U.
The radius r=(1+kappa)^(-1/sigma) is in (0,1]. On the support of
chi, the distance between v_0+r z and v_0 is at most three, so
the ground ratio and its reciprocal are bounded independently of
v_0. The same holds for the required scaled derivatives. Consequently
the cutoff function W_(v0,r) has a uniform GLOBAL supremum bound,
even as the center tends to infinity.

The rescaled original kernel is q(v_0+r z,r h), with its unchanged
increment evenness and ellipticity interval. Changing variables
w=r h in the original stable integral supplies exactly the factor
r^sigma in SLT10. On B_1 the cutoff equals one in a full neighborhood,
so there is no singular derivative/product commutator at the sender.
Every omitted receiving value lies at |w|>r.

The first two terms in SLT10 are bounded by
C r^sigma(kappa+1)<=C. In the exterior term the full Student tail
bound is C r^(-sigma) times the local g(v_0+r z)/g(v_0) ratio.
The rescaling factor r^sigma cancels it. This pays all far receivers
uniformly in the moving center; a false uniform truncation of the
natural receiving tail is not used.

The ground identity is applied before rescaling the ORIGINAL even
operator. It therefore retains the canonical natural first-order
convention when sigma>=1. The elliptic theorem is not applied to
an arbitrarily compensated nonsymmetric jump kernel.

## 3. Exact applicability of the elliptic theorem

The inspected Theorem 12.1 assumes a globally bounded function and
the two opposite extremal inequalities in a unit ball. It gives a
positive interior Holder exponent with constants controlled by the
stable ellipticity parameters and a positive lower bound for the
fixed order. SLT9--11 verify those hypotheses for W_(v0,r).

At each point, the rescaled original row value lies between the
two stable extremal operators. Thus its bounded equality gives
both inequalities, even if the coefficient depends measurably on
the point. The translation invariance of a particular variable
coefficient row is not being assumed: the theorem is used for the
extremal inequalities themselves. At the actual smooth stages,
classical inequalities imply the corresponding viscosity ones by
positivity of the patched test kernel.

The paper's factor 2-sigma and the half in the paired-integral
convention are absorbed into fixed ellipticity constants. No
kernel-derivative hypothesis from a C^(1,alpha) result is used.

On B_(1/2), division by the local ground ratio preserves the uniform
Holder estimate because that ratio has a uniform positive lower
bound and a bounded Lipschitz reciprocal. This proves SLT13 for
every center v_0, with one common constant. The localization avoids
the loss that would result from dividing a single global estimate
for gU by g(v_0).

## 4. The crossing cutoff and its linear kappa dependence

The prescribed c_(a,b) is at most 1/8 and at most
((b-a)/(2C))^(1/alpha). If |w|<=c_(a,b)r, SLT13 therefore bounds
the value difference by (b-a)/2, contradicting a separated crossing.
All crossing pairs hence have |w|>c_(a,b)r.

For I=0, a crossing forces at least one endpoint to have value at
least b. For I=1, an endpoint is at most a. This proves the stated
two-bit endpoint comparison using m_(a,b)=min(b,1-a).

The outgoing full-rate bound pays the first endpoint error; the
receiving adjoint bound pays the second. The resulting rate factor
is [c_(a,b)r]^(-sigma). Because r^(-sigma)=1+kappa exactly, the
dependence on the transport bound is LINEAR. There is no remaining
power kappa^(sigma/alpha). The value-gap dependence appears only
in the fixed constant c_(a,b)^(-sigma), as recorded in SLT16.

Since the value difference is at most one, the squared crossing
cost is bounded by the same count intensity. Both statements keep
the entire receiving tail and are valid separately for each fixed
immutable bit.

## 5. Actual parent integration and limitations

The frozen (t,x) inequality is pointwise and needs no parent density.
It can be integrated against the actual colored parent source measure,
with prescribed predictable weights that leave the receiver eta law
unchanged. A fixed genuine reset rate multiplies both sides. No
conditioning on a future path, spatial-marginal substitution, or
refitting of the color occurs in this step.

The sufficient quantity in SLT18 is exactly the source-fidelity
integral weighted by 1+kappa(t,x). A uniform kappa bound pays it
linearly. Stagewise smoothness alone supplies no uniform control
of that weighted integral, and the written theorem correctly
does not infer one for the unrestricted native family.

NSM and RGT do have uniformly bounded transport on their implantation
strips; their exact equations therefore give the required uniform
kappa. The complete separated-level trace is consequently paid in
those particular families, including their remote receivers.
This is consistent with their divergent full or smooth-gray energy,
which counts arbitrarily small value changes. Neither construction
has been converted into a separated-level counterexample.

The theorem is a precise proper-class source estimate and a useful
description of an additional sufficient input. It does not pay the
unrestricted signed source gate, supply the native two-color coarse
face, or resolve the exact Holder target.
