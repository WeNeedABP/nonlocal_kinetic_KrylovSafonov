# Audit: matched Gaussian copy and same-box constant core

Date: 2026-11-09 UTC. Reviewer: /root.

Candidate: `../notes/matched_gaussian_copy_constant_core_feasibility_guard.md`,
frozen Git blob `1ff7af8174a4b6f4a0dac77789d7b38c1969324b`.

Verdict: **NO_GAP_FOUND in the precise same-box periodic feasibility
guard.** The reviewer asked that a varying-copy diagonal be distinguished
from PQM's fixed-action radius example; the candidate supplies an
independent full-tail calculation for that distinction.

With normalized Haar measure, int(-cos v)_+=1/pi and the stable
symbol of cos v is -psi. Hence the bang-bang scalar row gives the
maximal pairing D psi/pi, D=Lambda-lambda. The complete real increment
measure is retained on the torus, so no tail truncation enters this
calculation. Positive Gaussian copying multiplies that pairing by
exp(-theta), while leaving the uniform prior unchanged.

The copied action is feasible in the original box: the row S_theta a
has exactly that action. If another representative is independent of
phase in the inner marks, those marks contribute zero to the cosine
pairing. Maximizing every outer mark over the same box leaves at most
D(psi-psi_core)/pi. Thus psi_core<=(1-exp(-theta))psi is necessary.
At R=c_0 sqrt(theta), the core is comparable to R^(2-sigma), whereas
the right side is O(theta). Since 0<sigma<2, the necessary inequality
fails for every fixed c_0>0 at small theta.

For the quantitative version, subtracting the phase mean leaves the
same cosine pairing. Cauchy--Schwarz with the normalized core weight
m_R proportional to R^(sigma-2)w^2 nu gives a complementary squared
factor O(R^(4-2sigma)); the required pairing is order D R^(2-sigma).
The normalized coefficient variance is therefore bounded below by
c D^2. This checks the stated scaling and does not yield a Gaussian
amplitude-dissipation lower bound, because the phase frequency is fixed.

The bounded positive scalar multiplier has the usual stable time-change
realization, but only its instantaneous periodic action is needed.
There is no native common classical field or kinetic counterexample.
The guard requires the SAME structural box and an EXACT phase-constant
core. In particular it does not contradict LAR's enlarged receiving
box and nonconstant finite-rate core, nor rule out a signed-source
representation or a different observation kernel.

