# Curvature-selected marks: sharp absorption and a Hellinger clock

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.

Status: **proved frozen-observation algebra and conditional experiment lemma;
independent review requested.** A complete native history potential is not
constructed. The preservation of the score bound after adaptive observation
history is an explicit unresolved premise, not a conclusion of this note.

## 1. Mark and channel conventions

Fix one observed phase `z`, a binary tag `I`, and its posterior `u=P(I=1|z)`.
Write `U=u(1-u)`. At each even mark pair `w,-w`, let the residual colored
coefficients be `eta_0,eta_1` with `0<=eta_i<=M`; these coefficients are equal
at the two signs. A deterministic source channel of coefficient `c0>0` has
the same even mark reference measure. Its channel flag is distinguished from
the residual channel if a mark is revealed. This distinction matters: merely
merging the two channel flags changes the information experiment.

Set

    a=(1-u)eta_0+u eta_1,
    c=Cov(I,eta|z)=U(eta_1-eta_0),
    d=[u(z+w)+u(z-w)-2u(z)]/2,
    e=[(u(z+w)-u(z))^2+(u(z-w)-u(z))^2]/2.

Thus `e>=d^2`. If `a>0`, the posterior after revealing a residual mark is
`beta=u+c/a`. The incoming revelation and total receiving hiding quantities
for the pair are

    G=c^2/a,
    J=a[(beta-u(z+w))^2+(beta-u(z-w))^2]/2+c0 e,
    T=2cd-(a+c0)e=G-J.                              (CSM1)

The floor's incoming revelation is zero, while its receiving hiding is
`c0 e`. These are exact frozen-prior identities; no time derivative is used.
When `a=0`, `c=0` and `T=-c0 e<=0`; use `G=0` in that case.

The native use-point is the finite-mark part of VSW30 with the retained
Pearson source penalty included. The reference measure there is
`H^(-sigma)Gamma_H(dw)`. The negative constant stable square remains separate
and favorable. The calculation also applies to a stable reference measure
when a genuine deterministic floor is available in the same marked identity.

## 2. A sharp pointwise absorption constant

For every `C>=M/c0`,

    T<=C J.                                         (CSM2)

For `a>0`, completion of a square gives

    C J-T
      =(C/a)[c-a(C+1)d/C]^2
        +(C+1)(c0-a/C)d^2
        +(C+1)(a+c0)(e-d^2)>=0.                     (CSM3)

The constant `M/c0` is sharp for this unrestricted pointwise algebra. To see
the limiting equality mechanism, take `e=d^2`, let `a` approach `M` from below
with a small nonzero coefficient contrast, and choose
`c=a(C+1)d/C`. All posterior values stay in `(0,1)` when `d` is sufficiently
small. The coefficient interval can be respected, for instance by taking
both `eta_i` near `M` and then letting their contrast tend to zero.

For comparison, if the floor penalty is *not* included in the left-side
current, the sharp sufficient constant becomes

    C=(M+sqrt(M^2+4 M c0))/(2c0),

equivalently `c0 C^2>=M(C+1)`. This is the distinction between controlling
`2cd-ae` and the already source-penalized `T` in (CSM1).

Define the same selector for the two signs and both channel flags by

    p(z,w)=T_+/(C J) if J>0, and p=0 if J=0.          (CSM4)

Then `0<=p<=1`, the selector is increment-even, and

    T_+=C p J.                                      (CSM5)

Thus retaining only the selected marked hiding loss still pays the entire
positive paired current. This statement is algebraic; it does not declare
the selected receiving rows to be the original physical law.

## 3. Selected coefficient information is bounded by relative curvature

The Hellinger intensity between the two selected residual mark rates is

    chi=p(sqrt(eta_1)-sqrt(eta_0))^2.                (CSM6)

The floor channel has zero Hellinger contrast because its selected rate
`p c0` is the same for both tags at the fixed readout. The common selector
factor cancels from the nonzero residual likelihood ratio. Its dependence on
the readout still matters when that readout evolves or is conditioned on.

On `0<u<1`,

    chi<=min{M, (M+c0)|delta_w^2 u|/[u(1-u)]}.         (CSM7)

Here `delta_w^2 u=2d`. At `u=0,1`, set `p=chi=0`, since `T<=0`; the
hypothetical coefficient of an absent tag is then irrelevant.

To prove (CSM7), first use

    (sqrt(eta_1)-sqrt(eta_0))^2
       <=(eta_1-eta_0)^2/(eta_0+eta_1)
       <=(eta_1-eta_0)^2/a=G/U^2.

On the selected positive-current set, `G=T+J` and (CSM4) imply

    pG=pT+T/C<=(1+1/C)T
       <=2M(1+1/C)U|d|.

Take `C=M/c0` and divide by `U^2`. The separate bound `chi<=M` follows
directly from (CSM6). This proves the stated coefficient and requires no
positive lower bound on each residual `eta_i`.

### Raw selected counts need not be finite

This selector pays information, not necessarily the number of small marks.
For example, at a posterior critical point let

    u(z)=1/2,      u(z+w)=u(z-w)=1/2+gamma |w|^2,
    a=M/2,
    eta_0=a-2(a+c0)gamma|w|^2,
    eta_1=a+2(a+c0)gamma|w|^2.

For sufficiently small marks these rates lie in `[0,M]`. Then `e=d^2`,
`c=(a+c0)d`, and (CSM4) gives `p=a/M=1/2`. The selected raw stable-mark
count is infinite, while `chi=O(|w|^4)` is integrable against
`|w|^(-d-sigma)dw` for every `0<sigma<2`. A no-event-count argument is
therefore not justified by this selector.

## 4. The genuine-copy score gives a positive-floor information clock

Suppose the two positive observed colored densities satisfy, for a scale
`ell>0`,

    |D_v P_i|<=A1 ell^(-1)P_i,
    |D_v^2 P_i|<=A2 ell^(-2)P_i.                     (CSM8)

The constants do not depend on the colored priors. Put `u=P_1/(P_0+P_1)`.
The log-odds `ellog=log(P_1/P_0)` have relative first and second derivative
bounds at the same scale. The logistic identities then give

    |D_v^2 u|<=C ell^(-2)u(1-u),
    u(z+theta w)(1-u(z+theta w))
       <=exp(C|w|/ell)u(z)(1-u(z)).                  (CSM9)

Taylor's symmetric remainder proves

    |delta_w^2 u|/[u(1-u)]<=C |w|^2/ell^2,
                                      |w|<=ell.

Combining this with (CSM7) yields

    chi(z,w)<=C min{|w|^2/ell^2,1},
    int chi(z,w)|w|^(-d-sigma)dw<=C ell^(-sigma).     (CSM10)

The radial integration is explicit: its two parts are proportional to
`ell^(-sigma)/(2-sigma)` and `ell^(-sigma)/sigma`.

For the genuine joint kinetic copy, the inherited SFC/CBR score hypothesis is
`ell=tau^(1/sigma)`. A further common independent Student velocity convolution
preserves (CSM8), because the derivatives may remain on the original copied
densities. Consequently

    int chi nu<=C/tau.                               (CSM11)

PSR's stable domination `H^(-sigma)Gamma_H<=C nu` gives the same upper bound
when the reference measure in (CSM6) is the native Pearson receiving measure.
No factor `H^(-sigma)` remains in this information bound.

The source inputs for this step were read in full:

- CBR, `research/2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  blob `5dd3b3572b229db29b7b87e036d95964a0d24507`, CBR1--2;
- SFC, `research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, SFC2;
- PSR v2, blob `b977412115d5499523cc2c73fcad1b98b5ebd48a`, PSR13;
- VSW, blob `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`, VSW30.

This is a pointwise-in-readout, positive-copy-scale bound. It is not asserted
after an arbitrary history reveal that may destroy (CSM8).

## 5. A conditional experiment lemma replaces a no-event floor

Here is a precise way an information bound could retain a risk floor even
when selected raw counts are infinite. Consider a binary experiment with
prior `u` and two conditional history laws `P_0,P_1`. If their Hellinger
affinity is

    A(P_0,P_1)=int sqrt(dP_0 dP_1),

then the posterior Brier risk satisfies

    E Var(I|history)>=u(1-u) A(P_0,P_1)^2.           (CSM12)

Indeed, relative to any common dominating measure, the left side divided by
`u(1-u)` is `int p_0 p_1/[(1-u)p_0+u p_1]`. Cauchy--Schwarz bounds this from
below by `(int sqrt(p_0p_1))^2`, since the mixture has mass one.

For a finite-rate marked point-process observation, suppose its two
tag-conditioned predictable intensities, expressed as functions of the SAME
observed history, are `lambda_0(s,w),lambda_1(s,w)`. If

    int ds int (sqrt(lambda_1)-sqrt(lambda_0))^2 dw<=B (CSM13)

for every relevant history, with deterministic finite `B`, the usual finite
point-process likelihood expansion gives

    A(P_0,P_1)>=exp(-B/2),
    E Var(I|history)>=exp(-B)u(1-u).                 (CSM14)

One direct verification writes the geometric mean of the two likelihoods as
the likelihood with predictable intensity `sqrt(lambda_0 lambda_1)`, times
`exp[-(1/2)int(sqrt(lambda_1)-sqrt(lambda_0))^2]`. The geometric-intensity law
has mass one for a finite bounded-rate truncation. Zero rates cause no extra
term; histories impossible under one tag contribute zero affinity. This
proves the inequality first on such truncations.

For a pre-existing full observation law with increasing finite mark-cutoff
sigma-fields, a uniform (CSM14) passes to the full history by martingale
convergence of the bounded posterior. Thus an infinite raw mark count does
not itself prevent a risk floor. The point-process laws, cutoff consistency,
predictable intensities, and UNIFORM bound (CSM13) must be established; they
are premises of this lemma.

If the score bound (CSM8) and the fixed structural coefficient bounds persist
under the augmented filtering history, recomputing the selector yields
`B<=C int ds/tau(s)`. A window of length

    h(tau) approximately H(tau)^sigma
           =epsilon_0^sigma tau/log(e/tau)^(p sigma)

with comparable copy age throughout then has

    B<=C h(tau)/tau
      <=C epsilon_0^sigma/log(e/tau)^(p sigma).        (CSM15)

This would preserve a structural coarse risk floor without a no-event atom.
It is an implication, not an established native adaptive-history theorem.

## 6. Unresolved adaptive and temporal interfaces

The selector in (CSM4) depends on the current posterior and its paired
increments. If it depends on the actual noisy readout, conditioning on its
past reveals can correlate that readout noise with the latent phase. The
common-convolution score bound cannot then be assumed unchanged. If instead
an independent fresh readout is used for selection, its averaging can change
the mark-diagonal current. Future-history conditioning also tilts physical
rows, as in the exact chronology/clock tests of this window.

Therefore the missing step is concrete: construct one actual or explicitly
justified auxiliary observation experiment for which its two conditional
intensities obey (CSM13), while the selected hiding loss is the same one
appearing in the native signed current. Its physical-time, copy-time,
selector, and upper-window forgetting terms must all be retained. A bound
for the initial unconditioned posterior is not that construction.

The new verified content is the sharp absorption constant, the explicit
curvature selector, the summable mark-information bound, and the precise
conditional risk-floor criterion. None supplies the complete potential
derivative required by CRP.
