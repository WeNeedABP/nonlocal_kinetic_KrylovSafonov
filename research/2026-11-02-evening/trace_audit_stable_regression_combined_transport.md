# Independent audit of the all-order regression and combined observed-velocity flux

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Source: `copy_stable_regression_combined_transport.md`, RFX1--6,
frozen blob `b5ab7ea32a6d505d45cdd6a0d871b6562f59e5a6`.
Verdict: **NO_GAP_FOUND in the stated localized actual-law identities.**

I read the source completely, independently reconstructed the coefficient
and cancellation before it was written, and checked the source/edge and
cutoff details afterward. The complementary conditional-moment derivation
in `trace_additive_copy_conditional_velocity_moments.md` has separately
been audited by `/root/copy_current`.

## Conditional first moment and radial regression

The cited additive kinetic heat-kernel upper profile is at most
C(1+|(x,v)|)^(-1-d-sigma). Integrating |v| at fixed x is finite for every
sigma>0 and yields C(1+|x|)^(-sigma). The same tail gives locally uniform
conditional q moments for q<1+sigma. It does not supply an unconditional
first moment when sigma<=1, and the note does not assume one.

Testing the copy equation against a compact spatial test and a velocity
cutoff justifies partial_h kappa=div n: the transport term is paid by the
localized first moment, while the constant stable generator of the cutoff
is uniformly O(N^-sigma). The passage is uniform on compact positive-h
intervals. Kinetic scaling gives partial_h kappa=-c_h div(x kappa).

Isotropy makes n+c_h x kappa a continuous radial vector field. Its
distributional divergence is zero. For d>=2, its spherical flux is constant
and continuity at the origin makes that constant zero; in d=1, oddness
and zero distributional derivative give the same conclusion. Thus the
regression has exactly the negative coefficient -(sigma+1)/(sigma h).
This agrees with the independent localized Fourier derivative calculation,
including the reflected Gaussian -3/(2h) check. It is an actual integrable
conditional mean at each spatial output, not a formal global mean.

## Actual killed latent law and centered flux

The strict velocity crossing is the same actual stop used in SFT. Bounded
initial position and bounded surviving velocity give bounded surviving
position. The local observed-velocity moments therefore exist after
convolution with the full copy. Applying the regression to their noise
part gives the two formulas in RFX3.1 with the displayed signs.

In N1-b_X N, the output-y terms cancel exactly before any global absolute
value is taken. The remaining expression is the convolutional covariance
of I with the bounded hidden linear variable V+c_h X. This proves the
global L1 bound (R+c_h M_R)p_X. No global first moment of the copy and no
absolute integral of |G_v||grad_x k_h| is substituted for that cancellation.

The posterior representation is valid pointwise in spatial output using
the conditional first moment. Its centering term drops because the
conditional mean of b_Z-b_X is zero. Its quadratic-information norm is
exactly J_R=E_Z^R-E_X^R. These statements do not imply that the uncentered
observed-velocity first moment is globally integrable in y.

## Directed equation, entropy sign and cutoff boundary

The actual physical spatial equation is partial_t p_X=-div(kappa*j)-beta.
The copy equation gives partial_h p_X=div(n*rho). Subtracting therefore
ADDS the noise flux to the physical flux, producing -div N-beta. The same
holds for the colored equation. The perspective identity consequently has
the sign +2 integral grad b_X dot(N1-b_X N), as stated.

The entropy flux before spatial integration is
2b_X N1-b_X^2 N. On the annulus supporting a radius-N spatial cutoff its
magnitude is bounded by C[R+c_h(|y|+M_R)]p_X. Multiplying by the cutoff
gradient O(1/N) costs only a positive-h constant times the p_X tail mass,
which tends to zero. This justifies the global identity even if the
uncentered flux lacks a global first moment.

The actual death source retains SFT's exact removal-segment contribution
at every time atom and the nonatomic contribution, including singular
continuous source times. Its total absolute integral at a fixed h is at
most delta_R. No additional birth, exit or entropy jump face is dropped.

## Full-current identity and error independent of the lower copy cutoff

The exact algebra E_Z=E_X^R+J+(E_X-E_X^R) uses the FULL J. Static deletion
changes E_X by at most delta_R uniformly in h. The initial difference is
zero; the terminal-time edge costs H delta_R and the two copied-horizon
edges cost 2T delta_R. The genuine integrated exit source costs another
H delta_R. Hence the complete error is at most 2(H+T)delta_R, with no
negative power of h0. This is stronger than estimating the two parts of
SFT's separated covariance/debit expression independently.

PST pays only the lower J face in the sharp-family polynomial diagonal.
The two physical-time J faces and upper-horizon J face remain with their
actual signs. Any R_alpha tending to infinity pays the exit error; no
special R(h) balance is necessary for this exact combined expression.

For each individual law and fixed R, the complete SIGNED W_R rectangle
integral has a zero-lower-horizon limit by its own four-edge identity and
finite exit source. The note correctly does not infer separate absolute,
positive or negative integrability at that endpoint.

## What the conditional information controls

On a compact spatial output set and a fixed positive copied horizon, choose
1<q<min(2,1+sigma). The q-moment exists. Holder with q'=q/(q-1)>2 and
|b_Z-b_X|<=1 bounds the pairing by J_R^(1-1/q) times the displayed moment
factor. The uncentered observed z is legitimate on this localized set.
Outside it, the exact globally L1 centered formula gives the stated tail
bound. These estimates do not remain uniform as h decreases or the actual
velocity cutoff increases, so they do not close the new signed current.

The result is an exact, all-order legal combination of spatial transport
and copied noise. It does not assign a sign to the observed-velocity
covariance or pay its remaining true J faces. No unrestricted Holder
estimate, actual-row heat kernel or classical counterexample is asserted.

## Supplemental audit of RFX7

The append-only version `cd664878fda2f2c87b4d00c6335671ec2b8bf451` was
checked after RFX1--6. The fixed-h spatial marginal identity has the same
normalization as the copy equation: partial_h kappa_h=A h^sigma L_x kappa_h.
Substitution into the already audited directed equation gives RFX7.1 with
the stated positive diffusion and negative true-exit source. The regression
then gives the conditional hidden coordinate V+c_h X and the covariance
Q_R exactly. Bounded surviving coordinates justify these conditional means.

For psi_R(v)=R psi_1(v/R), the even second-difference integral below radius
R costs C R^(-1) integral_0^R r^(1-sigma)dr, while the bounded difference
above R costs C R integral_R^infinity r^(-1-sigma)dr. Both are
C R^(1-sigma). The carré-du-champ uses the Lipschitz bound below R and
the bounded test above R, giving C R^(2-sigma). Applying EBR to the bounded
coefficient L_k psi_R proves its finite-test color replacement; no moment
of the actual exit velocity is required or asserted.

Verdict: **NO_GAP_FOUND in RFX7 at the stated finite-test scope.** A
closed pressure equation and a sign or bound for Q_R remain unproved.
