# Independent audit of the compact-score rough-kernel bound

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Source: KCS37, `../notes/challenge_compact_score_full_rough_kernel.md`,
exact Git blob `bd3e3147d890f3fe462554be4ad560d29efaf8e0`.
Verdict: **NO_GAP_FOUND in the stated frozen-kernel scope**.

Read the complete KCS source. Rechecked its CPC input against the
actual C7--C9 proof at `8ca4704a3cc448a36695251a4299af281a84eb4e`,
including the full capped atom and the retained positive half-floor,
and the inherited GSC paired Gaussian ratio.

1. CPC does retain `a0 I-c J_A>=(a0/2)I` at large score, uniformly
   in the normalized cap. This is stronger than simply knowing its
   negative part vanishes, and is the correct input for KCS K2.

2. For the remaining nonnegative even row r, the paired Gaussian
   ratio is `exp(-|u|^2/2)cosh(xi.u)-1`. Its negative part is bounded
   by `1-exp(-|u|^2/2)`, whose complete stable integral is finite
   for 0<sigma<2. This gives K3 for arbitrary source/mark dependence
   of r, without regularity or receiver symmetry.

3. Restriction of the variance integral to 1<=u<=2 gives the lower
   bound `c exp(rho^2/4)`, while its entire negative part has a fixed
   bound. Thus a further structural score threshold lets one quarter
   of the retained a0 floor pay K3, leaving the stated positive
   quarter-floor. The threshold can indeed be bounded by a fixed
   multiple of `sqrt(1+log(1+Q/a0))`, with CPC's original threshold
   incorporated into the structural constant.

4. In the complementary compact score region CPC bounds both the
   variance integral and its actual capped atom uniformly, including
   arbitrarily small and large normalized caps. Combining this with
   K3 proves K7. The separate physical row a/4 has not been used.

5. Multiplication by an arbitrary nonnegative OLD loss is legitimate
   pointwise before observer averaging. The note correctly does not
   identify a completed height-dependent current with that frozen
   kernel expression. The positive incoming portion spent in K6
   cannot also be assigned to a height or decision remainder.

No native propagation, selected-current domination, posterior-to-history
transfer, or new parameter sector follows from this audit. The exact
height/product and whole-copy interfaces remain as stated in KCS.
