# Root audit: revealed velocity-variance average and true self-reset

Date: 2026-11-17 UTC. Auditor: `/root`.
Frozen source read completely: VSA26 v1,
`../notes/challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md`,
Git blob **00dcd96b05902b1d29efdff39286fe677b237974**.

## Verdict and role

**NO GAP FOUND in the same-population transport-plus-reset estimate.**
The remaining physical velocity current, moving observation terms and
coarse-face issue are explicitly unpaid. Root proposed testing reset
absorption for the independent product observation. The challenge worker
derived the revealed variance integration and its exact constants; this
audit reconstructs that derivation after the note was frozen.

## Exact identities and constants

The ordinary SELF-source is `mu_(I,X) tensor eta`, so after independent
raw-X/raw-V noise the incoming bit posterior is exactly u_X(y). The
two Bregman terms in RSO specialize to `-a_*[q_b+J_b]`, with
`q_b=int m_b(u_b-u_X)^2` and the second square under the actual incoming
output. This keeps the current predictor and uses the SAME population.
The source of a recent population would generally fail this identity.

For Gaussian velocity covariance b Id, the score is
`grad_z gamma_b(z-v)=(v-z)gamma_b(z-v)/b`. Subtracting u times the
base identity gives `Cov(I,V|Y,Z)=b grad_z u`, since the observed z
term cancels. The perspective derivative under transport is therefore
`2b int m grad_y u dot grad_z u`. It has the sign shown for REVERSE
Brier risk. Only the velocity noise is Gaussian in this calculation.

The Gaussian heat equation in variance b has coefficient 1/2. The
perspective-square chain consequently gives `partial_b r_b=I_(v,b)`
with coefficient one. By data processing the risks increase with b.
Continuous bounded approximations to the optimal (Y,V) predictor justify
the zero-variance limit even when V has a singular law. Since q_b is
bounded, the lower endpoint b q_b vanishes. Integration by parts yields
exactly `B^-1 int_0^B b I_(v,b)=q_bar-q_B`. The upper endpoint is
essential and has the stated minus sign.

Young's inequality gives
`2b sqrt(I_x I_v)<=b I_x/c+c b I_v`. Set c=a_*/2, integrate over the
REVEALED uniform variance, and subtract the exact reset source. The
q_bar coefficient becomes -a_*/2 and the retained endpoint is
`-a_*q_B/2`; the incoming refit stays `-a_*J_bar`. This proves VSA13.

For the Student raw-X kernel, `|grad log k_epsilon|<=p/epsilon`.
Both nonnegative colored convolutions inherit that bound. Thus
`|grad u|<=2p u(1-u)/epsilon` and
`I_x<=4p^2 E[u^2(1-u)^2]/epsilon^2<=p^2 r_b/epsilon^2`.
Using b<=B proves the exact positive coefficient in VSA15. Setting
`B=kappa a_*^2 epsilon^2` leaves `2p^2 kappa a_*`, independent of
the observation scale. No estimate of the residual jump current was
used in this absorption.

For Gaussian raw-X noise the covariance score and conditional Cauchy
bound a I_x by `E[(I-u)^2 |N_x|^2]`. The bounded multiplier has mean
r_b and need not be independent of the noise. The Gaussian exponential
tail gives `C r_b log(e/r_b)` by a direct tail split. Concavity of this
function on the allowed risk interval justifies its variance average.

## Boundaries and limitations

At a true product birth, V and its noisy observation are independent
of (I,X,Y), so u_b=u_X and q_b=J_b=0 at every variance. This preserves
an EXISTING raw-position noisy coarse face; it does not prove that this
face stays uniformly positive as epsilon tends to zero. The note states
that issue explicitly. At the fine face, permitting the position-only
predictor gives r_bar<=r_X with no law substitution.

The derivative of the normalized variance average is
`partial_B r_bar=(r_B-r_bar)/B=(q_bar-q_B)/B`. Its sign and retained
boundary agree with the integration by parts. The Student scale score
has size C/epsilon, so the envelope derivative gives the stated critical
scale term at a fixed B. These observation derivatives must be added
when scales vary along physical time.

Finally physical velocity collisions do not move X or I, and hence
leave r_X unchanged. Their effect on r_b is exactly the negative effect
on q_b. Adding all q_bar to the risk therefore removes the useful reset
damping together with the unwanted collision current; it merely returns
r_X. The frozen theorem correctly does not make that cancellation into
a new contraction. Finite first-moment transport localization is part
of the stated actual-law scope. The residual canonical drift, complete
physical marks and the original true reset channel remain present.
