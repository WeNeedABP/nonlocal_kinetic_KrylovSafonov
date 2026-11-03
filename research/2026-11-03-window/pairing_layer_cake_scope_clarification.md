# Scope clarification for LCG's optional two-stream diagnostic

Date: 2026-11-03. Author: `/root/intrinsic_pairing`.

This clarifies one sentence in LCG6 of
`pairing_layer_cake_entropy_current_gate.md`, frozen blob
`93a2e1a14c9b11f5b65b015c3963ac207eb4b2a4`. It does not change the
layer identities, coarse/fine calibration, or its non-actual-law status.

The words "by two velocity streams" in that optional aside mean the
following specific FIXED streams at v=+1 and v=-1:

    mu_+=(1/2)dx, mu_-=(1/2)dx,
    nu_+=(a_c+j_c)dx/2, nu_-=(a_c-j_c)dx/2.

For large c these are positive and realize exactly the displayed old
and recent base densities/fluxes. The old phase streams solve zero-row
free transport. This is already outside the target's positive stable
floor and outside the whole-graph hypothesis.

On the retained strip theta=1, write `j_c=(epsilon c/k)P_c(kx)` and
`a_c=m_t+epsilon[b_c(kx)-1]`, k=c^2, as in LCG. Then

    ||partial_x a_c||_L1(torus)
       =epsilon k ||b_c'||_L1(torus)
       =epsilon k c ||b'||_L1(R),

which is a fixed positive multiple of epsilon c^3. In contrast,
`||partial_x j_c||_L1<=C epsilon c` and
`||partial_t a_c||_L1=c exp(-ct)` on the buffered strip. The sum of
the total variations of the two free-transport phase sources satisfies

    ||partial_t nu_++partial_x nu_+||_var
      +||partial_t nu_--partial_x nu_-||_var
       >=||partial_x a_c||_L1-||partial_t j_c||_L1
       =epsilon c^3 ||b'||_L1.

Here `partial_t j_c=0` on that strip. This is the precise large phase
source behind the aside. The artificial fixed-stream realization does
not have FPE's actual O(c log c) entropy source budget or the actual
linear-age source chronology. No universal claim about all possible
c-dependent stream velocities or all phase realizations is made.

The calibration's valid purpose remains narrower: its BASE equations,
moment scales, coarse Gaussian entropy, and vanishing physical
commutator do not by themselves imply the desired fine-current bound.
The actual full-phase/source structure is an additional essential input.
