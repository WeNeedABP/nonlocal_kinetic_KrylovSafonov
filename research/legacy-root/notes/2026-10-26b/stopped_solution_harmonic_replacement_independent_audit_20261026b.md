# Independent audit of the actual-solution harmonic replacement

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the final auxiliary application**.

Frozen source: `stopped_solution_harmonic_replacement_20261026b.md`
(SHR), author `/root`, Git blob
`3a323ed3b558b650cb8e8d0b0767e724479b4069`.
The complete source and its final birth/observation clarifications were
read. The construction inputs SCI, PFG's representative proof, PEM and
the predictable-bracket extension were previously read and independently
audited. The reviewer authored related backward-predictor notes but did
not author SHR's choice of the actual stopped solution as terminal data.

## Terminal value and physical transport

The single Phi is a Borel function of the common actual absorbing state:
the original solution at the common cap if still alive, and its actual
exit value otherwise. It depends on neither initial label nor controller.
The original spatial boundaries are strictly inside the equation domain;
velocity overshoots retain their actual exterior values at the same
admitted position. Nonjump boundary values are included, and the cap
is not misclassified as a geometric exit.

The note consistently uses PHYSICAL X'=-V. Therefore along a live path
the backward drift of f is exactly

    -f_t-v dot grad_x f+L_epsilon f
                 =-h_f+(L_epsilon-L_K)f.

This sign is correct and has no unbounded transport-derivative remainder.
The stopped SCI identity consequently gives the pointwise estimate
|h_r-f(t_*-r)|<=eta(T-r) from every admitted live starting phase.
Its essential source norm is legitimate through the actual occupation
absolute-continuity interface; the exact exit correction prevents a
spurious fixed tail error.

## Common predictor, errors, and energy

Under every fresh original continuation, h_r(W_r) is the conditional-
expectation martingale of the SAME bounded Phi. Binary linearity makes
|I-h_r(W_r)| a bounded martingale as well. Its initial expectation is
bounded by the original solution deficit plus the remaining source/
consistency budget. For a random birth, the final source correctly
distinguishes the conditional eta(T-a) bound from the unconditional
eta E(T-a), or the larger eta T. That clarification was requested
during review and is included in the frozen file.

PFG's predictable prevalue/strong-Markov postvalue argument works for
this arbitrary bounded Phi; it never required Phi to be a posterior.
Thus all original interior squared jumps are paid by bounded martingale
variation. The conditional future-variance bound and PEM give the
coefficient-one first moment and n!4^(1-n) higher moments. No canonical
posterior ratio, receiving-fiber positivity, boundary continuity of h,
or new classical equation for h is used.

Genealogy and finite-channel likelihood transfer retain the same Phi,
absolute cap, absorbing rule and ORIGINAL h. The candidate correctly
does not call h a martingale under the changed law. PEM instead supplies
that law's error and unbounded original-energy bounds through a genuine
likelihood moment.

## Different births and the overlap constant

The final source explicitly requires a deterministic observation window
and born-before-r indicators for stopping-time births. It also requires
c_i to bound prediction error at every deterministic observation time;
a terminal bound alone under a changed law would not suffice. The
original martingale bound and PEM's uniform-time version supply exactly
this requirement.

H is supported strictly inside the live velocity core, so its observation
remains a common live phase at the same physical time and position.
The subordinate original rate q bounds the observation's squared h
increment by q^(-1) times the interior Gamma. The square triangle
inequality therefore gives 2|J|c_i+2q^(-1)e_i for branch i.

For conditional branch occupation densities a,b, the equally weighted
mixture's Bayes variance is a b/[2(a+b)] pointwise, at least
min(a,b)/4. Its comparison error is one half of the sum of the branch
errors. Consequently the constant in SHR4.1 is exactly

    4[|J|(c_0+c_1)+q^(-1)(e_0+e_1)].

This uses raw occupation subprobabilities, with no survival normalization.
Multiplying each branch measure by one half scales both sides by one
half, as stated. Controllers may differ by initial label; the predictor
and original subordinate kernel still remain common.

## Final scope

SHR provides a simpler zero-source predictor tied directly to the
original solution, avoiding the factor-two terminal-posterior route
and avoiding SPE/KPF's ratio interface for this application. It does
not replace or strengthen the canonical-posterior theorem itself.
It still needs a structural LOWER common part of the same physical-
time/position occupations. No such overlap or target Holder theorem
is proved. The review clarifications are all present, and no remaining
gap was found.
