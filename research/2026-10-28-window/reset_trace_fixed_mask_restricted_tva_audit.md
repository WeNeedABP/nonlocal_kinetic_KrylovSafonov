# Independent audit of fixed-envelope classical approximation

Date: 2026-10-28. Reviewer: `/root/reset_trace`, separate from author
`/root`. Frozen source: `fixed_mask_restricted_tva.md` (FMA), blob
`0555f5f3aedb0e39aa44a9bc5773610c102ce375`.

Verdict: **NO_GAP_FOUND in FMA1--FMA6**. This is a fresh reconstruction
of the general-envelope changes after the full SBA audit in
`reset_trace_sparse_annulus_restricted_tva_audit.md`, blob
`b3269ba2f5a9615a77a5c5c4defd8ae87327a46a`. The envelope generalization
was discussed between workers before the manuscript was written;
independent scrutiny here is not a claim of independent discovery.

## 1. General fixed interval endpoints

The proof works directly with any deterministic measurable even
lambda<=l(w)<=b(w)<=Lambda. Let g=b-l. The concave lower integrand
is b(w)q-g(w)q^+, and its Jensen defect is exactly
`g(w)[E q^+-(Eq)^+]`. Since 0<=g<=Lambda-lambda, all JSR small,
middle and large increment estimates are bounded by their already
audited unrestricted counterparts. SNR's Alexandrov lower-test and
Hessian-measure integrability arguments need only the same uniform
Lipschitz bound in q and positive ellipticity. Kinetic left translations
preserve w; the reflection sends w to -w and is licensed by evenness.
Consequently the fixed interval is preserved by the separate one-sided
envelopes and residual smoothing. No increment regularity is required.

The fixed additive baseline must be l(w), exactly as the source states.
The only cutoff is in the nonlinear gap g 1_(|w|>epsilon). The error
from suppressing its small increments is at most
`C ||D_v^2 a|| epsilon^(2-sigma)` on each smooth barrier; smoothing
the remaining positive part costs at most C eta epsilon^-sigma.
Thus the nested epsilon/eta choice is valid. The exact selector is l
plus g times a number in [0,1], even in w. Its value on small increments
is l, still inside the fixed interval. The realization introduces no
additional source error. These assertions also cover the unrestricted
mask m=1, without claiming an entropy bound in that case.

## 2. The arbitrary additive baseline and nonlinear tails

The even stable-comparable density l(w)nu defines a conservative
additive Levy process. Its moving-coordinate probability convolution
has the displayed characteristic exponent and is a positive contraction,
strongly continuous on BUC and commuting with all phase derivatives.
Neither homogeneity nor radial symmetry is needed for those properties.

At fixed epsilon the nonlinear remainder has finite Levy mass, even
though its support is unbounded. To check time continuity of its shifts,
first discard a large-increment tail in this finite measure, then use
uniform continuity of the function on bounded shifts. This pays the
only distinction from SBA's bounded annulus at that step.

The transformed coefficient tails are also controlled. A patched
barrier is a time-dependent constant plus a smooth compact phase part.
At sufficiently large base velocity its central compact part and its
derivatives vanish. A nonzero centered receiver difference then requires
one of v+w or v-w to lie in a fixed compact velocity set. Such increments
have size comparable to |v| and lie in sets of uniformly bounded volume.
Every phase derivative of the baseline or p_eta of the difference is
taken on those smooth receiver values, not on l, g, or m. Since the
increment coefficients are bounded, the integral is therefore
O((1+|v|)^(-d-sigma)) at every fixed derivative order, with constants
allowed to depend on eta and that order. This proves the asserted
large-velocity decay even for merely measurable increment masks.

After x=y+tv, that decay and compact-velocity uniform continuity pay
time continuity of the coefficients in BUC^k. The finite nonlinear
operator is globally Lipschitz after the temporary scalar cap and becomes
order preserving after adding C Id. Thus the same convolution Picard
construction, barrier comparison, inactive cap, and differentiated
Gronwall induction from TVA/SBA apply. The full small-jump baseline is
paid by two phase derivatives and its tail by boundedness. This gives
the classical equation and the exact local |h|<=H bound. No assertion
of smoothness in the increment variable is hidden in the construction.

## 3. Uniform EDH and Liouville interfaces

For the scalar mask parametrization, every selector satisfies
`|k-a0|<=(Lambda-lambda)m`. The global logarithmic square integral of m
therefore bounds the small-increment EDH remainder norm uniformly over
all approximants. It is invariant under w->Rw. The approximation can
thus be followed by EDH and the same-time clipping/Liouville argument
already audited in SBA6, with constants uniform over the mask.

For FMA6, a deterministic even a(w) between l and b is a legitimate
one-dimensional Hilbert factor: choose b_H=1 and c_H(w)=a(w), with
norm product at most Lambda. At every base,

    |k-a|^2 <= max((a-l)^2,(b-a)^2)
             <= (a-l)^2+(b-a)^2.

Hence the global budget in FMA6.1 pays EDH for every allowed coefficient,
including the realizing approximants. Dilation composes all three
increment functions with w->Rw and leaves this full logarithmic budget
unchanged. The bounded-viscosity transfer and equal-time ancient
Liouville conclusion therefore hold uniformly in the endpoint/reference
triple. No common scalar mask need survive a weak limit.

The proper-class scope is exact: FMA1--4 give approximation for arbitrary
fixed interval endpoints, but the uniform reference Holder/Liouville
consequence needs the finite GLOBAL square budget. In particular the
unrestricted full interval does not acquire that budget from this proof.
A separate compactness argument must establish it for any proposed
limiting triple. The unrestricted research target is not resolved here.
