# Nonlocal kinetic Krylov–Safonov research

**The unrestricted Hölder theorem remains OPEN.** The exact statement is
[docs/research/TARGET.md](docs/research/TARGET.md), retained verbatim in the
[checkpoint](checkpoint.md). It asks for a structural Euclidean interior
Hölder estimate for bounded classical solutions with arbitrary measurable,
increment-even comparable kernels and full receiving velocity tails.

## Active continuation: 20 November 2026

Fixed window: **05:42:21–12:42:21 UTC** (06:42:21–13:42:21 Europe/Zurich).
Branch: `research/2026-11-20-duality-regularisation`, from main `67f603a`.
The [window overview](research/2026-11-20-duality-regularisation/README.md)
and [exact source/review index](research/2026-11-20-duality-regularisation/SOURCE_INDEX.md)
contain the new proofs, conditions and version-specific written reviews.

The new power-height mechanism separates native feature decay from overlap
curvature: take F(H)=(1+tau H)^(-p), p>1, and
Phi(a,b)=(a^(-k)+b^(-k))^(-1/k), 0<k<1/p. It gives a strict positive
source fraction, joint convexity of the complete observed height functional,
and a positive original-matrix Fisher term at every ellipticity contrast.
The finite incoming Gaussian frame cost is paid on the same frozen native
history. A receiver-based classifier bounds the actual height bridge
history directly, with all outer receivers retained; no source-freezing
or square-root-capacity estimate is needed for those terms.

A separate [source-paid current theorem](research/2026-11-20-duality-regularisation/notes/mollification_source_paid_carre_current_transfer.md)
proves velocity Besov gain s and spatial gain s/(1+2s) in L2 physical time
and L1 output for the exact original signed carré current. Its full coloured
mild identity retains an unpaid coefficient-row residual. This is an
auxiliary regularisation estimate, not a density theorem for the entire
original law.

**Remaining bottleneck:** make the SAME observed communication gain strictly
larger than the two surviving history costs and the actual fine, terminal
and exterior costs. Summability alone does not do this. The new finite
classical rectangle is being checked, and its original weak/source/exit
passage remains explicit. The coefficient-row residual in the direct PDE
route likewise needs its own source-sensitive estimate.

**Next action:** complete the original semimartingale height-bridge chain
rule, then test the signed history using the retained source and Fisher
terms, including its physical-time kinetic commutator.

## Prior results and approaches

Yesterday already pursued duality, Gaussian/kinetic mollification, source
freezing and native receiver estimates. Its [closed overview](research/2026-11-19-duality-regularisation/README.md)
and [source index](research/2026-11-19-duality-regularisation/SOURCE_INDEX.md)
remain unchanged. The [integrated frontier](docs/research/integration-2026-11-19/RESEARCH_FRONTIER.md)
locates the earlier restricted small-order, near-local, small-contrast and
forecast-class results. Their additional premises are retained.
Generic adjoint density bounds, free future-clock conditioning, and generic
strict Fisher absorption are not valid substitutes for the missing gate.

[Summary](SUMMARY.md) · [Checkpoint](checkpoint.md).
