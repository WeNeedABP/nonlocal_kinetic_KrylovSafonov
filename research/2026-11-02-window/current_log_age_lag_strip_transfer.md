# A lag-strip transfer for the actual logarithmic-age Student current

Date: 2026-11-02. Author: /root/signed_current.
Status: auxiliary proof on the inherited actual-law/weak-chronology interface;
independent audit requested. This is a signed averaged DIFFERENCE of currents.
It is not the missing upper bound for the fine physical current.

## LSC1. Same law, different age cutoffs, one observation

Use the SAME original-history law, invariant accepted A-source, fresh B/REST
categories and actual full-clock conditioning of PRV, TSO and LAM. Use DPT's
independent auxiliary observation clock; no physical source or latent prior
reads that auxiliary clock. Keep its master upper-q cutoff fixed, with
finite first-q moment. Keep fixed R>0 and an arbitrary S>0 in the full-phase
Student observation A=diag(S^2 I,R^2 I).

Let 0<h<exp(-2), H=log(1/h), fix theta in (0,1), and put

    ell=h^theta, H_ell=log(1/ell)=theta H.

Assume h is small enough that ell<exp(-2). The actual physical logarithmic
age family is

    n_[a](s)=[log(1/a)]^(-1) int_a^1 n_b(s) db/b,

with exactly the common source weights of LAM1. The old weight remains G.
The terminal-Doob family uses the terminal weight Z_[h](t); the comparison
family uses the PHYSICAL current weight Z_[ell](s).

Let F_D,h(s,t), P_D,h(s,t) be the terminal-Doob entropy and its STUDENT
current. Let F_0,ell(s,t), P_0,ell(s,t) be the physical coarse-age entropy
and its STUDENT current. The latter still uses the same observation at
(s,t). Every derivative keeps A, h, ell and the clock cutoff fixed.

For a smooth time test chi supported on a buffered interval I, choose
w_ell(l)=ell^(-1)w(l/ell), where w is a fixed smooth nonnegative function
supported in (1,2) with integral one. Then

 | int_ell^(2ell) w_ell(l) int_I chi(s)
                   [P_D,h(s,s+l)-theta P_0,ell(s,s+l)] ds dl |
       <= C_(R,theta,I,chi,w)
                         [ell^(-1)+(h H^2)^(-1)].          (LSC1)

The constant is independent of the positive spatial scale S. All full
actual/auxiliary clock expectations are implicit. The expression is
the absolute value of the SIGNED doubly integrated current difference.
Neither pointwise current bounds nor an integral of absolute currents
are asserted.

## LSC2. The value defect is uniformly bounded on the whole lag strip

For any l in [ell,2ell], retain the common core

    U_l=(1/H) int_ell^1 exp(-l/a)n_a(s) da/a.

The physical past part of the terminal numerator and coarse numerator are

    P_(h,l)=U_l+b_young,l,
    theta n_[ell](s)=U_l+b_old,l.

Exactly as in LAM6, now with l/ell in [1,2],

    mass(b_young,l)+mass(b_old,l)<=C/H,
    b_young,l+b_old,l<=C m/(ell H).

LAM4 with epsilon=1/H therefore pays each entropy addition by C_theta.
The actual future remainder beta has 0<=beta<=a_* m, so DST's bounded
addition estimate pays it. The old Doob addition satisfies d<=C l m,
whose entropy defect is bounded by N log(1+C l). Finally attenuation by
the fixed factor theta has a mass-sized entropy defect. Hence

    E(s,t)=F_D,h(s,t)-theta F_0,ell(s,t),
    |E(s,s+l)|<=C_theta, l in [ell,2ell].           (LSC2)

This uses the bounded actual accepted source rate and old count weight
G>=1, with bounded old/recent masses. It is uniform in every common
observation and all retained clocks after their prescribed averaging.

No derivative of E is bounded merely from LSC2. We use it only after
a two-dimensional distributional integration by parts below.

## LSC3. Current-time chronology has no terminal mixed-death term

The current variable is s with t FIXED. Terminal-Doob weights are then
actual conditional martingales. The inherited finite-band weak proof gives

    partial_s F_D,h
       =P_D,h+C_D,h+L_v^D,h-B_Palm,h,             (LSC3)
    partial_s F_0,ell
       =P_0,ell+C_0,ell+L_v^0,ell+B_0,ell.       (LSC4)

C denotes actual predictable/postweighted state contributions. B_0,ell
denotes the physical coarse source/death and old-flag contribution.
L_v is the COMMON vertical Gaussian loss of the indicated fixed pair.
B_Palm,h is the separate actual incoming-prior Bregman.

There is no terminal derivative in LSC3--4. In particular the fine mixed
death at t is neither omitted from a terminal identity nor replaced by a
scalar rate; that derivative is not used here. At fixed h all mixture
weights have finite caps and smooth age kernels. Linearity of the
weight/compensator identities, positive age integration, and the square
bounds below permit the same finite-band and positive-blur passages as
FWC/PBC. No restriction to an arbitrary one-dimensional parameter trace
is needed: LSC1 is a genuine lag-strip integral.

Subtracting theta times LSC4 from LSC3 gives exactly

    P_D,h-theta P_0,ell
       =partial_s E-C_D,h+theta C_0,ell
          -(L_v^D,h-theta L_v^0,ell)
          +B_Palm,h+theta B_0,ell.               (LSC5)

The partial derivative on the right is at fixed terminal t.

## LSC4. Fine-family state and Palm payments use the kernel energy

The fine logarithmic age kernel is

    k_h(u)=[exp(-u)-exp(-u/h)]/(H u), u>0.

The ONE Hilbert-valued source-rate martingale used in PRV6 and LAM8 gives,
for every fixed lag l<=2ell,

    E sum_s |Delta R_s^(s+l)|^2
       <=C_I ||k_h 1_[0,l]||_2^2
       <=C_I/(h H^2).                             (LSC6)

This is a statement about the actual bounded compensator RATE. It does
not substitute a raw future birth count. PRV's exact B/REST
reclassification transfers it to the bare incoming Palm term, giving

    int_I B_Palm,h(s,s+l)ds<=C_I/(h H^2).          (LSC7)

The TSO REST/scheduled-state covariance proof uses the same square sum
against the finite physical second-mark moment. It therefore costs

    C_(R,I)/(sqrt(h) H).                          (LSC8)

At a CURRENT A birth, its contribution to the TERMINAL mixture has the
exact coefficient k_h(l), not k_h(0). Since l>=ell,

    k_h(l)<=1/(H ell).

The finite A state proof of TSO4 and its bounded future remainder thus give

    int_I |C_D,h(s,s+l)| ds
       <=C_(R,I)[1+1/(H ell)+1/(sqrt(h)H)].        (LSC9)

The purely physical predictable coarse state term has the ordinary
RCC bound C_(R,I); its receiving births are kept separately in B_0,ell.
These payments are uniform in l in the strip, observation width and
the finite-band approximations. The second-moment assumption is the
already stated bounded-mark/upper-q ACTUAL reduction, not a false
finite second moment of a full untruncated stable tail.

## LSC5. The exact coarse death is paid at its own coarse scale

Write r_0=n_[ell]/m after the common observation. The physical coarse
kernel has

    k_ell(0)=(ell^(-1)-1)/H_ell,
    D_[ell]=(1/H_ell) int_ell^1 n_a da/a^2.

Its exact weight contribution is

 B_0,ell
   =k_ell(0) int S_tr,obs log(1+r_0)
       -int D_[ell],obs log(1+r_0)
       +int S_all,obs[log(1+r_0)-r_0].            (LSC10)

The first source is the ACTUAL receiving source at current s. It is
not the projection of a terminal source. From the original caps and
bounded source mass,

    r_0<=k_ell(0),
    mass(D_[ell])<=a_* k_ell(0), mass(S_tr)<=a_*.

Also S_all,obs<=C_R m is the inherited finite-A rational-moderation
bound. Thus, using log(1+k_ell(0))<=C H_ell and
r_0-log(1+r_0)<=r_0,

    int_I |B_0,ell(s,s+l)|ds<=C_(R,I)(1+ell^(-1)). (LSC11)

The exact age-weighted death was used, not an average death rate. This
estimate would be much worse at the fine age h; it is applied only to
the physical coarse comparison in LSC4.

## LSC6. The vertical heat difference is already uniformly paid

Every positive population after the common full-phase Student observation
has |partial_v log density|<=C_R, independently of S; further common
Gaussian convolution preserves this. Therefore its common vertical psi
Fisher satisfies J_v<=C_R N. Along a common extra vertical Gaussian
addition, the same estimate persists. With the fixed master's finite
first-q moment, each vertical loss integrates to at most C_R N.

Both actual recent masses are uniformly bounded. Consequently

    int_I |L_v^D,h-theta L_v^0,ell| ds<=C_(R,I).   (LSC12)

This simple vertical payment suffices for LSC1. SMH's small-mass theorem
gives the stronger TWO-DIRECTION full-Gram comparison when a terminal
tilted heat face is also required, but no such face occurs in LSC5.
No Gaussian heat loss is counted twice.

## LSC7. Both strip faces are retained

In coordinates (s,l) with t=s+l,

    partial_s|t E = partial_s|l E - partial_l E.

Hence, distributionally,

 int chi(s)w_ell(l) partial_s|t E(s,s+l) ds dl
   =-int chi'(s)w_ell(l)E(s,s+l)ds dl
      +int chi(s)w_ell'(l)E(s,s+l)ds dl.          (LSC13)

LSC2 bounds this by

    C_theta[||chi'||_1+C_w ell^(-1)||chi||_1].     (LSC14)

The second term is the actual lag-face cost. It is not discarded.
For sharp strip indicators it would be the difference of the two lag
faces; smooth tests avoid asserting unsupported pointwise traces.

Insert LSC7, LSC9, LSC11, LSC12 and LSC14 into LSC5. Since H>=2 and

    1/(sqrt(h)H)<=1+1/(hH^2),

their sum proves LSC1. For fixed theta<1 and h tending to zero,
ell^(-1)=h^(-theta)=o(1/(hH^2)), so the leading transfer budget is the
actual Palm energy scale 1/(h log^2(1/h)).

## What remains unresolved

LSC1 relates the TERMINAL fine-age current to theta times the PHYSICAL
coarse-age current, at one and the same fine spatial observation and
on a positive lag strip. It does not compare the fine physical age-h
current with that terminal current for free. That further comparison
would reintroduce the fine physical weighted death and the entropy
of the omitted young population.

Thus LSC1 is not F_[h]<=theta F_[h^theta]+C, does not prove FSC7, and
does not turn theta into a strict coefficient in the original same-age
entropy balance. It is a concrete chronology-compatible transfer that
retains the smaller Hilbert source-energy scale. Any closing recursion
must still connect this transfer to a fine physical face without paying
that same unknown face with coefficient one.

Exact supporting files inspected under research/2026-11-01-window/:
- stable_diagnostic_log_age_mixture_renormalization.md (LAM1--8);
- lower_activity_palm_reclassification_verification.md (PRV1--6);
- stable_diagnostic_terminal_state_operator_energy.md (TSO1--8);
- stable_diagnostic_doob_physical_current_transfer.md (DPT1--4);
- stable_diagnostic_physical_weight_two_time.md (PWT3--5);
- stable_diagnostic_full_phase_student_current_criterion.md (FSC1--7).

