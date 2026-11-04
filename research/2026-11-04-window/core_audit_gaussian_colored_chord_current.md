# Independent audit of Gaussian colored chord-current payment

Date: 2026-11-04. Auditor: /root/core_response.
Candidate: regularization_gaussian_colored_chord_current.md.
Frozen candidate blob: 4b738659fe6d23ddb24220bb7cfabe3f0ba8e359.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

This audit independently reconstructed the conditional Gaussian estimates
and the exact information identity. It does not certify a spatial
regularity or rigidity conclusion, which the candidate does not claim.

## 1. Observation conditioning and derivative estimates

Under the joint actual-law/independent-observation experiment, the latent
H is standard Gaussian before conditioning on the observed phase. Its
conditional polynomial and exponential moments have every finite moment
under the observed occupation, by conditional Jensen and then integration
over the observation. The bounds remain independent of the actual row,
which may depend on the tag and the entire previous history.

For Ebit=I-b(t,x), keep the same observed x fixed when differentiating in v.
Then |Ebit|<=1, r=E_O|Ebit|, and the Gaussian derivatives of q-b rho have
conditional factors E_O[Ebit H] and E_O[Ebit(H tensor H-I)].
Conditional Cauchy--Schwarz bounds these by sqrt(r P_2) and sqrt(r P_4).
The quotient rule adds terms involving e=pi-b and conditional derivatives
of rho. The potentially largest product is

    sqrt(r P_2) sqrt(P_2) = sqrt(r) P_2 <= sqrt(r P_4).

The e D^2 rho term has the same bound because |e|<=r<=sqrt(r) and
P_2<=sqrt(P_4). Thus both inequalities GCC4 follow as written.
No Gaussian pointwise logarithmic-derivative bound is being used.

The integrated D^theta estimates follow from Holder: for a multiplier
M having all finite observed moments,

    int rho r M
       <= (int rho r^(1/theta))^theta
          (int rho M^(1/(1-theta)))^(1-theta)
       <= C_theta D^theta,

since 0<=r<=1. This also verifies the limiting exponent restriction
theta<1; the candidate does not claim a uniform theta=1 estimate.

## 2. Exact chord matrix and conditional ellipticity

For |w|/delta<=1 the Gaussian ratio is exactly

    exp(theta(w/delta).H-theta^2 |w/delta|^2/2),

between exp(-|H|-1/2) and exp(|H|). Apply these scalar inequalities
INSIDE the latent expectation before using the predictable covariance
bounds. The integral of 1-theta is 1/2, matching the convention
A_source=(1/2)int ww^T n. This proves GCC7 with the stated constants.

Cauchy--Schwarz gives
E_O exp(-|H|) times E_O exp(|H|)>=1, which proves the inverse-matrix
bound GCC8. Consequently A and A^(-1) have all finite observed moments.
This is not pointwise uniform ellipticity, and the candidate explicitly
does not insert this matrix into the local Krylov theorem.

For Hcol=G_1-bG retain I-b(t,x) inside the same chord expectation.
The same ratio bound and conditional Cauchy--Schwarz give
|Hcol|/rho<=C Lambda_0 sqrt(r W_2). Subtract eG and use
r W_1<=sqrt(r W_2). This proves GCC9 and then GCC10.
The source decoder has not been evaluated at a shifted spatial point.

## 3. Paid coefficient work and velocity information

Multiplication of the independently verified GCC4 and GCC9 gives

    |R:D_v^2 pi|
        <=C Lambda_0 delta^(-2)rho r sqrt(W_2 P_4).

The product sqrt(W_2 P_4) has every finite observed moment. The preceding
Holder argument proves GCC11. Similarly
G:(grad_v pi tensor grad_v pi)
is bounded by C Lambda_0 delta^(-2)rho r W_1 P_2, giving GCC12.
These bounds are absolute, are uniform in the spatial smoothing width,
and do not rely on a uniform Gaussian chord ratio.

Changing the velocity observation kernel does not change the error of
b(t,x), because integration in v removes that independent observation.
The VOF deletion scaling then pays delta^(-2)D^theta for every fixed
theta>0. Merely knowing D->0 without its quantitative relation to delta
would not be sufficient; the candidate retains the actual relation.

## 4. Horizontal identity, signs and chain rule

The Gaussian Stein identity gives
B_i=-delta^2 grad_v rho_i and therefore
B_1-pi B=-delta^2 rho grad_v pi exactly.

For J=int q^2/rho, the matrix contribution is
2R:D_v^2 pi-2G:(grad_v pi tensor grad_v pi).
The horizontal contribution is
-2(B_1-pi B).grad_x pi.
The tag mass is constant, so E=int q-J has the opposite derivative.
This gives exactly GCC14, including the negative sign of its mixed
Gaussian Fisher term.

For fixed eta,delta>0, the L1 time derivative of each convolved density
is finite: the transport term uses the first velocity moment and
eta^(-1), while the compensated jump term uses the covariance bound
and the L1 Gaussian second derivative. The perspective q^2/rho has
bounded first derivatives on 0<=q<=rho. Positive convolution, denominator
regularization, and phase cutoffs therefore justify the chain rule.
Spatial logarithmic-derivative bounds give |grad_x pi|<=C/eta, and the
proved Gaussian velocity moments make the mixed term integrable.
No bound uniform in eta is extracted for that term.

## 5. Precise remaining scope

The paid matrix current is a new valid auxiliary estimate. The exact
horizontal posterior structure is preserved, and the candidate does not
replace it by an arbitrary small-action drift. Arbitrarily fine x
oscillations can still defeat a bound inferred only from velocity
posterior energy. No absolute mixed-Fisher payment, unblurred density
bound, tag overlap, or native signed-core closure is proved here.

A small additional observation follows from the displayed identities:
if the integrated Bayes variance is small and the two paid matrix terms
vanish, then the SIGNED mixed-Fisher work vanishes against smooth compact
time weights, by integrating GCC14 in time. This does not bound its
absolute value, its spatial oscillation, or a suitable norm of the
horizontal current. It therefore does not supply the missing rigidity.
