# Audit addendum: WFC historical reconciliation v1.1

Date: 2026-11-15. Auditor: `/root/spatial_trace`.

**Status: CHECKED / NO_GAP_FOUND, with the same mathematical scope as the v1 audit.**

This addendum binds the original audit
`spatial_audit_multifocal_frequency_chain_and_wiener_gap.md`, Git blob
`a97780fa2a537358cd50f3e9b226e553aaefd39b`, to WFC v1.1:

- Candidate: `../notes/alternate_multifocal_fourier_chain_and_wiener_payoff_gap.md`.
- Frozen candidate blob: `3428817839d04be8a8943d6017b99b5d591a6299`.
- Preserved v1: `../versions/alternate_multifocal_fourier_chain_and_wiener_payoff_gap_v1.md`, blob `7b57eaf4aa1b68530be272cfbbf3999633f1086e`.

An exact byte diff of v1 and v1.1 changes only the version/status introduction and adds the historical-reconciliation paragraph. All displayed mathematics and proofs WFC1--7 are unchanged, so the complete v1 reconstruction remains applicable.

The added provenance was checked against the complete retrieved historical files:

- FWL, `research/2026-10-29-window/binary_frequency_lyapunov_wiener_smoothing.md`, blob `92732d6047a39cd9482d85d8f6a01e712e54442b`.
- MWP, `research/2026-10-29-window/binary_matched_shell_wiener_holder_propagation.md`, blob `0cfe7d7a73a10e9d64e348eb2592b9bf08074b0c`.
- FWL independent audit, `research/2026-10-29-window/trace_audit_frequency_lyapunov_smoothing.md`, blob `64a16bc7a2e09a18954eadbf448a6c66a5bd5379`.

FWL already proves positive-time smoothing of each terminal Fourier mode and of uniformly bounded Fourier--Stieltjes norm data in the matched one-dimensional shell class. Its constants tolerate arbitrary measurable time phases satisfying the stated matching bounds, and its actual infinite-head passage is explicit. WFC's new Hardy renewal estimate removes that shell/frequency matching for its finite multifocal class in every dimension. It does not inherit the older infinite-head statement or the older arbitrary time-phase class without additional arguments. The new paragraph states precisely this distinction.

The restriction to globally linear unwrapped transport and the Fourier--Stieltjes/Wiener norm is unchanged. Neither candidate version proves bounded-payoff total-variation regularity or resolves the unrestricted repository target.
