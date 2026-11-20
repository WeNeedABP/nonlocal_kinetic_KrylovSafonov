# Audit of height layer cake and the complete quadratic tail current

Date: 20 November 2026. Reviewer: `/root/kinetic_mollification`.

Candidate: `notes/challenge_quadratic_height_layer_cake_and_signed_tail.md`,
exact Git blob **645992ae10a2919df54b5c4b88b09a5caf52d58b**.

Verdict: **NO_GAP_FOUND in the finite-age classifier, layer-cake and
same-carrier signed-tail scope.** This is a written review, not formal
verification or a target proof.

The complete candidate was read. QFF34, FFD34, TQB34 and the complete
SKR28 v2 had also been read at their cited exact versions. The proof
was checked directly as follows.

1. The good source cores have the declared kinetic separation. Removing
   the actual high-height source mass and the full observer-noise bad
   mass gives H2 by the quadratic inequality `M<=min(a0,a1)`. It uses
   the tail distribution itself, not a substituted Markov estimate.

2. With `h=H exp(-B s)`, the exact measure becomes
   `w(h)dh/h=B exp(B delta s)ds`. Ordinary layer cake gives H3,
   including atoms and its continuous `delta=0` interpretation.
   The first observer term has exponent `-B(gamma-delta)s`; the
   second has exponent `-B[(1+sigma)gamma-delta]s`. These give both
   denominators and all prefactors in H4. H5 follows by increasing
   `min(Y,L)` to Y. H6 is precisely the elementary exponential
   derivative bound; the source first moment alone does not remove
   its finite-fine-face exponential factor.

3. Write `d=pi(y+(0,w))-pi(y)`. Expanding the actual two classifier
   changes yields

       A0[(pi+d)^2-pi^2]
        +A1[(1-pi-d)^2-(1-pi)^2]
          =A d^2-2(A1-pi A)d.

   This proves H8 with its correct sign and no symmetric-in-source
   assumption. Completing this scalar square gives H9 exactly.
   The source row and its same-mark dependence remain inside A_i.

4. Substitution `A_i=a_i b_i` gives
   `C_w=a pi(1-pi)(b1-b0)` and `A=a bbar`. Discarding only the
   first nonnegative square in H9 gives H10. With the actual
   half-baseline split, the residual interval is
   `[lambda/2,Lambda-lambda/2]`, giving exactly the stated lower
   bound for bbar and range `Lambda-lambda`. When the row upper and
   lower constants are those of the ODP law, these symbols must of
   course be replaced by those constants, as in TQB/TNF.

5. The finite scalar tail measure justifies Fubini and all square
   expansions at positive observation age. The common-translation
   specialization has C_w=0 and retains its positive action. A
   small total colour overlap can be concentrated at ambiguous
   outputs, so it does not supply an extra small factor in H10.

The candidate correctly distinguishes the native height budget from
the independent observer-noise term and from a weighted exponential
height moment. It proves finiteness of a particular unweighted
logarithmic occupation estimate, not the strict coarse/tail comparison
needed for TQB. No generic own-amplitude or same-mark coefficient-square
absorption follows from this audit.
