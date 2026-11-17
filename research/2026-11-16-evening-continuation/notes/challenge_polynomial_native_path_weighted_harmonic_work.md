# Polynomial path weights in the same native harmonic work

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **PWW26**, version 3, frozen for independent audit.
Version 3 corrects inherited NML provenance only; all mathematical formulas
and conclusions of version 2 are unchanged.
Status: proved same-law weighted-work estimate. No instantaneous fresh
receiving-energy trace or pressure-current sign is claimed.

This combines the inherited NML full natural path-moment range (also
reconstructed by BCV's Lyapunov argument) with
higher bracket moments of the SAME bounded near-bit reward martingale.
It pays polynomial weights at the actual sender AND receiver of every
physical jump. The weight is on the actual physical work; it is not a
newly substituted product law.

## 1. Actual law, reward chronology, and statement

Use one genuine product-born ordinary natural continuation from NLA,
with birth S, fixed bounded horizon H, and immutable I in {0,1}
measurable in the actual birth filtration. Keep

    Q=q g(v+w)/g(v),       g(v)=c<v>^(-d-sigma),
    lambda<=q<=Lambda,     q(v,w)=q(v,-w),
    0<sigma<2,

with every receiving mark and the canonical natural drift. The true
initial receiver is eta=Z^(-1)g^2. The same smooth classical actual
flow and the same bounded future reward Y are retained.

On the pre-reward interval, let

    U(t,Z_t)=E[Y|F_t],       0<=Y<=1,
    (partial_t+v dot grad_x+L_Q)U=0,
    delta_0=E|U(S,Z_S)-I|<=1.                              (PWW1)

The proof is equally valid for any bounded actual conditional-future
martingale. When the reward is time averaged, stop in the pre-reward
strip, or use its accumulated-reward martingale after averaging begins;
one must not identify the remaining-reward phase field alone with that
martingale after its forcing has started.

Put P_*=d+2sigma. For every 0<k<P_* and

    0<theta<1-k/P_*,

there is a structural C such that

    BOX:
    E int_S^(S+H) int Q(t,Z_(t-),w)
          [<V_(t-)>^k+<V_(t-)+w>^k]
          |U(t,Z_(t-),w)-U(t,Z_(t-))|^2 nu(dw)dt
                  <=C delta_0^theta.                     (PWW2)

The time integral is stopped at the chosen pre-reward endpoint if it
comes earlier than S+H. The receiver notation means the SAME phase
point with its velocity changed by w. There is no receiving cutoff.

At k=0 the ordinary bound is O(delta_0), so there is no need to lose
an exponent. At delta_0=0 the complete work is zero.

Constants depend on the fixed moment exponents, horizon, and original
structural tuple, not on coefficient derivatives, individual smoothing
indices, or a spatial observation scale.

## 2. Higher Lyapunov power gives a path-sup moment

BCV23 proves, for every 0<p_0<P_*,

    L_Q <v>^(p_0)<=C_(p_0)<v>^(p_0).                      (PWW3)

Its proof pairs the original even small marks and integrates the COMPLETE
large receiving tail; it does not replace the true natural row by a
bounded row. The eta birth has every moment in this strict range.

At the already constructed actual stage, stopped Dynkin and localization
show that exp(-C_(p_0)(t-S))<V_t>^(p_0) is a nonnegative supermartingale.
The usual hitting-time maximal inequality therefore gives

    P(sup_(S<=t<=S+H)<V_t>^(p_0)>R)<=C/R.                 (PWW4)

Use a slightly higher Lyapunov power than the moment desired. For every
0<p<p_0<P_*, integrate PWW4 with exponent p/p_0<1 to obtain

    E sup_(S<=t<=S+H)<V_t>^p<=C_(H,p,p_0).               (PWW5)

Thus PWW5 is not inferred from a one-time p-moment alone. It uses the
higher-power nonnegative supermartingale and the strict exponent gap.
The same estimate includes left limits, since the paths are cadlag.

Compact actual birth positions give the corresponding path-sup
position moments through X_t=X_S+int_S^t V_s ds. More generally one
can retain an initial X moment of the same slightly higher order.
This yields the same statements for polynomial full-phase path weights,
when those actual initial moments are supplied.

## 3. Every higher moment of the actual bracket is near-bit small

Let

    M_t=U(t,Z_t)-U(S,Z_S),
    D_t=|U(t,Z_t)-I|.

Because I is a birth-measurable BIT, D_t is the nonnegative bounded
martingale U_t on I=0 and 1-U_t on I=1. Therefore E D_t=delta_0.
For every q>1,

    |M_T|^(2q)<=C_q[D_T^(2q)+D_S^(2q)],
    E|M_T|^(2q)<=C_q delta_0,                            (PWW6)

where T is the chosen bounded stopping endpoint. Doob's L^(2q)
inequality and the Burkholder--Davis--Gundy inequality give

    E sup_(S<=t<=T)|M_t|^(2q)<=C_q delta_0,
    E[M]_T^q<=C_q delta_0.                               (PWW7)

Here [M] is the OPTIONAL quadratic variation of the actual martingale.
A first-moment bracket estimate by itself would not imply PWW7; the
bounded near-bit terminal martingale in PWW6 is the extra argument.

If a predictable-bracket moment is wanted as well, let
A=<M> and B=[M]. In the present pure-jump flow, A=int Gamma_Q U dt
is continuous. Truncate first. The predictable compensator identity
and Holder give

    E A_T^q
       =q E int A_t^(q-1)dA_t
       =q E int A_t^(q-1)dB_t
       <=q (E A_T^q)^((q-1)/q)(E B_T^q)^(1/q).

Consequently E<M>_T^q<=q^q E[M]_T^q<=C_q delta_0.
The weighted proof below only needs the optional bracket estimate,
but this verifies that no unproved higher compensator moment is hidden.

## 4. Weighted optional square and full marked compensation

Choose p with k<p<P_* and then p_0 with p<p_0<P_*.
Let a=p/k>1 and q=a/(a-1)=p/(p-k).
Pathwise,

    sum_(S<t<=T) [<V_(t-)>^k+<V_t>^k](Delta M_t)^2
       <=2 [sup_(S<=t<=T)<V_t>^k] [M]_T.                 (PWW8)

PWW5, PWW7 and Holder imply

    E(weighted optional square)
       <=C (E[M]_T^q)^(1/q)
       <=C delta_0^(1-k/p).                              (PWW9)

Since p may be any number strictly below P_*, this gives every theta
in PWW2. For 0<delta_0<=1 a stronger exponent implies every smaller
displayed exponent.

For complete rigor, first truncate the nonnegative polynomial weight
and the time/mark integrals. The predictable marked compensator identity
is applicable to both

    <V_(t-)>^k |Delta_w U|^2
    and <V_(t-)+w>^k |Delta_w U|^2.

The second is a measurable predictable function of the actual sender
history and the proposed physical mark. Its compensated expectation
is exactly the postjump term in PWW8. Monotone convergence removes all
truncations. This proves PWW2 with the full original receiving tail.

In particular, PWW2 is not restricted to a sender weight. It controls
the polynomially weighted ACTUAL postjump receiving work as well.
It does NOT evaluate Gamma U at a new independent eta receiver.

## 5. Same original-birth average, counts, and recent continuations

All constants in PWW5 are uniform for genuine eta product births with
the displayed native phase moments. Hence one can apply PWW9 in each
unchanged original-birth fiber and then integrate that same finite birth
measure. Concavity gives

    int (delta_0(S))^theta dB(S)
                   <=C [int delta_0(S)dB(S)]^theta.       (PWW10)

No color is renormalized on a rare event and no new birth decoder is
selected.

The same estimate tolerates any fixed polynomial weight in the actual
constant-rate reset count. Indeed N_H has moments of all orders, even
though it may be correlated with M and V. Apply Holder to the THREE
factors sup<V>^k, (1+N_H)^ell and [M]_T, choosing the count exponent
arbitrarily large. For every theta<1-k/P_* this yields

    E int (1+N_(t-))^ell
         int Q[<v>^k+<v+w>^k]|Delta_w U|^2 nu(dw)dt
                                      <=C delta_0^theta. (PWW11)

The count is the actual same-process count. The argument does not
assume independence of the weight and the reward.

For an exponentially seeded RECENT law of width h, apply PWW2 to the
true seed and to each genuine product-born continuation before mixing.
Let delta_seed be the actual seed error and delta_birth the integrated
literal receiving-birth error. Its weighted ordinary work is at most

    C delta_seed^theta +C h^(-1)delta_birth^theta.         (PWW12)

When BOTH errors are at most delta, as in the native application,
this is C delta^theta+C h^(-1)delta^theta. An unrelated seed is not
controlled by the later birth error alone. The factor 1/h is retained. The mixture kernel has been bounded by one
for each continuation's future work; it does not create an instantaneous
birth energy estimate. If recent continuation phase moments are not
uniform, their actual moment constants must remain in this formula.

## 6. Endpoint-grounded original form

NLA's exact bounded-potential prefix is

    dP^g/dP |F_t
       =g(V_t)/a_0 exp(-int_S^t V_g),    |V_g|<=C.

On the fixed strip, nonnegative natural work is therefore comparable
to the original endpoint-grounded work. The PWW2 original form contains

    int q(t,x,v,w) g(v+w)
          [<v>^k+<v+w>^k]|Delta_w U|^2 nu(dw),

averaged over the ORIGINAL actual parent histories, with the same
fixed normalization and bounded prefix factors as NLA. The sender g(v)
multiplies Q and cancels its denominator exactly. This keeps the whole
receiving tail and the actual same field; it is not an independently
chosen weighted reference process.

## 7. Provenance and what is still unpaid

The complete NET26 v1 source was reread:
root_unregularized_binary_entropy_current_transfer.md,
blob e2a6dafda306a8d224565d8c3f4109178512939b.
It pays native Bernoulli entropy work and original-mass full-tail
entropy flux/current transfer. It does not state PWW2's polynomial
path-sup quadratic-work range. Native's source author also identified
no exact prior statement of that range in the neighboring NET/RFO/NRT
chain. This is a targeted provenance check, not an exhaustive corpus
content search.

BCV26 v2, blob 8be4e3e3899e49b9e9d41c6d86144feef922d328, supplies
the strict Lyapunov range below d+2sigma. NLA v2,
a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, supplies the actual law,
bounded future reward, birth-measurable bit, same-source fidelity,
and exact prefix. The probabilistic mechanism in PWW6--9 is the
standard Doob/BDG/Holder argument, made explicit at this native scope;
it is not claimed as a new martingale inequality.

PWW2 and PWW11 concern actual ordinary physical work, including its
actual postjump polynomial weight. They do not bound

    int dt E_(mu_(I,X) tensor eta)[Gamma_Q U(t,X,v)],

which is the distinct instantaneous fresh receiving trace. They do not
give a sign to BCV18 or NVR17, a conditional pressure floor, uniform
inverse pressure, or a zero-ridge transport passage. The upgrade can
pay polynomial velocity factors multiplying ordinary harmonic work
in such a correction; the correction's principal signed transport
term still requires its own proof.

Fixed project deadline: 2026-11-17 05:39:07 UTC.

## Provenance correction in version 3: the full moment input is inherited

The complete earlier NML v2 was recovered and read after the first audit:
research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md,
blob 4e3c82f3e99140dcb5623cce6f500514d923e758; independent audit
research/2026-11-13-continuation/audits/independent_audit_natural_path_moments_and_fixed_dimension_lift.md,
blob 860cc0e6c2ec920fe27f9508092543a28ddb3759.

NML9--13 already prove the sharp full natural path-supremum range
p<d+2sigma, including fixed count weights, by the stopped exact
original-to-natural likelihood. This is earlier and stronger provenance
for the moment input reconstructed by the Lyapunov argument here.
Neither that moment range nor the fixed-dimensional lifting principle
is a new result of this research window. The displayed moment proof is
retained as supporting mathematics; no formula or mathematical scope
is changed. The distinct current result in BCV is its same-field
covariance/regression ledger; the distinct result in PWW is the
small-fidelity polynomially weighted optional/predictable quadratic
work, including the actual postjump receiver weight. NML's path-moment
bound alone does not supply that small-work estimate or either missing
pressure/source sign.
