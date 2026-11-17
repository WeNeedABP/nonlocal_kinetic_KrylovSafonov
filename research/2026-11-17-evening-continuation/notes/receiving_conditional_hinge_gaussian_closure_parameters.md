# Conditional closure from PKC and the native expanded-hinge ledger

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **HGC28**, version 1.
Status: complete conditional contradiction with one explicitly unpaid
same-law signed-current bound. The hypothesis HGC11 has NOT been proved.
This note is not a claim that the authoritative Holder target is solved.

## 1. Fixed original law and all parameter choices

Assume the exact sharp-failure setup that supplies CPB/GEC classical
fields W_j and their prescribed compact initial original-bit law. Fix
a physical strip [0,H], and a horizon interval [T_1,T_2] with
0<T_1<T_2<H. Use the SAME common CPB folded law for every prospective
Gaussian horizon T in that interval. Its actual stable bounds are

    lambda_0=lambda/2,       Lambda_0=Lambda+lambda/2.

No row or initial prior is changed with T. The deterministic free chart
may be `z_T=(x+(T-t)v,v)`, exactly as in PKC.

Apply PKC28 v2 with these actual bounds. Put

    chi=2+4/sigma,
    C_*= (Lambda_0/lambda_0) exp(1/2) 2d chi/sigma,
    p=min(1/4,1/(8C_*)),       gamma=C_*p<=1/8.          (HGC1)

These are fixed structural numbers. A smaller structural p would also
work. Use PKC's exact kinetic Gramian with amplitude

    a0^(sigma/2)=lambda_0 exp(-1/2)
           [|S^(d-1)|/(d(2-sigma))] chi^((sigma-2)/2).

For each T, its remaining age is r=T-t and its matrix is
`Gamma_T(t)=a0 int_0^r u^(2/sigma-1)L_u L_u^T du`,
where L_u=(uI,I)^T. Its native negative clock is gamma/r.

Let alpha tend to zero only after the classical limits described below,
and write L=log(1/alpha). Choose the following FIXED exponents:

    K_f=4,
    b_pad=2 sigma K_f C_*+2,
    epsilon=L^(-b_pad),
    r_f=L^(-sigma K_f),
    delta=alpha log L.                                 (HGC2)

The fine Gaussian velocity width is a structural multiple of
`r_f^(1/sigma)=L^(-K_f)`. Choose a phase-localization exponent M and a
Gaussian-tail constant B_0 so large that

    M beta/2>=b_pad,
    c_G B_0>=b_pad,                                    (HGC3)

where beta is the fixed native maximal-moment exponent and c_G is the
standard Gaussian tail constant used in RHI. These choices do not
change with alpha or j. Let

    M_noise^2=B_0 log L,
    eta=C_M alpha log L,
    d_*=delta+eta,
    g=2d_* .                                          (HGC4)

Choose C_M large enough for AHB's actual range bound on
`R_kin<=L^M`. For sufficiently small alpha, RHI5 holds and
`g+d_*<=1/2`. These are consequences of alpha log L tending to zero;
no implicit inequality between the fixed large constants is required.

The admissible intervals have left endpoint
`a in [-eta,delta+eta]` and length 1-delta. Their normalized raw losses
are L_a(W)=l_a(W)/delta as in RHI2. Fix once and for all a smooth
positive probability reference rho in free phase space, for example
a Student density with exponent above half the phase dimension. It is
a deterministic weight at the output, independent of the actual law,
its mass, the covariance and the stopping time.

## 2. One real stop and one receiving measure

Keep the original bit I only as an immutable label and define the raw
signed own error Y_I=I+(1-2I)W_j. The actual population is killed at

    tau=first{Y_I>=g} wedge tau_j,                      (HGC5)

where tau_j is the original true box exit, including its overshoot.
An initial Y_I>=g is an initial kill under the same convention for
every T. The actual row remains independent of I; no reset or refit is
performed. Negative raw own-error overshoots are not projected.

Denote the resulting subprobability population by mu_t^alive, with its
actual raw current label W_j(t,Z_t), and its one true receiving measure
by K_j. Both are independent of T. Let

    Q_a^T(t,y)=int L_a(W_j(t,z))g_(Gamma_T(t))(y-z_T)dmu_t^alive(z),
    B^T(t,y)=inf_a Q_a^T(t,y),
    E_j^T(t)=int rho^(1-p)[B^T(t,y)+epsilon rho(y)]^pdy. (HGC6)

The reference and padding are not particle masses. The actual
first-variation coefficient is

    beta_j^T(t,y)=p rho^(1-p)[B^T+epsilon rho]^(p-1)
                             <=p epsilon^(p-1).       (HGC7)

At a current active decision a_j^T(t,y), it multiplies the actual
loss L_a(W). The decision is not allowed to change the original law.
Envelope smoothing uses exactly the deterministic-output and convex
hinge conventions stated in PKC/RHI.

## 3. The actual frozen/current decomposition

PKC's kernel inequality and exact covariance ODE give, for the
frozen-label part, `dE>=-(gamma/r)E dt`. For the actual live label add
the native same-output term, the exact cross term and the true sink.
Write

    N_j^T(t)=int beta_j^T(t,y)
       int g_(Gamma_T)(y-z_T) (T+L_q)L_(a_y)(W_j)(t,z)
                               dmu_t^alive(z)dy,

    C_j^T(t)=int beta_j^T(t,y) int dmu_t^alive(z)
       int q(t,z,w)[L_(a_y)(W_j(t,z+w))-L_(a_y)(W_j(t,z))]
          [g_(Gamma_T)(y-z_T-L_t w)-g_(Gamma_T)(y-z_T)]
                                                   nu(dw)dy. (HGC8)

Here a_y is held at this CURRENT output while each physical generator
acts; all actual receiver values and every even mark are included.
The sign of the final cross term is not simplified. Central senders
with zero active loss may equivalently keep their complete nonnegative
arriving term together rather than splitting it into N and C.

RHI gives the exact decomposition

    N_j^T(t)=R_j^T(t)-err_j^T(t),
    R_j^T(t)>=0,
    0<=err_j^T(t)<=p epsilon^(p-1)[h_j+C_H alpha^2]/delta.
                                                               (HGC9)

One possible literal choice is
`err_j^T=p epsilon^(p-1)[h_j+C_H alpha^2]/delta`
and `R_j^T=N_j^T+err_j^T`; any sharper nonnegative retained native
reserve is also permitted. In particular the positive tail A_W and
fold-remainder terms need not be discarded. No second independent
version of the same positive native term may be spent later.

Let D_j^T be the nonnegative exact receiving secant of E_j^T. RHI proves
that its middle-gray part is exactly zero and, after Gaussian output
integration, its remaining total over the strip is bounded by

    C_H p epsilon^(p-1)[alpha+sqrt(alpha)/log L]+o_j(1).
                                                               (HGC10)

The initial convention and true box sinks are included as specified in
RHI. This is a bound on the real signed ledger's receiving term, not
on the total gray-exit probability. It uses the same K_j for every T.
More precisely it is measurewise: outside the exactly zero middle
receivers, `D_j^T(ds)<=p epsilon^(p-1)int sup_a L_a(W_receiver)K_j(ds,dz)`.
The right side is ONE nonnegative measure independent of T. Its total
is the quantity bounded in HGC10. This measurewise domination, rather
than a bound on separate T-dependent totals, is what is used below.

## 4. One remaining sufficient signed-current hypothesis

The outstanding hypothesis is

    liminf_(j->infinity) int_(T_1)^(T_2)
        int_0^(T-r_f) (T-t)^(-gamma)
                    [C_j^T(t)+R_j^T(t)] dt dT
                            >=-omega(alpha),
    omega(alpha)->0.                                  (HGC11)

All auxiliary positive floors and envelope approximations have their
stated limits at fixed alpha before this liminf. Equivalently, it is
enough to pay the negative cross term by the ONCE-retained native
reserve and an error whose ACTUAL horizon-weighted integral vanishes.
A bound on its negative part is sufficient but is stronger than needed.
The hypothesis is on one original law and prior, one true stop, and
all horizons integrated together. It is not a pointwise branchwise
estimate, a new conditional posterior or a cohort mass-power claim.

If a separate legitimate frozen Bregman reserve is used instead, its
actual padded identity and any fixed-weight correction must first be
inserted into HGC8--9. One cannot import the unpadded homogeneous
reserve for free. The desired replacement remains a single bound of
the form HGC11 with no double spending.

HGC11 is the ONLY mathematical premise added by this note to the
already stated PKC/RHI native setup. It has not been proved. In
particular, uniform favorable drift for each fixed active loss does
not alone imply HGC11: the odd mark part in HGC8 remains real.

## 5. Why that one hypothesis closes the exact ledger

Multiply the complete current by the exact integrating factor
`r^(-gamma)`, r=T-t. Its derivative cancels the adverse clock, giving

    r_f^(-gamma)E_j^T(T-r_f)
       >=T^(-gamma)E_j^T(0)
          +int_0^(T-r_f)r^(-gamma)[C_j^T+R_j^T]dt
          -int_0^(T-r_f)r^(-gamma)err_j^Tdt
          -int_(receivers before T-r_f)r^(-gamma)dD_j^T.
                                                               (HGC12)

This is the true weight; it is not replaced by the maximum fine-floor
weight on the source or receiving terms. Integrate over T in [T_1,T_2].
For every fixed source time, the kernel r^(-gamma) has bounded integral
because gamma<1. Tonelli for the positive error and receiving measures
therefore gives, after the fixed-alpha j limit,

    total paid adverse error
       <=C_H p L^(b_pad(1-p))
            [alpha/log L+alpha+sqrt(alpha)/log L]
           ->0.                                       (HGC13)

The h_j and true box errors have first vanished at fixed alpha, delta,
epsilon and r_f. No inverse fine-floor weight multiplies HGC13.

At the initial face, the fixed compact original cores retain positive
mass after HGC5: the initial discarded mass is O(alpha/g)=O(1/log L).
Raw near-bit fidelity and the 1-Lipschitz loss imply the coarse powered
risk error O((alpha/delta)^p)=O((log L)^(-p)). The enlarged decision
range still has bit risk exactly min(P_0,P_1). Hence

    int_(T_1)^(T_2) T^(-gamma)E_j^T(0)dT>=c_p>0         (HGC14)

for small alpha and large j, uniformly in the horizon. Deterministic
padding is nonnegative and does not weaken this lower bound.

At t=T-r_f the raw expanded-interval fine estimate is uniform in T.
HGC3 and RHI11 give

    limsup_(j->infinity) E_j^T(T-r_f)
                         <=C_H L^(-b_pad p).           (HGC15)

This includes the output padding epsilon^p. Consequently its weighted
left endpoint in HGC12 is at most

    C_H L^(sigma K_f gamma-b_pad p)
       =C_H L^(-p[b_pad-sigma K_f C_*])->0,             (HGC16)

because b_pad was fixed strictly above sigma K_f C_*.
The constants C_M and B_0 needed for the fine tails only enlarge eta
by a fixed multiple; RHI5 and the stopping thresholds still hold as
alpha tends to zero.

If HGC11 were proved, insert HGC13--16 into the horizon integral of
HGC12 and let alpha tend to zero. Its left side tends to zero while
its right side is at least c_p-o(1), a contradiction. Thus under the
existing sharp-failure reduction it would exclude the supposed failure
sequence for the original structural Holder target.

## 6. Order of operations and present status

Fix the structural tuple, the physical strip, p, every exponent and
one alpha. At that alpha, delta, eta, g, epsilon and the positive
Gaussian floor are fixed. Derive the exact full-mark identities using
finite annuli and legal smooth/positive envelope approximations, then
remove those auxiliary regularizations with their explicit error
bounds. Take the original classical/true-box j limit at this fixed
alpha. Only afterwards send alpha to zero. The actual row/prior and
stop are never independently reselected for a different observation.

The receiving/source/fine bookkeeping is now explicit and does not
contain the former generic total-gray-mass obstruction. The problem
has been reduced, within this candidate route, to the genuine
same-law signed cross-current estimate HGC11. That estimate is the
next executable research action and remains unresolved.

Sources: PKC28 v2 `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`;
RHI28 v1 `7b8cb6108da54d0dbe763823c233e2c02f381f58`, independently
audited at `d8097c88e0ec4f3275ecc2d448f3566360e0f30e`;
CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d` and AHB
`1f03dfed40ed048469ae409ca9921d6bc36be82c`.
Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
