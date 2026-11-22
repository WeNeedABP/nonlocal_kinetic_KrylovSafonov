# Scoped independent audit of the low-height native decision scale

Date: 22 November 2026. Auditor: /root/contact_envelope.
Reviewed source: communication_low_height_decision_improved_native_scale.md,
JLD35, exact **10ec603e4bd4e66118188500458521dd586da1cd**.
Verdict: **NO_GAP_FOUND in the stated observation and parameter-order scope.**

I read the complete JLD source, complete JFD
e464489feb7334c92d9ae3ddd0171bf1a6dbb576, and complete NCF
6e9d78fadc0ca0422e358a267e57f2a5f27a593c. The common-buffer input
was already fully audited against f406000a.

## 1. Threshold and half-gray accounting

The exact extreme-decision loss at a correct color is
sqrt(ell)(1-sqrt(t))^2-R(1-t), at most
-(R-sqrt(ell))(1-t). The wrong-decision surcharge is exactly
(ell^(-1/2)-ell^(1/2))(t-ell), bounded by the stated C_B and
zero at a both-inactive source.

J1 implies
u=2C_B/c_R<1/2 and u<1-ell. Therefore
L=-beta^(-1)log(1-u) lies strictly between zero and H.
The inequalities u<=-log(1-u)<=2u give both constants in J3.

At D>=L, E_gray>=2C_B/c_R, so the whole possible wrong-decision
surcharge consumes at most half the negative gray term. At D<L,
the source belongs to its own low set, and a noise displacement
smaller than half the set gap makes the nearest-set decision
correct. These two disjoint cases prove J5 for every finite prior.

If one low set is empty, the other decision suffices; if both are
empty, either fixed decision suffices. All possible wrong sources
then fall in the already-paid D>=L case. No output density or
regularity of the Borel trial classifier is required.

## 2. Native separation at the lower height level

NCF N6 and N7 give, on opposite active capped points,

    f_0+f_1>=c_phi m_0 log(1/d_0)-2c_phi c_0.

Both closed low sets are active because L<H. Their two heights
sum to at most 2L, so d_0>=exp[-C(L+1)]. If the Euclidean phase
distance e is at most one, then

    d_0<=2^(1/8)e^(1/(1+sigma)).

This proves the Euclidean gap in J6 after adjusting structural
constants; larger distances already satisfy it. The native
approximation/source box includes the complete active cap set,
so no unverified exterior extension is used.

With fixed B and large R, c_R is comparable to R and J3 gives
L comparable to H/R. Thus the improvement of the logarithmic
spatial/velocity scale from H to H/R is literal.

## 3. Buffered fine strip and its parameter order

The shifted identity is exact. Applying J5 inside it leaves
precisely the three signed terms of J7. If b_*<=b(t)<=b^* with
fixed positive lower bound and bounded upper bound, then for large H

    R(1+ell)(1-exp[-B b(t)/H])>=c R/H.

The Gaussian tail is at most
2n exp[-d_L^2/(8n lambda_max(Gamma))].
Making it smaller than a fixed multiple of R/H is therefore
ensured by

    lambda_max(Gamma)<=c d_L^2/[1+log(H/R)].

For the stated fixed-amplitude kinetic covariance,
lambda_max(Gamma)<=C tau^(2/sigma) at small tau. Combining this
with J6 and L<=C H/R gives exactly a sufficient strip of the form
J8. It is uniform over all probability priors and classical
derivatives in the stated native regime. It is not a lower bound
on any physically realized current debit.

When R=R(H) tends to infinity with R/H tending to zero, the low
height threshold tends to infinity. Uniformly bounded unscaled
native anchor heights eventually lie in those sets. Their
unshifted gray penalty and future-buffer debit are O(R/H), while
the fixed nondegenerate coarse Gaussian Jensen gap stays positive.
As the source correctly states, any simultaneous change in observer
parameters must retain its actual coarse value separately.

Finally, the displayed arithmetic for the logarithmic strip length
is correct: an independently proved R/H current coefficient would
yield only an O(1) upper estimate after multiplication by that
length; a genuinely R-independent 1/H coefficient would yield
O(1/R). Neither current estimate is supplied by this observation
argument.

## 4. Exact limits of the conclusion

The trial nearest-low-set decision bounds the functional; it does
not replace its actual optimal old decision in a current calculation.
No selected NCA repair, original material subtraction, or relative
zero-face propagation is paid by JLD alone. These limits are stated
explicitly and are necessary in view of JZF/NDS.

I independently anticipated the threshold/half-gray split in a
message to the author, after the root's proposal, and separately
reconstructed the complete frozen proof and native geometry here.
This audit does not claim independent origin of the construction.

The audit was preserved through the GitHub blob API during the
observed execution-environment outage. No local save or branch
update is claimed.
