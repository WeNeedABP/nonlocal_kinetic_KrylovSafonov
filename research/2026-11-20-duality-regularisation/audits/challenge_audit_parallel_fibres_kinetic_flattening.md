# Independent audit: parallel fibres and kinetic flattening

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: PFR34, `notes/mollification_parallel_fibre_rigidity_and_kinetic_flattening.md`, exact current Git blob **c4a31c4f62e1f4e3e0adf9e08c9aeda5859064f4**.
Verdict: **NO_GAP_FOUND in the exact global-fibre and explicitly covered-flight scope.** No native near-null or path-coverage bridge has been established.

I read the complete first version **7aacad52e0a17de1b883c77eaf6b4a80cf46a869** and checked the added constant-V branch in the current source. The first source was preserved by the author. I authored BCR34 and independently identified the exceptional-centre argument, so this review is an independent check of the new proof and kinetic estimates, not a second independent review of BCR itself.

## 1. Exceptional centres

The full reflection-centre set is closed by the countable rational-increment test. Two centres generate the stated translation identity. Iterating a translation and using boundedness removes its additive constant, so twice every difference of two centres is a period.

A bounded positive-measure subset has an L1-translation-continuous indicator. For small shifts the symmetric difference has measure below the subset's measure, hence the two translates intersect in positive measure. The difference set contains a neighbourhood of zero. Therefore a positive-measure reflection-centre set would give a neighbourhood of periods and force a continuous profile to be constant. This proves the exceptional set is null.

The consequence `a=A` almost everywhere for nonconstant V follows directly from `(a-A)delta^2V=0`. It also holds when U is constant and A=0. The constant-V case has no posterior implication and is kept separate.

## 2. Jensen-defect bound and original equation

For a bounded function, the candidate's dyadic identity follows from

    delta^2_(2^k w) f(v+2^k w)
       =[f(v+2^(k+1)w)-f(v)]-2[f(v+2^k w)-f(v)].

The terminal term vanishes after multiplication by 2^(-N), regardless of the size of the finite-stage global bound. The geometric sum gives the claimed increment bound. The estimate genuinely uses all receiving increments.

In the nonambiguous full-fibre branch, the exact relation solves for the paired W curvature with coefficient `1/(tau chi s)`. Bounded Abar and U give the finite second-difference estimate; the Jensen-defect lemma gives whole-fibre oscillation. TDP's absolute full receiving-generator estimate integrated over the actual age interval gives the logarithmic curvature bound. Applying the ORIGINAL equation then gives the material derivative estimate, with its original residual h_j and no derivative of the posterior or affine coefficients.

In the added constant-V branch, `tau chi W=Abar-constant` gives the same bounds directly, with no posterior denominator. This branch is therefore harmless for flattening even though its posterior remains unconstrained.

## 3. The two forward flights

The chosen velocity v_star makes the two positions coincide at time l. One initial velocity change, two forward material integrations, and one final velocity change give P10 with chi bounded below by `T_*-l`. The original equation is used only on the explicitly covered curves, and the whole-fibre estimate pays the two velocity changes.

If the full-current objective is zero after its wedge closes, the conditional full-null hypothesis there is still a hypothesis on the dual relation; the estimate merely uses the upper age length H. Nothing in this argument asserts that such a null relation actually holds on those additional times.

The passage to time-zero velocities can be made along the covered curves by classical continuity. The fixed flight velocities may be large but remain in a fixed compact once l and the normalized anchors are fixed. The native initial gap then yields the stated logarithmic multiplier bound under these path-coverage hypotheses.

## 4. Limits retained

The actual global dual controls a source/mark L1 residual, not the pointwise complete-fibre relation used above. A killed live source box is insufficient for BCR's global-centre conclusion. A small raw-posterior ambiguity mass does not itself furnish the two deterministic connecting flights. The candidate correctly retains all of these missing transfers, does not drop the tail mask from a tail-only objective, and does not assert a generic hypoelliptic density estimate.
