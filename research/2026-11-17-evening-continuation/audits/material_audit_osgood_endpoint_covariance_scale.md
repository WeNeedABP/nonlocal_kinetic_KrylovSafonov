# Independent audit of OEC28: conditional Osgood endpoint and covariance scale

Date: 2026-11-18 UTC. Reviewer: /root/material_time.
Status: **NO_GAP_FOUND in the stated conditional scope.**

Reviewed source: ../notes/receiving_osgood_clock_endpoint_closure_and_covariance_scale.md,
OEC28 version 2, blob 00ebffbf1b26c5ea025fd2f4bb6caa95e07f4dc9.
Exact version 1 is preserved by the author at blob
9a1bbb5221f4a7a03d041e76261a623c1cdc0d1d.

Version 2 makes A_k>=0 explicit without loss of generality. This is the
only clarification requested in this review; it justifies directly the
E+eta monotonicity passage in the scalar comparison.

## 1. Actual functionals and true sinks

The BSH/SFR/SAC bounded features vanish at every true kinetic-box
receiver. Each listed fixed-reference functional therefore has zero
receiving loss, because both weighted Q_i receiving coordinates vanish.
The row, original bit, and actual prior are not changed with the
observation.

The source correctly distinguishes an unweighted parent-density
perspective. Deleting a receiver with Q_0=Q_1=0 can still change its
parent P, so that different functional would require its parent sink.
The zero-sink premise is not silently extended to it.

For fixed k, the initial powered-feature L1 error is bounded by k
times the BSH error. Since alpha/delta=1/log L, the coarse face stays
positive at every fixed positive observation floor.

## 2. Scalar comparison

For E>0, V=log(C_k/E) turns the asserted full lower current into

    V'<=A_k/r+b_k V/r,       r=T-t.

The integrating factor r^(b_k) gives OEC3 with the stated sign and
constant. At b_k=0 the direct integral is OEC4.

With A_k,b_k>=0 and C_k>e M_k, the function
A_k x+b_k x log(C_k/x) is increasing on the relevant bounded
interval. Adding a small eta therefore gives a valid comparison for
E+eta, and then eta can be removed at fixed positive floor.
The same one-sided argument works for the stated integrated or
distributional inequality, with favorable upward jumps of E retained.

The result prevents a positive coarse E from reaching zero before
a positive remaining time. No alpha-uniform classical convergence
rate is used.

## 3. Fine face and exponent comparison

The full normalized kinetic Gaussian has, for each fixed k, velocity
width C_k R_f and position width C_k R_f^(1+sigma).
On a standard-noise cutoff M=R_f^(-eta), the kinetic separation is
at most C_k R_f M. Using this weaker common bound for both coordinates
is valid for M>=1.

The sharp raw modulus has logarithmic deficit
alpha K_f(1-eta) log L+o(alpha log L). Thus the strict condition
K_f(1-eta)>2 guarantees raw diameter below 1-2delta after the
fixed-alpha classical limit. BSH's inside shift only narrows the
endpoint supports.

One coordinate is zero on the whole good latent set and all normalized
powered labels are at most one. The fine min-risk is at most the Gaussian
bad-noise probability. For the fixed-reference min-power use Holder.
For the fixed-reference geometric example, write Q_0 Q_1 as
min(Q_0,Q_1) max(Q_0,Q_1) and apply three-factor Holder; the total mass
of max is bounded. This proves the same exponential scale OEC8.

The logarithm of the Osgood lower bound grows at most like
r_f^(-b_k)=R_f^(-sigma b_k), whereas the fine upper bound forces growth
at least R_f^(-2eta). Their strict comparison is exactly
sigma b_k<2eta. The example eta=1/2, K_f=8 gives the displayed
b_k<1/sigma threshold. All k-dependent constants are fixed first,
so none affects this strict power comparison.

## 4. Exact kinetic leverage normalization

Let b=2/sigma. The scalar two-by-two Gramian has entries proportional to

    r^(b+2)/(b+2), r^(b+1)/(b+1), r^b/b.

Direct inversion at the current shear vector (r,1) gives
2(b+1)=2+4/sigma=chi. This proves the first part of OEC10.
Radial integration gives
M(A)=C_M kappa^(sigma-2) Id, with the stated C_M.

Equating the actual covariance derivative to c_k L_r M(A)L_r^T
therefore gives

    a^(sigma/2)=c_k C_M chi^((sigma-2)/2),
    kappa^sigma=chi/(c_k C_M r).

Every factor is correct. In particular a raw defect of order 1/k
does not remain of that order in the final r^(-1) clock if the
positive covariance coefficient also has order 1/k.

The source explicitly includes the adverse copy heat before drawing
any conclusion. Its last section is a calibration, not a no-go theorem
for all possible improved currents.

## 5. Frozen Gaussian calibration and scope

Two frozen separated Gaussian atoms have affinity of the form
exp(-A r^(-2/sigma)). Its logarithm has exact derivative
(2/sigma)V/r, independently of the covariance amplitude. The leading
exponent is likewise unchanged for Gaussian min-risk.
This confirms the normalization warning and explains why a bare
slowing of the copy does not meet the strict endpoint condition.

OEC proves a precise conditional implication, but the full premise
OEC1 with sufficiently small final b_k remains unproved. No positive
physical Fisher fraction or unrestricted Holder theorem follows
from the auxiliary scalar calculation.

No further repair is requested.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
