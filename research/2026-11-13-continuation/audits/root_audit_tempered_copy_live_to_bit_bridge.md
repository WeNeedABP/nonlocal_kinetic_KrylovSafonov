# Root audit: tempered-copy density and live-to-bit current bridge

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: TGL, `notes/tempered_generator_bound_and_native_live_to_bit_current_transfer.md`,
blob `e667ac43b34b61b50d2e313fbb5fff8040d355d8`.
Verdict: **NO_GAP_FOUND within the stated same-prior current scope.**
This does not bound the remaining immutable-bit heterogeneous current.

## Kernel proof

Read TGL and the complete TBC construction
(`f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`).
The integral in TGL1 is uniformly comparable to <a>^(-m):
for a<=1 restrict the lower integral to [1/2,1]; for a>=1 use
<a/t>^(-m) comparable to a^(-m)t^m on the whole interval.
Thus the scaled Levy density has exactly the asserted two-scale tail.

For p_e=<z>^(-m)<ez>^(-m), the mass is uniformly bounded above and
below. The triangle-inequality split in its convolution, together
with uniform doubling and integrability, proves p_e*p_e<=Cp_e.
In TBC's actual decomposition the finite-jump density agrees with
the Levy density outside radius two and is uniformly positive and
bounded inside. Hence it is comparable to p_e. The bounded-jump
density has uniform exponential decay and a fixed amount of mass
in one fixed ball. Those facts give its upper comparison with p_e
and the lower comparison of its convolution with one finite-jump
density. The Poisson expansion and factorial denominator give both
sides of TGL5 with constants independent of e.

Relative first/second scores from TBC, integrated on bounded segments,
give TGL6. In scaled coordinates w=e r, the physical Levy measure is
tau^(-1)|r|^(-m)<er>^(-m)dr. At |r|<=1 the second difference is
quadratic and integrable since sigma<2. At |r|>1 the measure is bounded
by Cp_e(r), and sub-convolution pays every shifted density. This proves
the ABSOLUTE pointwise bound TGL7, not only its signed version.

For the odd estimate, the small scaled marks have the additional
e|r| factor and the first difference adds |r|. On 1<|r|<=1/e,
e|r|<=1 and the omitted tempering factor is bounded below, so the
same convolution argument applies. No mark beyond the stated unit
ball is used in TGL8.

## Sender bound and all posterior refits

Even pairing converts the small even row into a centered difference.
Its odd part contributes O(|w|) times a first difference. The natural
row's symmetric-PV convention already contains its odd compensation;
there is no additional unlisted drift or double counting.

Consequently |A_H|<=CP_|H|/tau for every integrable incoming scalar label,
on the exact weighted prior and with its observed birth coordinate.
For two labels F,J, the posterior difference is at most
P_|F-J|/P. Subtracting both complete currents produces exactly the
three displayed terms: the changed numerator, the changed linear
predictor, and the changed quadratic predictor. The sender estimate
pays each by C E|F-J|/tau. No predictor is silently held fixed.

## Retained-half row, full tails and native weights

FRR's residual row is positive and has uniformly bounded total rate
on |w|>1. Its passive tail current is an incoming square minus the
actual receiving square. Keeping the latter nonpositive yields
T_tail(F)<=C B^F. This is one-sided, and TGL correctly refrains from
an absolute comparison between the two full tail currents.

Replacing the label only in the small-mark residual therefore gives
TGL13 on the same native law. The remaining bit current still uses
the original selected row, its full small-mark heterogeneity and its
negative square. No new row is selected from the bit.

LFB's integrated live-to-bit fidelity, Tonelli on c=L-tau, and the
fixed native physical strip give C alpha integral G(z)dz.
With Z<=alpha^(-1/2) and G(Z)<=alpha^(-1/4), this is O(alpha^(1/4)).
The compact copy interval costs O(alpha). Each positive floor is
fixed before removing the classical, inner-cutoff and true-exit
errors. Thus no unproved rate for those errors is required.

The Gamma-clock substitution has its separate paid weighted error
because its integral equals the difference of amplification factors.
An arbitrary additional tight A-clock cannot simply be multiplied
by the fidelity estimate; the note explicitly leaves that obligation.

## Outcome

TGL proves a stronger bound for the existing observation kernel and
a quantitative, completely refitted small-mark live-to-bit bridge.
It does not improve the generic critical B/tau clock, transfer an
arbitrary clock between priors, or resolve the target. A new estimate
for the SAME-prior immutable-bit residual is still needed.
