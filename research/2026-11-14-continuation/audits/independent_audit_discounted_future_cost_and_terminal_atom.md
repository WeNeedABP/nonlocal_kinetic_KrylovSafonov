# Independent audit of the discounted future cost

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the stated original-law field scope.**

Audited source: `../notes/discounted_logarithmic_future_cost_and_its_true_terminal_atom.md`,
FQD version 1, exact blob
`834794b5fbccbc9cbbbdeb2419350f36be25e709`.
The audit also read the precise FCF and FQI constructions cited there
and uses the previously independently audited PCL and RFS statements.

## 1. The finite sampling law and generator

The density p z^p s^(-p-1) on [z,N), together with mass (z/N)^p
at N, is exactly a probability. Its physical hazard is p/(tau z),
because dz/dt=1/tau. Dynamic programming therefore gives
D_Q k_i=kappa(k_i-c_i), with the actual terminal value c_i(t_N).
The sign is correct. A terminal cost has not been silently replaced
by zero or by an infinite-horizon limit.

The pointwise bounds on the normalized complete costs propagate
through this positive expectation. In particular S>=1, E=S-1<=2k_i,
and the stated bit errors hold for F=k_0/S. The full jump product
rule gives

    D_Q F=kappa(FC-c_0)/S-Gamma_Q(E,F)/(1+E).

This verifies the denominator commutator on the original natural
law. The commutator is not removed by declaring a different law
to be native.

## 2. Positive Fubini and the terminal contribution

At a fixed current logarithmic age z, the common original population
can be propagated to each sampled future age under Q, with the
bounded original ground potential paid by a structural factor.
This yields FQD7 on the actual horizon domain. Integrating z^p
over z<=min(M,s) gives p/(p+1), hence the O(p) running-cost bound.
The terminal contribution is bounded by

    C M^(p+1)/[(p+1)N^p]

using bounded total population mass and bounded complete cost at
the terminal age. No pointwise fine-budget trace is required.
Likewise z B_p(z)<=C[p+z(z/N)^p]. These are exactly the estimates
used for the weighted endpoints. Choosing finite N after p,M,
and then making the native passage with all floors fixed, is
consistent with the stated range N<=c_*/alpha once alpha is
subsequently sufficiently small.

## 3. Complete original-law square work

Since z kappa dt=p dz, the equations for E and the quotient source
R have the claimed integrated drift bounds. In the forward square
identity weighted by z, the term z' times the square has a positive
sign before solving for Gamma and therefore a favorable negative
sign afterward. The bounded potential c_g costs only the ordinary
value error multiplied by z tau, which is bounded on the physical
horizon. The nonnegative terminal-square face is paid by FQD9;
the lower square face has the favorable sign if the triangular
domain begins later than the nominal z_min.

For F, the full mixed bracket is bounded by one half of Gamma F
plus a structural multiple of Gamma E. This closes the complete
square estimate; integral Cauchy--Schwarz then pays the generator
commutator. All marks and the actual (T,t) domain are retained.
In particular this proves the z-weighted physical occupation
estimate, not the singular receiver trace with weight 1/(tau z).

## 4. Homogeneous current and receiver scale

For Psi=k_0 k_1/(k_0+k_1), its exact supporting-plane remainder
at a jump is S'(F'-F)^2. Euler homogeneity gives
grad Psi dot k=Psi. Inserting D_Q k_i=kappa(k_i-c_i) therefore
gives exactly the sign and coefficients in FQD12:

    D_Q Psi=kappa(Psi-L)-int Q S'(Delta F)^2 nu.

The full mark form is comparable to the original Gamma F because
1<=S'<=4. Its current, value, and cost bounds follow from the
same original cost budget.

PCL supplies a structural expected pair-cost lower bound throughout
a fixed future band [az,bz]. The probability that the actual FQD
sample lands in that band is a^(-p)-b^(-p), comparable to p for
0<p<=1. Division by S<=4 verifies the order-p receiver separation.
The subsequent square comparison consequently divides by p and
p^2 as displayed. The source correctly keeps the resulting
nonvanishing or worsening errors rather than calling them small.

No correction is required. A signed identification of the actual
RKR receiver reaction with this original-law field current remains
unproved, and the source states that limitation explicitly.
