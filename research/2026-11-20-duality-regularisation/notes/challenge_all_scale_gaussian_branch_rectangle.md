# An unrevealed Gaussian branch at every original scale

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **AGR34**, version 2 (provenance clarification only).
The exact first version is preserved as
`versions/challenge_all_scale_gaussian_branch_rectangle_ab02305.md`,
blob **ab02305b2aeab71aa59700ce6caee519ec0631a6**.
Status: original-law branch decomposition and finite-cap signed rectangle
with an all-scale positive Renyi/height-gap action. Independent audit
requested. The strict operational-history payment remains open.

## 1. Purpose and exact inputs

ULR34 obtains a positive common-Gaussian action when the corresponding
physical clock is averaged rather than revealed. A fixed large-Q
region was convenient but left a scale mismatch with very small
operational histories. There is no need to leave a rough residual
inside the unrevealed branch: extract a smaller common Gaussian
component at EVERY original Q, reveal only the residual branch clock,
and retain the Gaussian component as an averaged physical generator.

The exact inputs are:

- ULR34, `challenge_unrevealed_large_clock_renyi_action.md`, blob
  **36798783f02a22e0aa7a5b01676a3ffd028d6bb5**;
- LHG34, `challenge_large_gaussian_exact_height_gap.md`, blob
  **57504e3a27bd5c1baf718f14810979e324f1e0bf**;
- SLR34, `challenge_small_clock_large_renyi_rectangle.md`, blob
  **2a475f37bd602f0d1535cb8921ff180c380321c5**;
- the actual finite-cap HC rectangle, blob
  **5352fbe7d36674c77cd31754d1a9e06c1c580301**;
- actual KW/germ construction, blob
  **9bfb5918afe47d56e99dd4c26581d91708f5ecf4**, and the signed
  no-log V18 action, blob **b4f1effbab70812ee7018ccef8cd7cf6eda44092**.

The physical path and its original native coefficient selector remain
unchanged. The branch label below is appended by conditional
randomization AFTER the existing endpoint is sampled. It is not a
replacement physical process or an extra feedback choice.

The inherited construction `research/2026-11-01-window/direct_common_gaussian_branch.md`
(CGB), exact blob **80fab081b5b381c45b4f965b603d7c10566df99d**, was
subsequently recovered by the root and read completely for this
provenance check. CGB2 already extracts a common Gaussian branch at a
normalized original clock by endpoint Radon--Nikodym randomization;
CGB1--2 identify its deterministic compensator on the unchanged actual
law. That branch-marking mechanism is inherited. The present combination
uses a HALF floor to preserve uniformly positive residual Gaussian
tilts, conditions only on the residual Q clock, and places the new
power-height N+R action on the unrevealed Gaussian branch at ALL scales.
CGB3's warning about future response and differing physical priors
continues to apply; AGR does not bypass it when stating the remaining
physical-to-operational history obligation.

## 2. A uniform half-floor preserves the residual tilt

At the ORIGINAL exogenous variance mark Q the genuine endpoint density
is

    P_(z,Q)(dw)=f_(z,Q)(w/sqrt(theta_(z,Q)))
                                  gamma_(theta_(z,Q) I)(w)dw,
    0<a_-<=f_(z,Q)<=a_+,
    c_-Q<=theta_(z,Q)<=c_+Q.                          (AGR1)

All retained original history labels are included in z. The row is
even in w. Put

    G_Q(dw)=gamma_(c_- Q I)(w)dw,
    c=(1/2)min(1,a_-(c_-/c_+)^(d/2)),   0<c<=1/2.     (AGR2)

Since gamma_(c_-Q)/gamma_theta<=(c_+/c_-)^(d/2),

    P_(z,Q)=c G_Q+(1-c)R_(z,Q),                       (AGR3)

where R is a probability row and, relative to the SAME transported
Gaussian gamma_theta, its tilt f_R obeys

    a_-/[2(1-c)]<=f_R<=a_+/(1-c).                    (AGR4)

It is even, and theta/Q retains the same structural interval. Therefore
the residual row still admits the inherited actual SDR or PMG bridge
with structural uniform ellipticity. In particular subtracting the
Gaussian component has not destroyed the lower bound required by the
residual bridge. The smaller half-floor in AGR2 is essential here.

Integrated over the original mark measure, the removed physical
Gaussian component has a constant multiple of the full stable velocity
kernel. The remaining physical Levy kernel lies between one half of
the original kernel and the original kernel. No physical receiving
tail is deleted.

## 3. Append a branch label on the existing endpoint law

Attach independent fresh uniforms to the countably many original
Poisson atoms, using a countable finite-band exhaustion if desired.
Given the original incoming history, Q and actual endpoint w, label
the atom G with probability

    c (dG_Q/dP_(z,Q))(w),                             (AGR5)

and R otherwise. The probability lies in [0,1/2] by the chosen floor.
The original path, endpoint and coefficient history are untouched.
Conditional on the original incoming history and Q,

    P(label=G,w in dw)=c G_Q(dw),
    P(label=R,w in dw)=(1-c)R_(z,Q)(dw).               (AGR6)

Thus the JOINT marked point process which retains (Q,w) on G atoms
and only Q on R atoms has deterministic compensator

    dt [c nu_a(dQ)G_Q(dw) on G
                         +(1-c)nu_a(dQ) on R],
    nu_a(dQ)=c_a Q^(-1-a)dQ,  a=sigma/2.              (AGR7)

Here the residual endpoints are omitted only from this clock-mark
space; they remain present in the physical history and row R.

On every finite collection of finite-rate mark bands, the counting
exponential is a true martingale and its conditional Laplace functional
after a deterministic time equals that of the deterministic measure
in AGR7. Hence the marked process is Poisson relative to the enlarged
actual past. Passing through the countable sigma-finite bands proves
the same assertion for the complete marked measure. In particular,

- the complete Gaussian marked driver has intensity c nu_a(dQ)G_Q(dw);
- the residual Q clock has intensity (1-c)nu_a(dQ);
- these two clock/driver measures are independent Poisson measures;
- their future increments are independent of the actual enlarged past.

This does NOT assert independence of the residual endpoint path from
the Gaussian driver: residual endpoints and future coefficients may
respond to past Gaussian increments. The original control need not
read the newly attached labels.

The usual disintegration over these branch drivers is an equivalent
description of this SAME augmented original joint law. It is not an
existence or uniqueness claim for a newly chosen rough SDE.

## 4. Reveal only the residual Q clock

Condition on the full residual Q clock through T+R. Keep the Gaussian
driver and residual endpoint seeds unrevealed. The Gaussian physical
endpoint compensator remains exactly c nu_a(dQ)G_Q(dw)dt.

Here is the compensator argument without an anticipative assertion.
First take a bounded nonnegative cylinder of finitely many finite
residual Q-bands. Its conditional-expectation martingale Y has jumps
only at residual-clock atoms. A localized Gaussian-branch compensated
test M has jumps only at G atoms, so [M,Y]=0. The product formula and
bounded clock tilts preserve the Gaussian compensated identity.
Finite-band monotone classes and disintegration give the result under
the full residual clock. For infinite Gaussian activity, first use
finite Gaussian Q-bands and compact classical velocity tests, then
pass their original even-compensated limits. The argument never
conditions on the future Gaussian endpoint marks themselves.

The same future-independence statement also preserves the actual
residual endpoint row at a distinguished residual Q atom. Its
inserted-atom Palm law has ORIGINAL rate (1-c)nu_a(dQ) and actual
endpoint row R_(z,Q), with the incoming history and all full receivers
retained. The current base posterior is computed before insertion of
that atom, exactly as in HC/SLR.

## 5. Residual-clock observation and actual residual bridges

Define S^R from the residual Q clock and use the heat matrix

    Sigma^R_(t,r)=int_(0,r](-sI,I)^T(-sI,I)dS^R_(t+s),
    C^R_(t,r)=b Sigma^R_(t,r).                        (AGR8)

S^R is a stable subordinator of index a and intensity scale 1-c.
Its positive-lag Gramians have the same intrinsic almost-sure floor
and inverse moments as the original clock, with changed structural
constants. They are increasing in r in current inverse-sheared
coordinates. The full future residual clock is retained after any
physical source-box exit.

At each residual Q atom attach the chosen actual bridge for the
residual tilt f_R, conditional on its existing physical endpoint.
With fraction s and operational amount eta=Qs, the observer uses

    b[Gamma^R_(t,r)+Q(1-s)D_rD_r^T].                 (AGR9)

The residual endpoint has not been changed. Its normalized bracket
matrix has structural bounds lambda_R I<=A_R<=Lambda_R I. Let
Delta_R=Lambda_R-lambda_R. Choose b under the residual incoming-heat
restriction and b<=lambda_R/[4(2p+1)]. The existing local action gives

    d_s E>=c_F Q I ds+eta_p dS
                            -(Delta_R/4)Q kappa_s E ds,
    c_F=lambda_R/[4(2p+1)], eta_p=1/[2(p+1)].          (AGR10)

The complete base-frame entrance Bregman is retained, and its only
frame debit is the literal frozen incoming heat on THIS residual
bridge, bounded by its actual risk-log history. No previously computed
history for the unsplit row is relabeled as a residual history.

## 6. All-scale Gaussian physical action and the exact signed mean

At physical traces the conditional incoming populations average the
entire Gaussian branch. Use the capped native heights, base observer
and first variations from HC/SLR. At each original Q, ULR/LHG give
the EXACT common-branch identity

    X_(G_Q)-D_(G_Q)=N_Q+R_Q>=0.                       (AGR11)

N_Q is the Hellinger Renyi action ULR12, and R_Q is the actual
receiving-height gap LHG3. These are physical dt contributions. There
is no Gaussian-branch auxiliary bridge, observer copy or B_ent.

Their signed native means join the residual bridge means to give

    c int nu_a(dQ)(G_Q u-u)
       +(1-c)int nu_a(dQ)(R_(z,Q)u-u)
        =int nu_a(dQ)(P_(z,Q)u-u)=L_original u.        (AGR12)

Every term is tested in the SAME base observer before this original
even compensation. Adding the physical height derivative therefore
gives exactly -c0 E+R_phys, c0=p tau A_j and R_phys>=0, as in HC9.
There is NO finite residual relative loss c_res: the unrevealed
physical branch is purely common Gaussian, and the complete residual
row is handled by its actual bridge.

For rigor, establish AGR11--12 first on finite Q-bands. At the finite
classical capped stage and fixed positive lag, the symmetric paired
small-Q action is O(Q), with Gaussian tail control outside a fixed
classical source neighborhood. The observer and its derivatives are
smooth and have the fixed-window integrable Gaussian bounds.
Thus the full signed Gaussian native generator is passed in its
ordinary even-compensated convention. At large Q the capped features
and first variations are bounded and the rate is finite; no first
moment of Q is used. The nonnegative N_Q and R_Q then pass by monotone
convergence over the same exhausting bands. This identifies their
sum with the finite source-subtracted action, rather than silently
integrating two divergent signed pieces.

At finite localization, the common-carrier cap gives a further direct
check: log(T0(y+D_rw)/T0(y)) is bounded, its small w derivative is
bounded on compact source localization by Gaussian posterior formulas,
and N_Q<=C min(Q,1) at this stage. These constants need not be uniform
in j or in the fine lag; the final signed estimate is what supplies
uniform bounds at a fixed positive native lag.

## 7. The all-scale finite-cap rectangle

Use the capped heights and parameters of SLR1--2, with any p>0.
Fill only residual-clock atoms. This completed length is finite
almost surely on finite horizons, though its expectation need not be
finite. The honest residual-clock stop S^R>N may be used exactly as
in the inherited graph localization: retain the entire crossing
residual mark, apply its source, then remove its parent. Its total
entropy allowance is at most C_M R P(S^R_T>N), which tends to zero.
The future observer clock is never stopped. Full physical source-box
exits, including Gaussian-branch exits, retain their actual receiving
value before the same legitimate removal secant.

Let C_R^psi,F_R^psi,A_R(0) denote respectively the current coarse face,
fine face and initial age potential for this RESIDUAL-clock observer,
with psi(t)=exp(-gamma t). Let I_R^psi,S_R^psi,B_R^psi be the positive
residual-bridge Fisher, tested source and full entrance integrals, with
their original (1-c)nu_a(dQ) Palm rate. Let H_R,act^psi and
H_R,old,log^psi be its literal linear actual and risk-log frozen
incoming histories. Let

    N_G^psi=int psi(t)dt int_epsilon^R dr
                      E_residualclock int_0^infinity N_Q nu_a(dQ),
    R_G^psi=int psi(t)dt int_epsilon^R dr
                      E_residualclock int_0^infinity R_Q nu_a(dQ). (AGR13)

The structural coefficient c multiplying their actual physical rate
has deliberately been left outside these definitions. It occurs once
in the theorem below. The physical relative source clock is c0=p tau A_j.

The same characteristic boundary identity and residual-clock age
monotonicity as HC/SLR prove

    [1-(gamma+c0)R] C_R^psi+A_R(0)
       +c_F I_R^psi+eta_p S_R^psi+B_R^psi+R_phys^psi
       +c N_G^psi+c R_G^psi
      <=F_R^psi+(M_pair,M R/2)exp(-gamma T)
         +(Delta_R/4)H_R,act^psi
         +C_heat,R b H_R,old,log^psi+Exit_M.           (AGR14)

At gamma=1/(4R), c0R<=1/4 leaves at least half the same coarse face.
All residual bridge terms and both Gaussian physical terms are on
ONE augmented original law, with no duplicated scalar curvature.
The only entropy experiment change is that the Gaussian branch is
averaged rather than revealed.

For p<1 the exact cap error remains (1+tau M)^(-p), as in SLR17.
The same scalar order, j first at fixed alpha,M,positive lag, then M,
then a justified native fine-window limit, is available. Favorable
all-scale N_G and R_G are retained by their nonnegative numerical
liminf values. The old p>2 absolute-history certificate is not invoked
for p<1.

## 8. What is new, and the remaining decisive inequality

AGR14 retains a common Gaussian PHYSICAL action at every velocity
scale, with no finite-rate residual loss and no large-mark observer
cutoff. It therefore removes the fixed-L scale mismatch in SLR.
SRC34 applies to each N_Q and on any common source carrier, while LHG's
extreme-ratio tests keep the actual receiving-height/source gap.

The remaining task is still substantive: compare the two ACTUAL
residual operational histories with a strict fraction of the same
coarse face, Fisher/source reserves and all-scale Gaussian N+R.
Physical Gaussian action is integrated in dt, whereas residual
operational histories have their inserted-atom/filled-clock carrier.
One cannot identify them pointwise, commute their rough residual rows,
or multiply a favorable source by an inverse age for free. The new
all-scale branch permits a correctly scaled comparison; this note
does not yet prove that comparison or the unrestricted theorem.
