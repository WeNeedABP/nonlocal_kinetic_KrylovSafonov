# The future-only deletion term in the terminal entropy balance

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact finite-slab identity and algebraic identification of every
moving-label term. Its differential formulation retains MFC's stated
fixed-parameter domination hypothesis; this note does not silently
construct an infinite-clock chain rule from entropy-value convergence.

Inputs: MFC `stable_diagnostic_moving_future_clock.md`, blob
`a9cfe9ae3aaf487ea462300e0c070b500ef91d03`; TTH; RCI; PRV; TSO.

## FCB1. The past label is actually deleted

Fix a finite selected B intensity and a terminal t. At current s the
entropy retains ONLY omega=C_(s,t]. It does not retain the B past.
For a slab (s,s+epsilon], split this future configuration into eta in
the slab and omega after s+epsilon. Let M_eta^- be the observed
incoming pair at s conditioned on eta,omega, and M_eta^+ the observed
outgoing pair at s+epsilon conditioned on the SAME eta,omega. The
outgoing observation kernel already excludes eta. Both use the same
actual terminal weights, with no predictable substitution.

At s+epsilon the label eta is then forgotten. The tower property
therefore gives the exact identity

    F(s+epsilon,t)-F(s,t)
      =E_omega E_eta[H(M_eta^+)-H(M_eta^-)]
       -E_omega{E_eta H(M_eta^+)-H(E_eta M_eta^+)}. (FCB1)

The second line is the outgoing conditional-entropy loss caused by
releasing the newly past clock. It is present even if the full horizon
clock is used as an intermediate conditioning to estimate other terms.
FCL's entropy-value convergence or the choice of a coarse test cannot
justify omitting this line.

For finite activity, fixed positive observation and entropy
regularization, MFC's dominated one-event expansion gives the B part
of the weak current-time derivative as

    integral {DH(M0)[Mqplus-M0]-H(Mqminus)+H(M0)} nu(dq)
      =integral {DH(M0)[Mqplus-Mqminus]
                                  -B_H(Mqminus||M0)} nu(dq). (FCB2)

The no-event survival terms are the displayed -M0 and +H(M0).
Equivalently the integrand is
`H(Mqplus)-H(Mqminus)-B_H(Mqplus||M0)`, making the outgoing deletion
deficit explicit. FCB2 is not the state derivative of a full-horizon
labeled entropy. It is precisely the derivative associated with FCB1.

In a setting where a pointwise derivative has not been supplied, FCB1
remains the exact statement. Passing from it to FCB2 requires the
fixed-regularization current/observation increments and Palm limits
to be dominated, as stated in MFC2. Terminal weight dependence alone
does not imply differentiability in an inserted atom's time.

## FCB2. State, incoming prior, and observation have separate terms

With the current-q auxiliary Gaussian removed, let

    Ubar_q=M0+(0,e_q),
    Mqminus=G_q^v Ubar_q.

Here e_q is the ACTUAL changed-clock future-birth prior. The old
component is common. The outgoing pair Mqplus uses actual postweights.
The state contribution, with its test at the no-extra pair, is

    Jq_state=DH(M0)[Mqplus-Ubar_q].

Substitution in FCB2 gives the exact algebraic identity

    B-clock current contribution
       =Jq_state+L_q^v(Ubar_q)-B_H(Ubar_q||M0).     (FCB3)

Indeed the non-state part is
`DH(M0)[Ubar_q-G_q Ubar_q]-B_H(G_q Ubar_q||M0)`.
Expanding the Bregman definition reduces it to
`H(M0)-H(G_q Ubar_q)+DH(M0)[Ubar_q-M0]`, which is exactly the
last two terms of FCB3. Thus the released-label entropy has NOT
vanished: after survival and common-heat algebra, its residual is
the bare incoming-prior Bregman with a minus sign in the derivative.

TSO6/8 pay Jq_state. PRV pays the bare Bregman on the SAME incoming
Palm law. The heat in FCB3 uses Ubar_q; RFS pays its difference from
the no-extra current-direction heat. This is the RCI10 decomposition
written without leaving an unnamed observation-response term.

## FCB3. Terminal derivative and the fixed-lag assembly

At terminal t, a newly added non-A B atom changes no terminal counting
weight. Its insertion changes only the common Gaussian observation,
and contributes minus the tilted heat loss. The actual terminal-weight
derivative remains T_weight, with the incoming source values at s.
Combining that derivative with FCB3 at a fixed lag yields

    d_s F(s,s+ell)
      =P_R+C_all_state+T_weight
         +L_v(Ubar)-L_tilt(M0)-B_Palm.              (FCB4)

All heat symbols here include their true clock/Palm averages. RFS/GHC
compare the Gaussian part of P_R with P_phys and the SAME no-extra
heat difference; their absolute error pays the remaining Ubar heat
perturbation. Hence, at the justified RCI/TTH regularization level,

    P_phys=d_s F-C_all_state-T_weight+B_Palm+E_obs. (FCB5)

The plus sign of B_Palm in this upper-current identity is mandatory.
TSO's terminal-source formula then produces the critical F/h term,
with all other displayed pieces having the recorded integrated bounds.

This proves that the finite future-label deletion loss is already
the MFC/TTH/RCI term paid by PRV. It is not an additional unlisted
loss created when the full-clock ENERGY proof is coarsened. Conversely,
a balance originally written for a fixed full-horizon entropy cannot
be relabeled as FCB4 without FCB1--3.

For infinite activity, the nonnegative PRV and square-energy estimates
and the absolute TSO/RFS estimates supply summability of the decomposed
terms. An application still needs its common finite-clock/positive-
observation approximation and weak time identity to converge. FCL
identifies entropy VALUES in the final future-only limit; it is not
itself that chain-rule or derivative passage. The original target is
not declared resolved by this interface calculation.
