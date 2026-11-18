# TLB30: a time-scaled barrier with logarithmic horizon cost

Date: 2026-11-18. Status: proved auxiliary calculation; independent audit requested.
This refines LAB30 on the same classical CPB law. It does not prove a native
horizon coercivity inequality or the unrestricted target.

## 1. Inputs and range of parameters

Write sigma=2s and fix 0<beta<min(1,sigma). The original two-anchor ancient
sharp field has the pointwise range estimate from AHB3

    dist(U_alpha(t,x,v),[0,1])
       <= C alpha (1+log rho(t,x,v)) rho(t,x,v)^alpha,             (1)

where rho>=2 can be chosen with

    rho <= C[1+t^(1/sigma)+|v|
                    +(|x|+t|v|+t)^(1/(1+sigma))].               (2)

The constants in (1)-(2) are independent of t and alpha. We work on [0,T]
with alpha<=beta/2 and alpha log(2+T)<=c_sigma, where c_sigma>0 is a fixed
sufficiently small structural constant. For every fixed T these conditions
hold for all sufficiently small alpha.

The classical CPB fields W_j approximate the sharp field on their expanding
interior, have the stated global growth bound, and use their own actual
increment-even row. Put H_j=min(W_j,1-W_j). The original decomposition is

    dH_j=dM_j-dK_j+e_j(t)dt,
    e_j(t)=h_j+eta_alpha(t),
    dK_j >= kappa_0 int |delta_w^2 H_j| nu(dw) dt.               (3)

The last domination follows from RHI1 and
|delta_w^2 H_j|<=|delta_w^2 W_j|+R_w. Here
nu(dw)=|w|^(-d-sigma)dw and kappa_0>0 is structural.

## 2. The natural kinetic gauge

Let a=1+t, xi=x-tv, and

    R_t(x,v)^2=1+|xi|^2/a^(2+2/sigma)+|v|^2/a^(2/sigma),
    L_t=log(2+t).

Since |v|<=a^(1/sigma)R_t and
|x|<=|xi|+t|v|<=2a^(1+1/sigma)R_t, (2) gives

    rho(t,x,v)<=C a^(1/sigma)R_t.                              (4)

Let y=log R_t>=0. Under the alpha-horizon restriction, (1) and (4) imply

    dist(U_alpha,[0,1]) <= C alpha (L_t+y) exp(alpha y).          (5)

For alpha L_t<=1 and alpha<=beta/2,

    (L_t+y)exp(alpha y)
       <=L_t+(1+alpha L_t)y exp(alpha y)
       <=L_t+C_beta exp(beta y).                              (6)

The first inequality uses exp(z)-1<=z exp(z). Thus one fixed D, independent
of T and alpha, can be chosen so that the barrier

    B_alpha(t,x,v)=D alpha [L_t+R_t(x,v)^beta]                   (7)

satisfies, for the sharp field,

    min(U_alpha,1-U_alpha)+B_alpha
                 >=(D/2)alpha[L_t+R_t^beta].                  (8)

Increasing D only changes structural constants.

For W_j, (8) holds on the approximation region up to its uniform
approximation error. Outside that region, at fixed alpha,T, the term
alpha R_t^beta dominates the CPB global bound C_T(1+R_j)^alpha
as j tends to infinity, because beta>alpha and R_t is comparable with
the phase norm on each fixed strip. Hence, for all sufficiently large j,

    H_j+B_alpha >=(D/2)alpha[L_t+R_t^beta]-delta_j               (9)

globally, after reducing D/2 to D/4 if needed. Here delta_j tends to zero.
All limits below keep alpha,T fixed before taking j to infinity.

## 3. Generator bounds and the actual source-free height

Along free flight, xi and v are fixed. Therefore R_t is nonincreasing and

    (partial_t+v.grad_x)B_alpha <=D alpha/(2+t).                 (10)

A velocity mark w changes the normalized gauge coordinates by

    A_t w=(-t a^(-1-1/sigma)w, a^(-1/sigma)w),
    ||A_t||<=sqrt(2)a^(-1/sigma).

For phi(y)=(1+|y|^2)^(beta/2), uniformly in y,

    |phi(y+z)+phi(y-z)-2phi(y)|
                          <=C_beta min(|z|^2,|z|^beta).

Splitting the full stable integral at |w|=||A_t||^(-1) gives

    int |delta_w^2 B_alpha|nu(dw) <=C D alpha/(1+t),
    |L_q B_alpha| <=C D alpha/(1+t).                            (11)

These estimates use every mark and the same original row. They do not
truncate a receiver or replace a tail.

Choose 0<kappa<=kappa_0 and a structural C_0 large enough to pay both
bounds in (11), including kappa times the first. Define

    E_j(t)=int_0^t e_j(s)ds
              +D alpha log((2+t)/2)+C_0 D alpha log(1+t),
    Hhat_j=H_j+B_alpha-E_j.

Then the actual decomposition is

    dHhat_j=dMhat_j-dKhat_j,

where

    dKhat_j=dK_j+
       [E_j'-e_j-(partial_t+v.grad_x)B_alpha-L_q B_alpha]dt.

Equations (10)-(11) show both

    dKhat_j>=dK_j,
    dKhat_j>=kappa int |delta_w^2 Hhat_j|nu(dw)dt.               (12)

No new row or law is used. The predictable finite variation in (12)
includes the actual barrier drift. A possibly large negative transport
derivative helps this inequality and is not bounded in absolute value.

Since int eta_alpha<=C alpha^2, (9) implies

    Hhat_j >=-C alpha log(2+T)-h_j T-delta_j.                   (13)

The constant C is independent of T, subject to the displayed
alpha-horizon restriction.

## 4. Stopped budgets, support, and exponential weights

Use the original tag I and the honest own-height stop
Y_I+B_alpha-E_j>=g, together with the original classical localization.
On its live branch Y_I=H_j. Take g=alpha A.

For all large j, every live sender satisfies

    R_t^beta<=C[A+log(2+t)],                                  (14)

so its physical phase coordinates obey

    |v|<=C(1+t)^(1/sigma)[A+log(2+t)]^(1/beta),
    |x|<=C(1+t)^(1+1/sigma)[A+log(2+t)]^(1/beta).              (15)

These are sender and surviving-receiver bounds. True dead receivers
are retained in all jump formulas.

The initial compact CPB tagged law has
E Hhat_j(0,Z_0)<=C alpha+o_j(1). Localized optional sampling of the
source-free supermartingale and (13) yield, for every bounded actual
stopping time tau<=T,

    E Khat_j(tau)<=C alpha log(2+T)+o_j(1),
    E (Hhat_j(tau))_+<=C alpha log(2+T)+o_j(1).                 (16)

Pass the classical localization by the original CPB integrability
procedure. Consequently a gray exit with Hhat_j>=g has probability
at most C log(2+T)/A+o_j(1), and an opposite exit with receiver
Hhat_j<g has probability at most C alpha log(2+T)+o_j(1), by the
original fold receipt, provided g+E_j(T)<1/4.

For every fixed c>0, put Phi=exp(-Hhat_j/(c alpha)). After the classical
limit,

    0<Phi<=(2+T)^(C/c),                                     (17)

up to a structural factor depending on c. The initial expectation and
each initially nontrivial color mass have a positive lower bound
depending on c and the initial compact law, independent of T.

The total positive exponential-height compensator is bounded by the
right side of (17), since Phi is a bounded submartingale on the fixed
strip. This statement does not say that compensator is small.

Relative to the unscaled barrier, (17) replaces an exponential in a
power of T by a power of T. This is useful only after all other constants
are tracked. In particular, if another estimate forces c to shrink with
a separation cutoff X, then (2+T)^(C/c) can still defeat an exp(-X)
tail. No parameter closure is asserted here.

## 5. Scope and sources

AHB3 is the complete source of the time-uniform sharp range estimate:
research/2026-10-30-window/current_ancient_horizon_curvature_budget.md
(blob 1f03dfed40ed048469ae409ca9921d6bc36be82c).

CPB v2, RHI1, and BGS v2 provide the actual classical law, full fold
reserve, and honest own-height stopping convention. LAB30 provides
the fixed-strip predecessor, but its constants are not used to infer
(13).

Open: compare the full actual horizon-averaged native current with its
Gaussian copy cost for arbitrary attainable colored populations. This
barrier does not settle that inequality or the exact repository target.
