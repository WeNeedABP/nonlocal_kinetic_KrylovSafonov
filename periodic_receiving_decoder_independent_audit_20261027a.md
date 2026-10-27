# Independent review of periodic receiving-decoder separation

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidate: periodic_receiving_decoder_separation_20261027a.md,
final frozen hash e4942ea97e49c1a5f5b07fee391809fd09fe7ddd.

Verdict: NO_GAP_FOUND in PRD1--4 with the stated SR0 input and
receiving-error interpretation. I read the complete candidate and
the complete exact SR/MCO/FBE source blobs for the preceding DPM
review. I also checked the CSO/SAC measures and survival constants
used in PRD4.

## Reconstruction

For each fixed receiving velocity, the periodic BV coefficient bound
|b_hat_n(t,u)|<=V/(2pi|n|) is uniform in time and in the arbitrary
template/phase changes. SR controls the time integral of |m_(n xi)|,
so summing the nonconstant modes costs
C V |xi|^(-eta) sum_(n!=0)|n|^(-1-eta), which is finite.
Fejer sums stay between zero and one and converge at every periodic
argument because each template is continuous. Joint measurability
and bounded convergence therefore justify the original occupation
and receiving-velocity integrations without a density assumption.
The constant mode is exactly p(t,u) times the true survival S(t).

For finite interval indicators, continuous exterior/interior
trapezoids have variation at most 2L and their phase means converge
to the union's Haar mean. The argument does not presume that the
process avoids moving endpoints. The initial wording also mentioned
an arbitrary g below the indicator; I requested the precision that
such a g inherits only the upper estimate. The final candidate now
states this explicitly; the lower estimate is for the indicator itself.

For the two laws, adding
A_+>=M_+-D_+-B_g^+ and A_->=B_g^--D_- gives the main time integrand
(1-p_bar)S_++p_bar S_-. This is at least min(S_+,S_-), with no
constraint on the phase mean. This verifies PRD3.2 for the SAME
decoder and color on the two receiving records. Cauchy--Schwarz
against the sum of their measures gives the displayed squared-error
conversion using their actual total mass.

In the CSO specialization, both survival functions are at least 3/4
on the fixed elapsed-time interval, the discount is deterministic,
and SAC pays the sum of the two receiving deficits by C alpha.
Thus PRD4.1 follows with exactly the common absolute-velocity
receiving measure. Current-state classification error has not been
substituted for receiving error.

## Scope

The result rules out a single increasingly fine uniformly-BV periodic
receiving classifier, even with arbitrary deterministic time/velocity
phase and shape refreshes. It does not identify an unrestricted
solution color with this class, and it does not supply general
projected uniform integrability or the CSO common-mass lower bound.
