# RLE36 — Common actual receivers give finite logarithmic spatial energy

21 November 2026. Author: /root/height_particles.
The integrable-tail observation was proposed by /root.
**Conditional auxiliary geometric consequence of BRR36; audit requested.**
The unrestricted target remains open.

This note keeps the actual full receiving source. A finite mean of an own
phase height alone would only control phase separation, and would not
give the spatial statement below. The same fresh receiving velocity for
the two colors is the essential additional step.

## 1. Exact assumptions and the all-mark birth carrier

Take two immutable-color actual HSP particle laws on a common buffered
interval I=[s,t]. Fix a spatial compact K on which the native comparison
below is legal, with a buffered receiving velocity compact U. Use the
sender-locally-restricted BRR36 selected physical channel

    1_(X_- in K) j(V_-) w_R(H_-) rho(u)du,
    w_R(h)=R^2/(R+h)^2,

with the SAME receiving probability density rho supported in U for both
colors. All xi_i below are these restricted sender measures and are
supported in K. The restriction can be omitted only if the native
comparison is supplied globally. This sender cutoff decreases every
BRR mass and height upper bound; BRR's global rate lower bound is not
used here.
Record ALL selected jumps, retaining their actual post-jump H, color and
physical time. Write the resulting expected birth measures as

    beta_i(dr,dx,du,dh)
       =dr xi_i(r,dx) rho(u)du kappa_i(r,x,u,dh),       i=0,1. (R1)

Here kappa_i is the disintegration of the ACTUAL post-jump auxiliary height.
The probability kernel is defined on the corresponding product base.
It need not be a deterministic original field and no pre-relaxation
height mark is identified.

The all-mark source has

    m_i(r):=xi_i(r,R^d)<=c0,
    Q_i:=int h beta_i(dr,dx,du,dh)<infinity.             (R2)

BRR gives Q_i<=6R+(6A+2R c0)|I| for probability parents.
The restriction to all marks is intentional: their source factor is
exactly the predictable rate a_R(r)=1_(X_r in K)j(V_r)w_R(H_r), without a
no-earlier-mark indicator. Their total expected multiplicity is finite,
and BRR pays their sum with its ONE actual concavity reservoir.

Assume the genuine native all-time trace

    H_i^native(r,x,u)<=C_* h                           (R3)

at these actual recorded receivers, and the native quantitative separation

    log_+(1/d_kin(z_0,z_1))
        <=C_1[1+H_0^native(r,z_0)+H_1^native(r,z_1)]    (R4)

whenever both displayed heights are finite in the declared legal region.
This is the same-time logarithmic native separation reconstructed in
HGR35 (809ad71fadd6f63fecc7e025d53e942746e2c86e) from the unit-sharp
modulus, with EHT/HSP's genuine trace required on the current carrier.
No arbitrary lsc pair is assigned R3--R4.

For equal velocities u in the fixed receiving compact, retain the native
metric comparison

    d_kin((x_0,u),(x_1,u))
                      <=C_K |x_0-x_1|^(1/(1+sigma))      (R5)

on the spatial compact under consideration. A global version may be used
only if the native metric/barrier statement is globally supplied.

## 2. Couple the receiving velocity, not the descendant laws

At each physical time r, couple the two birth measures by the COMMON u:

    Pi_r(dx_0,dh_0,dx_1,dh_1,du)
       =xi_0(r,dx_0)xi_1(r,dx_1)rho(u)du
                     kappa_0(r,x_0,u,dh_0)
                     kappa_1(r,x_1,u,dh_1).            (R6)

This is a measure coupling of two genuine first-generation receiver marks.
It does not change either physical law, does not synchronize actual jumps,
and does not claim that their later velocities remain common.

The height costs have the exact marginals

    int h_0 dPi_r=m_1(r) int h beta_0(r,dx,du,dh),
    int h_1 dPi_r=m_0(r) int h beta_1(r,dx,du,dh).        (R7)

The product source structure in R1 justifies these equalities despite an
arbitrary correlation of receiver height with u. No independent-height
assumption is made.

Combining R3--R5 at the same u gives

    log_+(r_*/|x_0-x_1|)<=C_K(1+h_0+h_1)               (R8)

for a fixed sufficiently small r_*>0. At x_0=x_1 the left side is
infinite; the native finite-domain separation rules out that event on
the common receiver coupling.

Integrate R8 against R6 and then in the SAME physical time. R2 and R7 yield

    int_I int int log_+(r_*/|x_0-x_1|)
                       xi_0(r,dx_0)xi_1(r,dx_1)dr
        <=C_K[c0^2 |I|+c0(Q_0+Q_1)]<infinity.          (R9)

This is a spatial logarithmic energy of actual SENDER position measures.
It follows only because their genuine RECEIVER heights were paid while
the common velocity factor remained unweighted.

## 3. The exact scale summability consequence

Define the synchronized spatial near-pair mass

    C(e)=int_I int int 1_(|x_0-x_1|<e)
                       xi_0(r,dx_0)xi_1(r,dx_1)dr.

Tonelli's theorem gives exactly

    int_0^(r_*) C(e) de/e
       =int_I int int log_+(r_*/|x_0-x_1|)
                              xi_0 xi_1 dr<infinity.  (R10)

In particular its small-scale tail tends to zero. For any fixed b>1,
the decreasing near-pair masses also satisfy

    sum_(n>=1) C(r_* b^(-n))<infinity.                  (R11)

Using only a crude weak-L1 bound at each height level would lose this
summability. The finite ACTUAL receiving first moment from BRR supplies
it directly.

Statements R9--R11 are integrated in physical time. They do not assign
a finite receiving height to every velocity at an exceptional spatial
crossing time, and no time-erasure is performed.

## 4. A pathwise logarithmic clock, without E sup H

Consider independent realizations of the two parent laws. On a compact
interior interval the physical paths are cadlag, and HSP's actual
maximal-height conclusion gives sup_I H_i<infinity almost surely.
Thus both sup_I |V_i| and sup_I H_i are finite almost surely. First
restrict to the fixed path event E_i that the sender position stays
in K and every required native phase comparison remains legal. Define
the terminal path weight

    omega_i = 1_(E_i)c0 <sup_I |V_i|>^(-m)
                       R^2/(R+sup_I H_i)^2.             (R12)

It is positive on E_i and at most the predictable source rate a_R(r)
at every ordinary time.
No expectation of either supremum is assumed. For
bar_rho_i(r,dx)=E[omega_i delta_(X_i(r))(dx)],

    bar_rho_i(r,.)<=xi_i(r,.)                          (R13)

as positive measures at almost every r. Consequently R9 and independence
give

    E[omega_0 omega_1 int_I
                   log_+(r_*/|X_0(r)-X_1(r)|)dr]<infinity. (R14)

Since the two terminal weights are strictly positive on E_0 times E_1,
the logarithmic spatial clock is finite for almost every independent
pair of parent paths on that event:

    int_I log_+(r_*/|X_0(r)-X_1(r)|)dr<infinity
                       a.s. on E_0 times E_1.          (R15)

The weight is only used in this integrability proof. It is not declared
to preserve physical martingale characteristics after reweighting.
The original-law jump statement remains on the original law.

For locally supplied native geometry, apply the argument on the event
that both phase paths stay in a fixed legal compact and use a sending
cutoff equal to one there. The corresponding weight is zero off that
event and positive on it. Exhaust the compacts afterward. This yields
the local almost-sure version, with its real geometry constants, rather
than a fabricated global bound.

## 5. Why this does not yet exclude a crossing

A transverse deterministic crossing X_0(r)-X_1(r)=r-r_0 has

    int_(r_0-epsilon)^(r_0+epsilon)
                 log_+(1/|r-r_0|)dr<infinity.

Thus R15 permits transverse position crossings. It is not PCC's
self-density clock or a uniform Gaussian collision-density clock.
It also does not provide a bounded maximal inverse distance: the
logarithm may be infinite at an isolated crossing and still integrable.

The PHI35 diagnostic
(original_pathwise_extended_height_and_crossing_trace.md,
97372d912895a23e8bc7b2695c1300508501670c) already warns that lsc
finite own heights, logarithmic phase separation and ordinary-time
integrated curvature do not give an exceptional crossing trace.
The present additional result is the ACTUAL common-receiver spatial
energy R9 and its original-law consequence R15; no contradiction with
that diagnostic is claimed.

## 6. Next precise obligation

A communication argument may now use the exact Dini tail R10 on the
same original source carriers, rather than replacing every height tail
by C/M. It must still show that its remaining signed transport or
crossing trace is controlled by this logarithmic energy. A factor
1/e, a collision-density trace, a self-energy, or an unbounded
height-selected conditioning cannot be discarded. Establishing such a
trace estimate would be a genuinely new step; this note does not assume it.

