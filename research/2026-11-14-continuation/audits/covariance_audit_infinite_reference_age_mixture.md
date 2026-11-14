# Independent audit: infinite reference ages and the exact ground reaction

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.
CANDIDATE_VERSION: IRA v1,
`7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the
kernel, source/fine faces, full derivative, and conditional prefix
implication from the displayed note. Written mathematical review, not
formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: IRA1--19, using the explicitly bound
SVS/NGB/JBP inputs at their stated scopes. No native estimate for
IRA18, coefficient covariance, or terminal-ground reaction is verified
as proved.
VERDICT: **NO_GAP_FOUND** in the stated auxiliary and conditional scope.

## Kernel and finite measure

Splitting the age integral at A=|y|^sigma reconstructs
K_tau(y)<=C(tau^(1/sigma)+|y|)^(-d). The derivative bound uses the
corresponding stable density derivative estimate. Stable scaling gives
div(y p_A)=-sigma A partial_A p_A; integrating against dA/A leaves
sigma p_tau, since the upper p_A endpoint vanishes. This is a
pointwise age calculation, not an assertion that K_tau has finite mass.

For any bounded integrable terminal weight b, the interval A<=1 costs
||b||_infinity log_+(1/tau), while A>=1 costs
C||b||_1 int_1^infinity A^(-1-d/sigma)dA. This is uniform in the
sender v. Applied to k and |w|^p k(w), it proves both the normalized
mass bound and the displacement moment without imposing a high moment
on the original velocity or the unweighted reference increment.

The SAME-field receiving statement uses two distinct valid estimates.
Small ages use the exact stable receiving inequality with k<=Cg.
Large ages use the stable supremum and k<=C eta, followed by the
actual completed product-channel receiving inequality from the native
construction. Multiplication by the EXTRA sender g causes no loss:
the small-age term has g^2, bounded by a constant times g, and the
large-age term already has the required original-sender g. The result
is an ordinary receiving-value bound, not a receiving-work trace.

## Source and fine faces

On the genuine source strip tau is bounded below and above, hence z
and tau^(-d) are structural. Restricting the reference age, v, and Z
to fixed compact sets gives a strictly positive lower kernel bound
for both actual birth colors. It is predictor uniform and therefore
applies to the mixture posterior used in the derivative.

For the fine classifier, the prior depends on tau, but its entire
conditional y mass is bounded by C times the SAME g-weighted
original parent measure, uniformly in tau after dividing by z.
Thus the bad-parent indicator can be bounded before integrating y.
The existing horizon change T to t=T-tau then uses the unchanged
ordinary native fidelity in its layer cake. The good-parent
displacement error uses IRA6. This justifies the constant budget
without incorrectly applying an old fixed-prior estimate to a new
prior or assigning a modulus to the Bellman field.

## Exact signs and normalization

At fixed y, physical velocity jumps change W by w and F by tau w.
They therefore give precisely the complete original action IRA11.
The derivative of z^(-1) is +1/(tau z^2); its risk contribution is
+R/(tau z). The lower age endpoint contributes
-L_tau/(tau z), where L_tau is UNNORMALIZED and uses the ONE
mixture posterior.

The explicit reverse parameter derivative and reverse physical
transport leave y dot grad_F. Since grad_y on the loss/output factor
equals tau grad_F, integration by parts gives

    z^(-1) int K_tau g k y dot grad_F(h r^2)
       = -sigma L_tau/(tau z)
         -(1/tau)E_N[y dot grad log k(W) r^2].

This reconstructs the coefficient -(sigma+1), the minus sign of
D_k/tau, and every factor z. The derivative of k cannot be dropped.
Equivalently, reversing that one integration by parts extracts
sigma L_tau/(tau z) from -D_k/tau and leaves the genuine copy
transport covariance. This latter rewriting supplies no sign.

At a fixed positive tau floor, K_tau is locally bounded and k and
its derivatives are integrable. The paired physical small generator
has Gaussian output L1 bounds, and the large part is finite only
after keeping its complete receiving expression. The explicit copy
transport derivative is integrable because |y|<=|W|+|v| and the
sender Student factor makes |v|g(v) bounded. The y integration by
parts has no inner boundary at positive tau and no outer boundary
after the terminal weight. IRA16 follows from K_tau<=C|y|^(-d):
the inner |y|^(1-d) bound is locally integrable, and the outer factor
is at most one in every d>=1. Its conclusion is correctly stated
as an additive bound divided by z, not a risk clock.

## Conditional closure

For w(tau)=z(tau)exp[-(C_0+C_1)tau],

    w'/w = -1/(tau z)-(C_0+C_1).

This exactly cancels the coefficient-one critical term in IRA14.
After the physical upper ledger and the hypothesized signed prefix,
the upper endpoint is zero and the source has a fixed positive
weighted integral. The resulting lower bound is c/z(tau_f), with
only a native-vanishing error at each fixed finite fine range.
Its integral in -log tau grows like log M, whereas IRA9 is constant.
The contradiction is valid in the displayed order if IRA18 is
proved. The current note explicitly leaves that hypothesis open.
