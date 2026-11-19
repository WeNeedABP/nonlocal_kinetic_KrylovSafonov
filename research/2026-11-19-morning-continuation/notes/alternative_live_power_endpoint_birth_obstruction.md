# A live power does not inherit the immutable-loss endpoint cancellation

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **LBE32**, version 1.
Status: exact current identity and sourcewise auxiliary calibration.
The shared native Bayes optimizer and whole native history are not
realized by the calibration, and no target counterexample is asserted.

## 1. Exact live bracket after the causal observer commutator

FGH30, blob `e61dc208dbad20ff12859e70775cae676b2cba4b`, and NPF31,
blob `d44cd255e1b42db325046ea44cac471035b684b2`, use the actual
nonnegative linear hinge A and its genuine drift

    (T+L_q)A>=R-e,    R>=0.

Their powered loss is `A^Q`, Q>2, with a positive harmless normalization.
The complete FGH and NPF sources were read. The power source and its
mark cross must be combined before any observer estimate is applied.

Let K be a causal observer whose physical commutator minus age derivative
contains the negative endpoint birth `-L_b K`. For one original sending
state and one held output decision, write

    A'=A at the true receiver,   r=K'/K,
    q=q(t,z,w),                 b=b_h(w).

After inserting the ORIGINAL full q-drift of A, the exact mark part
of the powered current, including this endpoint debit, is

    K {q[r A'^Q-A^Q-Q A^(Q-1)(A'-A)]
                                    -b A^Q(r-1)}.    (LBE1)

The full R source and error remain separately as
`K Q A^(Q-1)(R-e)`. The ordinary power conjugate identity gives

    r A'^Q-A^Q-Q A^(Q-1)(A'-A)
       >=(Q-1)A^Q[1-r^(-1/(Q-1))].                  (LBE2)

It does not remove the final term in LBE1. In particular, decomposing
the physical rate as `(q-b)+b` leaves the exact additional live term

                         b K'(A'^Q-A^Q).             (LBE3)

One cannot replace q by q-b in the physical current while retaining
the old full-q drift source of A without LBE3 or an equivalent term.

For an immutable nonnegative loss, the held loss is unchanged at the
receiver, and the constant physical baseline cancels the endpoint
birth directly. The live hinge has a different identity. Both root and
receiving independently obtained LBE1 while checking the causal route.

## 2. A full-mark hard-cap sourcewise calibration

Use the positive normalized hard-cap density p_t of NQF32/HLS32 at one
fixed structural t>=T_0. Write its cumulant exponent C, and use the
uniform Fourier moments in HLS32 and the logarithmic Hessian theorem
HLC32, blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`.
For simplicity set the normalized age to one. A physical velocity mark
w is the phase displacement e_w=(0,w). Fix one velocity direction e_1
and a fixed kappa>0. For R tending to infinity choose

    theta_R=R e_(v,1),   z_R=t grad C(theta_R),
    Q_R=1+R/kappa.                                   (LBE4)

Let the physical row be any fixed positive constant q_* in its allowed
interval. The endpoint row b(w) is fixed, even, nonnegative, bounded
above, and has positive measure on a bounded mark set with w_1>=w_0>0.
The hard-cap endpoint birth satisfies this premise. It has
`int min(|w|^2,1)b(w)nu(dw)<infinity`.

At the single sender v=0 take ONE actual bounded receiver profile

    A(v)=A_0[1-tanh(kappa v_1)],       A_0>0.          (LBE5)

It is nonnegative and smooth, and

                 A(w)+A(-w)=2A_0                    (LBE6)

for every mark. Thus its paired linear-hinge curvature vanishes at the
sender for all marks. It can be represented by a raw lower-tail field
`W(v)=a-delta A(v)`, for which the same hinge branch is active everywhere.
There is no hinge corner gap at this sender. Its original constant-row
material source can be set to zero there because `L_k A(0)=0`; no
whole-strip source or native normalization is asserted by this local
calibration. In particular the displayed strict RHI curvature/corner
reserve at this sender is zero.

## 3. Uniform control of the entire physical mark integral

The fixed-saddlepoint contour identity gives exactly

    p_t(z_R-e_w)/p_t(z_R)=exp(R w_1)F_R(w),           (LBE7)

where F_R is the normalized Fourier integral with the additional
oscillatory factor corresponding to e_w. Since p_t is positive, F_R(w)
is real and positive. HLS's absolute normalized Fourier moments give

    0<F_R(w)<=C_0,
    |D_w^j F_R(w)|<=C_j,   j=1,2,                    (LBE8)

uniformly in R and w, at the fixed t. Also F_R(0)=1. These are full-mark
bounds: the extra Fourier phase has modulus one.

Using Q_R kappa=R+kappa, the received product is

    [p_t(z_R-e_w)/p_t(z_R)] [A(w)/A_0]^Q_R
       =F_R(w) exp(-kappa w_1)cosh(kappa w_1)^(-Q_R).
                                                               (LBE9)

Put `B_Q(s)=exp(-kappa s)cosh(kappa s)^(-Q)`. For Q>=2 elementary
differentiation gives

    sup B_Q<=C,
    sup |B_Q'|<=C sqrt(Q),
    sup |B_Q''|<=C Q,                               (LBE10)

with kappa fixed. For example use
`B_Q'/B_Q=-kappa-Q kappa tanh(kappa s)` and absorb powers of
`sqrt(Q) tanh(kappa s)` with the factor `cosh(kappa s)^(-Q)`.

After pairing w and -w, the linear source term in LBE1 cancels exactly
by LBE6. The remaining paired received function equals two at w=0,
has zero first derivative there, and by LBE8--10 has uniformly bounded
value and Hessian at most C Q. Therefore the entire physical powered
current, normalized by `p_t(z_R)A_0^Q`, has absolute value at most

    C int min(Q|w|^2,1)nu(dw)<=C Q^(sigma/2).         (LBE11)

This estimate retains every physical mark and the actual common
receiver profile LBE5. It is not obtained by choosing different
receivers for different outputs or discarding the power remainder.

## 4. The endpoint birth grows exponentially at the same source

HLS3 and HLC5 give

    grad log p_t(z_R)=-theta_R+O(1),
    D^2 log p_t>=-C Id,

where t is fixed. Taylor's formula therefore implies

    p_t(z_R-e_w)/p_t(z_R)
                  >=exp(Rw_1-C|w|-C|w|^2).           (LBE12)

On a fixed bounded positive-birth set with w_1>=w_0 this is at least
`c exp(Rw_0)`. Elsewhere the paired negative kernel increment has the
uniform lower bound supplied by HLC:

    [p_t(z_R-e_w)+p_t(z_R+e_w)-2p_t(z_R)]/p_t(z_R)
                             >=-C min(|w|^2,1).      (LBE13)

Integrating against the fixed b(w)nu(dw), LBE12--13 prove

                    L_b p_t(z_R)/p_t(z_R)
                                    >=c exp(Rw_0)-C.           (LBE14)

Combine this with the full physical bound LBE11. The exact normalized
physical-minus-birth expression in LBE1 is at most

                    C Q_R^(sigma/2)-c exp(Rw_0)+C.   (LBE15)

Thus no sourcewise bound `current>=-gamma p_t A^Q` with gamma uniform
in the growing power Q follows from the native linear-hinge drift,
its displayed strict curvature/corner reserve, and the hard-cap
log-Hessian bound alone. The necessary scalar clock diverges at least
exponentially along this test.

## 5. Scope, provenance, and the remaining useful question

LBE15 concerns the separately assessed source/output current. The
profile LBE5 does not realize the actual shared Bayes minimizer of a
complete native population, the original near-bit strip, or its legal
source and receiving faces. It therefore does not contradict NPF31,
the target, or a genuinely shared-output/history estimate that uses
additional native information. Nor does it rule out a different
observer family with a separately proved endpoint-generator bound.

The older NHP31, blob `84d21297422aea14c95130d3bc3b9f8bd3bbb9`, was
read in full. It similarly warns against separately minimizing a
fixed-profile high-power sourcewise current. Its hypotheses use a
radial convex profile and an unbounded dilation. The present argument
instead uses HLS's fixed-saddlepoint Fourier bounds, one bounded common
receiver profile, and the EXACT causal endpoint birth after the shape
commutator has already been canceled. The mathematical obstruction is
not the same discarded shape term.

The next legitimate task is to pay LBE1 jointly under the actual
output minimizer and native history, or prove a different complete
observer identity. Applying the immutable nonnegative-loss kernel
bound to A^Q without its receiver variation is not such a payment.
