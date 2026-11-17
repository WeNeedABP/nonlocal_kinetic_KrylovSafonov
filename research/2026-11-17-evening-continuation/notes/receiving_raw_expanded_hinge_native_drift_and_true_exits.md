# Raw expanded interval losses: favorable native drift and paid true exits

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **RHI28**, version 1.
Status: complete proposed same-law native hinge, raw fine-face and true-exit
lemmas; independent audit requested. The shifted Gaussian commutator is
explicitly still unpaid. No unrestricted Holder theorem is asserted.

## 1. One common CPB law and fixed parameters

Work on a fixed strip [0,H] with the exact classical W_j, folded row q_j,
true box exit tau_j and original immutable bit I of CPB v2. Put

    H_j=min(W_j,1-W_j),
    A_W=int |delta_w^2 W_j| nu(dw),
    R_w=s(W_j)delta_w^2 W_j-delta_w^2 H_j>=0,
    q_max=Lambda+lambda/2.

The SAME actual folded law satisfies, before tau_j, in the precise
jump/Tanaka sense,

    b_H:=(T+L_q)H_j
       <=-(lambda/4)A_W-(lambda/4)int R_w nu+e_j(t),
    e_j(t)=h_j+eta_alpha(t),       eta_alpha=O_H(alpha^2). (RHI1)

The extra R reserve follows from the original CPB algebra, as checked
in DFB28. All original marks and true overshoots remain in RHI1.
The raw overshoot O_*=sup_(t<=H)dist(W_j(t wedge tau_j,Z_(t wedge tau_j)),[0,1])
satisfies E O_*<=C_H alpha+o_j(1) and E O_*^2<=C_H alpha^2+o_j(1).
The full clipped jump bracket is O_H(alpha)+o_j(1).

Choose delta>0 and eta>=0, both fixed before j tends to infinity, and set

    d_*=delta+eta<1/4,
    A_dec=[-eta,delta+eta],
    l_a(w)=(a-w)_+ +(w-a-(1-delta))_+,
    L_a=l_a/delta,             a in A_dec.               (RHI2)

Unlike BIR's first formulation, the decision interval is slightly
expanded. This is essential for the raw W_j fine face. The normalizing
length remains delta; it is not changed to d_*.

## 2. Exact uniform native drift of every raw hinge loss

Define G_a=l_a+H, with H(w)=min(w,1-w). Because both hinge endpoints
straddle 1/2, its exact values are

    G_a(w)=a                    on w<=a,
           H(w)                on a<=w<=a+1-delta,
           delta-a             on w>=a+1-delta.          (RHI3)

These tail plateaus remain bounded even for arbitrary RAW overshoots.
For a lower-tail sender w<=a, a negative change of G_a can occur only
at a receiving value w'>1-a. When it occurs,

    G_a(w)-G_a(w')<=delta+2eta,
    r(w,w'):=H(w)+H'(w)(w'-w)-H(w')
                    =2w'-1>=1-2d_*.

If a<=delta/2 there is no such negative change. The upper-tail
calculation is the reflected one. Therefore at either tail sender,

    [G_a(w)-G_a(w')]_+
            <=[(delta+2eta)/(1-2d_*)] r(w,w').          (RHI4)

The full paired remainder r(w,w_+)+r(w,w_-) is exactly R_w.
Since G_a is locally constant at a strict tail sender,

    (T+L_q)G_a
        >=-[q_max(delta+2eta)/(2(1-2d_*))] int R_w nu.

Subtract RHI1. If the parameters obey

    q_max(delta+2eta)/(2(1-2d_*))<=lambda/8,             (RHI5)

then on either tail

    (T+L_q)l_a(W_j)
       >=(lambda/4)A_W+(lambda/8)int R_w nu-e_j(t).      (RHI6)

At a strict central sender l_a=0, its material derivative is zero
and its complete jump generator is nonnegative. In particular the
uniform conclusion, adequate for the fixed-output source, is

    (T+L_q)L_a(W_j)>=-e_j(t)/delta                      (RHI7)

for EVERY decision a in A_dec, with the positive tail reserves in
RHI6 retained when needed. No constant proportional to alpha was
introduced: the only new error is the original h_j+O(alpha^2).

For nonsmooth hinges use their convex jump/Tanaka formula with all
receiving values. The conclusions can also be established first for
compactly mollified hinges. Mollifying in w is an average of the
same losses with a shifted by the mollifier displacement; apply the
uniform argument on a slightly larger decision range. At fixed
alpha send that smoothing scale to zero. The nonnegative convex
remainders are retained. There is no continuous martingale part in
the classical kinetic label; any additional nonnegative convex
local-time term would be favorable. No derivative norm uniform in j
is used. At a central sender it is preferable to keep the entire
nonnegative arriving loss together rather than split it into two
signed commutators.

## 3. Expanded decisions repair the raw fine face

Let L=log(1/alpha). Fix a structural exponent M>0 and localize only
the STATIC fine-face estimate to the kinetic gauge

    R_kin(z)=1+|v|+|x|^(1/(1+sigma))<=L^M.

AHB's fixed-strip range estimate and the classical approximation give,
on that set after the fixed-alpha j limit,

    -eta<=W_j<=1+eta,
    eta=C_M alpha log L,                               (RHI8)

with a sufficiently large fixed C_M. The double-anchor range estimate
has its actual logarithm; alpha log L tends to zero and L^(M alpha)
is bounded. Set delta=c_delta alpha log L. Condition RHI5 then holds
for small alpha, regardless of the fixed ratio eta/delta.

Suppose the fine Gaussian has velocity scale R_f=L^(-K_f), and keep
only latent points with standard Gaussian noise norm at most
M_noise, M_noise^2=B_0 log L. The sharp modulus bounds the diameter
of their raw W_j values by

    (1+C alpha)(C R_f M_noise)^alpha+2e_j.

For K_f sufficiently above c_delta this is less than 1-delta, with
a fixed multiple of alpha log L to spare. If those values also obey
RHI8, some interval [a,a+1-delta] with a in A_dec contains ALL of them:
the allowable left endpoints [max W-(1-delta),min W] intersect
[-eta,delta+eta]. Thus the optimal loss vanishes on every such good
latent point. This does not require an assumed separation of the two
alive original colors.

For every raw real w and every a in A_dec,

    l_a(w)<=delta+eta+dist(w,[0,1]).                    (RHI9)

The native beta moment of R_kin and the AHB range bound imply

    E[dist(W_j,[0,1]) 1_(R_kin>L^M)]
        <=C_H alpha L^(-M beta/2)+o_j(1),               (RHI10)

after the true box error is separated. To see this, absorb
`(1+log R)R^alpha` into C_beta R^(beta/2), then use
`R^(beta/2)1_(R>L^M)<=L^(-M beta/2)R^beta`.
The same beta moment bounds the bad phase mass by C_H L^(-M beta).
For the bad Gaussian-noise event, its probability factors against the
actual label marginal, including the raw overshoot: the observation
noise is independent of the original latent state. No conditional
posterior tail estimate is assumed.

Let Q_a(y)=int L_a(W)g_C(y-z)dmu(z), B(y)=inf_a Q_a(y), with the
actual (possibly killed) unnormalized phase/label measure. A positive
fixed probability reference rho gives

    E_0=int rho^(1-p) B^p,
    E_0^fine<=[C_(M,c_delta)(exp(-c M_noise^2)
                           +L^(-M beta/2))+o_j(1)]^p. (RHI11)

Holder was used only after integrating the true bad posterior mass
and its RHI9 weight. The raw range term therefore has a freely large
polynomial-log rate, rather than an O(1/log L) baseline. M and B_0
are any fixed constants chosen before alpha and j. The classical
true-box contribution is at most
`C(delta+eta+M_j)P(tau_j<=H)/delta=o_j(1)` at fixed alpha.

At the initial coarse face the same raw near-bit error is O(alpha).
Every l_a is 1-Lipschitz, so the powered risk differs from the original
bit risk by at most C(alpha/delta)^p. For a bit, enlarging the decision
range does not lower the optimum below the original interval:
`inf_(a in A_dec)[(a)_+ P_0+(delta-a)_+ P_1]=delta min(P_0,P_1)`.
Hence the fixed compact original cores still give a positive coarse
face up to O((log L)^(-p)).

## 4. Deterministic output padding preserves zero gray sinks

For a fixed positive probability reference rho, set

    E_epsilon=int rho^(1-p)[B(y)+epsilon rho(y)]^p dy,
                                     0<p<1, epsilon>0. (RHI12)

This is deterministic OUTPUT padding. It adds no positive loss to
an actual particle. Every original candidate loss vanishes on the
common middle interval

    d_*<=w<=1-d_*.

Deleting any actual receiver supported there leaves every Q_a, B,
and E_epsilon exactly unchanged. This remains true at time atoms,
for singular receiver measures and where B=0. No posterior refit is
made. The actual population first-variation coefficient obeys

    beta_y=p rho(y)^(1-p)[B(y)+epsilon rho(y)]^(p-1)
                         <=p epsilon^(p-1).            (RHI13)

At a differentiable envelope it multiplies L_(a_y)(W). Testing the
fixed-output drift RHI7 therefore costs at most

    p epsilon^(p-1)[H h_j+C_H alpha^2]/delta.           (RHI14)

After the fixed-alpha classical limit this is
`C_H p epsilon^(p-1) alpha/log L`. Taking epsilon=L^(-B_pad), with any
fixed B_pad, makes it vanish. The fine padding contribution is at most
epsilon^p, by subadditivity. Thus its exponent can be chosen to beat
a declared polynomial-log clock while RHI14 still tends to zero.

If a smooth unique decision is needed, a small strictly convex
penalty in a can be added as a DETERMINISTIC OUTPUT term proportional
to rho(y), before taking the minimum. Such a penalty must be retained
in the supporting functional and its own explicit derivatives. It is
not a per-particle loss and does not change under a gray deletion.
Together with compact hinge mollification and an interior middle-band
margin, this gives a positive-floor regularization preserving the
literal zero sink. All these auxiliary errors are removed at fixed
alpha and epsilon; they are not silently exchanged with that limit.

## 5. Exact same-law stopping and the remaining true receivers

Retain the immutable initial bit I, and choose a fixed threshold

    g=2d_*,       g+d_*<=1/2.

Let tau_g be the first time the RAW signed own error
`Y_I=I+(1-2I)W_j` reaches or exceeds g; also stop at the true box exit
tau_j. The row is the original common folded q_j and does not depend
on I. Negative raw own-error overshoots are not changed or projected.
The stop, its initial convention and its receiver measure are fixed
independently of every Gaussian observation horizon.

A continuous first-gray entry has W=g for I=0 or W=1-g for I=1,
so its debit is literally zero by RHI12--13. A jump receiver in the
middle interval also has exactly zero debit. For I=0 any remaining
gray receiver must satisfy W_receiver>1-d_* while W_sender<g; for
I=1 it is the reflected opposite endpoint. Such a jump obeys

    |Delta clip(W_j)|>=1-g-d_*>=1/2.

The actual CPB clipped bracket therefore bounds its probability by
C_H alpha+o_j(1). There is at most one such first-exit receiver per
path. Initial first exits outside the middle interval obey the same
probability bound by the original near-bit fidelity; an initial
middle receiver still has zero loss.

RHI9 and Cauchy--Schwarz with the ACTUAL maximal raw overshoot give

    E[sup_(a in A_dec) L_a(W_receiver); opposite exit]
      <=C_(eta/delta)[alpha+o_j(1)]
           +(E O_*^2)^(1/2)P(opposite exit)^(1/2)/delta
      <=C_H[alpha+alpha^(3/2)/delta]+o_j(1).             (RHI15)

The o_j(1) is interpreted at fixed alpha and delta. Multiplying by
RHI13 prices the full true receiving secant, including arbitrary
Gaussian receivers and time atoms, by

    C_H p epsilon^(p-1)[alpha+sqrt(alpha)/log L]+o_j(1).(RHI16)

This has a positive power of alpha for epsilon=L^(-B_pad). It uses
both the large ACTUAL clipped-label jump and the second true-range
moment. Merely bounding raw overshoot by its first moment would lose
this gain. It does not sum fractional powers of separate cohorts.
True box receivers are bounded by
`C p epsilon^(p-1)(delta+eta+M_j)R_j^(-beta)/delta=o_j(1)` and retain
their actual overshoot values. A simultaneous gray/box exit can be
assigned to either class and bounded once by their sum.

If a complete current has exponent gamma<1, its horizon-averaged
receiving weight costs only a structural multiple of RHI16 because
`int_(T>s) (T-s)^(-gamma)dT` is uniformly finite on the fixed strip.
This uses the ONE stop and ONE receiver measure declared above;
there is no T-dependent stopping or conditional-copy renormalization.

## 6. Exact remaining commutator; no closure is claimed

For a fixed current output y and its active a=a_y, the derivative of
Q_a has three terms before sinks: the frozen-label phase current,
the same-output native drift `g_C (T+L_q)L_a(W)`, and the EXACT cross
term

    int q(z,w)[L_a(W(z+w))-L_a(W(z))]
         [g_C(y-z-Lw)-g_C(y-z)] nu(dw).                (RHI17)

The actual first variation beta_y multiplies all three terms. The
horizon covariance derivative and the fixed reference's explicit
terms must also be retained. RHI6 and RHI14 pay the native same-output
part favorably; RHI16 pays the true receivers. They do not alone pay
RHI17. In particular, the odd-in-w component of the first label
difference cannot simply be canceled after multiplying by the
Gaussian first difference. A proof that the positive A_W reserve or
the frozen Bayes-risk reserve controls this actual cross term is the
next executable obligation.

Sources: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
DFB28 v1 `7597a8e7aba8a05a98f00ea3113374b22d27cd9e` for the checked
stronger fold remainder (its barrier is NOT inserted here);
BIR28 v2 `8b97810a7ae47aa189bde262b54da20a8afab857`;
ZGR28 v1 `1ac090b95d678a648471b4ceec9014a8aed818aa`.
The raw hinge drift was proposed by root and derived here. The expanded
decision-range fine repair and the second-moment true-overshoot payment
were derived here. Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
