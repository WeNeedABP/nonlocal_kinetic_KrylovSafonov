# Independent audit of the exact quadratic log envelope

Date: 2026-11-02. Auditor: /root.
Source: direct_quadratic_log_envelope_exact_constraint.md,
Git blob d4051b4569131e571a8641e3ed700b6f2f31a6b3.
Verdict: NO GAP FOUND at the stated buffered global-receiving contact.

The oscillation bound confines maximizing velocities to a compact
classical region; continuity there gives attainment without presuming
continuity of exterior data. The derivative of -B|v-c|^2 with respect
to c is 2B(v-c), so v=c+phi_c/(2B) and F_v=phi_c at the joint contact.
The backward-time sign TF>=phi_t+v phi_x is correct.

Simultaneous translation of v and c leaves the quadratic penalty
unchanged. The full receiving comparison therefore gives
F(v+w)-F(v)<=phi(c+w)-phi(c). Exponentiation reverses the difference
inside the negative exponential exactly as written:
R=exp(F-F')-exp(phi-phi')>=0.
Matching first derivatives makes R=O(w^2), paying the singular
integral. The remaining nonlinear term has its even paired meaning.

For TU=LU+h and F=-log U, TF=integral(1-exp(F-F'))K-h/U.
Substitution gives QLE4 with the displayed negative residual and
actual row evaluated at the original contact v. No row is moved to c.

Semiconvexity only gives v_c>=0; zero slope is allowed. The mixed
Hamiltonian involves the same envelope's spatial derivative, and
two complementary envelopes cannot replace their separate mixed
terms by a term involving only their summed spatial gradient.
The note correctly leaves the global boundary/mixed-term argument
unproved. This is not an oscillation-reduction theorem.

