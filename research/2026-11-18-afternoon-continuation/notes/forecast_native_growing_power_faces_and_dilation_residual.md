# Growing power hinges on the original folded law: native faces, true exits, and one dilation residual

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FGH30**, version 1.
Status: proposed complete native specialization and conditional reduction.
Independent audit requested. The signed dilation-reserve criterion in
section 7 is NOT proved, so this note does not resolve the target.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.
Written directly to a GitHub blob while the execution filesystem is unavailable.

## 1. Exact native source and the correct scalar label

Use the SAME classical folded CPB/RHI law, initial bit, true box exit and
first-own-gray stop as RHI28. The row is never refitted to an output or
prospective horizon. Let

    A_a(t,z)=L_a(W_j(t,z))
       =delta^(-1)dist(W_j(t,z),[a,a+1-delta]),
    a in [-eta,delta+eta].                            (FGH1)

RHI28 supplies, in its actual jump/Tanaka sense,

    b_a:=(T+L_c)A_a >= R_a-e_j/delta,                 (FGH2)

where R_a>=0. On a strict tail sender one may take

    R_a=delta^(-1)[(lambda/4) A_W
                         +(lambda/8) integral R_w nu], (FGH3)

and on a strict central sender one may take R_a=0, keeping the complete
nonnegative incoming loss. Here e_j=h_j+O_H(alpha^2). All marks and raw
receiving values are retained.

This is the appropriate input for FNH30. The raw W_j itself need not be a
near-martingale under the folded row, and no such premise is inserted.
Apply the scalar power/Fenchel identity to the NONNEGATIVE ACTUAL LABEL
A_a, not to a fictitious raw-label martingale.

For q>2 define

    ell_(a,q)=c_q A_a^q,       c_q=2^(q-1).             (FGH4)

The factor c_q normalizes the balanced two-bit cost. For every current
output decision a_y, the exact receiver inequality is

    r A_a'^q-A_a^q-q A_a^(q-1)(A_a'-A_a)
            >=(q-1)A_a^q[1-r^(-1/(q-1))].           (FGH5)

It is the ordinary conjugate identity for x -> x^q on x>=0. In particular
the true RHI drift (FGH2) can be multiplied by q A_a^(q-1)>=0.

The RHI reserve in FGH3 is not spent by FGH5. The latter uses the additional
convexity of the POWER of A_a. Both contributions are kept separately below.

## 2. High raw overshoot moments from the actual stable tail

AHB's pointwise two-anchor bound on a fixed strip is

    O_* <=C alpha(1+log R_*) R_*^alpha,              (FGH6)

where O_* is the maximal raw distance from [0,1], and the SAME actual
upper-bounded-row path has E R_*^beta<=C for a fixed
0<beta<min(1,sigma). At the classical prelimit one also retains the
approximation and true-box errors from CPB.

For every real k>=1 with k alpha<=beta/2,

    limsup_(j->infinity) E O_*^k <=(C_beta alpha k)^k. (FGH7)

Indeed, with y=log R_*>=0, the elementary bound

    (1+y)^k exp(-beta y/2) <=(C_beta k)^k

and k alpha<=beta/2 give
(1+log R_*)^k R_*^(k alpha)<=(C_beta k)^k R_*^beta.
Insert this in FGH6 and use the actual maximal moment.

At fixed alpha and k, the original true-box contribution is at most a
constant times R_j^(k alpha-beta), and the approximation error tends to zero.
Thus FGH7 is obtained in the required order j->infinity at FIXED alpha,k.
It does not multiply an uncontrolled global W_j derivative by h_j.

## 3. A concrete growing-power schedule and its moment cost

Put L=log(1/alpha), and fix positive structural constants c,D. Set

    q=q_alpha=max(3,c log L),
    delta=D alpha log L,
    eta=C_M alpha log L,                             (FGH8)

where M is a later fixed phase-localization exponent and C_M is the AHB/RHI
range constant on R_kin<=L^M. RHI's smallness condition on delta+2eta holds
for small alpha, for every fixed M,D.

Set

    Z_*=1+eta/delta+O_*/delta.

RHI's raw bound A_a<=Z_* and FGH7 imply, for every fixed multiplier k0>=1,

    limsup_j E Z_*^(k0 q) <= L^(C_(k0,c,D,M)),        (FGH9)

because k0 q alpha tends to zero and
(k0 q alpha)/delta is a fixed constant of order k0 c/D.
The normalization c_q=2^(q-1) is another fixed power of L.

If the range constant C_M grows at most linearly in M, as follows directly
from the displayed logarithmic AHB envelope on R<=L^M, the exponent in
FGH9 grows at most C c log(2+M), with the other parameters fixed. This
logarithmic dependence is useful for choosing M below.

These are genuine high moments of the original raw labels. They are not
deduced from EQT28's quadratic continuation.

## 4. Coarse face and true source/receiver payment survive

### Coarse face

At the compact original initial law,
E|W_j(0,Z0)-I|<=C alpha+o_j(1). Choose a fixed M0 large enough that each
original color retains a fixed positive submass with
|W_j-I|<=M0 alpha. Those submasses are not initially killed for small alpha,
since the own-stop threshold 2(delta+eta) is much larger than M0 alpha.

On a fixed compact output set, any observation kernel converging uniformly
on compact sets to a positive coarse kernel assigns both submasses a
positive density bounded below. Every decision interval of length
1-delta then leaves a total gap at least delta-2M0 alpha between the two
groups. Minimizing the two q-th powers and multiplying by 2^(q-1) gives

    B_q(0,y) >=c0 [1-2M0 alpha/delta]^q >=c1>0        (FGH10)

on that output set, for small alpha. Here c1 may depend on c/D but is
independent of alpha. A fixed positive reference and any fixed 0<p<1
therefore give a positive coarse outer-power face.

This argument does not assert that an L1 label perturbation remains uniformly
Lipschitz after taking a growing power; it instead retains actual good
submasses and the exact q alpha/delta ratio.

### Native source

Using FGH2 in FGH5, the negative same-output source for the powered loss is

    c_q q A_a^(q-1) e_j/delta.                       (FGH11)

For output padding epsilon_pad=L^(-B_pad), the first-variation multiplier
is at most p epsilon_pad^(p-1). Integrating the normalized observation,
then using FGH9, gives after j->infinity

    total source debit <=alpha L^C ->0.              (FGH12)

The constant C includes the declared normalization, q factor and padding.
The h_j contribution vanishes first at fixed alpha. A fixed additional
polynomial power of L, including a fine-clock maximum, does not change
FGH12.

### True receiving secants

All powered losses are exactly zero on RHI's common middle interval.
A continuous first-gray receiver and every jump receiver there therefore
have LITERAL zero debit, also under output padding.

Outside that interval an actual first-own-gray receiver must be an opposite
endpoint overshoot. RHI's actual clipped jump bracket and initial fidelity
bound its probability by C alpha+o_j(1). There is at most one such receiver
per path. By Cauchy--Schwarz and FGH9,

    limsup_j E[c_q Z_*^q; opposite receiver]
                    <=c_q (E Z_*^(2q))^(1/2)
                                      P(opposite)^(1/2)
                    <=sqrt(alpha) L^C.              (FGH13)

The padded finite-removal secant is at most
p epsilon_pad^(p-1) times this ACTUAL receiving loss. Hence its total is
sqrt(alpha) L^C->0. This is linear in the one true receiving measure; no
sum of fractional powers of cohort masses is used.

At fixed alpha,q, the true box receiver term is bounded by a fixed multiple
of delta^(-q) M_j^q R_j^(-beta), which tends to zero when q alpha<beta.
The actual overshoot is retained. A simultaneous gray/box exit is counted
only once.

## 5. Fine face for the fast-plus-polynomial observation

Use FNH30's normalized mixture in n=2d dimensions:

    k_epsilon=(g+epsilon_mix j)/(1+epsilon_mix),
    g=C_a exp[-(1+|z|^2)^(a/2)],
    j=C_m(1+|z|^2)^(-m),
    0<a<min(1,sigma), m>n/2,
    epsilon_mix=L^(-B_mix).                          (FGH14)

Use the prospective-horizon chart and kinetic scales of FNH30, and choose

    r_f=L^(-sigma K),       K>D+1.                   (FGH15)

For the STATIC fine face restrict the latent phase to R_kin<=L^M and the
normalized observation noise to |N|<=L^(K-D-1). The actual kinetic distance
between any two good latent inputs at a common output is then at most a
structural multiple of L^(-D-1). The sharp modulus therefore places their
raw values in an interval of length at most 1-delta, for small alpha.
RHI's expanded decision range supplies an admissible interval containing
them all. The optimal powered loss vanishes on every such good input.

On bad inputs use the actual bound ell_(a,q)<=c_q Z_*^q. Hölder with FGH9
and P(R_kin>L^M)<=C L^(-M beta) gives a bad-phase contribution at most

    L^(C_M') L^(-M beta/2),                           (FGH16)

where C_M'=O(c log(2+M)) with other parameters fixed.
The observation noise is independent of the original latent state. Its bad
event factors against the actual q-th loss moment. Its probability is at most

    C exp[-c L^(a(K-D-1))]
       +C L^(-B_mix) L^(-(2m-n)(K-D-1)).             (FGH17)

Thus the integrated fine risk is bounded by the sum of FGH16 and FGH17
times a declared fixed power L^C. There is no baseline O(1/log L) error.

For the outer power and fixed reference,

    integral rho^(1-p) B_q^p <=(integral B_q)^p,      (FGH18)

and output padding contributes at most L^(-p B_pad).
For any desired FIXED fine exponent B_*, first choose M large enough to
make FGH16 at most L^(-B_*), then B_mix and B_pad sufficiently large.
The exponential term in FGH17 is smaller than every fixed inverse power
of L. The true-box error is removed first at fixed alpha,q and floor.

The constants in the physical mark estimate need one refinement to make
this parameter order harmless; it is proved next.

## 6. The asymptotic mark constant need not grow with B_mix/c

FNH30's direct uniform bound allows a constant proportional to
exp(B_mix/c). That rough dependence is unnecessary for this fixed-ratio,
alpha->0 schedule.

For ANY fixed positive c and B_mix, q=c log L and
epsilon_mix=L^(-B_mix), there is a threshold L0(c,B_mix) such that

    (q-1)L_crow(G^(-1/(q-1)))/G^(-1/(q-1))
                              <=C_* Lambda/r         (FGH19)

for L>=L0. The constant C_* depends on d,sigma,a,m and the fixed kernel
normalizations, but not on c or B_mix. The threshold may depend very badly
on their ratio. This is sufficient because all these constants are fixed
before alpha tends to zero.

Proof: let l_+(z,h) be the positive log shift ratio. The mixture bounds are

    l_+<=C|h|^a,
    l_+<=B_mix log L+C+2m log(1+|h|).                 (FGH20)

On a fixed annulus |h|<=R, expand exp(l/(q-1)); uniformly in the center z,
the paired expression times q-1 is its paired logarithmic increment plus
an error tending to zero. The paired logarithmic increment is bounded by
C|h|^2 for |h|<=1 and by C|h|^a otherwise, using the uniform first/second
logarithmic derivative and shift bounds. Its full stable integral is
bounded by a structural constant.

For |h|>R, FNH30's estimate gives, once q is large,

    positive integrand
       <=C exp(2B_mix/c+C) |h|^(a+(sigma-a)/2).       (FGH21)

Its stable integral on |h|>R is at most
C exp(2B_mix/c+C) R^(-(sigma-a)/2).
Choose R depending on B_mix/c so this is at most one, then choose L so
large that the fixed-annulus expansion error is at most one. This proves
FGH19 uniformly over the center and over every original bounded even row.
No limit of the actual law or decision is used in this estimate.

Consequently one may set gamma=p C_* Lambda, choose a target fine exponent
B_*>sigma K gamma/p, and then make the independent choices in section 5.
All source and receiving terms remain a positive power of alpha times
fixed powers of L; multiplying them by r_f^(-gamma) still makes them vanish.
A restriction gamma<1 is not needed for that crude maximum-weight payment
with this polynomial-log fine floor.

## 7. One exact signed native dilation-reserve criterion remains

The following is a precise conditional closure, not a proved estimate.

At fixed alpha, one prospective horizon T and its remaining age r=T-t,
write A=A_(a_y)(W_j), G=G_r(y-Xi_t), and let beta_y be the actual padded
outer-power first variation. Define the NONNEGATIVE power Fenchel remainder

    F_q(ratio,A,A')
      =ratio A'^q-A^q-q A^(q-1)(A'-A)
                       -(q-1)A^q[1-ratio^(-1/(q-1))]. (FGH22)

For each true mark, ratio=G'/G. The actual retained reserve is

    Res_j^T(t)
      =integral beta_y c_q integral mu_t(dz) {
          G q A^(q-1) R_(a_y)(t,z)
          +integral G F_q(G'/G,A,A') crow(t,z,w)nu(dw)
        }dy >=0.                                    (FGH23)

The actual auxiliary dilation term, with its real sign, is

    Dil_j^T(t)
      =integral beta_y c_q integral
                         A^q partial_r G_r(y-Xi_t) mu_t(dz)dy. (FGH24)

The output decision is held fixed in each displayed source/mark derivative.
There is no refitted prior or receiving field. All the reserve in FGH23 is
retained exactly once.

The complete original-law current and FGH19 give

    dE_j^T >=-(gamma/r)E_j^T dt
                 +[Res_j^T-Dil_j^T]dt-dS_j^T-dD_j^T. (FGH25)

The kernel normalization, raw power normalization, both true source/receiving
terms and the time faces are all present.

A sufficient remaining hypothesis is

    liminf_(j->infinity) integral_(T1)^(T2)
       integral_0^(T-r_f) (T-t)^(-gamma)
                [Res_j^T(t)-Dil_j^T(t)] dt dT
                                              >=-o_(alpha)(1). (FGH26)

The same original folded law, same stop and same true receiving measure are
used for every horizon T in one fixed [T1,T2]. All envelope floors, finite
annuli and fixed-alpha regularizations have their legal limits before the
j limit, and only then alpha tends to zero.

If FGH26 holds, multiply FGH25 by r^(-gamma), retain BOTH time endpoints,
and integrate over T. Section 4 gives a positive coarse face; sections 5--6
make the weighted fine face vanish; FGH12--13 and true box payment remove
all adverse source/receiving terms. This is a contradiction to the original
sharp-failure setup, and would prove the target through that reduction.

FGH26 is unproved. In particular, the ordinary unconditional bound on the
kernel's dilation current is false for arbitrary minimized fast-kernel
priors. The condition here is deliberately on the ACTUAL native joint
reserve and dilation, not on a fixed-prior Fisher surrogate.

## 8. Verified inputs and exact scope

The complete sources read at use points were:

- FNH30 v1, blob dea844896c405a7027642b6d49dd67c5190eb1f7.
- RHI28 v1, blob 7b8cb6108da54d0dbe763823c233e2c02f381f58,
  research/2026-11-17-evening-continuation/notes/receiving_raw_expanded_hinge_native_drift_and_true_exits.md.
- Its independent audit, blob d8097c88e0ec4f3275ecc2d448f3566360e0f30e,
  research/2026-11-17-evening-continuation/audits/material_audit_raw_expanded_hinge_native_faces_and_exits.md.
- AHB, blob 1f03dfed40ed048469ae409ca9921d6bc36be82c,
  research/2026-10-30-window/current_ancient_horizon_curvature_budget.md.
- CPB v2, blob 9c264371414cff9e6206dfe9c9abb6c36147c00d,
  fetched by exact blob; its full classical prelimit, true exit and
  fixed-alpha source interfaces were read.

The new content is the application of power Fenchel to RHI's actual linear
hinge label, the legal growing-power native moment/coarse/fine/true-exit
calibration, the asymptotically ratio-independent mark constant, and the
explicit single native residual criterion FGH26. The original mathematical
problem and every quantifier remain unchanged.
