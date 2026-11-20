# Independent audit: receiver-relative coherent coarse height

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/root_coarse_coherent_receiver_height_gate.md,
frozen blob **58a99412c04d04225f8c64b44404dbeb9cf37496**.

Verdict: **NO_GAP_FOUND in C1--C9 and the declared conditional scope.**
The receiver-weighted height remains an explicit unproved quantitative
input; this audit does not certify the strict gate C8.

I read the complete candidate and reconstructed both conditional Jensen
steps and the common-submeasure comparison. The observation is independent
of the future terminal variable conditional on the specified current
history G. Hence
\[
 E_i[h_i\mid O]
 =E_i[e^{-\vartheta H_i/2}\mid O].
\]
Conditional Jensen first for the square and then for the exponential gives
\[
 E_i[h_i^2\mid O]\ge e^{-\vartheta E_i[H_i\mid O]}.
\]
This does not require conditioning a physical source inequality on the
complete future clock.

With one dominating output measure, gamma<=P_i^O implies
n_i>=r exp(-vartheta m_i). The map xy/(x+y) is increasing in both
coordinates and is at least min(x,y)/2. Therefore the successive lower
bounds in C5 have the correct orientations, including
exp(-vartheta max(m_0,m_1))>=exp(-vartheta(m_0+m_1)).
Jensen under the genuine probability measure gamma/b gives exactly
(b/2) exp(-vartheta H_gamma). Infinite conditional heights yield only the
stated trivial bound. No phase density or common conditioned process is
needed.

The total time weight in a finite time-output measure remains in b.
Adding nonnegative subpopulations can only increase the Brier functional,
because its two first variations are nonnegative. Both scope extensions
in Section 2 are valid.

For C6, restriction by gamma<=P_i^O gives
\[
 \int E_i[H_i\mid O]\,d\gamma\le E_iH_i.
\]
Division by b is unavoidable in this inference. The target height remains
at t+R on a characteristic coarse face; replacing it by a height at t
would change the declared terminal family.

C8 is correctly presented as a sufficient strict comparison after all
signed rectangle faces are assigned, not as an established estimate.
C9 records when increasing vartheta improves the exponential-rate ratio:
the ratio of the displayed history term to the coarse lower bound is
(2A/b) exp[-vartheta(c log(1/R)-H_gamma)].
Thus a positive exponent gap is needed for improvement by increasing
vartheta; fixed prefactors and all remaining bracket/boundary terms still
have to be checked. No parameter choice or target closure follows from
this algebra alone.

The final warning about capping the terminal lag is correct: it changes
the characteristic target and needs a new derivative/payment. I found no
hidden normalization, clock-conditioning, or receiver-source substitution
in the candidate.
