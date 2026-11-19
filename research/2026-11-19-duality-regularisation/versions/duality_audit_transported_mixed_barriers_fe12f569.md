# Independent audit: transported mixed barriers

Date: 19 November 2026 UTC. Reviewer: adjoint-duality workstream.
Candidate blob e490bce5ed335d2e6205f1741e1cb437ce70e5ba,
notes/mollification_transported_mixed_barriers_spatial_gap.md
(the blob identifies the reviewed text regardless of its final path).
Verdict: NO_GAP_FOUND in B1–B15 under the stated original native
martingale and sharp-modulus premises.

I read the complete candidate and the complete pure-spatial predecessor
ee167dae433c3a9e5faa803e038b65f3ae69fb4b. The foundational native
martingale comparison is an explicit premise here, not a newly proved
statement in this audit.

## Source and future comparison

The rank-one map B satisfies B X_*=V_* exactly when X_* is nonzero.
Adding L^8|v-Bx|^8 preserves both opposite birth radii and majorizes
the ordinary native radius.

The transported barrier has zero material derivative and its exact
receiving direction is (-tw,w). On the nonconstant floor region,
the position contribution to the radial first derivative is bounded
by C t r^(-sigma), and to the second by C t^2 r^(-1-2sigma).
Since r is bounded below there, these fit the displayed K and
K^2/r estimates. The mixed contribution uses L||I+tB||. The radial
chain rule gives the small-mark alpha K^2 estimate. Along large
segments the clipped radius is CK-Lipschitz; separating initial
radius comparable to the displacement from a much larger radius
gives the alpha logarithmic tail bound. Substitution u=Kw is valid
over the complete stable integral, whose tail converges because
alpha_0<sigma. No spatial transport derivative is omitted.

The clipped ordinary power is indeed below F_L, including the
transition region: there log R_L >= log r_- whenever the radius
exceeds r_-, while below r_- the stated floor is zero. Its material
derivative is bounded by C alpha d_0^(alpha-sigma), which is bounded
on the unclipped region. Thus B10 does not require monotonicity of
the smooth floor.

For the unchanged original process, Xi_s=(X_s-sV_s-x_j,V_s-v_j)
starts at zero and its jump is (-sw,w). In the source-even convention
it has no additional velocity drift. Applying B6 to F_L(eta-Xi_s)
gives B11; the stated alpha-moment condition pays removal of the
localization. The exact identity z-Z_t=M_t(eta-Xi_t) then gives the
future comparison from the native martingale premise and the sharp
same-time modulus. This is the correct time direction. The resulting
heights have exact own births zero and the retained normalized
source C_delta(1+K^sigma).

## Spatial projection gap and limitations

The two mixed anchor offsets vanish because v_j-Bx_j=0. Consequently
their difference is exactly (I+tB)(v^0-v^1)-B(x^0-x^1).
The inverse bound under T||B||<=1/2 yields B14, with 4M/L and
2||B|| eta as written. In the large-radius case one barrier equals
M^alpha; in the small-radius case both keep their floors. This
reconstructs the finite-alpha all-point gap B15 without expansion
at an unbounded radius.

The result applies to every fixed nonvertical pair X_*!=0, but its
constants depend on ||B|| and its time strip must shrink accordingly.
The final conditional cone implication is elementary and correct;
the native cone premise itself is not supplied here. The logarithmic
height gain still has an L^sigma source price. Neither a general
structural pair reduction nor a strict source/coarse comparison is
claimed or established by this audit.
