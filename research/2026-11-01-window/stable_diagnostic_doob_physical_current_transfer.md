# The exact Doob-to-physical Student current transfer and its critical coefficient

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: complete auxiliary signed-current transfer; independent audit
requested. It pays a DIFFERENCE of actual currents, not either current.
The arbitrary-fine physical Student current remains the unresolved term.

## DPT1. One observation family and one actual pair

Use IOC/RDC's independent resampled-clock construction. Retain the actual
future B clock C only for the genuine terminal Doob populations and PRV.
An independent clock Ctilde on (s,t] builds the common Gaussian covariance.
Its fixed master small-q floor and fixed upper cutoff are retained. The
current physical prior and terminal Doob prior are independent of Ctilde.
Past physical clock labels are averaged as in the future-only identities.

The common base observation is a full-phase Student with
A=diag(S^2 I,R^2 I), S>0 and FIXED R>0. Every time derivative holds these
parameters and the master cutoff fixed. Extra positive Gaussian devices
may first be retained. DHC's full-Gram estimate is applied only after its
legitimate positive-observation infinite-clock limit.

Denote the physical-pair entropy by F0(s,t), the terminal-Doob entropy by
FD(s,t), and their STUDENT current contributions by P0,PD. Write

    eta=exp(-(t-s)/h),     E=FD-eta F0,
    Delta L_v=L_v^D-eta L_v^0,
    Delta L_t=L_tilt^D-eta L_tilt^0.

The prior inequalities in DST give an observation-uniform interval for E.
After actual history/clock averaging, its endpoint absolute values are
bounded and integral |E| is bounded, uniformly in S and small h, when
the lag is at most a fixed multiple of h. The sharper source-mass version
is DST3. Nothing here bounds a derivative of E from bounded values alone.

## DPT2. Exact recombination before estimates

Use the exact terms in DHC8: C0 and CD are the corresponding actual
state operators; E0 is the physical receiving-source/death remainder;
ED is the actual terminal-weight remainder. Both source conventions
are retained. Let B_Palm be the incoming actual-clock prior Bregman term.
On a fixed lag ell=t-s, eta is constant along simultaneous time shift.
The two chronological balances subtract to

    d_s E=(PD-eta P0)+(CD-eta C0)+(ED-eta E0)
                  -E/h-B_Palm+Delta L_v-Delta L_t.       (DPT1)

Thus, as a distributional identity on the buffered time strip,

    PD-eta P0=d_s E+E/h+B_Palm
              -(CD-eta C0)-(ED-eta E0)
                                 +Delta L_t-Delta L_v. (DPT2)

The signs are consequential: the terminal heat difference is POSITIVE
on the right, and the current vertical heat difference is NEGATIVE.
Neither is an extra dissipation after GHC. In fact the independent
auxiliary clock gives the exact identity

    P_St-P_phys=L_tilt-L_v

for EACH of these same pairs. Consequently DPT1 is equivalently

    d_s E=(P_D,phys-eta P0,phys)+(CD-eta C0)+(ED-eta E0)
                                               -E/h-B_Palm. (DPT3)

This explicitly shows the Gaussian cancellation and prevents paying
the same heat loss twice.

## DPT3. The signed integrated difference is paid uniformly in fine S

PRV/TSO and the fixed-R rational/Student score estimates pay the actual
state and source terms in DPT2 by C_R/h on the fixed-lag strip. PRV pays
the bare incoming Palm term by C/h. The entropy defect's endpoints and
integral E/h have the same budget by DST. DHC11 pays

    integral |Delta L_t|+integral |Delta L_v|<=C_R/h,     (DPT4)

after the stated actual and independent-clock averages. This uses the
actual cap K_h=1/h in the OLD-denominator response, whose amplitude is
delta=O(ell); the full auxiliary inverse Gram supplies 1/ell. Positive
future additions and pure attenuation have their separate mass-based
payments. No inverse moment of an empty finite clock is asserted.

Integrating DPT2 and retaining its endpoint traces proves

    |integral [PD(s,s+ell)-eta P0(s,s+ell)]ds|
                                                    <=C_R/h. (DPT5)

The constant is uniform in the positive spatial base scale S, and in
good lags 0<ell<=c h in the established weak chronology. DPT5 is the
absolute value of a SIGNED time integral. It is not an integral of
absolute current differences. In particular it improves DST's purely
static shear-face transfer by using the actual chronology and full Gram.
It does not assert the existence of a zero-lag current limit.

## DPT4. Why the critical coefficient is still one

In the same range of lags, DST gives

    integral FD=eta integral F0+O(1),
    integral PD=eta integral P0+O_R(1/h).             (DPT6)

Therefore a proposed Doob balance whose remaining expression is

    integral PD-(1/h)integral FD

becomes, using DPT6,

    eta [integral P0-(1/h)integral F0]+O_R(1/h).      (DPT7)

For ell=c h, eta=e^(-c) multiplies BOTH leading terms. Dividing by eta
leaves exactly coefficient one. For fixed h and ell tending to zero,
eta tends to one, with the same conclusion. A small eta obtained by
moving the terminal time many h away does not improve DPT7; dividing
the error then introduces eta^(-1).

The actual upper criterion still requires a signed bound for P0 (or an
equivalent same-pair fine face) that does not already contain F0/h with
coefficient one. Full-Gram inverse estimates pay the Gaussian part and
all the above DIFFERENCES, but leave this one physical Student current.
No thin R/S estimate has been used to pay it. Such an estimate diverges
at fixed R as S tends to zero and cannot be substituted into DPT5.
