# Independent audit of killed spatial overlap without an exit floor

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Source: `killed_spatial_overlap_no_exit_floor_20261026b.md`,
Git blob c937a878cb7ceef143912ca2051fdbb31e0b7aef.
Verdict: NO_GAP_FOUND for KSO1--KSO3 in the displayed SCI/stopped-record scope.
This is a written mathematical review, not formal verification.

I read the complete KSO source and its stated SPE source at
42e8cdb0b4034dbeb510aa53923073a3a79aae5b, together with the parent's SPE
reconstruction. This review checks the corollary independently; it does
not represent a fresh independent audit of every construction in SCI/SPE.
The variance/fiber/overlap algebra is correctly credited to existing
RV3/RV6 and is not new to KSO. The improvement comes from SPE's retained
exit-record interface and its absence of an exit-probability error.

With equiprobable distinct initial labels, R(0)=1/2 and
R(0)-R(r)=E[eta_r(1-eta_r)] on the FULL live-plus-absorbed observation.
Discarding its nonnegative absorbed part gives the stated live deficit.
Disintegration of the live subprobability p over its spatial marginal
nu yields

    D_live + int Var_pi(eta)dnu = int beta(1-beta)dnu.

The branch laws are conditioned on the INITIAL label, not on survival.
Accordingly dmu_1=2 beta dnu and dmu_0=2(1-beta)dnu. Their common mass is
2 int min(beta,1-beta)dnu. The pointwise inequality
min(b,1-b)<=2b(1-b) proves the factor four in KSO2.1. It is valid also
when either branch has lost mass, because no survival normalization enters.

For the uniform probability H on B_R, direct expansion gives

    int pi(dv)H(dv')|eta(v')-eta(v)|^2
      =Var_pi(eta)+Var_H(eta)+(mean_pi eta-mean_H eta)^2.

The full SCI lower bound between two live velocities is
lambda(2R)^(-d-sigma), so the displayed C_R equals precisely the
inverse of that lower bound times |B_R|. SPE's positive-fiber receiving
representative is essential here and is explicitly cited. The pure
deleted-jump cutoff would not justify this step without its hole error;
KSO uses the full SCI kernel and does not make that substitution.

Finally D_r<=delta for every r and integral E_r dr<=delta imply
integral O_r dr<=4(T+C_R)delta. If the branch measures include the initial
factor 1/2, their common mass and the constant both halve, as stated.
No exit tail, outside-velocity tail, invariant weight, prior density
bound, or changed hidden-label kernel has entered the proof.

The remaining lower-overlap premise is genuinely separate. High
survival probability or weak proximity cannot supply it. The source
correctly states that an eventual lower overlap must concern the SAME
original killed laws, and that the subsequent oscillation/scaling bridge
is still required for the exact target.
