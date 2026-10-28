# Independent audit of the upper-baseline cutoff diagnostic

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the exact estimates and scoped limitations.
Frozen source: `reset_trace_full_class_envelope_cutoff_diagnostic.md`,
`6fac4ef5a9bf5f7a6c23a9ad64a9170fc5d39138`.

The full inherited `conditional_holder_bridge.md` was fetched and read
at source blob `2cd23572809bca17986841017590f6810fba2d10`, including
CB3--CB6 and the later CB7 qualification. Its conditional PO premise
is not treated as an established unrestricted theorem.

## 1. Exact cutoff sign and finite annulus

For a receiving-nonnegative smooth cutoff G, the lower extremal uses
lambda on positive second differences and Lambda on negative ones.
Replacing it by Lambda below epsilon changes the operator by EXACTLY

    (Lambda-lambda)/2 int_(|w|<epsilon) (delta_w G)^+ nu(dw).

At the comparison bases, sufficiently small receivers lie where the
velocity cutoff equals one. Fixed-envelope semiconcavity bounds their
positive second differences by C_eta|w|^2, uniformly in the subsequent
mollification. Hence the error is C C_eta epsilon^(2-sigma), with
the correct supersolution sign. Replacing by lambda instead would
charge the uncontrolled negative part; the distinction is real.

For |w|>2R_0, both receivers leave the compact velocity support, so
delta_w G=-2G<=0 and the minimizing coefficient is Lambda (choose
Lambda also when the difference is zero). Thus the coefficient differs
from Lambda only on [epsilon,2R_0]. Its logarithmic square budget is
bounded by contrast squared times sphere area times log(2R_0/epsilon).
The literal small-jump/finite-proposal law and EAD entropy bound are
therefore valid uniformly in mollification at fixed eta,epsilon.
There is no omitted logarithmically infinite large-increment cost.

The remaining source debit is C C_eta epsilon^(2-sigma). Sending the
mollification scale to zero does not remove it, while changing epsilon
also changes the available entropy/growth constants. This order-of-
limits warning is correct.

## 2. Envelope geometry and exact optimization

For sin^2(pi m x_1), a pure spatial group shift of size at most 1/(2m)
reaches a zero. The inf-envelope is consequently at most
1/(8 eta m^2), whereas the original half-height set occupies half of
an integral-period box. The source explicitly does NOT assert these
functions are supersolutions with uniformly bounded source, so this
is a geometric warning rather than a target counterexample.

For a local modulus C h^beta, 0<beta<2, differentiating
C h^beta-h^2/(2eta) gives the maximizer
h^(2-beta)=beta C eta and the stated value
(1-beta/2)C(beta C eta)^(beta/(2-beta)). Boundedness confines minimizers
to the local neighborhood when eta is sufficiently small. With a
bounded modulus constant and beta proportional to alpha, using this
certificate to achieve a fixed small amplitude error permits an
exponentially small eta and hence an entropy certificate of order
1/alpha after the cutoff choice. The source correctly describes these
as available upper-bound choices, not necessary lower bounds for every
individual sharp profile.

## 3. What the saved entropy-growth formula actually certifies

If the PARTICULAR numerical split Mq+H/log M<=c_0 is used, it forces
log M>=H/c_0 and q<=c_0/M<=c_0 exp(-H/c_0). Thus the bad-volume
threshold certified from that supplied entropy bound can become
exponentially small. In CB3 the projected bad-set volume is a fixed
structural multiple of the high-density deficit mu, so the same
conclusion applies to that certified mu up to structural constants.

The actual CB5 recurrence has
a_m=((m+1)/m)(1-c_1 mu) and q_rec>a_m. Therefore
q_rec>=1-c_1 mu. With C_2>=1, the displayed requirement
C_2 q_rec^k0<1/2 implies k0>=c/mu (after the usual small-mu adjustment),
because -log(1-c_1 mu)<=C mu. Since M_level>2,
c_star=(2M_level^k0)^(-1)<=exp(-c/mu). Combining these two numerical
steps gives the stated possible double-exponential deterioration of
the SAVED certificate. Additional support-chain constants cannot
improve that displayed value.

This is not an upper bound on the best possible growth constant of
the PDE or of every occupation argument. The note keeps that distinction
throughout. It correctly identifies the unpaid comparison between the
cutoff debit and the simultaneously varying certified growth threshold,
as well as the missing uniform high-set preservation when the envelope
is removed. Neither the diagnostic nor this audit resolves the
unrestricted target or proves its failure.
