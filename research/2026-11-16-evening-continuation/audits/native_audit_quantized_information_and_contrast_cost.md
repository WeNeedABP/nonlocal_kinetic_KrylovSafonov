# Audit of quantized information and the sharper contrast cost

Date: 2026-11-16 UTC. Reviewer: /root/native_information.

CANDIDATE_VERSION: UQC26 v1,
../notes/fourier_quantized_information_and_sharper_contrast_cost.md,
Git blob 6140c04c969d326205e290527b8837d5c7ef2a76.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-worker written
reconstruction. I previously audited UPI26's exact stated
entropy-deficit theorem, but did not derive this quantization or
square-root coefficient companion. No formal verification is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: UQC2--3 as TIME-AVERAGED Shannon
cell-entropy inequalities, and UQC4--5 as a quantitative refinement
of the actual UPI entropy-deficit argument. No pointwise-in-time
dimension bound, Hausdorff dimension, phase/spatial density or
colored overlap is inferred.

VERDICT: **NO_GAP_FOUND in these precise auxiliary conclusions.**
The final prose phrase about an information-dimension lower bound
is read only in the displayed time-averaged quantized-information
sense; it is not a new pointwise geometric theorem.

## 1. Additive-channel information and all entropy terms

At a fixed physical time, let Z have the actual law and let N_h
be independent with density K_h. The density of Y=Z+N_h is bounded
at fixed h and has the stated fractional moment, so both the
positive and negative parts of its differential entropy are finite.
The same is true of K_h. Therefore the usual additive-channel
identity can also be verified directly by integrating
K_h(y-z) log[K_h(y-z)/rho_h(y)] against the joint law. All separated
logarithmic terms are absolutely integrable.

The kinetic scaling has determinant h^Q. It gives

    h(N_h)=h(N_1)+Q log h.

Consequently I(Z;Y)=Q log(1/h)-Ent(rho_h)+Ent(K_1), with exactly
the signs in UQC6.

For the cell J=floor(S_h^(-1)Z), put
R=S_h^(-1)Z-J. Conditional on any value of J, R is in the fixed
unit cube and N_1 is still independent. Scaling and subtracting
the now-known J give

    I(Z;Y | J)=I(R;R+N_1 | J).

The beta moment of R+N_1 is uniformly bounded over every possible
conditional distribution of R. Relative entropy against
c exp(-<z>^(beta/2)) bounds its differential entropy above by a
fixed constant. Subtracting the fixed finite h(N_1) proves the
uniform conditional mutual-information bound. No input density or
conditional density of R is used.

Since J is a deterministic function of Z,

    I(Z;(Y,J))=H(J)+I(Z;Y | J),

and forgetting J can only decrease information. Thus the complete
phase cell entropy bounds I(Z;Y) from below up to the stated
constant. Physical time is frozen for this argument and averaged
only afterward, exactly as required for UQC2.

## 2. Discrete entropy finiteness and the velocity subtraction

For delta=h^(1/sigma), the reference lattice weights

    pi_j proportional to (1+|delta j|)^(-d-gamma)

have normalizing sum at most C delta^(-d). The exponent gamma>0
ensures summability. Also
|delta floor(V/delta)|<=|V|+sqrt(d), so the actual beta moment
bounds the expected logarithmic lattice weight. The cross-entropy
relative to pi is therefore finite and at most

    (d/sigma)log(1/h)+C.

The nonnegative relative-entropy comparison proves UQC8 and
finiteness of the discrete velocity entropy. The same construction
on the anisotropic phase lattice proves finiteness of H(J) at
every fixed h. Finite partitions followed by monotone limits
justify the countable entropy chain if desired.

Now H(J_x,J_v)<=H(J_x)+H(J_v). Subtracting the uniform velocity
upper bound from the time-averaged joint lower bound gives

    T[Q-d/sigma-theta Q]log(1/h)-C
      =T[d(1+1/sigma)-theta Q]log(1/h)-C.

This is UQC3. It pays the velocity contribution explicitly; it
does not replace conditional velocity entropy by an assumed sign.

With r=h^(1/sigma), log(1/h)=sigma log(1/r).
Multiplying the two coefficients gives respectively
(1-theta)d(sigma+2) and
d(sigma+1)-theta d(sigma+2), with the same physical-time factor T.
This verifies the stated kinetic scaling.

## 3. Standalone coefficient-pair calculation

Orient the two densities as R>=P and set

    r=R/P, u=a-ell/2, v=a'-ell/2.

Subtracting the favorable ell/2 density dissipation leaves
P(vr-u)log r. This is nonnegative unless u>v and 1<=r<u/v.
Put B=u/v>1. For B<=4,

    (B-r)log r<=(B-r)(r-1)<=(B-1)^2/4
       <=(9/4)(sqrt(B)-1)^2.

For B>=4,

    (B-r)log r<=B log B
       <=4 log B (sqrt(B)-1)^2.

These establish UQC10 with its harmless common constant.
Because v>=ell/2 and u<=L-ell/2, B<=2L/ell. Multiplying back
by Pv gives exactly UQC9. Reversing the two endpoints handles
R<P, so the error has the stated minimum density weight.

For a common original label b, the quantities
sqrt(a-ell/2), sqrt(a'-ell/2) are the Hilbert norms of
sqrt(b-ell/2)U and sqrt(b-ell/2)U'. The reverse triangle inequality
gives UQC11. Its final constant is sqrt(L-ell/2), so after squaring
the physical pair error is bounded by
4L[1+log(2L/ell)] times the common-posterior Hellinger energy.

In UPI's flowed equation,
ell=lambda/2 and L=Lambda-lambda/2.
The retained favorable coefficient is ell/2=lambda/4, unchanged
from the previous argument. The adverse coefficient is at most
C Lambda[1+log(4Lambda/lambda)]. The earlier midpoint/Young bound
remains C(Lambda-lambda)^2/lambda. Selecting the smaller of two
separately valid bounds gives UQC4, including zero contrast.

## 4. Small-leg choice and deficit rate

The minimum-weight directional comparison has a density error
C G eps^sigma H_2. Taking eps a sufficiently small structural
multiple of min(1,(G/lambda)^(-1/sigma)) absorbs that error into
the retained lambda D_2 term.

Since a_1=lambda b_1/4, b_1=eps/(1+eps), and a_2=lambda/4, the
remaining label coefficient satisfies

    K<=C (G/lambda)/eps
       <=C g(1+g)^(1/sigma),  g=G/lambda.

This includes the smaller second-leg term after enlarging the
constant. UPI's coefficient is theta=K/(c_0+K), so
1-theta=c_0/(c_0+K) gives UQC5. No initial-moment dependence enters
theta; the moment is retained only in the entropy-edge constants.
At g=0 one takes a fixed slope and K=0, in agreement with the
equal-coefficient case.

## 5. Source, limit order and interpretation

The checked dependency is UPI26 v1,
6b63ce925e412a51594d1128dcd300a26730ec72, and its separate audit
native_audit_universal_posterior_entropy_deficit.md,
f9146997b0d61ee2f5b8f19da4e68c7e36918fcf.
Its actual-law existence assumption, initial fractional moment,
full stable tails and exact auxiliary/physical faces remain.

Quantization is performed after fixing h and the actual law.
The conditional unit-cube remainder has a uniform information cost,
so no exchange of a singular input limit with an uncontrolled
conditional entropy is made. Integrating in physical time does not
erase that time from the conclusion.

The lower cell entropies allow singular distributions, and the
spatial coefficient can be nonpositive at large contrast. Even
a positive coefficient provides only the stated quantized-information
lower bound. The candidate does not gain common mass, continuity
or a target Holder theorem from it.

MOST_FRAGILE_STEP_RECONSTRUCTED: conditioning on the anisotropic
cell leaves a bounded residual with independent fixed noise, so
its conditional additive-channel information is uniformly bounded;
the velocity cell entropy is then explicitly subtracted. The
square-root refinement retains the SAME favorable physical
coefficient and changes only its contrast cost.

SOURCE_AND_HYPOTHESIS_CHECKS: exact companion blob verified.
All uses of finite entropy were supplied by bounded convolution
densities and the stated fractional moment; all contrast and
kinetic scaling factors were reconstructed above.
