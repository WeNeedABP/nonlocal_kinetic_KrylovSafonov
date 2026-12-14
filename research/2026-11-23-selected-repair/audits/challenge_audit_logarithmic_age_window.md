# Independent audit of LAO37: logarithmic age windows

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_logarithmic_age_windows_and_relative_risk_obstruction.md`,
exact Git blob `f2ae066d0fcf59c98d706346244a5e3068485069`.
Verdict: **NO_GAP_FOUND in the declared revealed/hidden Gaussian
scale-window obstruction and fixed-terminal bookkeeping**. It does
not rule out a native scale-spread estimate or another complete observer.

I read the complete candidate. I independently audited TAS37's exact
two-atom formula, source `975414671e8a31d586673f13a5dfd3528288bfc5`,
in `challenge_audit_two_atom_clock_and_rare_packet.md`, exact audit
`e05a1e9e12d3c0e4810b596f23b6bc05c434b860`. I read the complete actual
RTO source and its fixed-terminal copy in the present research run.

## Revealed scale

The change of variable a=exp(s)h gives L2 exactly. Its logarithmic
derivative is the difference of the two endpoint risks divided by L.
At h_L=a_0 exp(-L), the upper endpoint is fixed and the lower tends
to zero. The two-atom Gaussian formula has superpolynomial decay at
zero, so the integral I(a_0) is finite and strictly positive. Both
risk and absolute derivative are order 1/L, giving the positive
ratio in L4. This indeed contradicts a uniform relative C/L bound
whose constant is independent of the resolution and L.

## Hidden scale and the concentrating endpoint

The harmonic product formula L5 has the correct factor 1/2 for equal
prior weights. H_L increases pointwise to H_infinity away from zero.
Substituting u=|x|a^(-1/sigma) in the defining scale integral shows
its order-1/|x| singularity and its Gaussian decay at infinity. The
minimum of its translates at plus/minus one is integrable: near one
singularity the other translate is bounded. The harmonic product is
increasing in both arguments, giving L6 by monotone convergence.

The kernel derivative is [K_(exp(L)h)-K_h]/L. Quadratic-risk Euler
differentiation uses the ACTUAL hidden-scale posterior, and the decision
derivative cancels by conditional minimization. This proves L7 rather
than importing the revealed decision. The positive endpoint term
converges by bounded convergence and is strictly positive because the
limiting posterior is strictly between zero and one off the two atoms.

The concentrating endpoint needs its separate argument. At
y=z+h_L^(1/sigma)Z, restricting the same-source H_L scale integral to
[h_L,2h_L] gives c_Z h_L^(-1/sigma), while the opposite-source factor
stays bounded. The posterior therefore tends to the correct label
for each fixed Z. The loss is bounded by one, so bounded convergence
against the fixed standard Gaussian proves that endpoint tends to
zero. This verifies L8 with no invalid interchange at an atom.

The displayed kernel value at zero follows from integrating a^(-d/sigma)
against da/a. Its exact relative derivative is -d/sigma; its absolute
L1 derivative is still at most 2/L. These are consistent diagnostics.

## Literal observer calendar

The enlarged age exp(s)(T-t) gives T_s(t)=t+exp(s)(T-t), hence
T_s'=1-exp(s). Differentiating the own-time cap with respect to this
terminal changes every capped future mark in its future direction
L_u, in addition to the current lower-boundary removal. The displayed
cap derivative is correct away from the null threshold set. For each
fixed finite window, its expected contribution near the upper endpoint
is locally integrable because sigma/2<1. It is consequently a real
additional covariance term, not the old fixed-terminal copy.

Keeping enlarged terminals fixed avoids that moving-terminal term
but leaves them at positive age at the old terminal. Their fine face
must be checked anew. The candidate states both alternatives without
declaring either impossible. No correction to the frozen candidate
is requested.
