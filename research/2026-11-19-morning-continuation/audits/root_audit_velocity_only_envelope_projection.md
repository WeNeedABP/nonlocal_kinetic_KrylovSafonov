# Root audit of the original velocity-only projection bridge

Date: 19 November 2026 UTC. Reviewer: `/root`.

Source: `../notes/alternative_velocity_only_envelope_original_projection.md`,
Git blob `dbe8949595b198bf16b926f677e2d84bd02cc431` (VPE32 v1).
The complete source was inspected against EPI32's patched lower-test convention.

**Verdict: NO_GAP_FOUND in the stated auxiliary reduction.** No transport
propagation or target regularity theorem is certified by this review.

1. Nonnegativity and the velocity quadratic make every bounded-cost minimizing
   sequence compact. This proves attainment and joint extended lower
   semicontinuity without moving original time or position. A finite competitor
   at one velocity center gives one at every center; the projected finite set
   therefore agrees exactly with that of the original field.
2. Freezing the center of a lower test gives the genuine original test
   `psi(t,x,v)=phi(t,x,c0)-b|c0-v|^2`. The minimizing velocity can be ANY
   active minimizer. Its material derivative uses that actual velocity; no
   substitution of the center velocity is made.
3. Global velocity minimization and original nonnegativity give the two
   independent negative-curvature bounds `2b|w|^2` and `2h*`. Their minimum
   has full radial integral of order `b^(sigma/2)(h*)^(1-sigma/2)` for every
   `0<sigma<2`. At `h*=0` the negative curvature vanishes identically.
4. In the patched original inequality the inner test integral tends to zero
   like `r^(2-sigma)`. The integrable negative outer part is uniformly bounded,
   so the positive outer parts are forced to a finite monotone limit. This
   proves finiteness of the entire original absolute paired curvature, not
   only of a truncated or envelope curvature. It also proves almost-everywhere
   velocity finiteness on this exact original `(t,x)` fiber.
5. Writing `I+` and `I-` for the full positive and negative integrals gives
   `(lambda/2)I+-(Lambda/2)I- <= A-D`, hence
   `I++I- <= (2/lambda)(A-D)+(1+Lambda/lambda)I-`.
   This verifies VPE11 and its constants' permitted dependence.
6. `|v*-c0|<=sqrt(V_b/b)` has the correct sign in VPE10: the worst contact
   transport gives the subtractive gradient term. The stronger inequality
   remains valid at every actual minimizer. Increasing `b` at one finite
   original point does not control the finite projection nearby, and the
   source coefficient grows with `b`.

The note correctly leaves projected finiteness propagation unresolved.
Lower-test points can approach a finite point with moving times and positions;
neither lower semicontinuity nor density of such tests yields open finite
domains or their overlap. The retained contact-velocity uncertainty is the
precise remaining transport interface.
