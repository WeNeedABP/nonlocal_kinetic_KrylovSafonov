# A clock-compatible positive-fold correction with true kills

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **TCB28**, version 1.
Status: exact auxiliary scalar ledger. It supplies a legitimate extra
native reserve, not a bound on the remaining hinge/Gaussian cross term.

## 1. The timed deterministic barrier

Use DFB28 v2 on a fixed physical strip [0,H]. Its actual deterministic
barrier is

    B_(alpha,j)(t,z)=B_alpha(z)+delta_j
       +2M_j[chi(v/R_j)+chi(x/R_j)]
       +D_(alpha,j)(H-t),
    D_(alpha,j)=C_H alpha+C_cut M_j R_j^(-sigma).

The constants dominate the complete upper generator of the preceding
time-independent terms. Therefore the new time derivative -D cancels
that upper bound, its spatially constant addition has zero jump
generator, and before the true box exit

    (T+L_q)B_(alpha,j)<=0.

The addition is nonnegative throughout the fixed strip. Consequently

    Htilde_j=min(W_j,1-W_j)+B_(alpha,j)>=alpha

at every actual phase, including every true overshoot. Its first
moment is O_H(alpha)+o_j(1). The actual folded row is unchanged, and
DFB's exact native inequality is

    (T+L_q)Htilde_j
        <=-(lambda/4)A_W-(lambda/4)int R_w nu
                              +h_j+eta_alpha(t),
    eta_alpha=O_H(alpha^2).                            (TCB1)

The cutoff correction has no remaining positive generator source.
Its initial and true receiving moment errors still vanish at fixed
alpha in the original classical order.

## 2. Kill the same positive height on the same actual population

Take the original RHI/HGC alive population, killed at the ONE initial-bit
own-gray stop and true box exit, independently of the Gaussian horizon.
Set

    h_j(t)=E[1_(t<tau) Htilde_j(t,Z_t)].                (TCB2)

Here h_j is a scalar expectation, distinct from the classical equation
residual denoted h_j in inherited notes; below call that residual
`err_class,j` to avoid confusion. Positivity gives h_j>=0 and
h_j<=C_H alpha+o_j(1).

Let A_j(dt)=E[1_alive A_W(t,Z_t)]dt, and let K_H,j be the ACTUAL true
receiving measure weighted by Htilde_j at its receiving phase. It is
nonnegative because the barrier holds globally. Applying TCB1 and
retaining all losses gives the measure inequality

    dh_j<=-(lambda/4)A_j(dt)
          -(lambda/4)E[1_alive int R_w nu]dt
          +[err_class,j+C_H alpha^2]dt-dK_H,j.          (TCB3)

Extra nonnegative native Tanaka losses may also be retained on the
right with a minus sign. The kill term is a literal loss of the same
positive height. It is not a normalized alive expectation, and it is
not removed when the Gaussian risk has zero loss at that receiver.
Initial kills can either be included as atoms or incorporated into
the declared initial alive population; the convention must match the
risk ledger. In either convention the coarse bound remains O_H(alpha).

## 3. Exact cancellation with the Gaussian integrating factor

Let E_j^T(t) be the actual p=1 degree-one interval risk of LHC, or any
other already-declared functional with the actual frozen clock gamma/r,
r=T-t, and full remaining current S_j^T and true risk sink D_j^T:

    dE_j^T>=-(gamma/r)E_j^T dt+S_j^T dt-dD_j^T.         (TCB4)

All sources and sinks in this line are the original ones. In particular,
the nonnegative-kernel inequality was applied only to E, not to the
signed corrected functional defined next.

Fix a structural A>0 and put

    a_T(t)=A(T-t)^gamma,
    F_j^T(t)=E_j^T(t)-[a_T(t)/delta]h_j(t).             (TCB5)

Then a_T'=-gamma a_T/r. Substitute TCB3 into the exact product rule.
The adverse clock combines algebraically as

    -(gamma/r)E_j^T-a_T' h_j/delta
                       =-(gamma/r)F_j^T.

Hence

    dF_j^T>=-(gamma/r)F_j^T dt+S_j^T dt
       +[lambda a_T/(4delta)]A_j(dt)
       +[lambda a_T/(4delta)]E[1_alive int R_w nu]dt
       -[a_T/delta][err_class,j+C_H alpha^2]dt
       +[a_T/delta]dK_H,j-dD_j^T.                     (TCB6)

The height's true receiving contribution is FAVORABLE. The actual risk
sink remains exactly its separately proved RHI value. No endpoint or
continuous gray receiver is reset, and no positive reserve is spent
twice. The correction is allowed to be signed; the integrating-factor
inequality is algebraic and does not require F to be nonnegative.

## 4. Boundary and source sizes, including gamma>=1

At the coarse face, T ranges in a fixed compact positive horizon band,
so the correction costs at most

    C_H A alpha/delta+o_j(1)=O_H(A/log L)+o_j(1).

At the fine face h_j>=0, hence F_j^T<=E_j^T. The corrected functional
therefore has the SAME useful fine UPPER bound as the risk, even if
F itself becomes negative. It is not necessary to estimate its fine
height term by an absolute value and reintroduce a baseline.

The actual integrating factor gives the exact identity

    (T-t)^(-gamma) a_T(t)=A.

Thus the new barrier/native error in TCB6 costs only

    (A/delta)int_0^(T-r_f)
                    [err_class,j+C_H alpha^2]dt,

which tends to C_H A alpha/log L after the fixed-alpha classical
limit and then vanishes. This has NO fine-floor amplification and
requires no assumption gamma<1. The additionally available positive
A_W and fold-remainder reserves carry the same factor A/delta after
weighting, while their unweighted coefficients weaken as r^gamma.
That weakening must be retained in any proposed pointwise absorption.

For the p=1 risk the other already-paid RHI errors have positive powers
of alpha and can be multiplied by the polynomial-log fine-floor factor
even if gamma>=1, as explained in LHC. The exact remaining requirement
is still a legitimate weighted bound on its actual live cross current,
now possibly using the ONCE-added reserves in TCB6. This note does not
supply that bound and does not assert a target resolution.

Sources: DFB28 v2 `9c1127952e835436345db351fdbb8f8df5760c76`, independently
audited at `10433ee44ea33eec7b3570378d3e63d401cf2357`;
RHI28 v1 `7b8cb6108da54d0dbe763823c233e2c02f381f58`;
LHC28 v1 `0b8fd498fd8458e503a34f96b17d8a9e6a24310c`;
PKC28 v2 `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`.
The decreasing-time barrier and clock-compatible coefficient were
proposed by root. The full actual-kill scalar ledger is checked here.
Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
