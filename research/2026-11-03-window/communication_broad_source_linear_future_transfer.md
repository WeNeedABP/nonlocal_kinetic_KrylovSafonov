# Linear whole-future transfer for the fixed broad channel

Date: 2026-11-03. Author: /root/communication.
The independent-count improvement was supplied and reconstructed by
/root/intrinsic_pairing while auditing BRC.
Status: sharpened auxiliary corollary; BRC remains frozen unchanged.

Use exactly BRC's disjoint fixed broad and N-dependent tiny original
channels, its original physical law P, the tiny success event E_N, and
the HGT hybrid indicator. Write

    c_N=P(E_N),       delta_N=1-c_N,
    R_N=1_(E_N)/c_N,       lambda_B=rate of the broad channel.

The vector of marked broad/tiny processes is a Poisson random measure
on disjoint channel types, with deterministic intensity and no common
events. In particular the original broad count N_B(J) is independent
of E_N. This is true although the physical future responds to all
marks and may depend strongly on both channels.

BRC's total-variation test first removes the bounded measurable future
test by its supremum. At that point the remaining first expectation
factors exactly:

    E_P[N_B(J)|R_N-1|]
       =E_P N_B(J) E_P|R_N-1|
       =2lambda_B|J| delta_N.                         (LBF1)

There is no conditioning of the physical future in this factorization.
It concerns only the deterministic-rate disjoint marked counts after
the arbitrary future test has already been bounded.

The missing hybrid contribution remains the exact predictable broad
compensation cost lambda_B tau_m. Therefore BRC4 improves to

    ||beta_N-beta_P||_var
       <=2lambda_B|J| delta_N+lambda_B tau_m.           (LBF2)

Here beta_N and beta_P are finite positive measures on the SAME actual
source-record space, retaining source time, PRE/POST phases, immutable
label, the genuine death record if desired, and the ENTIRE original
physical trajectory. Thus LBF2 controls arbitrary fixed measurable
functions of the actual original future. It is stronger than the
safe square-root bound in the frozen BRC.

The pure vertical hinge maps each source record to a coefficient of
mass at most B^2/2 and a complete marked boundary of variation at most
2B. Consequently their differences before a chart push satisfy

    ||V_N-V_P||_var
       <=(B^2/2)[2lambda_B|J|delta_N+lambda_B tau_m],
    ||D_N-D_P||_var
       <=2B[2lambda_B|J|delta_N+lambda_B tau_m].         (LBF3)

The per-mark w delta_u boundary is retained. After the actual HGT base
push, add only the separately proved uniform map displacement times
the bounded source/current mass when testing uniformly Lipschitz base
and threshold functions. A test may still be arbitrary bounded
measurable in the future record.

No Markov property is needed for LBF1--3. BRC's conditional conclusion
that a common POSTphase component extends through a COMMON future
kernel still uses its separately stated actual Markov-family premise.

This improvement does not alter BRC's geometric limitation: a positive
broad vertical coefficient is not a mass-additive positive normal
subcurrent of a mixed current, and it does not create positive original
time-position overlap.

Frozen BRC source:
communication_fixed_broad_source_hybrid_component.md,
cc600e45c342a75c06c1314c8650d6048aba6cec.
