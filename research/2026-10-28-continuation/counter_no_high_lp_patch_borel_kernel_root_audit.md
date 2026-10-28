# Root audit of the deterministic Borel-kernel strengthening

Date: 2026-10-28. Reviewer: /root.
SOURCE: counter_no_high_lp_patch_borel_kernel.md
FROZEN_SOURCE_GIT_BLOB: 299300cd5355bd481a825f74122a6fdc0f840fe1
VERDICT: NO_GAP_FOUND, conditional only on the cited superposition theorem.

The reviewer read HLB in full and independently reopened the primary
author-hosted paper by Roeckner, Xie and Zhang:
https://www.sfb1283.uni-bielefeld.de/preprints/sfb19096.pdf
Checked Definition 1.1, Definition 1.3, Theorem 1.5, and the global growth
condition (1.18), including its general large-jump logarithmic term
(1.19). This is a check of the theorem's application, not a new proof
of that published theorem. HLP/HLS have a separate root audit.

The finite dominating increment measure m=(1 wedge |w|^2)nu makes the
statewise Radon--Nikodym construction legitimate on all time using the
exp(-t) factor. Clipping and increment symmetrization preserve its
forward measure identity while enforcing both bounds everywhere. The
compensated smooth-test increment is dominated by a constant times m,
so the identity passes to the actual generator without a phase density
or an unjustified conditional-path-law identification. The original
martingale identities and absence of fixed-time jumps give the required
narrowly continuous probability solution.

In ambient R^2 the vertical Levy measure is permitted to be degenerate.
The chosen drift (v,0) has linear growth; its compact-test transport
integral is bounded. Small second moments and the general logarithmic
large-jump moment are uniformly finite at every state. Truncation at
ell=1/2 changes no drift because the finite annular first moment is odd.
The displayed checks imply both the theorem's global growth condition
and the local integrability requirements in its weak-solution definition.

The resulting martingale problem has the prescribed semimartingale
characteristics, obtained with localized coordinate/exponential tests.
They imply no horizontal jumps or martingale part and the pathwise
identity X_t=X_0+integral_0^t V_s ds. No first moment of large velocity
jumps or uniqueness of the martingale problem is needed. The compact
smooth initial density and all spatial occupation Lp conclusions depend
only on the preserved marginals, so they transfer to this new law.

The proof correctly constructs a NEW realization. It does not claim the
old hidden-component path law acquires a state-only compensator merely
by conditioning. It proves neither Markov uniqueness nor backward
classical irregularity. The high threshold and unresolved L2 patch
limitations of HLP/HLS remain essential.
