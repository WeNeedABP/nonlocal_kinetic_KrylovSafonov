# The critical hidden-velocity tail pays local transport without velocity killing

Date: 2026-11-03. Author: `/root/entropy_gate`.
Provenance: `/root` supplied VCW and independently obtained the mixed
risk/debit exponent. The half-noise subtraction and direct original-label
application below were developed here. Status: complete auxiliary proof;
independent audit requested. The macroscopic signed communication gate
remains unresolved.

## ULT1. Original full-row scope and conclusion

Let `d>=1` and `1<sigma<2`. Use the ORIGINAL sharp-family law P_alpha on
`[0,T]`, with bounded initial velocity, its immutable binary label I,
and its actual predictable full even stable-comparable row. No velocity
or fidelity stop is made. Fix independent stable noises and observe

    O_h=(Y_h,Z),
    Y_h=X+N_(B h^sigma),       Z=V+N_c,

where B,c>0 are fixed and the two noises are independent of each other
and of the physical law. Write `b_h=E[I|O_h]`. The velocity observation
is retained; the only channel changed by h is the independent spatial
noise. All posteriors also observe physical time.

Let `0<=chi_Q<=1` be a fixed smooth spatial cutoff, supported in
`{|y|<=2Q}`, with `||grad chi_Q||_infinity<=C/Q`, Q>=1. Denote by
`T_(tr,chi)^I(t,h)` the frozen passive TRANSPORT first variation of

    integral chi_Q(y) p_(Y_h,Z)(y,z)b_h(y,z)^2 dy dz.

The actual immutable I is held fixed in this response. Define

    q=1+sigma,
    a=(q-2)/(2q)=(sigma-1)/[2(1+sigma)]>0,
    b=1-1/q=sigma/(1+sigma),
    ell(s)=log(e+s)/log log(e^e+s).

For each fixed p>0, structural S_0, S>=S_0, and sufficiently small alpha
such that `p log(1/alpha)>=S`, the original law satisfies

    integral_0^T integral_(alpha^p)^(exp(-S))
                   |T_(tr,chi)^I(t,h)| dh dt
       <= C_Q S^(-a) ell(S)^b + C_Q exp(-S).        (ULT1)

For the ONE fixed channel-removed law Q_alpha of FCT, the same conclusion
has the sharper first term `C_Q S^(-a)`, without ell(S)^b. Its unchanged
original-profile source remains the one already paid in FCT; no further
change of law occurs here.

The interval is declared empty if its lower endpoint exceeds its upper
endpoint. Constants may depend on the fixed B,c,T, initial velocity bound,
and structural parameters. They do not depend on a velocity radius, a
discarded velocity population, alpha, or the polynomial-window exponent p.
The eventual small-alpha threshold may depend on p.

## ULT2. One genuine global spatial-channel debit

At each frozen physical time split the spatial noise into two independent
parts of amplitude `B h^sigma/2`. Put

    Y_f=X+N_(B h^sigma/2),
    A_h=E[I|Y_f,Z],
    Y_h=Y_f+N'_(B h^sigma/2),
    r(t,h)=E(I-b_h)^2,
    e(t,h)=E(A_h-b_h)^2.

The fine and coarse channels have the SAME hidden law and observed Z.
Consequently

    e(t,h)=r(t,h)-r(t,2^(-1/sigma)h)>=0.           (ULT2)

Write `s=log(1/h)`, `rbar(s)=integral_0^T r(t,exp(-s))dt`, and
`e_bar(s)=integral_0^T e(t,exp(-s))dt`. Then rbar is nonincreasing and,
with `l=(log 2)/sigma`,

    e_bar(s)=rbar(s)-rbar(s+l),
    integral_A^D e_bar(s)ds<=l rbar(A)  (D>A).     (ULT3)

MCT on the original P law and FCT on its one fixed Q law respectively give

    rbar(s)<=C ell(s)/s             on P_alpha,
    rbar(s)<=C/s                    on Q_alpha,    (ULT4)

for `S_0<=s<=1/alpha`, after a harmless structural change of the sharp
window endpoint. These are the audited global FULL-observer estimates.
They apply to precisely the fixed product reference pair above. A
spatial-only projection bound is neither needed nor inferred.

## ULT3. VCW interpolates the hidden velocity against a small error

On the joint physical-time, hidden-state and observation probability
space, use the positive finite measure

    dnu_h=chi_Q(Y_h) dt dP_alpha dP_noise.

VCW11 and the independent-noise convolution consequence in VCW4 give,
uniformly in h and alpha,

    nu_h{|V|>R}<=C_Q R^(-q),               R>=1,    (ULT5)

after enlarging C_Q to cover a fixed bounded range of R. The same is
true on Q_alpha, since its residual row obeys the same upper bound.
Only the HIDDEN velocity V occurs in ULT5. The observed Z contains an
independent stable velocity noise and need not have this q-moment.

For every measurable `0<=F<=4` and `m=integral F dnu_h`, the weak tail
ULT5 implies

    integral |V|^2 F dnu_h <= C_Q m^(1-2/q).       (ULT6)

For m=0 the assertion is immediate. Otherwise split at L>=1:

    integral |V|^2 F dnu_h
      <=L^2 m+4 integral_(|V|>L)|V|^2 dnu_h
      <=L^2 m+C_Q L^(2-q).

Choose L of order `m^(-1/q)`, with fixed constants absorbed and the
bounded-m range treated by L=1. This proves ULT6 because q>2. It uses
the WEAK critical endpoint directly; it does not assert a strong
critical velocity moment.

## ULT4. Exact half-noise subtraction with the spatial cutoff

Move the physical transport derivative onto the second spatial noise.
Its conditional score is

    S_tr=-V dot grad p_(B h^sigma/2)(N')
                              /p_(B h^sigma/2)(N'),
    |S_tr|<=C_B |V|/h.

The stable density's bounded logarithmic derivative supplies this bound.
The coarse perspective is `2I b_h-b_h^2`. The fine perspective
`2I A_h-A_h^2` is independent of the second noise conditional on the
hidden state and first noise. Subtracting it with cutoff chi_Q(Y_f),
whose score average is zero, gives exactly

    T_(tr,chi)^I
      =E chi_Q(Y_h) S_tr (b_h-A_h)(2I-b_h-A_h)
        +E[chi_Q(Y_h)-chi_Q(Y_f)] S_tr(2I A_h-A_h^2). (ULT7)

The second term is not dropped. Integrating its signed score FIRST in
the second noise identifies it, up to the immaterial sign convention,
with

    E (2I A_h-A_h^2) V dot grad(P_(B h^sigma/2)chi_Q)(Y_f).

Its absolute value is at most `C Q^(-1) E|V_t|`. The ordinary stable
upper-row maximal estimate gives `E integral_0^T|V_t|dt<infinity`
uniformly for bounded initial velocity when sigma>1. Thus the cutoff
term costs a constant C_Q after integration in t, and only `C_Q H`
after integration over `0<h<H`. This is a true cutoff term, with no
claim of a favorable sign.

Conditional orthogonality also gives the EXACT weighted identity

    E chi_Q(Y_h)(2I-b_h-A_h)^2
      =4 E chi_Q(Y_h)(I-b_h)^2
                       -3 E chi_Q(Y_h)(A_h-b_h)^2. (ULT8)

Indeed, conditional on `(Y_f,Z,N')`, the residual I-A_h has mean zero.
The identity follows by expanding `2(I-A_h)+(A_h-b_h)`. In particular,
the time integral of the left side is at most `4 rbar(s)`.

Apply Cauchy--Schwarz in the complete time/probability integral to the
first term in ULT7. Its first squared factor is at most e_bar(s),
because `0<=chi_Q<=1`. Apply ULT6 to the second squared factor, using
`F=(2I-b_h-A_h)^2<=4` and ULT8. The result is

    integral_0^T |T_(tr,chi)^I(t,h)|dt
      <= C_Q h^(-1) rbar(s)^a e_bar(s)^(1/2)+C_Q.  (ULT9)

The velocity is placed on the second residual factor. Placing it on
the entire product and estimating a crude tail would lose this exponent.
The debit in ULT9 remains the genuine GLOBAL channel debit in ULT2;
no cutoff-dependent monotonicity has been asserted.

## ULT5. Logarithmic blocks and the original-label window

On a logarithmic block `[A,2A]`, or any truncation of it, monotonicity
of rbar and ULT3 give

    integral rbar(s)^a e_bar(s)^(1/2) ds
      <=A^(1/2) rbar(A)^a [l rbar(A)]^(1/2)
      =C A^(1/2) rbar(A)^b.                       (ULT10)

Using ULT4, this is bounded by `C A^(-a)ell(A)^b` on P_alpha and by
`C A^(-a)` on Q_alpha. Sum blocks starting at `S,2S,4S,...` until the
polynomial endpoint `p log(1/alpha)`. Each such block lies in the sharp
window for sufficiently small alpha. The slowly growing factor obeys
`ell(2^j S)<=C(1+j)ell(S)`; therefore the geometric factor `2^(-ja)`
makes their sum at most `C S^(-a)ell(S)^b`. The Q sum is the same
without ell. Finally `dh/h=-ds`, and the cutoff contribution in ULT9
integrates to at most `C_Q exp(-S)`. This proves ULT1.

The direct immutable-label proof requires no comparison with a passive
receiving mark J. In particular it introduces no `alpha/h` or weighted
receiver-error remainder. The original receiving profile enters through
the already paid MCT/FCT risk estimates, not through a false live equation
for a fresh observed-velocity color.

## ULT6. Scope and remaining obligation

For every fixed spatial observation window, ULT1 proves uniform prelimit
absolute microscopic transport control with NO velocity killing for
`1<sigma<2`, in every dimension. It improves that localization interface;
it does not make the macroscopic mixed transport current small or assign
it a sign. PVB's actual information faces, full velocity collision current,
and positive spatial-noise-removal production remain in their identities.

The argument uses q>2 and a finite global first hidden-velocity moment.
At sigma<=1 the exponent a is not positive and the cutoff term also
needs a different payment. Neither endpoint is included by continuity.
No estimate down to zero horizon for an individual fixed alpha is claimed
from ULT4 alone; its inverse-log bound is used only through the legal
polynomial window. No arbitrary physical-time-dependent-set density or
full observed-velocity critical moment is inferred from VCW.

Sources reconstructed:

- `root_weak_critical_streaming_velocity_tail.md`, VCW1--6,
  initial frozen blob `48f1e0c66104535c1d66842ac168ef7e06710c8b`.
- `copy_uniform_product_transport_from_original_receiver.md`, UPT1--4,
  blob `506c15098ecd078ec38fd0e51fb6dfb0b48e4519` (the fixed-R antecedent).
- `copy_full_phase_macro_noise_original_profile_trace.md`, MCT1--5,
  blob `de6187d2933f0c5ab344f1c381c3dee87f99bb35`.
- `copy_fixed_channel_macro_observer_trace.md`, FCT1--7,
  blob `5fc889c0851bc750b17e172711875405fe6205e5`.
- `entropy_isotropic_response_score_and_square_root_debit.md`, ISR6,
  blob `3657e4cd5157a508cff5c0d28e8197c9131e856d`, for the same
  integrate-score-first cutoff convention.
