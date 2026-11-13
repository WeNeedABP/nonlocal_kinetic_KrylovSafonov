# Local count tilts give pointwise Bellman fidelity at the critical source age

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: LCT. Version 1, frozen candidate; independent audit requested.
Scope: the SAME natural baseline, harmonic U, Bellman sequence V_n and
limit F. At kappa_l h bounded below, actual recent FIELD fidelity and
future-work potentials are pointwise O(alpha), uniformly in l,h.
No noisy-posterior refit estimate is inferred.

## LCT1. Exact inputs and parameters

Use the fields and full-tail actual additive channels of PCB v1,
baf9ee27beb960309a751597b31b319747d9d51a, and SAC v1,
8cb7aba2f85ab5f2476d59afb802e22eeabde1df. The underlying construction
is NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8 with its fixed
original-even control margin kappa_ctrl=lambda/8 and NLA v2
a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.

Let C_l(v,w)dw be the reserved ORIGINAL even channel, M_l its
whole-channel count, and N_l its retained natural constant-rate
additive subcount. Its properties are

    N_l<=M_l,
    intensity^g(M_l)<=C kappa_l,
    intensity^g(N_l)=kappa_l,
    C_l(v,w)dw<=c_ch nu(dw),

where c_ch is a fixed small structural fraction chosen in the
initial reservation. The physical law is unchanged by marking.
The companion branch, full tails and canonical drift remain.

Write A(t)=int_t^H a, Y=int a theta_tilde_j, and
d_j=C(alpha+e_j+e_theta). The SAME fields satisfy
0<=U<=V_n<=A and V_n->F locally uniformly. Controls begin after the
genuine first source birth S, which stays observed. Every estimate
below is on the aggregate normalized birth family, not a pointwise
assertion on a possibly small individual birth fiber.

The uniform controlled native reward estimate is

    E^control |Y-I|<=d_j.                                (LCT1)

It applies to tag-blind predictable controls in the native margin,
including the finite full-tail channel tilts below and a later
classical optimal feedback. Their realizations are explicit finite
interlacings plus NGB's fixed-cutoff feedback law.

## LCT2. Tilt only a past window, then turn it off

Fix an elapsed observation age c and t=S+c before the end of the
reward horizon. Let J be a time window of length at most h,
contained in [S,t] and deterministic given the observed S.
Let a_h=kappa_l h and choose a small fixed delta_0>0 such that

    delta_0 c_ch<=kappa_ctrl/2,
    gamma=1+delta_0/max(1,a_h).                           (LCT2)

Multiply the WHOLE reserved even channel by gamma on J and leave
the original row unchanged outside J. In original-even coefficient
notation the perturbation is (gamma-1)C_l/dnu, hence lies inside
the native margin. It has finite total intensity at each fixed l.

On the natural marked baseline its exact likelihood is

    Z=gamma^(M_l(J))
          exp[-(gamma-1)int_J ell_l^g(Z_s)ds],            (LCT3)

where ell_l^g<=C kappa_l. Its compensator exponent obeys

    0<=(gamma-1)int_J ell_l^g ds<=C delta_0.              (LCT4)

Thus

    gamma^(N_l(J))<=gamma^(M_l(J))<=C Z,                 (LCT5)

with a constant independent of l,h,c and j. The tilt ends no later
than t. In particular Z is F_t-measurable and the conditional future
law after t is the original baseline.

This is a bounded-compensator LOCAL tilt. It is not the full-horizon
factor gamma^(N_H) with cost exp(C kappa_l H).

## LCT3. The same value field after the local tilt

Under the law tilted only on J, the distribution through t is fixed.
For color zero, compare V_n(t,Z_t) with its optimal feedback reward
after t. Use that feedback for both colors, so the policy is tag-blind.
The past window tilt has already ended, and therefore does not overlap
the optimal control margin. Its nonnegative penalty gives

    E_tilt[1_(I=0)V_n(t,Z_t)]<=C d_j

by LCT1 applied to this one splice.

For color one, V_n>=U and the future after t is baseline, so

    E_tilt[1_(I=1)(A(t)-V_n(t,Z_t))]
      <=E_tilt[1_(I=1)(A(t)-U(t,Z_t))]<=C d_j.

Likewise the exact conditional future reward identity pays both
colors for U. Consequently

    E_Q gamma^(N_l(J))
       [|V_n(t,Z_t)-A(t)I|+|U(t,Z_t)-A(t)I|]
                                                   <=C d_j. (LCT6)

The field V_n is the original baseline value, not a value recomputed
on the tilted law. Only its distribution at t is tilted. The two
comparison policies are separately tag-blind; restricting their
expectations to one color does not make a control depend on I.

Local-uniform convergence and the integrable weight in LCT5 pass
LCT6 to the SAME F. No classical equation for F is used.

Since log gamma>=c/(1+a_h), for each fixed p>=1,

    (1+N_l(J)/(1+a_h))^p <=C_p gamma^(N_l(J)).

Therefore

    E_Q (1+N_l(J)/(1+kappa_l h))^p
          [|F(t,Z_t)-A(t)I|+|U(t,Z_t)-A(t)I|]
                                                   <=C_p d_j. (LCT7)

This remains uniform when kappa_l h tends to zero or infinity.
Normalization by kappa_l h itself is uniform only when that
quantity is bounded below.

## LCT4. Pointwise recent FIELD fidelity

The actual seeded recent weight is

    L_(l,h)(c)=exp(-c/h)
      +(kappa_l h)^(-1)
          sum_(S<R<=S+c)exp[-(S+c-R)/h].                 (LCT8)

Partition the past into windows

    J_m=(max(S,t-(m+1)h), max(S,t-mh)],  m>=0.

Empty windows contribute zero. Pathwise,

    L_(l,h)(c)
       <=1+(kappa_l h)^(-1)
                        sum_(m>=0)exp(-m)N_l(J_m).        (LCT9)

Apply LCT7 to each window and sum its geometric weights. This proves

    E_Q L_(l,h)(c)
       [|F(t,Z_t)-A(t)I|+|U(t,Z_t)-A(t)I|]
          <=C d_j[1+(kappa_l h)^(-1)].                  (LCT10)

More generally, convexity of a weighted sum and LCT7 give

    E_Q L_(l,h)(c)^p
       [|F(t,Z_t)-A(t)I|+|U(t,Z_t)-A(t)I|]
          <=C_p d_j[1+(kappa_l h)^(-p)].                (LCT11)

In particular, for every fixed c0>0,

    sup_(l,h: kappa_l h>=c0) sup_c
       E_Q L_(l,h)(c)|F(t,Z_t)-A(t)I|
                                            <=C_(c0)d_j. (LCT12)

Before reward, A(t)=1. Hence at the critical source age
h comparable to l^sigma, the pointwise recent near-bit error is
O(alpha), rather than the generic d_j/h estimate.

The fields are evaluated on the ACTUAL recent population with all
later physical jumps retained. The later source timestamp has not
been added to the observation. LCT12 is an aggregate pointwise-in-age
estimate, not a conditional bound on each original birth fiber.

## LCT5. Pointwise future-work potentials

The same argument also pays the baseline future-work potentials.
At each classical cutoff,

    V_n-U=E_Q,future int J_n.

Because V_n-U<=|V_n-AI|+|U-AI|, LCT6--12 apply to this potential.

The Hamiltonian lower bound and conditional Fatou give, at every
starting state of the actual fixed-j baseline,

    E_Q,future int_t^H int|D_gF|nu ds <=C[F(t,z)-U(t,z)].
                                                               (LCT13)

Indeed first restrict to a fixed physical annulus, use the classical
future-J_n identity and its vanishing epsilon_n error, then remove
the annulus. No limiting instantaneous J density is asserted.

The centered classical square, with G_n=V_n-AI and terminal zero,
similarly gives

    E_Q,future int_t^H Gamma_Q V_n ds
        <=2(V_n-U)+2|U-AI|.

Conditional Fatou yields the same bound for F. For the limiting
Doob--Meyer compensator K^F, terminal conditioning gives exactly

    E_Q[K^F_H-K^F_t | F_t]=F(t,Z_t)-U(t,Z_t).

Before reward, NKT's kinetic variation is bounded by future
K^F plus the absolute paired-generator integral. Thus its conditional
future total variation up to T1 is bounded by C(F-U).

Combining these bounds with LCT10 proves pointwise recent bounds
C d_j[1+(kappa_l h)^(-1)] for each of the corresponding conditional
future-work potentials. They are uniformly O(alpha) at the critical
age kappa_l h>=c0.

These are FUTURE potentials, not instantaneous densities of curvature,
jump energy, or kinetic variation. No uniform instantaneous-work
statement is deduced from them.

## LCT6. What the improvement does not imply

The generic BSC observation-prior comparison still has an h/tau
displacement error. At h comparable to tau this is not alpha-small.
LCT12 does not turn that comparison into a posterior refit estimate:
two noisy observations of the same nearly perfect physical bit can
have different posterior functions.

Likewise, LCT does not differentiate a moving l,h family. Such a
current must retain its scale/age parameter derivatives and SMD's
fresh-velocity dilation boundary. SFS's actual source-field substitution
(0ba6a62b797c85d86301aca4c83c732579cd61a1) and the entire negative
physical square remain available.

The new input is the pointwise same-field calibration and future-work
control at kappa_l h of order one, obtained from a short local tilt and
a later tag-blind optimal-control splice. The source-minus-square
communication gate remains unresolved.
