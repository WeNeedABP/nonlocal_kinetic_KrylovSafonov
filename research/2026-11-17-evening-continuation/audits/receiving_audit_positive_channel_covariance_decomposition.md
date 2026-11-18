# Independent audit: positive-channel covariance split and radial defect

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **CAC28-AUDIT**, version 1.

Audited source:

- notes/product_positive_channel_covariance_current_decomposition.md
- CAC28 version 1
- exact Git blob 9a0eec6bfb74193c7f775e928a6df3f89bf89950

Verdict: **NO_GAP_FOUND** at the exact finite-edge decomposition,
two-sided mask, radial-defect payment, and parameter-interface scope.
The signed covariance current in CAC11 is still unproved.

## 1. Sources read and scope

The complete CAC28 source was read and its exact hash checked.
PCE28 v1 had just been independently audited in full. The complete
KPF28 product/factor/fine-face interface was reread for CAC16 and
the last parameter comparison. EWR28 v2 and CSP28 v2 were previously
read and audited at their exact current versions.

Relevant hashes:

- PCE28 v1: 559287ad7c3006b25da1517bcbae6aab5bd2a8d1.
- PCE audit: 1c0d9a4bbd1fb751ac7ff520fef8c9bc9a66dd58.
- EWR28 v2: 387989a2fc5d9c5fca1d5302bcd87f450345bf3a.
- CSP28 v2: 63c7990674ab58bf8a66cecf64aeb09c3c618a56.
- KPF28 v1: ce168742b3c4957b4f800b1abd6619c019708412.

## 2. Moving lower mask and rank-free activity

A discarded shell with inner radius below r_h has outer radius
at most 2r_h. The previously omitted global core also lies there.
Thus every newly omitted inner mark is in |w|<=C r_h.
Because kappa_h r_h=tau^(1/(2-sigma)) is small, EWR's weighted
paired second difference gives the exact bound C tau kappa_h^sigma.

The active cells are disjoint and lie in |w|>=r_h. Therefore
their total stable mass is at most C r_h^(-sigma), independently
of their number. This is a genuine improvement over multiplying
the cell count by a worst-cell intensity.

The whole-shell upper mask, active-cell cancellation, and true
one-sided tail retain PCE's same certificate. The sender vector
contains all cell means and is fixed over h. A later potential
depending on the active mask would still require its derivative;
the present note does not introduce or omit such a potential.

## 3. Exact posterior and Bregman algebra

The covariance W=PC equals N1-u(N0+N1). Direct substitution gives

    N0=A P0-W,        N1=A P1+W.

All quantities are from the same original marked colored measure.
The bounds 0<=A_i,A<=Lambda-lambda follow from positivity of the
kernel and of the channel coefficients.

For the repaired CSP entropy, the exact Euler defect is

    Delta(X)=H(X)-DH(X).X
            =X0^r+X1^r-2^(-delta)(X0+X1)^r.

It is nonnegative by convexity and at most
(1-2^(-delta))(X0+X1)^r. The linear repair cancels exactly.

Expanding the concavity gap gives

    D_H(X,Y)=DH(Y).X+Delta(Y)-H(X),

hence

    [DH(Y)-DH(X)].X
       =D_H(X,Y)+Delta(X)-Delta(Y).

This verifies both the orientation and the signs in CAC9.

For one symmetric cell, integration by parts gives

    J_common=-(1/2) int [DH(Y)-DH(X)].(A_Y Y-A_X X).

Applying the last identity in both orientations gives exactly
the two nonnegative gaps and

    (A_X-A_Y)(Delta(X)-Delta(Y))/2.

Thus CAC10 has the correct factor one-half. In the constant
baseline the two defect terms cancel, leaving CAC12.

The color derivative difference is exactly

    beta1-beta0=-r(P1^delta-P0^delta)/delta.

The symmetric-cell identity int f L_j g
=-(1/2)int (f'-f)(g'-g) then gives the PLUS sign and factor r/2
in CAC11. No covariance sign is implied by this identity.

## 4. Complete current legality

Every active cell has finite stable mass at the declared floor.
The CSP gradients are globally bounded there, and all channel
fluxes are finite subdensities. Thus the finite-channel pairings,
their defect terms, and their covariance split are integrable.

For the full constant stable baseline, take symmetric annuli.
The sum of the two concavity gaps is nonnegative. The paired
stable-kernel estimate gives L1 convergence of the truncated
generator on the smoothed density, so pairing with the bounded
fixed gradient converges. Monotone convergence of the gap
integrals then supplies the complete finite baseline identity.
No difference of separately infinite signed terms is used.

## 5. Radial defect and parameter choice

Since 0<=A<=Lambda-lambda,

    |A_X-A_Y|<=Lambda-lambda.

Also |Delta(X)-Delta(Y)|<=Delta(X)+Delta(Y).
Translation invariance therefore gives the per-cell defect bound

    C delta nu(E_j) int P^r.

Summing the disjoint active cells proves CAC14 with the displayed
tau^(-sigma/(2-sigma)) cost. The retained channel gaps may be
discarded because their coefficients are nonnegative.

For the fixed-k original conditional product, KPF's kernel
supremum gives int P^r<=C_k exp(C_k delta Z). Integration of
kappa_h^sigma in h contributes exactly O(Z), and a fixed physical
strip gives CAC15.

With tau=Z^(-s0), the defect exponent is

    delta Z tau^(-sigma/(2-sigma))
       =c Z^[1+s0 sigma/(2-sigma)-b_delta].

Thus CAC16 is the correct strict condition for vanishing.
Choosing a smaller delta also preserves PEA's sufficient upper
bound. EWR/PCE's source estimates contain no inverse delta,
so their payment survives this choice.

KPF's normalized fine potential has the stated factor
Z^(a+b_delta) times a risk bounded by Z^(-(k+1)/2).
Choosing a single odd k with (k+1)/2>a+b_delta pays that face.
The mark dictionary remains d-dimensional on each of k separate
blocks. Neither a rank exponent multiplied by k nor a moving
original-bit normalization is introduced.

## 6. Conclusion

CAC28 identifies and pays the small nonhomogeneous shared-A defect.
Its remaining signed term is exactly the coefficient-bit covariance
current CAC11, together with any useful retained positive gaps.
The note does not assign that term a sign, invoke a nonexistent
dimension-free product improvement, or infer a target resolution.

No repair is requested.
