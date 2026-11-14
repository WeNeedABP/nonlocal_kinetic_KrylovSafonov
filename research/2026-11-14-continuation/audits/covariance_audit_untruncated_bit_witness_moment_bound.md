# Audit of the untruncated old-bit witness moment bound

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Source: `notes/uniform_velocity_moments_limit_the_untruncated_bit_witness.md`,
BFM version 1, exact Git blob
`e0634abd3281b082a8ffcd2d75572765d02a94b1`.

Verdict: **PASS under its explicit moment premises.** No correction.

I read the complete source and reconstructed the inequalities.
Subtracting the spatial fiber constant theta from I does not change
Cov(I,V); division by max(pi_0,pi_1)>=1/2 gives exactly BFM1.
Splitting both velocity factors at R, using |I-theta|<=1 and e<=1,
gives the two contributions 2R epsilon and two copies of the first
moment tail, hence BFM2 with coefficient four. Uniform integrability,+rather than mere individual finiteness, is correctly required for a
family conclusion.

For BFM3, Holder on the original finite measure bounds the first
term by 2 M_p^(1/p) epsilon^(1-1/p). Holder on its spatial marginal,
followed by conditional Jensen for E[|V||t,x], gives the identical
bound for the second term. The inequalities |I-theta|^q<=|I-theta|
and e^q<=e, q=p/(p-1)>1, justify the fidelity factors. No probability
normalization or omitted total-mass factor is needed. Absent-color,
zero-fidelity, and zero-moment cases are consistent with the formulas.

The source explicitly retains the SAME population in all conditionals
and fidelity integrals. It neither supplies a native uniform moment
bound nor transfers fidelity to an uncontrolled weighting. The
unmarked FVC witness and the missing spatial derivative trace remain
outside this result. These scope limitations are correct.
