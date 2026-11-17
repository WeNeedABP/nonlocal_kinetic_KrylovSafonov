# The Gaussian joint cutoff clock leaves only small and continuous exit debits

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`, following the
joint sender-loss observation proposed by `/root`.
Identifier: **SGC27**, version 2.
Status: candidate exact auxiliary clock and conditional native reduction;
independent audit requested. The small/continuous exit premise below
is not proved. The unrestricted target remains unresolved.

The full physical receiver gain and the true receiving sink cancel on
a killed jump. For marks larger than a structural multiple of the
current Gaussian velocity width, discarding the remaining nonnegative
surviving gains costs only a bounded SENDER rate times ordinary Brier
risk. Thus large exits need no separate mass debit at all. GBC's small
ball positive quadratic still pays the backward Gaussian copy Fisher.
The only external exit terms are the actual small-jump and continuous
receiving debits.

Version 1 is preserved byte-exact at
`audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate_v1.md`,
blob `2dd1de1eaaa9dc3724be495c5403f1d10ea15509`. The reviewer identified
an imprecise phrase in Section 3: the positive quadratic belongs to
the nonnegative cosh-INCREMENT summand, not to the positive part of
the entire paired likelihood. The decomposition is explicit below;
no clock formula changes.

## 1. One actual law, one stop, and the original Gaussian copy

Use the actual original even row, immutable bit, finite alive measures,
and free-transport coordinates of GBC27/GEC27. In particular

    lambda<=q_s(w)=q_s(-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,
    Z_s=(X_s-sV_s,V_s),       L_s=(-s Id,Id)^T.

Keep ONE actual adapted stop, including true gray and box receivers.
Additional initial-wrong and first-direct-flip removals may be made
as in GRD27; their total mass is O(alpha)+o_j(1). The ordinary alive
measure and its stop are independent of the observation horizon T.

For `s<T`, put

    a=(2-sigma)/sigma,       r=T-s,       R=r^(1/sigma),
    C_(s,T)=2theta int_s^T (T-u)^a L_uL_u^T du,
    L_s^T C^(-1)L_s=(a+2)theta^(-1)R^(-2) Id.                (SGC1)

Let u be the ordinary posterior of I under this Gaussian copy, B
its homogeneous Brier risk, and `e=I-u(Y)`. Fix a structural b>0.
The split at `|w|=bR` is an algebraic split of the FULL actual
generator. It does not delete any physical mark or change the law.

## 2. Every larger killed jump is already a sender-rate term

Fix an alive sender, its original bit i, and the same independent
Gaussian noise used at the sender and its candidate receiver.
Write `e_-=i-u(z+noise)` and `e_+=i-u(z+L_s w+noise)`.

If a jump survives, its physical contribution is `e_+^2-e_-^2`.
If it is killed, subtracting its literal receiving sink leaves
`-e_-^2` exactly. Therefore the COMBINED contribution of all
physical marks `|w|>bR`, with their actual survival/removal rule,
is bounded below by

    -E[e_-^2 int_(|w|>bR) q_s(w)nu(dw)]
      >=-C_(d,sigma) Lambda b^(-sigma) B/R^sigma
      =-C_large B/(T-s).                                    (SGC2)

Only the surviving receiver square was discarded, and it is
nonnegative. This argument also covers a large jump leaving the
original box or causing an additional direct-flip removal. No
large receiving overshoot is clipped or reassigned. The row upper
bound gives the sender rate uniformly even when q retains history.
If bR<1, the original compensation on `bR<|w|<=1` has zero
integral by increment evenness on that radial annulus. It is the
FULL original compensation, before survival or removal is imposed;
it is not compensated against a truncated surviving row.

Unlike a separate estimate for the receiving sink, SGC2 has no
ordinary/receiving posterior comparison. Both squares in the exact
cancellation use the SAME ordinary posterior and Gaussian noise.

## 3. The remaining small physical current pays the copy Fisher

For `|w|<=bR`, first retain the FULL physical receiving source,
including receivers that may subsequently be killed. The exact
even Gaussian pair gives

    exp(-|h_w|^2/2)cosh(zeta.w)-1,
    zeta=L_s^T C^(-1)(Y-Z_s),
    |h_w|^2=(a+2)theta^(-1)|w|^2/R^2.                        (SGC3)

Split the paired likelihood EXACTLY as

    exp(-|h_w|^2/2)[cosh(zeta.w)-1]
                         -[1-exp(-|h_w|^2/2)].

The first, nonnegative summand is at least

    (1/2)exp[-(a+2)b^2/(2theta)](zeta.w)^2.

The subtracted nonnegative summand is `1-exp(-|h_w|^2/2)`.
This is not a claim about the Jordan positive part of the whole
paired likelihood. Pairing w and -w,
using the original lower/upper bounds on these two parts, and
integrating the small ball yields

    partial_s B|small physical
       >=c_+ r^a E[e^2|zeta|^2]-C_small B/r,                 (SGC4)

where

    c_+=(lambda c_(d,sigma)/2)b^(2-sigma)
                               exp[-(a+2)b^2/(2theta)],
    c_(d,sigma)=|S^(d-1)|/[d(2-sigma)],
    C_small=Lambda int_(|z|<=b)
       [1-exp(-(a+2)|z|^2/(2theta))]|z|^(-d-sigma)dz.        (SGC5)

All constants are finite. These are the GBC small-ball estimates;
the all-mark positive quadratic of GEC is not being used on the
large receivers discarded in SGC2.

The exact covariance contribution is

    partial_s B|copy=-2theta r^a F,
    F=int P|L_s^T grad u|^2<=E[e^2|zeta|^2].                (SGC6)

Choose b small and then theta as in GBC12, for example

    theta=(lambda c_(d,sigma)/16)b^(2-sigma),
    (a+2)b^2/(2theta)<=log 2.                               (SGC7)

The second condition is possible because its left side is a
structural constant times b^sigma. Then `c_+>=4theta` and the
entire backward-copy term is paid, with a nonnegative square left.
The sharper exact score identity GEC7 is compatible with this
calculation but is not needed for the stated bound.

## 4. The exact remaining exit terms

Let `D_small^T(ds)` be the actual receiving Brier debit of killed
jumps whose velocity increment satisfies `|Delta V_s|<=bR(s,T)`.
It uses the full receiving value and the same ordinary posterior.
The classification of these jumps may depend on T through this
cutoff; the underlying physical stop does not.

Let `D_cont^T(ds)` be the actual receiving debit of non-jump
removals. At time atoms use the exact secant along the removed
density segment. Initial removals are incorporated in the initial
alive law. A non-jump removal includes any continuous gray hitting;
the absence of a continuous velocity martingale by itself does not
justify deleting that measure.

Subtracting only these still-unpaired sinks from SGC4 and combining
SGC2 and SGC6 gives, on every positive observation floor,

    dB(s,T)>=-Gamma B(s,T)/(T-s) ds
                  -dD_small^T(s)-dD_cont^T(s),              (SGC8)

where `Gamma=C_large+C_small` is structural and finite at every
fixed d,sigma,lambda,Lambda. If an additional small or continuous
box/bad-path removal is kept outside these two measures, append
its actual Brier debit; it is at most that removal's mass.

Large exits have no separate sink on the right of SGC8. This is
stronger bookkeeping than applying GBC14 to every killed receiver.
It does not say that small gray exits have small receiving values:
an arbitrarily small velocity jump can cross a large amount of a
fixed-j field when no uniform derivative bound is available. All
true gray overshoots remain in D_small^T.

The original small physical source in SGC4, including its positive
quadratic, is retained only because its small receiving sink is
still present in SGC8. One cannot discard that sink and keep its
positive receiver gain without another proof.

## 5. A positive-power small/continuous payment would suffice

Keep the native parameters and limiting order of GEC:

    L=log(1/alpha),       delta_alpha=alpha log L,
    R_f=L^(-K_f),         r_f=R_f^sigma,
    0<T_a<T_b<H,          s_0=0.                            (SGC9)

The same initial compact positive-color core gives
`B(0,T)>=c>0` uniformly for T in `[T_a,T_b]`. The actual fine
alive law gives `B(T-r_f,T)<=C alpha+o_j(1)` after the true
box and approximation errors are removed at fixed alpha.

Suppose the following ADDITIONAL estimate were proved for some
fixed eta>0 and finite M, with the same actual law and all true
receivers:

    limsup_j int_(T_a)^(T_b)
       [D_small^T+D_cont^T]((0,T-r_f]) dT
                           <=C alpha^eta L^M.              (SGC10)

This may include the separately paid O(alpha) first-flip/initial
wrong and vanishing fixed-alpha box errors. A pointwise-in-T
estimate is unnecessary; the displayed retained-horizon average
is sufficient.

Multiply SGC8 by `(T-s)^(-Gamma)`, integrate to `T-r_f`, and
then average T. Since the remaining weight is at most
`r_f^(-Gamma)`, the positive coarse face would satisfy

    c<=C alpha r_f^(-Gamma)
         +C alpha^eta L^M r_f^(-Gamma)
      =C alpha L^(sigma K_f Gamma)
         +C alpha^eta L^(M+sigma K_f Gamma).                (SGC11)

The right side tends to zero. Thus ANY fixed positive power in
SGC10, with a fixed polynomial-log cost, would yield the native
contradiction for every fixed ellipticity contrast. There is no
Gamma<1 restriction in this conditional implication.

SGC10 is NOT an established result. The total gray mass bound
`O(1/log L)` is too weak to substitute for it. RGP/RGC supply
actual receiving payments for specified nonzero mark cutoffs and
Student velocity observations; they do not discharge SGC10 for
the Gaussian small-jump and continuous measures.

The next action is threshold averaging of the TRUE first-passage
measure, or another small-mark/continuous receiving estimate that
keeps its posterior weight and the exact CPB transport/fold clocks.
Pure-jump creeping and time-atomic boundary hits must be treated
explicitly. Until that input is proved, this is a precise reduction
of the unrestricted gate, not its solution.

## Exact sources and audit packet

- GBC27 v1,
  `alternative_full_even_row_gaussian_brier_clock.md`,
  `bc0082d3b62cf82363299596917b2678d0482ca8`, for SGC3--7 and
  the exact Gaussian copy convention.
- GEC27 v1,
  `audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`,
  `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`, for the same-bound
  native law, true fold/flip estimates, coarse/fine faces, and
  fixed-alpha limiting order. Its Gamma<1 averaging theorem is
  not invoked to prove SGC11.
- GRD27 v1,
  `audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`,
  `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`, for the exact
  sender/receiver cancellation, gray overshoots, and atomic secants.

The independent audit should check the division of the same full
generator, that no positive large receiver term is retained after
its sink is canceled, and that the remaining SGC10 premise is
explicitly unresolved. The unrestricted target is unchanged.
