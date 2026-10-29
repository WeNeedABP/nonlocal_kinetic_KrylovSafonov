# Independent audit of the relative-clock separability obstruction

Date: 2026-10-29. Reviewer: `/root/receiver_trace`.
Reviewed source: `coupling_relative_clock_separability_obstruction.md`,
Git blob `7db7d33f4ad9f860cf9528b02bb66c88964d13fd`.
Outcome: **NO_GAP_FOUND** in RSL1--5 at their stated pointwise-product
and uniform/annular-error scope.

I read the complete RSL source and reconstructed the relevant RCG
formula from `coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3`.

1. Independent copies have the summed relative jump generator. With
   W=V1-V0 and r=1/W, the principal reciprocal row is r^(1+2sigma)
   times the original summed row evaluated at -z/r^2. Solving for
   that original mark gives exactly
   F_w=W^(1+2sigma) a(s,t,1/W,-w/W^2). Both the power and the mark
   scaling in RSL1 and RSL3 are correct.

2. A sum of two own-state functions has zero mixed derivatives and
   zero mixed rectangular differences. Testing in difference/center
   coordinates pays the distributional implication D^2F=0 on the
   open difference box. Its connectedness gives the affine conclusion.
   The four-error bound follows directly by the triangle inequality.

3. At a clock midpoint, m_j=M_j/2. Adjusting an interior positive W
   by O(M_j^-1) makes the central phase an integer multiple of 2pi.
   The choice h=pi W^2/m_j then produces phase changes -pi+O(M_j^-1)
   and pi+O(M_j^-1), so both neighboring cosines are
   -1+O(M_j^-2). On a fixed compact positive-profile subannulus,
   the three profile arguments differ by O(M_j^-1). Smoothness of
   the fixed profile pays that error. Its compact containment in
   (1,2), together with Q>2, excludes every other shell uniformly
   once j is large. The baseline second difference is O(h^2).
   Thus the claimed strictly positive rectangle defect survives
   uniformly on the entire subannulus.

4. The annular stable mass is exactly (M_j/W_j^2)^sigma times the
   fixed dimensionless integral. Integrating the four-error bound
   and taking their maximum proves the stated M_j^sigma lower bound.
   The strict defect persists on an open neighborhood of the chosen
   positions, velocities and increments. This permits Fubini to
   avoid product-null exceptional representatives, paying the
   essential versions without assuming pointwise values of the
   original coefficient rows.

5. The conclusion remains confined to a pointwise closed relative
   principal row on an open product of the two individual states.
   It does not address conditional averaging over hidden centers,
   test-specific cancellations, other target rows, or actual
   independent-pair meeting laws. In particular the source correctly
   avoids inferring any such claim from independent terminal hitting-
   time differences or from its absolute mark-error lower bound.
