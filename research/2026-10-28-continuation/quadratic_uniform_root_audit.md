# Root reconstruction of uniform accelerated-autonomous regularity

Date: 2026-10-28. Reviewer: /root.
Verdict: NO_GAP_FOUND in the stated proper coefficient class, conditional
only on the explicitly imported and previously audited sharp-failure,
actual-law and NDF/VCF foundations. This is mathematical reconstruction,
not formal verification or an external certification.

Reviewed the complete QPU source quadratic_phase_uniform_exact_holder.md
at blob76854a5661090e143c4a901cb9b3ad00353703fb, complete QLP source
general_closure_quadratic_large_parameter.md at
blob070947f2f05ae0ad31bc03352fecae659b41448b, and DMT source
coupling_smooth_velocity_coordinate_maximal.md at
blobd91c37969d43f25783619f4f6938589e48ad5c6c.

1. Under kinetic translation/dilation the same q_r=q r^(sigma-1)
occurs in both the phase x1+a_r t+q_r t^2/2 and accelerated velocity
v+q_r t e1. Constant shifts and scalings enter only kappa. Extension,
evenness repair, additive small-jump replacement and fixed marked-channel
removal retain this class. This is essential: replacing it by arbitrary
extremal rows would lose the conclusion.

2. The prelimit state (Y,W,Vperp), W=V1+a+qt, is a literal autonomous
strong Markov interlacing construction. Its deterministic equations are
Y'=W, W'=q. The kernel is kappa(Y,W-a,Vperp,w). Positive Y-clock and a
GLOBAL monotone h give an invertible retained state. No projection of
an arbitrary nonunique martingale problem is used as a Markov argument.

3. For bounded parameters, E1=h(W)-qy, h=W^2/2 on a positive branch,
cancels the deterministic clock drift exactly. DMT retains the entire
Ito/truncation correction. Pairing original w and -w bounds the retained
pair by M|w|^2; mismatched retention lies in an ellipsoidal shell of
thickness O(Mr^2). Both terms give O(Mr^(2-sigma)), at EVERY order,
including sigma=1 without a logarithmic tail moment. The arrival
transport (1/W,Eperp/W) has determinant -W^(-d-2), so the existing
finite-reset Fourier mechanism applies.

4. For L=|a|+|q| tending to infinity, c=a/L,d=q/L satisfy |c|+|d|=1.
Thus b(t)=c+dt cannot vanish identically. Restriction to a buffered
single-sign interval loses no required global alternative. The signed
monotone h excludes a false quadratic receiver branch. At retained
clock y, W=L h^-1(c^2/2+d epsilon y+E1/L), so arbitrary dependence on
ALL accelerated velocity components is genuinely closed. The clock-time
map has second derivative O(1/L), and its time derivative cancels
D Phi times the actual deterministic drift.

5. The renormalized arrival coordinate L[t-T(Y/L)] has transport
L(B^-1/2-A^-1/2), with derivative -B^-3/2 and complete vector determinant
-B^(-(d+2)/2). The apparent L cancels before differentiation. Fixed
E-confinement bounds this arrival coordinate, then the EXACT identities
X1=-b(T)U1-d U1^2/(2L) and V1=2E1/(s+s0)-dU1 bound physical X,V.
There is no circular appeal to physical confinement or an unpaid extra
spatial stopping condition.

6. Initial clock planes may vary with the known-time restricted initial
state. Their elapsed clock intervals have one positive lower bound, so
the uniform Fourier estimates survive mixture over those states and
initial arrival phases. The generic-radius/Fubini argument treats both
tags, identifies the specific killed marginal of Q, and excludes only
the boundary equality cases. For bounded parameters the random plane
arrival has a positive bounded clock speed; for unbounded parameters
it tends to a deterministic physical time. These are distinct interfaces
and both are supplied in the sources.

7. The limiting transformed marginal has smooth spatial/arrival density.
Actual original stable tubes, used after a common known-time phase-box
restriction, give full support on a common open set for both tags. LSP
transfers along the positive clock or deterministic limiting clock and
forces mutual singularity. Two continuous nonnegative densities with
that common support cannot be singular. This uses no Markov property
of the limiting law and no phase absolute continuity.

8. Compactness of parameter SEQUENCES, with bounded and divergent
alternatives exhausted, returns constants depending only on the target
structural parameters. Finite-subsequence Fourier constants may depend
on the finite limiting a,q; this causes no defect in the contradiction.
The theorem allows kappa(Y,v+qt e1,w), not a further physical-time or
original longitudinal-velocity argument. It does not resolve the
unrestricted target or the transverse-acceleration regime.
