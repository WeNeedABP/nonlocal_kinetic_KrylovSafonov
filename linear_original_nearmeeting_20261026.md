# Linear original near-meeting occupation from a fixed three-reset crossing

Date: 2026-10-26. Authors: `/root` (fixed-count crossing reduction),
`/root/reset_translation` (reconstruction and quantitative interface).
Status: complete auxiliary candidate, author checked; independent audit pending.

In d=1 a fixed three-reset construction proves a LINEAR original-law
near-meeting occupation bound. Combining it with ONC improves the
finite-residual exclusion to delta>=c/(1+R_res), for every 0<sigma<2.
The final comparison uses only the ORIGINAL source pair. The full
infinite-residual target is still unresolved.

Complete sources read: CG `crossing_geometry_20261026.md` (CG1--7), frozen
`2e834bee3e38b349695704c1b90e74898248dcb0`;
RLM `sharp_single_reset_likelihood_20261026.md`, frozen
`b43f2fa25dced7ab73272ad5b1c5f6265a262265`; and ONC
`original_nearmeeting_crossing_20261026.md`, frozen
`3bd74faf7845296b431922abec7af44edb8de224` with separate audit
`95b67d5b909827f5ad659d980d495c2a347fc91b`.
ACF and SPR are the complete already-reviewed crossing/probe inputs
identified in ONC. All their actual-law and classical-solution hypotheses
are retained.

## LON1. A physical path event of fixed original probability

Use CG's constants

    e=1/64,
    C_noise=Lambda e^(-sigma)[4/sigma+16/(2-sigma)],
    T=min(1/8,1/(8C_noise)),   h=T/40,   g=13h.

The starts have t_star>=1/2, |x_i|<=1/2, |v_i|<=1/2, and
|x_0-x_1|<=h/8. Let P be the independent original pair, stopped at its
common exit from |X_i|<3/4 or |V_i|<3/4, with the exit jump retained.
The source law will be continued to the slightly later deterministic
horizon T_star=T+h=41h; no controls are added after CG's third stage.

Let R be CG's preliminary law with its THREE sequential resets and no
final observation reset. Each ratio is bounded by the structural number

    M_pre=[log(24)/h] (2e)^(-1) lambda^(-1) (3/2)^(1+sigma).

RLM4 applies to the compatible marked likelihood Z=dR/dP and gives

    E_P Z^2<=A_pre:=(1+M_pre)^3.                   (LON1.1)

There is no dependence on a later near-meeting width l. The likelihood
is constant after the last active stage; extending the common horizon
from T to T_star does not change this moment bound.

Use the backward convention Y=X_0-X_1, Y'=-W, W=V_0-V_1. Define the
following event C using ONLY the physical paths through T:

    no common exit through T;
    Y(g)>=h and Y(T)<=-h;
    |W(r)|<=19/32 for every r in [g,T];
    |V_i(r)|<=35/64 and |X_i(r)|<5/8
                         for every r in [g,T], i=0,1.

CG's good event is contained in C. In fact CG gives
Y(g)>=37h/32, Y(T)<=-17h/8, the displayed velocity bounds, and
|X_i|<=1/2+(35/64)T<5/8. Thus R(C)>=3/4. Cauchy--Schwarz with LON1.1
gives the ORIGINAL-law lower bound

    P(C)>=(3/4)^2/A_pre=:p_*>0.                    (LON1.2)

The auxiliary reference tagging flags do not occur in C. Under P the
physical source generators are original throughout, as required by RLM.

## LON2. Crossing occupation gives a linear uniform-clock probability

For any 0<l<=h, every path in C traverses the interval [-l,l] between
g and T. It is absolutely continuous and |Y'|<=19/32 there. Consequently

    integral_g^T 1_{|Y(r)|<=l}dr>=2l/(19/32).       (LON2.1)

One elementary proof is to take a first passage to -l and the last
preceding passage to +l. Between them the path stays inside the strip,
and the Lipschitz bound forces their time difference to be at least
2l/(19/32). No monotonicity of Y is assumed on the larger event C.

Choose A uniformly on I=[g,T], independently of the entire original
pair. Define exactly the strict-margin STATE event used in ONC,

    F_l(A)={A<tau_src, |X_0(A)-X_1(A)|<=l,
                |X_i(A)|<=5/8, |V_i(A)|<=11/16, i=0,1}.

On C all its margin conditions hold for every r in I. Tonelli, LON1.2,
and LON2.1 give

    m_l:=P(F_l(A))
       >=p_* [2l/((19/32)(T-g))]=:c_* l.           (LON2.2)

Only this original probability is used from now on. The comparison law
is P, with no resets and no likelihood-cap restriction. The crossing
event C may depend on future source paths, but F_l(r) is a state/history
event at r. Thus the conditional short-continuation argument of ONC2
is applied to F_l(r), not by incorrectly conditioning on C.

## LON3. Exact launch window and its post-launch buffer

For the ACF receiving intervals [7/8,15/16] and its reflection, take
source speed bound 3/4 and additive-field tolerance 1/64. As in ONC,

    c=7/64,    d_l=l/c.

Use the common additive field on J=[g,T+h], with Z_g=0, and take
0<l<=l_0, where l_0<=min(h,ch) is structural and will also ensure the
conditional source survival bound below. Then every probe launched at
A in [g,T] and stopped by A+d_l stays within the time interval
[g,T+h]. The original solution budgets use T_star=T+h throughout.
Since T_star<=41/320<1/2, the physical time remains positive.

The ACF coarea proof only requires this buffer and a fixed uniform
launch density 1/(T-g). Its earlier first-half-window convention is a
convenient sufficient geometry, not a required equation. Here its target
time integral is over J and its launch integral is over I; the same
bounded inverse Jacobian proves the asserted estimate.

There is already enough room in CG's constants to control the additive
field on J. The single-coordinate large-jump and small-martingale bound
at threshold 1/64 is

    P(sup_J |Z|>1/64)
       <=(C_noise/2)|J|=(C_noise/2)28h
       =(7/20)C_noise T<=7/160<1/4.                (LON3.1)

This uses only the additive kernel's upper bound by Lambda. It retains
all original noise in the sources. Conditional on F_l(r), their fixed
velocity and position margins imply, as in ONC2,

    P(tau_src<=r+d_l | source history through r)<=C_1 l.

Decrease l_0 so that C_1 l_0<=1/4. The original near-meeting event then
produces baseline probe success mass at least

    (1-7/160)(1-C_1 l)m_l>=9m_l/16.                (LON3.2)

There is no absolute O(l) subtraction from a small mass m_l.

## LON4. Source-specific comparison and linear finite-residual exclusion

Assume K=k_add+J_res, J_res>=0, and its total residual rate is at most
R_res<infinity. Let the same bounded classical observable 0<=f<=1 have
low/high initial gaps at most epsilon and original backward drift of
absolute value at most eta. Put

    delta=epsilon+eta T_star in (0,1).

Apply ONC4--5 with the original source law, the launch interval I of
length T-g=27h, the buffer in LON3, and its success lower bound. Every
original optional-stopping, Gamma, and supremum-square estimate is
unchanged, with T_star used as the budget horizon. The exact comparison
is

    9m_l/16 <= C sqrt(m_l delta/(T-g))
      +exp(R_res l/c)
            [delta+C sqrt(m_l delta/(T-g))+eta(l/c)m_l].
                                                        (LON4.1)

The low and high receiving changes occur at the same actual probe
crossing state. The finite residual is suppressed only on the sampled
probe's interval of maximum length l/c, as in SPR. No source residual
jump is removed.

Choose l=min(l_0,c/(1+R_res)). The exponential is at most e. As in ONC5,
eta<=delta/T_star and the structural geometry allow absorption of the
source term when delta is small; otherwise the conclusion below is
already true after decreasing its constant. Dividing by m_l>0 then
gives delta>=c_2 m_l. LON2.2 and

    l>=min(l_0,c)/(1+R_res)

therefore prove

    delta>=c_3/(1+R_res).                          (LON4.2)

All constants are structural for d=1, sigma, lambda, Lambda and the
fixed inner geometry. The exponent ONE is independent of sigma.
This strengthens the ONC/ETS finite-residual conclusion in d=1. ETS's
all-dimensional original near-meeting result is not replaced by this
scalar crossing argument.

## LON5. Full-class scope

For a finite residual obtained by discarding increments below epsilon,
R_res<=C epsilon^(-sigma), so LON4.2 has threshold of order
epsilon^sigma. The formal power comparison with a classical symmetric
error B epsilon^(2-sigma) is favorable exactly when sigma<1. This
does not provide a uniform cutoff choice: the unknown B and the fixed
initial near-extremal gap still impose potentially incompatible cutoff
constraints, and a one-sided bound would have to hold on the probe
occupation with the correct sign.

The missing full-class step remains a comparison that retains the
infinite-activity state-dependent residual, or a uniform paid estimate
for its actual solution-colored effect. No generic forward density,
individual record translation, or full target theorem is claimed.
