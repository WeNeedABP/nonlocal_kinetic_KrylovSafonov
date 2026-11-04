# Independent audit of the resonant-tail averaged-variation calibration

Date: 2026-11-04. Reviewer: /root/counterexample.
Candidate: comm_resonant_tail_variation_calibration.md,
Git blob 757cf28ab2fd8b64977b7ea192c2b07a0cba13bf.
Conclusion: NO_GAP_FOUND in the stated calibration scope.

I reconstructed the complete candidate, including the full stable tail
and its distinction from the normalized sharp-failure package.

1. With delta=N^(-1/(1+sigma)), the exact scaling is

       A_N(v)=N^(-1)delta^(-1)psi((v-c)/delta),
       L_sigma A_N=N^(-1)delta^(-1-sigma)
                                     (L_sigma psi)((v-c)/delta).

   The prefactor in the second line is one. For
   psi(y)=(1+y^2)^(-1/2), the bounds ||psi||<=1 and ||psi''||<=2
   give the candidate's absolute paired-integral bound
   2/(2-sigma)+4/sigma. Both tails are included; no first moment
   at infinity is used.

2. Transport differentiates only the sine phase and gives exactly
   epsilon (v-c)/sqrt((v-c)^2+delta^2) times its cosine.
   Thus the forcing defined by the equation has global sup norm
   at most epsilon(1+k_0 C_sigma), uniformly in N. The functions
   are globally smooth, bounded between 1/4 and 3/4, and require
   no boundary extension.

3. The normalized velocity average on [-1,1] is exactly the sum
   of the two arsinh terms divided by 2N. Therefore its amplitude
   coefficient a_N satisfies

       N a_N=(log N)/(1+sigma)+O(1).

   This logarithm comes from the full off-resonant 1/|v-c| tail,
   not from the narrow central velocity packet alone.

4. The bounded periodic primitive of |cos|-2/pi gives the stated
   uniform-in-time spatial integral error O(1/N). Integrating the
   exact absolute time and space derivatives then gives the two
   leading variation constants in RVB14, with the extra factor
   c in the time variation.

5. Choosing epsilon_N->0 but epsilon_N log N->infinity makes the
   forcing tend to zero while both ordinary averaged variations
   diverge. The Euclidean Holder check is also valid: time/space
   seminorms are bounded by C epsilon_N N^(eta-sigma/(1+sigma)),
   and the velocity seminorm by
   C epsilon_N N^((eta-sigma)/(1+sigma)).
   Both are bounded for 0<eta<=sigma/(1+sigma).

6. The qualification at the end is essential and correct. The
   averaged amplitude tends to zero, so its variation truncated
   at any fixed positive threshold is eventually zero. There is
   no opposite-anchor tag fidelity, and no counterexample to
   the exact Holder target or to CTD's fixed-threshold gate.

This is a genuine bounded-forcing classical PDE calibration against
a generic ordinary-BV upper estimate, stronger in that exact scope
than WAI's separate instantaneous-operator calibration. It provides
no obstruction to an upper estimate using the full faithful
fixed-amplitude common-profile geometry.
