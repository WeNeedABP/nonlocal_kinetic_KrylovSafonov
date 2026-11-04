# Independent audit of the stopped overlap and prelimit localization

Date: 2026-11-04. Auditor: `/root/communication2`.
Verdict: **NO_GAP_FOUND** for the exact auxiliary statements below.

Sources read in full:

- TCO, `defect_tagwise_finite_core_stopping_overlap.md`,
  Git blob `ac64e198416dad58199eb8a0957fe9c14f280ffb`.
- LFR, `counter_localized_finite_core_receiver_bridge.md`,
  Git blob `167e7076eb9b05147b2ee713e3628cba74e33df1`.

MRP2--3 in `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`, were reread verbatim to
check the classical realization, true receiving tail and exit ledger.
The continuous limiting profile is not differentiated in these proofs.

## ASL1. Tagwise endpoint components and the exact stopping time

TCO1--2 correctly weakens OJC/OAI's sufficient common-feedback
assumption. Each of the two literal finite-proposal laws has the same
additive baseline and a uniform compact incoming mass. Its last quiet
interval therefore supplies the same additive submeasure regardless
of its own accepted feedback. Deterministic endpoint marginals may
be transferred through the two tagwise mimics; an arbitrary stopping
law may not. TCO observes this distinction.

For its new stopping experiment, theta and eta are the first and
second selected baseline jump times after T_a. The time
tau=min(eta,theta+h,T_b) is a genuine bounded stopping time in the
actual driving filtration. In particular theta+h is a stopping time
for a fixed positive h, including the infinity convention. The
success condition does not define the law: the other branches remain
in the stopped population. On the successful branch eta-theta lies
in [h/2,h], so tau=eta apart from probability-zero endpoint ties.

The selected-channel first-event intensity is applied to the actual
predictable prefix with no prior selected event. The estimate

    P(Z_(t-) in K, no prior selected event | I=i)
       >= P(Z_(t-) in K | I=i)-P(any prior selected event | I=i)
       >= 3/4-q_h(T_b-T_a) >= 1/2

is valid without independence between the phase and that event.
The constant intensity and independent baseline construction make the
second term exactly bounded as stated. This pays the prefix before
the rare two-jump density is introduced.

## ASL2. Joint time/phase density, rather than a time-erased overlap

For each deterministic first time theta and gap u in [h/2,h], no
potential proposal during the gap has probability exp(-Mu), uniformly
bounded below. On that event the remaining future is the deterministic
additive baseline. Its independent remainder obeys
P(sup|R_v|>epsilon/h)<=C epsilon^(-sigma)h^(1+sigma), so the retained
event has probability at least 1/2 and |R_x|<=epsilon. It is independent
of the selected marks. The bounds hold uniformly in theta,u,prefix.

The terminal map is exactly

    X=x_0+u v_0+u w_1+R_x,
    V=v_0+w_1+w_2+R_v.

Its determinant in (w_1,w_2) is u^d. For X near A e_1 and hV near
-4A e_1, large fixed A makes the first inverse mark point in the
positive e_1 direction and the second in the negative direction.
Both lie in one fixed wide even annulus of radii proportional to 1/h,
with uniform margins over the prefix and retained remainder.

The two actual selected mark densities contribute h^(2d+2sigma),
the inverse Jacobian contributes h^(-d), and integration over first
times theta in [eta-h,eta-h/2] at EACH fixed eta contributes h. Thus
the density is at least c h^(d+1+2sigma) on the COMMON set
J x D_x x h^(-1)D_v. Its velocity volume is proportional to h^(-d).
The two actual tagged JOINT laws of (tau,Z_tau) therefore have common
mass c h^(1+2sigma). This establishes TCO17 for arbitrary common
time-dependent readouts; a merely time-erased phase overlap would
not have sufficed.

No future dynamics follows the second jump in this stopping law.
No tagwise one-time mimic is used to identify its joint distribution.
Splitting the baseline channel only adds independent past jump marks
to the actual driving filtration and does not reveal future noise.

## ASL3. Direct own-law source fidelity

For the literal FCS law, its bootstrap gives the UI decomposition
Y=Y_0+N+B-C with B,C increasing and E B_T=H_r. For every bounded
stopping time rho, optional sampling and C>=0 imply
E Y_rho<=E Y_0+H_r. Since Y=I+(1-2I)U,

    |clip U-I|=clip Y<=Y+dist(U,[0,1]).

The actual range envelope therefore proves TCO18 on Q^r itself.
Combining this with the JOINT stopping component gives
b_alpha+H_r>=c r^(sigma+2sigma^2) in every dimension. In dimension
one the deterministic one-jump full-phase component retains its
stronger exponent sigma(1+sigma). The new higher-dimensional gate
does not require JMT or FSR, although those separate bridges remain
valid.

## ASL4. Exact prelimit classical and null-source interface

MRP2 explicitly supplies ONE global smooth bounded realization on
each growing source cylinder, with approximation at most 2/n, bound
C(1+L_n)^alpha, and true source residual at most C L_n^(alpha-sigma).
Its common time shift and receiving margins are part of that input.
The altered far receiving tail is already included in this residual.
MRP3's upper stable moment estimates depend only on the fixed bounds
and initial moment, hence also apply to the NEW sign-controlled laws
used here, whose interval is still fixed.

If a realization's measurable coefficient identity or residual bound
is interpreted only almost everywhere in source coordinates, the
new literal finite-proposal laws do not charge its exceptional set.
Here is the needed direct argument. The deterministic additive kinetic
baseline has a phase density after every positive time: one may split
off a constant stable component, whose integrated-velocity/velocity
characteristic function is integrable, and convolve with the independent
remainder. At a fixed t>0 the potential clock has finitely many points
and its last point lies strictly before t almost surely. Conditional on
its last proposal and the preceding history, the remaining positive
interval is an independent additive baseline evolution. The event of
no later potential point does not bias that baseline. Conditioning on
these cases, including the no-proposal case, shows that each tagwise
phase law at t is absolutely continuous. Fubini consequently removes
Lebesgue-null source exceptions from dt times actual occupation.
This assertion is for the present finite-rate realizations, not a
generic limiting rough-row law.

## ASL5. True post-exit values and TCO's subtraction

Before the genuine cylinder exit, the approximation and AHB envelope
pay the stopped overshoot by C alpha+C/n. The spatial exit boundary
lies inside a slightly larger valid source domain. A velocity jump
exit retains the actual globally defined post-jump W value. Its
global bound and exit probability give the expectation debit
C L_n^(alpha-beta). The square contribution is bounded by
C L_n^(2alpha-beta); with the stated spare beta moment this supplies
the required uniform integrability. Cemetery zero or an incoming
pre-jump value is never substituted for the terminal field.

For TCO, the stopped source identity gives the displayed fidelity at
tau wedge zeta_L, including the bounded residual and its OWN positive
core work. To compare it with the original joint common component,
remove exited trajectories from each tag. Formally take the minimum
of the two remaining submeasure densities relative to a dominating
measure. At most the SUM of the two exit masses is lost. Thus the
common mass decreases by at most C L^(-beta), as TCO25 states. This
argument does not assume an identical exit event on two coupled tags.

At fixed alpha,r, the component mass is fixed and positive. Taking
L sufficiently large AFTER r, then the realization error sufficiently
small, pays every displayed tail/source/exit term. The positive core
work is still on the actual prelimit sign law and is not identified
with the original MRP/TSC curvature budget.

## ASL6. LFR's receiver tail and survival before the rare component

LFR supplies a different valid localization, retaining the spatial
receiver bridge on the direct own-Q law. Its source and coarse-curvature
budgets are integrated only up to the actual exit. For receiving marks,
the split |V_t|<=L_n/2, |w|<=L_n/2 stays inside the approximation
region at the same source spatial point. On the complement the true
global W_n bound costs

    C[R^(-sigma)L_n^(alpha-beta)+L_n^(alpha-sigma)].

The first term uses the actual velocity moment, the second the entire
large-mark tail. After normalization and the existing finite-core
volume bound, these give exactly the errors in LFR5. The growing
receiver overshoot of U_alpha is separately integrated as in FSR,
not replaced by a fixed-ball estimate.

LFR's incoming survival bound is paid before multiplication by the
rare component: at T-s_r, each tag has at least 1/2 mass alive and
in K once n is large. Conditional on such a history, the quiet-slab
one-jump event has its original lower density. Retaining sup|R_v|<=1/s_r
and the selected mark bounds yields |V|<=C/s_r and |X|<=C on the
ENTIRE successful slab. Taking L_n larger than these fixed-r bounds
keeps that whole component alive. Hence no subtraction comparable with
L_n^(-beta) is needed after the rare-event probability is obtained.

The resulting weighted spatial lower bound holds at every deterministic
T in the fixed terminal interval. Integrating T matches the stopped
receiver upper bound exactly. With R_r comparable to r^(-sigma),
the core hole is absorbable for d>sigma, and division by R_r^sigma
gives LFR9, including all three errors
n^(-1), L_n^(alpha-beta), L_n^(alpha-sigma). Replacing H by core-only
K pays the same already displayed residual order. The stronger d=1
one-jump full-phase conclusion remains separate.

## ASL7. Remaining obligation

These notes remove a classicality assumption on the continuous limit
from the proposed finite-core route by working before that limit and
stopping honestly. They do not prove a uniform favorable estimate of
the positive small-core response on the NEW prelimit sign laws.
The choices of realization/cylinder follow fixed alpha,r; any proposed
closing estimate must respect that order and all displayed errors.
The unrestricted regularity target remains unresolved.
