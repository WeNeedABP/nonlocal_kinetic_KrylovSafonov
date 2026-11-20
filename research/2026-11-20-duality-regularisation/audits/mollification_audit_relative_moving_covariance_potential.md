# Audit of the overlap-relative moving covariance potential

Date: 20 November 2026. Reviewer: `/root/kinetic_mollification`.

Candidate: `notes/duality_relative_moving_covariance_scale_potential.md`,
exact Git blob **00b2e49648d58b660ca59df623696611eb96b7e6**.

Verdict: **NO_GAP_FOUND in the stated auxiliary, same-original-carrier
scope.** This is a written mathematical review, not formal verification
or a proof of the unrestricted target.

The complete candidate was read. The review independently reconstructed
the Gaussian perspective calculation, the conditional dyadic variance
calculation, and the moving-profile and weighted-face algebra. The
relative stable derivative input is the same one established in SDP34
v2, exact **43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**; this audit does
not substitute an original rough-row transition estimate.

## Checks

1. On the bounded-label cone, each
   `r_i=a_i-epsilon |m_i|^2/a_i` is positive and concave. Composition
   with the increasing concave quadratic colour risk preserves
   concavity, degree one and the comparison in R5. R6 follows from
   Euler's identity at the actual modified masses. No raw total mass
   replaces the displayed overlap weights.

2. The perspective heat identity in R8 has the factor `2 epsilon`.
   Differentiation of the moving numerator gives exactly the signed
   contribution `-2 epsilon sum T_i B_i:S_i`. The conditional bound
   `|S_i|<=L_1 a_i/h`, followed by R6, proves R10 with the actual
   colour overlap. The comparison in R11 follows from the displayed
   derivative of `pi_r`; its squared error is
   `C epsilon^2 L^2 sum T_i a_i |grad B_i|^2`. Taking the structural
   potential amplitude small leaves both a colour reserve and a
   genuine amplitude-epsilon coefficient reserve.

3. For fixed endpoint label `A_h`, conditional variance gives R17
   exactly. If `r=L r_mid+q` with `q_i>=0`, concavity at the LARGER
   vector gives `M(r)-M(L r_mid)>=DM(r).q`. Jensen supplies the other
   nonnegative part. This proves R18 with `T_i(r(h))`, not an incoming
   or averaged test. The two relative increment derivative formulas
   then prove R19. In particular the quotient Hessian's score-gradient
   term uses the same conditional variance, and the current output
   weight remains outside that conditional calculation.

4. Along the actual bounded label segment from `A_(h/2)` to `A_h`,
   the first variation is `-2 epsilon T_i B_i`. The bound
   `|A_h-A_(h/2)|<=L_1 log 2` and R6 prove R20 by the overlap at
   age `h/2`. R21 retains this real profile cost; it cannot be
   removed by calling the label passive.

5. Direct substitution `u=h/2` gives R22 for any integrable `P`.
   Its fine strip has the favourable negative sign. R5 and
   monotonicity of the ordinary passive overlap under common
   convolution give R23, including the additional
   `epsilon int w M/h` profile term. No supremum of a divergent
   age weight or uncoloured-mass remainder is used. Constants are
   uniform for `0<delta<=1` as stated.

6. At positive fine age the measure and differentiation arguments are
   justified by bounded labels, bounded first variations, and the
   relative kernel derivatives. The stable entropy identity R15 is
   first valid on finite jump bands; concavity gives its nonnegative
   Bregman integrand. The limiting statement asserts that actual
   action, not a local-gradient coercivity inferred from it.

## Boundaries retained

The source tag is `A_h(z)` on the ORIGINAL prior. It is not the
receiving potential label and is not the complete displaced matrix
flux. Their comparison needs its own error estimate. The derivative
reserve has amplitude epsilon, and its moving-label debit is real.
The full physical matrix/Hessian pairing, common-score contribution,
true finite jump tail and physical/auxiliary rectangle remain outside
this lemma. No generic original phase-density estimate or final
regularity theorem follows from this audit.
