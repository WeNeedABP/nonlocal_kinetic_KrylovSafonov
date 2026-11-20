# Independent audit: finite common-channel action and its joint tested law

Date: 20 November 2026. Reviewer: `/root/duality_bridge`.
Candidate: JGA34, `../notes/challenge_finite_gaussian_action_joint_kl.md`,
exact blob **e4c29e57a373941672e6b0dc2a5643961f89d06d**.
Verdict: **NO_GAP_FOUND in the stated finite-channel scope.**

The complete candidate and FCH34 version 2, exact blob
**1ca0462642aaafe0772c3341afc44a5672f9162f**, were read. This is an
independent algebraic reconstruction, not formal verification.

1. The pre and pulled-back post measures really live on the same
   `(i,parent,pre-output,w)` space. Translation of the post output by
   the same mark has Jacobian one and leaves its common observation
   kernel equal to the pre kernel. Their masses are exactly E and E+.

2. The likelihood ratio is `r_i^p T_i(y)/T_i^+(y+Dw)`, with the
   receiving/sending height ratio r_i in that orientation. After
   integrating the parent, the pre measure has mass `e(y)/2` in each
   colour at fixed y,w. Hence the sum of the log-test terms is zero
   because both products of first variations equal 1/4. This step
   needs the common mark G to be independent of the parent; it is not
   valid for the general residual row.

3. With unnormalized KL defined as
   `int P log(P/Q)-mass(P)+mass(Q)`, the candidate's G4 follows
   exactly. The signed height derivative is
   `D_G=-p int(r_i-1)dL_pre`, so subtraction gives precisely G5,
   with the positive scalar remainder `p(r-1-log r)` and no missing
   mass or factor two.

4. The elementary scalar inequality
   `x log x-x+1 >=(sqrt(x)-1)^2` proves that this one orientation of
   unnormalized KL controls the symmetric square-root distance. The
   squared triangle inequality then gives both directions of G6 with
   exactly `(1+delta)` and `(1+1/delta)H`. No reverse-KL hypothesis
   is needed for the reversed bounded-tag transfer.

5. The finite cap and positive common Gaussian kernel ensure finite
   bounded tests in the declared application. All source tags in G6
   remain on their actual joint parent/mark/output space. The result
   does not reweight the finite action by a parent tag and does not
   compare an operational optimal test with a post physical test.

The stated scope limitations are material. In particular a
componentwise population upper bound does not transfer the tested
source law, and a singular mark/fraction weight may charge the same
Gaussian action with an unbounded multiplicity. Those two gates
remain separate from the verified finite identity.
