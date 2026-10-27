# Independent review of time-integrated physical winner purity

Date: 2026-10-27. Reviewer: /root/near_local_audit.

Frozen candidates read completely:

- time_integrated_physical_winner_purity_20261027a.md (TIP),
  4f2eba700b206c4d33ed4688eab14da562d8fdfa;
- backward_sharp_anchor_logarithmic_range_20261027a.md (BSL),
  3f1f2428f5e709f745e7996ace347a9cb6aa76b2.

I also reread the complete current WCE/WCR statements and the needed
proof sections. WCR's fixed-range derivation was separately reviewed
in weighted_backward_range_independent_audit_20261027a.md.

Verdict: NO_GAP_FOUND in TIP1--6 and the BSL1 confinement used there.
This review independently reconstructs the scalar dissipation and
measurable-fibre arguments. It does not claim control of the motion
of the spatial selectors, and it does not supply the missing CSO
overlap.

## Checked points

1. BSL1 confines EVERY phase maximizer/minimizer uniformly on a fixed
   backward strip. The key inequality is
   1-C_T alpha+alpha P_t<=r_t^alpha with
   r_t<=C_T(1+P_t)^(1/q). Dividing the power excess by alpha gives
   a bound C(1+P_t)^(alpha_0/q)log(2+P_t), whose exponent is strictly
   below one. This yields the asserted structural compact, not just
   a profile-dependent compact.

2. The compact winner graphs are closed. Each finite-annulus deficit
   is continuous on its graph, and minimizing over the compact fibre
   makes i_m lower semicontinuous in time. The increasing-annulus
   minimum really commutes with the limit: a convergent subsequence
   of its minimizing winners works for every fixed earlier annulus.
   Thus the limiting full deficit belongs to one actual physical
   fibre; no annulus-dependent selection is substituted afterward.

3. At an upper scalar test of h, the phase test zeta+alpha psi_+
   touches U globally in phase and locally in time. A velocity test
   patch of radius below 1/m leaves the entire annulus A_m exterior.
   Every exterior deficit has the favorable sign, and the stable
   lower bound retains at least lambda I_{+,m}. Characteristic
   transport of psi vanishes. The lower envelope gives the opposite
   sign in precisely the same manner.

4. Approximating the nonnegative lower-semicontinuous i_m from below
   by continuous functions justifies scalar viscosity integration.
   Monotone convergence in m and WCR's endpoint variation then give
   the O(alpha) full-annulus time integral. The stronger measure
   formulation correctly allows singular pieces of Dh and D ell.
   Since h-C alpha t and ell+C alpha t are monotone and their
   oscillations are O(alpha), their total variations are also
   O(alpha) on the fixed strip.

5. The nested closed-dyadic-cube selection is measurable. For a fixed
   cube, the minimum of the lower-semicontinuous full integral over
   its compact winner fibre is lower semicontinuous, with infinity
   for an empty fibre. Equality to the Borel optimal value is a Borel
   decision. Nested minimizer-containing cubes converge to an
   actual optimal winner. This provides a Borel selector, not a
   regular trajectory.

6. Subtracting the stated O(alpha) supporting velocity slope leaves
   exactly a nonnegative g deficit plus a characteristic-penalty
   remainder. Its small jumps have an O(|j|^2) bound and its large
   jumps an O(|j|^q) bound, q<sigma. This verifies the ABSOLUTE
   full stable first-difference integral in TIP4.2. The common
   receiving annulus eliminates the compensating term and has
   a uniformly positive shifted stable weight.

7. Markov's inequality in time gives TIP4.4 on a fraction 1-eta
   of the strip. The sharp same-time modulus then gives the
   structural lower spatial separation by taking logarithms.
   The constant is allowed to deteriorate exponentially in 1/eta,
   exactly as displayed.

8. Choosing one good time in the fixed interval
   [t_hat-1,t_hat-1/2] gives pure physical fibres with an alpha-
   independent future approximation margin. This genuinely removes
   the profile-dependent continuity shift from that part of the CSO
   interface. It does not bound spatial/velocity smoothing jets or
   TVA's realizing finite proposal rate.

## Scope retained

The positive gain is time-integrated full-fibre purity on actual
confined physical maximizers/minimizers, and a fixed interior time
for the classical approximation. Their spatial graphs may jump or
have unbounded variation. No coarea rule, time thickness, boundary
sampling theorem, or crossing-time Gamma estimate follows from
this selection alone. Those obligations remain explicit in TIP5.
