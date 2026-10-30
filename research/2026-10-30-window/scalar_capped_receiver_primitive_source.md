# Capped receivers can use a signed source primitive

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: exact auxiliary identity and scoped consequence; author checked.
This refines which source quantity would suffice for OLU. It does not
establish that quantity for a soft-scalarized sharp family.

## CPR1. Exact identity

Let an actual tagged kinetic law carry a deterministic continuous field
U(t,z), initial bit I, and the integrable deficit semimartingale

    D_t=I+(1-2I)U(t,Z_t)=D_0+M_t+S_t,

where M is a true martingale, M_0=0, and S is continuous adapted BV with
S_0=0. Assume E sup_(t<=T)|S_t|<infinity. Mark a finite globally positive
even channel J as in OLU, let N be its count, and record only its first n
arrivals. Put K=N wedge n. Product integration, including the receiving
jump in D, gives

    sum_(j<=n,tau_j<=T) D_(tau_j)
       =K_T D_T-int_0^T K_(t-)dM_t-int_0^T K_(t-)dS_t.

The stochastic integral has mean zero because K is bounded. Integrating
the BV term once more, using continuity of S, gives

    E sum_(j<=n,tau_j<=T) D_(tau_j)
       =E[K_T D_T-K_T S_T+sum_(j<=n,tau_j<=T) S_(tau_j)]. (CPR1.1)

Consequently the absolute source debit is at most

    2n E sup_(t<=T)|S_t|.                            (CPR1.2)

No estimate of E TV(S) was used. Equivalently one may apply optional
sampling to M between each recorded arrival and T; the event
{tau_j<=T} is measurable at tau_j and the source correction is
S_T-S_(tau_j). Localization proves the same formula when only the
displayed integrability assumptions are initially available.

## CPR2. The clipped receiver estimate and fixed-scale classifier

Let F=clip_[0,1]U. Suppose the sharp family's original stable moment
and overshoot estimates hold on this SAME actual law, and suppose

    E|F(T,Z_T)-I| <= C alpha,
    E sup_(t<=T)|S_t| <= C alpha.                    (CPR2.1)

The terminal term in CPR1.1 is bounded by n times the clipped terminal
deficit plus the recorded terminal overshoot. The latter is O(alpha)
under OLU's squared maximal overshoot bound and the uniform second
moment of N_T. The positive sum of receiving overshoots is O(alpha)
by the same original finite-channel compensation and stable moment
calculation. Thus

    E int_0^T 1_(N_(t-)<n) int J(w)
             |F(t,X_t,V_t+w)-I|dw dt <=C(n+1)alpha. (CPR2.2)

This is exactly OLU1.2 at its required scale. The unchanged sharp
spatial modulus, phase moment and count-tail argument therefore yield
the same fixed-s classifier rate, provided both original anchors and
tag masses are also retained. Total variation of the new source may
be much larger than alpha. The condition is the maximal SIGNED source
primitive under the actual law, together with the stated terminal
deficit; neither follows from an old-law curvature estimate alone.

## CPR3. Why the source-growth diagnostic does not rule this out

For RSG's one-branch fields under its actual soft rows, U stays in
[0,alpha] pathwise and its martingale bracket is at most C alpha^2.
Writing its actual signed source as

    S_t=U(t,Z_t)-U(0,Z_0)-M_t,

Doob's L2 inequality gives

    E sup_(t<=T)|S_t| <=alpha+2(E[M]_T)^(1/2)<=C alpha. (CPR3.1)

This coexists with E TV(S)>=c alpha sqrt(N) in RSG. Hence RSG decisively
excludes the proposed uniform total-variation estimate but does NOT
exclude a primitive-based classifier proof. Its sole bit and global
small range make the classifier trivial; no two-anchor conclusion is
claimed.

For the complete sharp family after soft scalarization, a useful next
obligation is exactly CPR2.1, or another conditional source-cancellation
bound paying CPR1.1. The generic O(alpha) energy estimate alone gives
only an O(sqrt(alpha)) martingale maximal bound and does not close it.
