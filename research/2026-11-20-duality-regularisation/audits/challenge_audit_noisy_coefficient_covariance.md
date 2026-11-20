# Independent audit of the noisy-coefficient covariance regularizer

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/mollification_noisy_coefficient_colour_covariance_gradient.md`,
exact Git blob **d6dab477799722eef0ca5d54075e8f8f1b171c90**.
The complete candidate and its exact SDP34 v2 input
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a** were read.

Verdict: **NO_GAP_FOUND for the stated fixed common tagged prior**.

The additional Bernoulli tag has likelihood ratios 1+/-epsilon a.
Its two output masses are uniformly comparable to the original mass.
The conditional variance calculation gives precisely
epsilon^2 c^2/(1-epsilon^2 A^2) in N4. Coordinatewise monotonicity
and homogeneity of the quadratic colour perspective prove N5.

Writing Delta=pi^+-pi^- and d(A)=1-epsilon^2 A^2 gives
c=d(A)Delta/(2epsilon). The first mixture derivative is
(epsilon/2)Delta grad A=grad pi-r^+grad pi^+-r^-grad pi^-.
Substitution proves N7 with its coefficient -2A. For the Hessian,
differentiating the mixture a second time gives

    D^2 pi-r^+D^2 pi^+-r^-D^2 pi^-
     =(epsilon/2)[Delta D^2 A
            +grad A tensor grad Delta+grad Delta tensor grad A].

This cancels BOTH the second derivative of A and the mixed derivatives
in D^2 c. The sole remaining coefficient derivative is exactly
-epsilon Delta grad A tensor grad A in N10. Its magnitude is bounded
by twice the magnitude of the first mixture derivative times |grad A|.
The stable relative first-derivative bound gives |D_v A|<=C h^-1/sigma,
and SDP's three gradient/Hessian budgets now give N9 and N11 with the
stated powers. There is no division by Delta and no colour floor.

The weighted dyadic identity N12 follows by h=2u in the second term,
with the fine face carrying a negative sign. Its coarse integral is
at most [(1-2^-delta)/delta]F(H), continuously ln(2) at delta=0.
This proves N13 and then N14 using M^a<=M. No supremum of the age
weight or uncoloured mass remainder is introduced.

At fixed R, the receiving prior with a Bernoulli colour of mean b_R
is a legitimate fixed tagged prior, and applying the scalar argument
entry by entry is valid. The final distinctions are exact: the
ordinary flux is n c and still has the common-score term c grad n;
R(h) changes the prior and the coefficient/colour tags. Neither this
audit nor the candidate applies the fixed-prior dyadic estimate to
that moving profile without its actual extra terms. No sign or
payment of the complete original kinetic matrix action is claimed.
