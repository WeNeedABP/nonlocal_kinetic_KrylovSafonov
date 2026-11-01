# A uniform prelimit entropy gate can reach the actual Borel limit source

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: conditional transfer theorem and recovered exact source interface.
The required uniform Markov-law entropy bound is NOT proved here. This
note explains how such a bound could be used without Markovizing the
relaxed limiting law or assuming continuity of its signed current.

## PMS1. Where common-state laws are actually available

The complete sources recovered and read are:

* `../../sharp_profile_relaxed_martingale_realization_20261027a.md`
  (MRP), Git blob 24bf43568433987c8b6f000bae1ca60d227d8b25.
* `../2026-10-28-continuation/row_original_classical_martingale_realization.md`
  (ROR), Git blob e1d7c45d9de47a7899638bd64c6e40d005e209c3.
* `../2026-10-30-second-window/root_classical_cylinder_corrector_repair.md`
  (PCR), Git blob 95bd907397a82270b93e66aa7fa0bdcbdca8e842,
  and its independent audit 437045a308e025cd96f44a227cff04ac053aa0ee.

ROR2--4 retain the original classical approximation and construct a
DETERMINISTIC BOREL common-state row: below a microscopic delta_j it is
an additive deterministic stable baseline, and above delta_j it is the
original state-dependent row, realized by finite independent proposals.
This is a canonical time-inhomogeneous Markov law. Its stable constants
are uniform; its phase density at a positive time need not be uniform.
Dropping ROR's additional row-window requirement leaves this construction
valid for the unrestricted target; PCR explicitly uses that alternative.
MRP2 gives another common-field stable-baseline/finite-adaptive realization.

The relaxed-control limit in MRP4--7 is only adapted. MRP explicitly
invokes neither uniqueness nor Markov selection. Conditional averaging
its row under the mixture occupation preserves the uncolored equation;
it does not identify every cohort's conditional future law with one
Markov propagator. Moreover PCR4's optional bounded path corrector changes
the row using a path-dependent Doob integrand, so that branch is NOT
common-state merely because PCR2's initial reference row was common-state.
A prelimit Markov argument must use the ROR/MRP original-classical branch,
or separately prove the needed state reduction for a corrected branch.

## PMS2. The conditional uniform estimate that would suffice

Fix one horizon and a deterministic finite compact A-mark density a(w),
chosen below the structural lower floor with slack. On each common-state
prelimit law mark this same A channel with fresh seeds. The original
unmarked process is unchanged. Let W=2^(-N_A), G=2-W and, for any
Borel acceptance 0<=g(t,z,w)<=1, define

    C_h^g(t)=h^(-1) sum_(A jumps s<=t)
        exp(-(t-s)/h) [W_(s-)/2] g(s,Z_(s-),Delta V_s).

The old population mu is weighted by G and does not depend on g.
The recent population nu_h^g is weighted by C_h^g. Since the total
un-discounted A increment sum is 1-W, one has h nu_h^g<=mu.

Assume a proposed common-state proof yields, for EVERY such prelimit
law and EVERY bounded continuous g in [0,1],

    H_psi(O_R nu_h^g || O_R mu)<=C_R                 (PMS1)

on the fixed spacetime horizon, with constants independent of the
microscopic cutoff, g and h. Here O_R is the fixed rational velocity
observation and the position coordinate is exact. A bound initially
proved with extra retained labels suffices, provided their forgetting
is a common observation: data processing gives PMS1 before passing to
a limit. Thus convergence of an infinite auxiliary B clock need not be
part of the final compactness passage.

This is the conditional premise, not a result of this note. A signed
current estimate without a completed entropy bound is insufficient:
there is no assertion that those currents are lower semicontinuous.

## PMS3. Retain the finite A marking during the existing compactness step

The MRP relaxed-control compactness can retain A counts and marks. The
augmented jump generator has an A component with deterministic density
a(w)dw and update W -> W/2; its remaining component has density K_j-a
and leaves W fixed. The original state still jumps by (0,w) in both
components. Positive channel slack preserves the needed small-jump
bounds in the remaining component. A has finite rate, hence its marked
point process is tight on finite horizons (first localize its marks if
needed), with no deterministic-time atoms.

For one fixed continuous g and fixed h>0, additionally retain C_h^g.
Between A jumps it solves dC=-C dt/h, and its A update is
C -> C+W g(t,z,w)/(2h). Its path is bounded by 1/h and has only the
finite A jumps in addition to this deterministic drift. The A part of
the augmented generator is continuous in (t,z,W,C) for continuous g,
after integration against the finite fixed a(w)dw; ordinary compact
localization handles noncompact state and marks. The remaining controlled
smooth-test generator has the same compact-control continuity used in
MRP4. Thus the augmented martingale identities pass jointly.

The limiting C is the actual cohort functional of the limiting A-marked
path: its deterministic drift and prescribed finite jump updates uniquely
determine it. No alternative postbirth law is selected. The old measure,
receiving source, and recent cohort all belong to that ONE limiting law.
The original sharp profile/tag budgets depend on the unmarked path and
are unaffected by this fresh marking. One may retain a countable family
of continuous acceptance tests and rational h values by a diagonal
subsequence; alternatively, after obtaining the A-marked path, cohort
continuity in h>0 supplies all h from the rational ones.

For fixed h and g, spacetime occupation measures therefore converge
narrowly, including their bounded weights G and C_h^g. The receiving
source also converges: it is the image of the finite incoming A-Campbell
measure under the continuous map (t,z,w)->(t,z+(0,w)), with its continuous
g weight. The usual countably many jump times do not affect dt occupation.

## PMS4. Entropy passes before the Borel source is chosen

Perspective relative entropy H_psi is jointly lower semicontinuous
under narrow convergence of finite positive measures on a Polish space.
For example its convex dual is a supremum of integrals of bounded
continuous tests after the usual bounded truncations; this also covers
unequal masses. The fixed rational velocity convolution preserves narrow
convergence. Hence PMS1 passes to the limiting A-marked law for every
retained continuous acceptance g. No phase density or Markov property
of that limiting law is used.

Now let g be ANY Borel acceptance in [0,1] on the limiting incoming
A-Campbell space, including the carrier/transverse acceptance selected
after the exact readable-bit or singular-source limit is known. Define
that finite measure by

    Lambda_A(dt,dz,dw)
       =E[W_(t-)/2 delta_(Z_(t-))(dz)] a(w)dw dt.

Choose continuous bounded 0<=g_j<=1 with
||g_j-g||_(L1(Lambda_A))->0. Finite Radon regularity supplies this
approximation; no Lebesgue absolute continuity is assumed.

The receiving sources satisfy

    ||S_(g_j)-S_g||_TV<=||g_j-g||_(L1(Lambda_A)).       (PMS2)

The same actual A jump and its actual future are used in both cohorts.
Therefore genuine A compensation and
integral_s^T h^(-1)exp(-(t-s)/h)dt<=1 give

    ||nu_h^(g_j)-nu_h^g||_TV
                    <=||g_j-g||_(L1(Lambda_A)),       (PMS3)

for spacetime cohorts, UNIFORMLY in h. This is simply the total mass
of their positive difference bound transported along actual paths;
no Markov transition or independently translated Palm future is used.
The old mu is exactly the same for all j. Another lower-semicontinuity
passage now proves PMS1 for the Borel g on the actual limit law.

At each fixed h the ratio cap also gives continuity of the regularized
entropy under L1 convergence relative to that fixed mu, but lower
semicontinuity already suffices. Source cutoffs in time or prevelocity
can be included in g, as can a mark-dependent transverse acceptance.

## PMS5. What this removes, and what it does not

If the uniform prelimit ENTROPY estimate PMS1 is proved, the Borel
source chosen only after compactness is not itself an obstruction.
One can pass the entropy first on continuous sources and then recover
the exact limit source by PMS2--3. The limiting law may remain fully
history dependent. Its existing singular-source divergence would then
contradict the transferred bound.

This does not assert that the new conditional Palm-energy estimate
already implies PMS1. Its physical/terminal balances, same observation,
cutoff uniformity, and source terms must still be closed. Nor does it
say that arbitrary Markov families with only measurable coefficients
have a unique infinite-activity law. The available prelimit Markov laws
are the explicit additive-baseline/finite-interlacing constructions
in ROR/MRP. Their uniform estimates, not a Markov claim about the limit,
are the proposed entry point.
