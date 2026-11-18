# A record-height clock with exact receiving births and paid small faces

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FRC30**, version 1.
Status: proposed complete auxiliary history-clock construction;
independent audit requested. No signed dilation absorption is claimed.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.
Preserved directly through GitHub while the execution filesystem is unavailable.

## 1. Why the positive-height history must be retained

A sender curvature bound alone cannot control every odd increment.
For example, at v=0 the bounded nonnegative profile

    H(v)=h0[1+tanh(nv)]

has delta_w²H(0)=0 for EVERY opposite mark pair, while its odd slope
can be arbitrarily large. If 2h0<1/2 and W=H, the folded remainder
also vanishes there. This is a local/current diagnostic, not a
counterexample to the original fixed-future sharp-field problem.

When h0 is comparable to the hinge margin, small-amplitude estimates
cannot be deduced from a lower raw barrier and the sender A_W alone.
Such positive own-height populations must retain their actual
excursion/history cost. The following construction records one such cost.

## 2. One actual record clock

Use the original CPB/RHI folded law, immutable bit, first-own-gray
and true-box stop S, and

    H_t=H_0+M_t-K_t+E_t,
    K continuous increasing, K0=0,
    0<=dE_t<=1_(t<=S)(h_j+C alpha²)dt.                (FRC1)

Before S, H<=g, where g=2(delta+eta) in the original schedule.
Use true stopped values at a jump. Let O_* be the actual maximal
negative folded overshoot, so E O_*<=C alpha after the fixed-alpha
classical limit. Initial near-bit fidelity gives E H_0^+<=C alpha.

Define the nonnegative increasing history label

    J_t=min{g, sup_(0<=u<=t wedge S) H_u^+}.          (FRC2)

It is adapted, cadlag, and bounded by g. Its value at a genuine
velocity mark is

    J'=min{g,max(J,H'^+)}.

The row and underlying phase process are unchanged. This is a record
of the actual folded height, not a new receiver law or an output-dependent
cutoff. In general J has positive jumps and a continuous increasing
part; neither is discarded.

## 3. Its first moment costs only a logarithm

For each 0<u<=g, stop at the first H>=u or S. Optional stopping in
FRC1, with the actual terminal overshoot, yields

    u P{sup_(t<=S)H_t>=u}
       <=E H_0^+ +E O_*+E E_S
       <=C alpha+o_j(1).                            (FRC3)

At a failed hit the true stopped height is at least -O_*; at a
successful hit it is at least u. The nonpositive -K term helps.

Thus, after the fixed-alpha limit,

    P(J_T>u)<=min(1,C alpha/u),     0<u<g.

Integrating the tail gives

    E J_T<=C alpha[1+log_+(g/alpha)].                (FRC4)

This does not assume an L1 maximal inequality for an arbitrary
martingale. It follows directly from the actual near-nonnegative
supermartingale decomposition and its true negative-overshoot budget.

For the fixed-q FQS schedule delta=delta0 alpha A,
eta=C_eta alpha A and g~alpha A,

    E J_T<=C alpha log(2+A).                        (FRC5)

At each fixed alpha, the same proof can retain
a_j=C alpha+o_j(1) inside min(1,a_j/u), integrate it, and then pass
j to infinity. No uniform-in-alpha approximation limit is inserted.

## 4. Replace the PCM history clock by K+J

Let

    C_t=K_t+J_t.

Then C is nonnegative increasing, but unlike K it need not be
continuous. Its continuous part is K+J^c and its jump is Delta J>=0.
Its first moment is

    E C_T<=C alpha log(2+A).                        (FRC6)

Use the exact positive PCM mixture, for fixed q>=3, 0<chi<1 and
a finite deterministic N>=2:

    pi_(chi,N)(d zeta)=chi zeta^(-1-chi)1_[1,N]d zeta,
    P_q(s,k)=s_+^q-(s-k)_+^q,
    P_(chi,N)(s,C)=int P_q(s,zeta C)pi(d zeta),

    L(s,C)=c_q delta^(-q)[s_+^q+P_(chi,N)(s,C)],
    c_q=2^(q-1).                                    (FRC7)

For the two colors s_i=a_i-H, a_0=a and a_1=delta-a, with one actual
constrained minimizing decision for this augmented loss.

All uniform static bounds from PCM remain valid:

    ell(s)<=L(s,C)<=2ell(s),
    u<=v<=2u,

where ell=c_q(s_+/delta)^q, u=c_q(s_+/delta)^(q-1), and
L_s=(q/delta)v. They do not require continuity of C. The KKT pair
bound and outward-boundary bound therefore remain the same, with
constants independent of N.

## 5. The exact receiving split has a new positive term

At an actual velocity jump, put s'=a_i-H' and C'=C+Delta J.
The true joint receiving expression splits EXACTLY as

    G'L(s',C')-G L(s,C)-G L_s(s,C)(s'-s)

      =[G'L(s',C)-G L(s,C)-G L_s(s,C)(s'-s)]
         +G'[L(s',C')-L(s',C)].                    (FRC8)

The square-bracketed term has the ordinary PCM full-mark q and
q-1 Fenchel decomposition at the SAME old clock C. Every coefficient
in that positive hinge mixture is fixed during that mark calculation.

The second term is nonnegative because P_q(s,k) is nondecreasing in k:

    Birth_J=G'[L(s',C+Delta J)-L(s',C)]>=0.          (FRC9)

It is evaluated at the TRUE receiving output and the TRUE new record.
It is not replaced by a sender-weighted compensator.

The added receiver birth may vanish, for example when s'<=0.
It is therefore not a uniform positive payment for every height
record, and no such lower bound is claimed.

At fixed N and bounded classical/clock localizations the identity is
ordinary finite-variation jump algebra. Since J is bounded increasing,
its jump sum is finite. Full-mark passages retain the nonnegative
birth and the positive Fenchel remainders. The upper particle loss
still has only the original q-th raw growth.

## 6. The continuous current and native K gain

For a held-fixed decision, ds=-dH=dK-dM-dE. The continuous clock
direction gives

    L_s dK+L_C(dK+dJ^c)
       =(L_s+L_C)dK+L_C dJ^c.

Writing u_zeta=c_q((s-zeta C)_+/delta)^(q-1), one has

    L_s+L_C
      =(q/delta)[(1+m_(chi,N))u
                     +int(zeta-1)u_zeta pi(d zeta)],
    L_C=(q/delta)int zeta u_zeta pi(d zeta)>=0.       (FRC10)

Thus the exact PCM amplified native K coefficient is retained, now
with its state argument C=K+J. There is also the nonnegative continuous
record current L_C dJ^c.

For outer power one, one current minimizing envelope and one
prospective horizon, the complete identity has the form

    dE_record
       =dNativeK_gain+dRecord_continuous+dRecord_jump
          +[FenchelReserve-MarkInverse-Dilation-Source]dt
          -dTrueRemoval.                           (FRC11)

Here dRecord_jump is the actual receiving integral FRC9, and all
other terms are the PCM formulas with C replacing K. The future
free center is unchanged. The inverse-kernel powers remain q and
q-1, so FQS provides their full-mark bound. The adverse source is
L_s e_j, at most twice the base source.

No derivative of a foreign optimizing decision is used. No
one-sided inequality is subtracted from a second optimized inequality.
The identity retains the record births exactly once.

## 7. Small added faces with the logarithmic record price

For a fixed outer exponent 0<p<=1 choose m>2/p and
0<chi<=1/(2m), with q large enough that

    nu=1-[2/m+(1-2/m)/q]/p>0.

PCM's positive mixing estimate gives

    c_q delta^(-q)P_(chi,N)(s,C)
       <=C (q/delta)^chi C^chi A_i^(1-chi)u_i.

Along interpolation of the mixing weight, each objective has its
own true minimizer and the same KKT estimates. With
Z=1+eta/delta+O/delta, use the history test

    f=C^chi Z^(1-chi).

Since 2chi m<=1, Cauchy and FRC6 give

    E[C^(chi m)Z^(m(1-chi))Theta]
       <=(E C^(2chi m))^(1/2)
           (E Z^(2m(1-chi))Theta²)^(1/2)
       <=C [alpha log(2+A)]^(chi m).                (FRC12)

The second factor uses only the same finite polynomial raw moments
as PCM. Consequently the exact interpolation proves

    0<=E_(p,record)-E_(p,base)
       <=C [q alpha log(2+A)/delta]^chi E_(p,base)^nu
       <=C [log(2+A)/A]^chi E_(p,base)^nu             (FRC13)

at fixed q, uniformly in every finite cutoff N.

At the coarse face J0=H_0^+ need not be zero. Thus this construction
does NOT have the exact zero excess of the K-only clock. Instead
the coarse excess is small by the same bound, while the augmented
coarse risk is at least the positive base coarse risk.

At the fine face L<=2ell preserves every base good-input zero.
FQS's fixed exponential fine rate, chosen with enough margin for
the fixed positive nu, pays the fine clock as in PCM. The factor
(log A/A)^chi alone is not used to pay an unsigned age integral.

## 8. Actual stops and tails

A common middle receiver has H'>=delta+eta>=a_i, hence s_i'<=0.
The base loss, every shifted power and the record birth are then
exactly zero.

At an opposite endpoint receiver, or a true phase/box receiver,
the bound L<=2ell gives the same actual raw receiving price as PCM.
The clock may acquire a record jump there, but the particle loss
does not gain any additional clock power. A simultaneous record
and killing event is treated by FRC8 followed by the one actual
removal secant; it is not counted as a surviving free birth.

The true box condition remains q alpha<beta. At fixed alpha,N,
any preliminary C localization is removed using the moment and
positive-remainder bounds already displayed. The law itself has
not changed.

## 9. Optional honest stop of the combined history

There is a direct extension of HKS. Set

    c0=alpha A^c,      0<c<1,
    tau_C=inf{t:C_t>=c0}.

Markov and FRC6 give

    P(tau_C<=T)<=C A^(-c)log(2+A).                   (FRC14)

Unlike the K-only stop, this stop can occur at a record jump.
Keep its actual receiving value. Under the same honest phase
fence as HKS, every receiver staying inside that fence has the
uniform fixed-q loss bound, whether or not C overshoots c0.
Receivers leaving the fence are paid by the true phase-tail moment.

Therefore at outer power one and gamma<1 the horizon-averaged
additional removal price is at most

    C_q A^(-c)log(2+A)+C_q exp(-c_M A).              (FRC15)

This follows by the same actual finite-removal secant and Tonelli
argument as HKS; it does not rely on continuity of C.

On every retained live path,

    K+J<=c0,     H^+<=J<=c0.

Thus this is a genuine way to impose a small positive own-height
range while preserving the real receiving ledger. The PCM native
K gain can be bounded relative to every active hinge by the HKS
three-case argument with C in place of K. The record terms FRC9--10
remain additional nonnegative currents.

No conclusion says that these currents already dominate the
auxiliary dilation. In particular an integrable inverse-kernel
clock does not remove the separate full frozen-profile obstruction.

## 10. Remaining signed obligation

FRC adds actual positive-excursion receiving work and a small
history-clock potential to the existing native ledger. It does
not prove that past record births pay every later moderate-noise
dilation. A state with large positive H and zero instantaneous
A_W remains possible; the history term is retained precisely
because a pointwise sender curvature substitution would be false.

A complete next use must compare the actual signed expression

    native K gain + record births + full Fenchel reserve - dilation

on this one history law, with its own true decisions and removals.
The source does not replace that comparison by the smallness of
the static excess in FRC13.

Frozen supporting sources:

- CPB v2: 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- RHI28: 7b8cb6108da54d0dbe763823c233e2c02f381f58.
- PCM30: 9bbea091aa535bb5df6aa661aa952f50c62ba3b1.
- PCM audit: e0b4c792ea8c0c849827eef84d091429847c582e.
- HKS30: 6530a02272d4911661cf1c7526ca4187ebf4bc43.
- HKS/DTC audit: 201d059d0f6d376f25acbe3209aa2650e170983f.
- FQS30: 39c3b06d8d93225dcef4cca9979c689f843f0c6a.
- FQS root audit: 14a2719585fc4a8417a114399c27d18d943d2fc0.
- GBC30: 75938f0c5391498ee283f78d9a18ec1b32963c8e.
