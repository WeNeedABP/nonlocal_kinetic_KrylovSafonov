# Independent audit of the positive angular Laplace receiving refit

Date: 2026-11-09 UTC. Reviewer: /root/paired_trace.
Candidate: `notes/positive_laplace_angular_receiving_refit.md`.
Frozen candidate blob: `172a5475a8568ade81dfd2e820f3d086007c6761`.

**NO_GAP_FOUND in the all-dimensional collision representation, row
bounds and normalized binary estimate.** This is a constructive
receiving-action identity. The stated transport, source and actual-law
limitations are essential and remain intact.

The complete candidate was read. The complete JSF source,
`exact_positive_jump_segment_flux.md`, blob
`e0188708ab2e323db9494e2faa0de5e1eea961cf`, and STP,
`student_smoothing_temporal_log_gap_and_native_faces.md`, blob
`4e9be74162b202664b30ab3cc0cda9405ffb64a2`, were also read for this audit.
The reviewer authored the cited FQM and MCG constraints.

The full-row split in LAR2 is exact. The constant floor a0 is subtracted
before forming the core tensor, leaving a strictly positive residual
at every original source. Taylor's integral remainder with weight
1-theta gives the core's second divergence; its angular and radial
mass includes the factor one half. The outer residual is retained
under the same convolution and has the literal conditional receiving
row between lambda-a0 and Lambda-a0. No source-row derivative or
Markov-selection assumption is used in this step.

The Student factor is the one with tail exponent d+sigma+2, not the
stable-tail exponent d+sigma. Its relative derivatives through second
order are bounded by C_m H^(-m), and shifts of size at most H change
it by only a structural factor. Since every core segment has length
at most R<=H, positivity gives both matrix bounds in LAR4 after
convolution with the arbitrary common nonnegative copy. The lower
tensor is uniformly positive definite wherever P_i is positive.
Derivatives can fall entirely on the Student factor, so the upper
relative tensor derivative bounds do not differentiate the original
row, history, or conditional phase measure.

The angular constant in LAR5 is correct. For a Gaussian with covariance
J, polar integration of its unnormalized second moment gives

    integral_S ee^T (e^T J^(-1)e)^(-(d+2)/2)dS
                        =(|S|/d) sqrt(det J) J.

Multiplication by d/(|S| sqrt(det J)) proves LAR6. The formula is
homogeneous of degree one. In dimension one, surface measure on S^0
counts both points and gives a_J(+1)=a_J(-1)=J/2, as claimed.

For the derivative claim, differentiate log a_J. Its first derivative
is a sum of trace(J^(-1)DJ) and a quotient involving
e^T J^(-1)(DJ)J^(-1)e divided by e^T J^(-1)e. The ellipticity ratio
of J and the relative bounds on DJ make each O(H^(-1)), uniformly
in e. A second derivative involves D^2J and two first derivatives,
and is O(H^(-2)). Adding the square of the first log derivative gives
|D^2 a_J|<=C H^(-2)a_J. This confirms LAR7 without a hidden angular
derivative or a determinant bound depending on the absolute density.

The directional Laplace law is the resolvent of I-ell^2D_e^2.
The chosen condition C_2 ell^2/H^2<=1/2 therefore makes
Q_e=a_e/ell^2-D_e^2a_e positive, between a_e/(2ell^2) and
3a_e/(2ell^2). Since a_e and its second derivatives are integrable,
convolution gives exactly Gamma_e*Q_e-Q_e=D_e^2a_e, without a
homogeneous-solution ambiguity. Uniform angular derivative bounds
justify the subsequent sphere integration and double-divergence
identity.

I checked the mark Jacobian separately. The two radial signs of the
one-dimensional Laplace measure each contribute exp(-r/ell)/(2ell).
Since Q_e=Q_-e, they add to exp(-r/ell)/ell. Dividing by the polar
Lebesgue factor r^(d-1) gives exactly LAR11. There is no missing factor
two or sphere area. The resulting channel is absolutely continuous
in all dimensions, despite each intermediate directional channel
being supported on a line. Its row is even and nonnegative.

The pointwise row and rate estimates follow from
Q_e/P_i<=C R^(2-sigma)/ell^2. Division by nu gives the factor
R^(2-sigma)ell^(-3)r^(1+sigma)exp(-r/ell); its supremum is
C(R/ell)^(2-sigma). Its total rate is the sphere integral of Q_e/P_i,
at most C R^(2-sigma)/ell^2. Adding the literal outer remainder
gives LAR14. For the quadratic action, squaring the displayed row
and using the radial stable density gives

    R^(4-2sigma)ell^(-6)
       integral_0^infinity r^(1+sigma)exp(-2r/ell)dr
                         =C R^(4-2sigma)ell^(sigma-4).

The outer squared action is O(R^(-sigma)); the square of the sum is
bounded by twice their sum. Setting R=ell=epsilon H with fixed small
epsilon proves both structural enlargement and the O(H^(-sigma))
finite/quadratic activity bounds. The nonconstant small-mark part
vanishes like |w|^(1+sigma); it is not an exactly constant core in
the original box, so MCG is not contradicted.

The forward collision identity uses j(z,w) at the incoming receiving
state: its adjoint is j(z-w,w)-j(z,w). Under the sphere decomposition
this is precisely Gamma_e*Q_e-Q_e. Thus LAR12 preserves the entire
forward action for each color, not just a covariance or a finite
collection of tests. The two colors may have different receiving
rows, as the candidate explicitly states.

For LAR17, the common stable row a0-A has its exact negative binary
square. For each nonnegative finite remainder use
Phi_i=i^2-(i-b)^2. Its jump increment is the incoming squared error
minus the receiving squared error. Dropping only the latter yields
the source rate times the incoming error. The uniform rate bound
therefore gives M_(R,ell)r_P, including the full outer tail. Division
by r_P is legitimate only when positive; the undivided inequality
is valid at zero. No color covariance is treated as a common row,
and the original negative square is not lost.

Finally, STP's Student kernel has a finite first moment for EVERY
sigma in (0,2), so the additional commutator flux M_i has global
L1 norm at most C H times its population mass. This does not give a
first moment of the physical velocity vP, which can fail when
sigma<=1 and still requires the inherited transport cutoffs. The
collision refit does not remove div_x M_i or produce a kinetic law
with the observed marginal and literal transport v. Its finite
quadratic action therefore cannot be imported into KAO without the
separate physical-law, source and reference-overlap premises.

The constructive gain is an exact positive finite-activity receiving
representation after the fixed Student observation, in every dimension
and stable order, with a retained common stable negative term. The
native temporal/spatial trace remains unproved.
