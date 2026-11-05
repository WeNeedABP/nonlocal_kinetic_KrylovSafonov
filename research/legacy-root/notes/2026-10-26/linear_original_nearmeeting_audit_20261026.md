# Separate complete audit of linear original near-meeting occupation

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.
Candidate: `linear_original_nearmeeting_20261026.md`, frozen
`389d23913cf2931e80ebce1fe79250ed45a313ee`.
Verdict: **NO_GAP_FOUND** for LON1--5 with the stated actual-law and
classical-test interfaces.

I read the complete candidate and the entire CG source it names, and
rechecked the relevant complete RLM, ONC, ACF, and SPR arguments. My
earlier complete ONC/ACF/SPR reviews are separately recorded. Root
communicated the fixed-count crossing idea and its preliminary check
before this review; root is a coauthor of LON. This report is therefore
an independent sampler's complete review with shared problem motivation,
not a blind review or formal verification. Foundational SCI construction
and essential-source interfaces remain the explicitly imported ones.

## LON1: fixed likelihood and a physical event

CG has three deterministic, nonoverlapping active reset windows, each
with at most one tag. The source and receiving velocity ranges give
the stated uniform bound M_pre on each added/original density ratio.
RLM4 consequently gives `E_P Z^2<=(1+M_pre)^3`, with no dependence on l.
After the last active stage the likelihood remains constant; continuing
both physical laws under their original kernels to T_star cannot change
that bound. The full stable lower bound is the one used here. If one
instead implemented CG's separate bare-truncation variant, its harmless
receiving-density renormalization would require the corresponding fixed
enlargement of M_pre; that is not needed for the full-baseline actual
laws used by the finite-residual comparison.

The inclusion of CG's good event in C checks directly. At the gate,
CG gives `Y(g)>=37h/32>h`; at T it gives `Y(T)<=-17h/8<-h`.
On [g,T] its relative velocity lies in [13/32,19/32], and each velocity
has magnitude at most 35/64. Also

    |X_i| <= 1/2+(35/64)T
           <= 1/2+35/512 < 5/8.

There is no exit on that event. Every clause in C concerns only the
physical paths, so C is a legitimate event under the unaugmented
original pair as well. Cauchy--Schwarz proves
`P(C)>=(3/4)^2/(1+M_pre)^3` exactly. No original source energy has been
transferred through the likelihood; only this event probability is used.

## LON2: the linear occupation estimate

For l<=h the continuous Y path goes from at least +l to at most -l.
Choose a first passage to -l and its last preceding passage to +l.
Between them Y is in [-l,l]; its Lipschitz constant is at most 19/32.
The segment therefore lasts at least `2l/(19/32)`. This proof does not
assume monotonicity on C, which is broader than CG's geometric good event.

All source margins hold on C throughout [g,T]. Integrating its strip
occupation and then the independent uniform observation clock gives

    P(F_l(A)) >= p_* 2l/[(19/32)(T-g)].

The strict clock condition A<tau_src causes no loss: the source horizon
is T_star>T, there is no exit through T on C, and a deterministic endpoint
of the uniform clock has zero mass. The resulting constant is structural.

Most importantly, subsequent conditioning is on the history-measurable
state event F_l(r), never on the future event C used to prove its mass.
Thus the original conditional compensated-noise estimate remains valid.

## LON3: launch buffer, field probability, and relative survival

The receiving constants give `c=7/64`. Taking l_0<=c h ensures each
launch in [g,T] stops by T+h. The additive field interval has length
`T+h-g=28h`, while the launch interval has length `T-g=27h`.

The single-coordinate additive-noise estimate has coefficient exactly
C_noise/2: its large-jump term is `2Lambda/sigma`, and its small-jump
Doob term is `8Lambda/(2-sigma)`, with the common factor e^(-sigma).
Consequently

    (C_noise/2) 28h = (7/20)C_noise T <= 7/160.

Thus the claimed field-good probability has the required margin without
introducing a new smallness assumption. Physical time also stays positive,
since `T_star=41h<=41/320<1/2` and t_star>=1/2.

The conditional original-source survival estimate uses F_l's margins,
not the stronger margins on C. Those are exactly the margins checked
in ONC2. Its failure bound C_1 l is conditional on each admitted history,
so integration loses at most C_1 l times m_l. Independence of the entire
additive field from source paths then multiplies the surviving mass.
For C_1 l_0<=1/4 the lower bound exceeds 9m_l/16.

ACF's coarea proof works with the new I and J: it only uses a uniform
launch density, a bounded inverse Jacobian, and containment of all crossing
times in the target interval. It does not require I to be exactly the
first half of J. Here the source Gamma budgets cover all of J and retain
the same normalization by |I|=27h.

## LON4: the actual source-specific comparison

The original pair's optional, square, and maximal-square budgets hold
up to T_star with `delta=epsilon+eta T_star`. The low receiving squared
error and high crossing squared error are each bounded by
`C delta/(T-g)`. Their sampling events have mass at most m_l, so their
first moments are `C sqrt(m_l delta/(T-g))`. The high source's own gap
uses `E Y_1^2<=2delta` and the same mass-sensitive Cauchy--Schwarz step.

SPR's independent no-proposal event for a single sampled probe is on
the deterministic relative interval [0,l/c]. It is independent of the
launch restriction, source paths, mark, and additive field. Thus the
factor is `exp(R_res l/c)`, and the source allowance is
`eta(l/c)m_l`. These give LON4.1 with the SAME actual crossing state
on both sides. There is no discarded source residual and no unpaid
velocity sample at the crossing.

For `l=min(l_0,c/(1+R_res))`, the exponential is at most e. Small
structural delta absorbs the last source term using eta<=delta/T_star;
large delta is handled by reducing the final structural constant.
Division by m_l>0 gives `delta>=c_2 m_l`. Combining this with the linear
occupation bound and
`l>=min(l_0,c)/(1+R_res)` proves LON4.2.

## Scope

The exponent one is valid for every fixed 0<sigma<2 in d=1. It improves
the finite-total-residual comparison and does not replace ETS's
all-dimensional probability statement. The kinetic crossing is scalar;
no simultaneous transverse matching is inferred.

The cutoff threshold is of order epsilon^sigma, and its formal comparison
with B epsilon^(2-sigma) favors sigma<1. LON5 correctly retains the
unknown B, the initial deficit constraint, the sign of residual deletion,
and the requirement that any bound hold on the probe occupation. It does
not claim a cutoff-uniform full-target result.

No repair is requested for the frozen candidate.
