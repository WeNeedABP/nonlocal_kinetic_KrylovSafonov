# Independent audit of polynomial native path-weighted harmonic work

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Identifier: **PWW26-A**.
Verdict: **NO_GAP_FOUND at the stated same-law, pre-reward, strict-moment scope.**

## Frozen target and dependency scope

Target: `notes/challenge_polynomial_native_path_weighted_harmonic_work.md`,
PWW26 version 2, Git blob
`3af1816ad5c4deb455622d7767859a31d438b14e`.
The complete target was read. Version 1,
`ae95a9ab6dd6d822b048cdcdbb7723f9da949096`, was also reconstructed;
version 2 adds the requested separation of the seed error from the later
literal receiving-birth error in PWW12 and changes no estimate.

The full natural Lyapunov calculation in BCV26 version 2,
`8be4e3e3899e49b9e9d41c6d86144feef922d328`, was independently
reconstructed in this auditor's earlier BCV audit,
`d456a76d35b1e986e3e734a5ecbbb492802cc809`. In particular its strict
range p<d+2sigma includes the complete receiving tail; it is not the
smaller range supplied by a crude bounded-prefix argument. PWW retains
the actual NLA law, genuine eta product birth, birth-measurable bit, and
same conditional future reward. This audit does not rebuild existence
of that inherited actual law.

## 1. Path supremum, not merely one-time moments

Write F_p(v)=<v>^p and P_*=d+2sigma. BCV's full generator inequality
L_Q F_(p0)<=C F_(p0), with p0<P_*, implies that
exp(-C(t-S))F_(p0)(V_t) is a nonnegative local supermartingale.
Stopping and Fatou make it a nonnegative supermartingale; the eta birth
has finite p0 moment. The maximal inequality therefore bounds its
path supremum tail by C/R.

To get E sup<V>^p, one must choose p<p0 and integrate that tail with
the power p/p0<1. PWW does exactly this. Neither the endpoint p=P_*
nor a path-sup p moment from a one-time p moment is asserted. Cadlag
left limits are also bounded by the same path supremum. Thus the
polynomial receiver appearing after an actual jump is covered.

For optional full-phase weights the note explicitly retains the
required actual initial X moments. The relation
X_t=X_S+int_S^t V_s ds then supplies the corresponding position
supremum moment. No spatial moment is manufactured by the velocity
estimate.

## 2. Near-bit martingale gives all higher bracket moments

Set U_t=E[Y|F_t] before the reward forcing starts and
M_t=U_t-U_S. Since I is measurable at birth and is a bit,
D_t=|U_t-I|=I+(1-2I)U_t is a bounded nonnegative martingale.
For every q>1 and bounded endpoint T,

    E|M_T|^(2q) <= C_q E(D_T+D_S) <= C_q delta_0.

Doob's maximal inequality and BDG then give
E[M]_T^q<=C_q delta_0. The smallness of every higher moment follows
from bounded near-bit terminal data, not from a first bracket moment.
This argument also handles delta_0=0 directly.

The optional bracket [M] is the bracket needed in the pathwise
weighted sum. The separate predictable-bracket argument is valid:
A=<M> is continuous here, so after stopping when A reaches a finite
level, A_t^(q-1) is predictable and

    E A_T^q = q E int A_t^(q-1)d[M]_t
             <=q (E A_T^q)^((q-1)/q)(E[M]_T^q)^(1/q).

The resulting bound is independent of the truncation, which can be
removed by monotone convergence/Fatou. This does not assume the
desired predictable-bracket higher moment in advance.

The time-averaged reward qualification is necessary and correctly
included: after forcing begins, the remaining-reward phase field alone
is not the martingale. One either stops in the pre-reward strip or
uses the accumulated-reward martingale.

## 3. Exact sender and receiving weights

Choose k<p<p0<P_*. Pathwise,

    sum_(S<t<=T) (<V_(t-)>^k+<V_t>^k)(Delta M_t)^2
       <=2 sup_(S<=t<=T)<V_t>^k [M]_T.

Holder with exponents p/k and p/(p-k), followed by the preceding
estimates, gives C delta_0^(1-k/p). By taking p sufficiently close
to P_*, this implies every theta<1-k/P_* in the target. The endpoint
theta=1-k/P_* is not claimed.

The postjump factor is not itself a predictable process, but the
compensated integrand is the predictable marked function

    (t,history,w) -> <V_(t-)+w>^k |Delta_w U(t,Z_(t-))|^2.

Its compensation is exactly the receiving term in the optional jump
sum. Truncation and monotone convergence justify the full nonnegative
mark integral. There is no receiving cutoff, conditional independent
receiver, or replacement by a fresh eta law. This is the load-bearing
distinction from an instantaneous product-source energy trace.

At k=0 the ordinary first bracket estimate gives O(delta_0), as stated.

## 4. Birth averages, counts, and recent law

For the unchanged finite birth measure, concavity gives
int delta_0(S)^theta dB(S) <= B(total)^(1-theta)
(int delta_0(S)dB(S))^theta. The finite mass is retained in the
constant; a rare color is not renormalized.

For a fixed polynomial reset-count factor, use three-factor Holder
on sup<V>^k, (1+N_H)^ell and [M]_T. First choose p<P_* sufficiently
large, then choose the count Holder exponent sufficiently large that
the remaining bracket reciprocal exceeds the requested theta.
The actual constant-rate reset count has all moments. Independence
from V or the reward is unnecessary. The physical integrand uses
the predictable count N_(t-).

For the exponentially seeded recent law, applying the ordinary result
to the true seed and each genuine product-born continuation gives

    C delta_seed^theta + C h^(-1)delta_birth^theta.

Version 2 correctly distinguishes those two inputs. If both are <=delta,
the displayed common-delta formula follows. The later birth error
alone would not control an unrelated seed. The exponential mixing
kernel is bounded by one, so the factor h^(-1) is not lost. If the
relevant continuation phase moments are not uniform, their constants
must remain, as the target explicitly states.

## 5. Exact ground prefix and full-tail scope

The natural-to-original prefix in the target multiplies Q by the
sender ground g(v). Therefore

    g(v) Q(t,x,v,w)=q(t,x,v,w)g(v+w),

which yields exactly the endpoint-grounded original receiving weight
in PWW section 6, with the same original parent histories and bounded
potential prefix. This does not imply an unweighted original-law
polynomial work bound.

All of the estimates concern the ordinary SAME actual harmonic work.
They do not control Gamma U at a newly sampled eta receiver, a
conditional pressure inverse, the sign of the remaining affine
regression transport, or a zero-ridge limit. PWW's final scope
restrictions are mathematically necessary and have been preserved.

## Outcome

The strict polynomial weight range, both actual sender and receiver
weights, near-bit higher bracket moments, optional/predictable
distinction, and count/recent mixing factors all check. The sole
clarification found during review was repaired in version 2 and is
included in this verdict. No target Hölder or arbitrary-contrast
communication closure follows from this ordinary-path work lemma.

Fixed project deadline: 2026-11-17 05:39:07 UTC.
