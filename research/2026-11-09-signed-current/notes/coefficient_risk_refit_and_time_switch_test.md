# Coefficient-weighted risk: exact refit and the time-switch test

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.

Status: **written auxiliary identities and a method obstruction; independent
review requested.** This note does not construct a potential satisfying CRP4
and does not decide the target. In particular, the time-switch test concerns
potentials claimed from a generic measurable row and the native field ledger.
It does not refute a potential using additional structure of FPR's specific
folded-Pucci row.

## 1. Exact setting and frozen inputs

The target is unchanged in `docs/research/TARGET.md`. The current native
reduction is OSW/VSW, with one unchanged physical law and the remaining signed
fully observed current. The frozen source versions used here are:

- CRP, `research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md`,
  Git blob `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5`.
- OSW, `research/2026-11-08-endpoint-communication/notes/original_law_two_source_student_ledger.md`,
  Git blob `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`.
- VSW, `research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md`,
  Git blob `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`.
- FOS, `research/2026-11-08-endpoint-communication/notes/fixed_common_hunt_input_for_student_ledger.md`,
  Git blob `e59fbe5b3beaa2ae2de2892eb043fef18a75efb7`.

The exact source and matching CRP audit were read. The identities below are
reconstructed directly. The labels are frozen only in the auxiliary channel
calculation; no frozen-label property is imposed on the live native field.

## 2. Optimizing the coefficient-weighted predictor changes the current

Let a joint probability law carry a bounded label `0<=F<=1`, an observation
`O`, and a latent coefficient `0<=K<=M`. The coefficient may depend arbitrarily
on the latent phase and label. Write, at each observed point,

    u=E[F|O],       a=E[K|O],       b=Cov(F,K|O).

On `{a>0}`, set

    v=E[KF|O]/a=u+b/a;

on `{a=0}`, put `v=u`. Since `K>=0`, `a=0` implies `K=0` conditionally and
also `b=0`, so this convention loses no term. Let

    Q=E[K(F-u)^2],
    Q_opt=E[K(F-v)^2],
    C=E[a(v-u)^2]=E[1_{a>0} b^2/a].                 (WPR1)

The conditional Pythagorean identity gives

    Q=Q_opt+C,       0<=Q_opt<=Q<=M r,
    r=E[(F-u)^2].                                    (WPR2)

Now evolve only the observation by a common finite convolution channel with
probability `Gamma`, generator

    B phi(o)=int Gamma(dw)[phi(o+w)-phi(o)].

The labels `F,K` are held fixed. Write `P_s` for the observed probability
density, `u_s` and `v_s` for its two predictors, and assume a positive smooth
initial observation so that the following finite-channel differentiations
can first be made with localized bounded tests. Put

    G_s=P_s*Gamma,      G_F,s=(P_s u_s)*Gamma,
    T_K(u)=E int Gamma(dw) K
                  [2(F-u(O)) Delta_w u(O)-(Delta_w u(O))^2].

The derivative of the native predictor is

    partial_s u_s=(G_F,s-u_s G_s)/P_s.                (WPR3)

Consequently the complete weighted-risk derivative is

    Q'=-T_K(u)-2 int b_s(G_F,s-u_s G_s)do.             (WPR4)

This is CRP12, with its receiving refit retained. For the optimized predictor,
the envelope derivative has no predictor term, because
`E[K(F-v_s)|O]=0`. It is instead

    Q_opt'=E int Gamma(dw)K(Delta_w v_s(O))^2>=0.      (WPR5)

Thus optimizing the weighted predictor does remove the refit from its own
derivative, but simultaneously replaces `u` by `v` and removes the conditional
covariance from that current. It does not give `Q_opt'=-T_K(u)`.

Combining (WPR2), (WPR4) and (WPR5) yields the exact residual identity

    T_K(u)=-C'
            -E int Gamma(dw)K(Delta_w v_s(O))^2
            -2 int b_s(G_F,s-u_s G_s)do.              (WPR6)

The same receiving refit therefore reappears when returning to the native
predictor. No sign has been assigned to the last term. This calculation uses
only a finite common observation channel, not the physical time generator.
The physical mark-diagonal mismatch from CRP3 is unchanged.

### Proof details

Conditionally expanding `F-u=(F-v)+(v-u)` gives (WPR2), because the cross term
has conditional expectation zero. For a moving predictor `w_s`, fixed-predictor
channel evolution changes `E[K(F-w_s(O))^2]` by

    E int Gamma(dw)K[(F-w_s(O+w))^2-(F-w_s(O))^2].

Expanding the square gives `-T_K(w_s)`. Differentiating the predictor adds
`-2E[K(F-w_s) partial_s w_s]`. For `w_s=u_s`, the latter is the second term
in (WPR4), by (WPR3). For `w_s=v_s`, it vanishes; the linear part of
`T_K(v_s)` also vanishes conditionally, leaving (WPR5). This proves all signs
and coefficients in (WPR6). One can also use finite observation spaces, where
these are ordinary differentiable finite sums and no analytic limit is needed.

## 3. A no-atom condition for instantaneous coefficient potentials

Suppose a proposed native potential is evaluated pointwise from the current
coefficient row as well as the current phase law and observation. If the
physical row can switch at a deterministic time while those latter inputs
are continuous, the potential may have a jump. This is already an obstruction
to the signed-measure version of CRP4.

Precisely, fix a positive copy floor and a diagonal `L=t+tau`. Suppose the
current `T_hat d tau` and the clock `b(tau)R d tau` have no atom at `tau_*`,
and the proposed error measure has no atom there. The required inequality

    T_hat d tau<=-dQ+b R d tau+dE                     (SW1)

then implies, by evaluating both measures on the singleton `{tau_*}`,

    Q(tau_*+)-Q(tau_*-)<=0.                           (SW2)

Thus an upward potential jump must be explicitly paid. A discontinuity of an
admissible coefficient is not itself a jump of the physical path, field drift
integral or expected field bracket. The native ledger cannot be assumed to
contain the missing atom.

In particular, the simple coefficient-weighted proposal

    Q(t,tau)=c(t)r_1(t,tau)                            (SW3)

fails this local test if a scalar coefficient `c(t)` decreases in forward
physical time. Along the backward diagonal it increases, while `r_1` remains
continuous. At a point with positive risk the resulting atom of `dQ` is
strictly positive. The size bound `0<=Q<=Lambda r_1` and the fine trace can
both hold while (SW1) fails.

This failure is present even when the row's coefficient covariance vanishes:
for a deterministic scalar multiplier, `Cov(F,c(t)|O)=0`. There is no
counterexample to a signed-current theorem here; the particular extra
potential has created variation that was absent from the current.

### An admissible smooth field demonstrating the coefficient issue

Take `d=1`, `0<sigma<2`, a positive bounded piecewise constant scalar `c(t)`,
and the full even row

    K(t,x,v,v+w)=c(t)|w|^{-1-sigma}.

Choose a smooth bounded field independent of `t,x`, for example

    F(v)=(1+epsilon sin v)/2,       0<epsilon<1.

The full nonlocal integral is well defined and bounded, since the symmetric
second difference is `O(w^2)` near zero and `F` is bounded at infinity. Set
`h=-L_c F`. Then `F` is a bounded classical solution of the target equation,
with a bounded measurable source, even across a deterministic jump of `c`.
No derivative of `c` occurs in the equation.

For the actual additive stable velocity law with deterministic multiplier
`c(t)`, the field process has a continuous drift integral and an expected
jump bracket absolutely continuous in time. At a deterministic coefficient
switch there is almost surely no physical jump. For a nondegenerate phase
prior and a positive copy scale, the smoothed conditional variance of this
nonconstant field is positive and continuous through the switch. Formula
(SW3) therefore has the positive backward-time atom described above.

This example tests the dependence of a proposed potential on coefficients.
It is not a sharp near-bit native family and does not refute the unrestricted
Hölder estimate or a theorem restricted to FPR's particular row.

### Consequence for arbitrary instantaneous row functionals

If a functional of the instantaneous row is intended to obey (SW1) for both
directions of every permitted deterministic row switch, with no coefficient
variation debit, (SW2) forces its value to agree before and after each such
switch whenever the remaining inputs are held at the same limiting values.
Hence a genuinely row-dependent instantaneous functional requires an actual
structural restriction, a causal evolution, or an additional paid variation
term. Replacing a rough row by a time-smoothed row does not by itself provide
a uniform estimate for that variation.

## 4. The exact fine-trace requirement in the conditional closure

This is a minor relaxation of CRP's sufficient criterion, useful when testing
a causal potential. It is not a new current estimate.

Suppose the established native inequality is

    dR<=T_hat d tau+h R d tau+dN,

where `h>=0` is structurally integrable and the `L`-averaged total mass of `N`
is at most `C delta_alpha`. Suppose a jointly measurable potential `Q_L` is
locally BV at every positive floor, `Q_L>=0`, and it satisfies (SW1), where
`b>=0` has a structural integrable bound and the `L`-averaged mass of `E` is
at most `C delta_alpha`. Assume local integrability of `R+Q` in `L`, the
actual endpoint representatives, and

    liminf_(tau0 down to 0)
       int_2^3 [R_L(tau0)+Q_L(tau0)]dL<=C delta_alpha. (TR1)

For every floor in a sequence realizing this liminf, signed-measure Gronwall
applied to `S=R+Q>=R` gives

    int_2^3 R_L(tau_c)dL
       <=exp(int(h+b))
          [int_2^3 S_L(tau0)dL+C delta_alpha].

Passing to that sequence gives an `O(delta_alpha)` coarse risk, contradicting
the structural coarse floor when `delta_alpha->0`. No pointwise upper bound
of `Q` by `R` was used away from the fine face.

In particular, an averaged bound `Q<=C_alpha R^theta`, with `theta>0` and
finite `C_alpha` at each fixed alpha, supplies a zero fine trace whenever
the original fine risk tends to zero and is uniformly bounded. Its constant
need not be uniform in alpha because the fine-copy limit precedes the
alpha limit. The derivative clocks and error bounds must still be structural.
An arbitrary bounded potential does not suffice: its fine trace must meet
(TR1).

## 5. Remaining mathematical obligation and next test

The useful outcome is that optimizing the coefficient-weighted posterior has
an explicit unpaid residual, and arbitrary instantaneous coefficient
variation has a precise signed-measure obstruction. The potential route must
therefore exploit more than the size bound of weighted risk.

The next executable test is a causal potential evolved by the fixed full
physical generator, so that coefficient changes enter through the generator
instead of through `partial_t q`. It must align the physical mark diagonal,
retain the residual in (WPR6) or genuinely replace it, and satisfy the actual
fine trace (TR1). No such potential has been constructed in this note.
