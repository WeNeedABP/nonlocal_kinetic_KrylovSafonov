# Whole review of the spatial Legendre receiver identity

CANDIDATE_VERSION: `spatial_legendre_receiver_gap_20261025.md`, Git blob
`0bddb9445689d0e905ad653a3fd5798300a6ca6a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written 2026-10-25 by
`/root/compactness_rigidity`. This reviewer read the complete frozen source
and independently reconstructed all four sections. The reviewer has
participated in the broader project, but did not derive or author this
spatial Legendre note. This is a mathematical written review, not formal
verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked SLR1's exact physical-base identity
and integrability, SLR2's supporting-slope decomposition and conditional
gradient bound, SLR3's mixed Hessian formula and limiting constants, and
both SLR4 diagnostics. The stated smooth genuine-contact and global
H-smoothness hypotheses are retained. No obstacle existence, contact
complementarity, nonsmooth normal-image theorem, cofactor absorption,
projected occupation estimate, or target Holder estimate is checked or
asserted.

VERDICT: NO_GAP_FOUND in that scope.

ISSUES: No repair was needed. The source explicitly separates the
additional reaction/complementarity assumption, the additional global
H-smoothness assumption, and its nonsmooth diagnostic from the proved
smooth-contact identities. The inability to assign a sign after the
normal-map change of variables is a substantive unresolved issue, not
an omission from the stated claim.

MOST_FRAGILE_STEP_RECONSTRUCTED:

1. At a unique interior strict spatial maximum, stationarity gives
   `U_x=p`. The implicit function theorem gives a local smooth maximizer;
   uniqueness on the compact spatial closure ensures that this branch
   continues to realize the supremum nearby. Thus `F_p=-x_*`,
   `F_t=U_t`, and `F_v=U_v`. At the base receiver w=0, the difference W
   and its first derivative vanish. A Taylor expansion makes W quadratic
   near zero, and bounded U on a bounded spatial domain bounds W for
   large receiver increments at fixed p. Hence its stable integral is
   absolutely finite for every sigma in (0,2). Subtracting the two
   operators at the same frozen physical kernel gives exactly
   `L_k^p F-L_k U=N`, so the sign in `F_t+v.p-L_k^pF=r-N` is correct.

2. The spatial concave majorant is finite and concave in the interior
   and therefore has a supporting affine plane at x_*. Its slope q
   attains the dual infimum: `Ubar=F(q)+q.x_*`, with
   `-x_* in partial F(q)`. Adding and subtracting this quantity splits W
   into the receiving convex Bregman remainder and the nonnegative
   majorant gap. No receiving contact with U is inferred. The integral
   Taylor formula has coefficient `(1-theta)` and no missing factor.
   If the whole receiving function has `0<=F_pp<=H I`, apply the descent
   estimate to `G(p)=F(p)+x_*.p`, whose minimum is at q:
   `G(p-grad G(p)/H)<=G(p)-|grad G(p)|^2/(2H)`.
   This proves the displayed conditional Bregman lower bound. The local
   strict-contact Hessian alone would not imply that global estimate;
   the source correctly assumes it separately.

3. Let A=U_xx, a negative definite matrix. Differentiating stationarity
   gives `x_p=A^(-1)` and `x_v=-A^(-1)U_xv`. Consequently
   `F_pp=-A^(-1)` and

       F_vv-U_vv=-U_vx A^(-1)U_xv
                  =F_vp(F_pp)^(-1)F_pv.

   This is positive semidefinite. It is exactly the receiver Hessian of
   W with the original physical point x_* held fixed. Taylor expansion
   gives W=(1/2)w^T S w+o(|w|^2), uniformly in direction. The angular
   identity `int_(sphere) theta^T S theta=|sphere| tr(S)/d` and radial
   integral `int_0^rho r^(1-sigma)dr=rho^(2-sigma)/(2-sigma)` yield both
   constants in SLR3.3. Ellipticity bounds the leading positive form,
   while the integrated little-o remainder is o(rho^(2-sigma)). No
   radial or directional limit of the coefficient is needed.

4. For the diagnostic `F(p,v)=max(0,p-v)`, at receiving v=-h choose
   q=-h and the zero subgradient at q. Evaluating at p=0 gives the
   Bregman remainder h despite a unit slope change. Its one-sided
   stable integral is `int_0^epsilon h^(-sigma)dh`, finite precisely
   below order one. This diagnostic is neither smooth nor asserted to
   satisfy the strict-interior-contact hypotheses of SLR1.

5. On a patch where `x=-F_p` is an injective smooth normal map,
   `|det D_p x|=det F_pp`. At each p the already checked identity
   `L_k^pF-N=L_kU(t,x_*,v)` remains pointwise true with the original
   source-dependent coefficient. Changing variables proves SLR4.1
   over corresponding patches, without moving or averaging the
   coefficient through the integral. There is no sign for its right
   side under the target's increment-even, base-dependent kernel
   assumptions; the source does not claim one.

SOURCE_AND_HYPOTHESIS_CHECKS: All conclusions follow from the frozen
source's displayed definitions, elementary convex duality and Taylor
calculus, and the original two-sided stable bounds. The review does
not import an external regularity theorem. Dimension d and every
sigma in (0,2) are retained in SLR1--3. The first SLR4 example is a
one-dimensional local diagnostic only. The source's distinction
between bounded global receiver tails and local strict-contact
smoothness is sufficient for the claimed integral N. No symmetry
between different physical source velocities or spatial points is
used anywhere in the reconstruction.
