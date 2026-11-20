# Audit of calibrated-height time cancellation

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/challenge_calibrated_height_occupation_time_cancellation.md`,
exact **a0b495d2af8a98c2cc487eaa21d068b4c97f3222**.
Verdict: **NO_GAP_FOUND in the declared SHS/OPE refinement**.

The full candidate was read. The complete exact SHM, SHS and
OPE sources are this auditor's earlier work; their independent
audits were also read. Full UET34
**3f7eab01e1a0b6343ca928ed6cf3340c9c2e1bcb** was read for
the endpoint gap premise. This review checks the new equality
stability, physical time cancellation, and exponents; it does
not assert a positive original-prefix entropy gain.

At each time the pair estimate gives a NONNEGATIVE deficit
R=alpha H_raw+N-s_alpha B. Its integral is O(alpha), because
the actual height resource is at most d+C and the calibrated
minority integral is alpha d+O(alpha). The denominator correction
(1-s_alpha)B has size O(alpha^2 d)=o(alpha). Rearranging gives
the L1 relation H4. Adding the actual P component costs only
O(alpha), by SHS; no full-height term is omitted.

Cauchy on the same observed population gives H5. The frozen
coercive exit resource indeed implies the integrated lost mass
bound H6, without a pointwise endpoint mass floor. The alternative
bound theta int(1-m)<=C alpha/theta is also consistent with
H5: alpha/theta is proportional to alpha^kappa, which is at
most sqrt(alpha) for kappa>1/2. Thus the full live-height mean
has precisely the L1-time calibration H7.

For the exact OPE term, extending the smooth compact time weight
by zero makes the constant part d/T cancel identically in
int[eta(r)-eta(r-s)]dr. Bounding only H-d/T gives H9 with
tau h^2 alpha^(-1)sqrt(alpha), and division by h gives the
second term in H10. No derivative of H, of the posterior or of
the rough row enters. All other OPE endpoint, slack and full
receiving-exit prices remain unchanged.

With tau<=C alpha, h=alpha^(1/4) balances alpha/h and
h sqrt(alpha), both alpha^(3/4). Comparison with
theta^2 proportional to alpha^(2-2kappa) gives exactly
kappa>5/8. For a hypothetical c theta h^m lower gain, direct
comparison of exponents gives gamma<kappa/(m+1) and, for
m>1, gamma<(kappa-1/2)/(m-1). The m=1 endpoint condition is
correctly stated. These are conditional scale checks, not a
new lower bound.

The candidate correctly keeps the SAME future full-phase
observation in the entropy difference. A projected or
time-erased occupation floor is still not a substitute for
that remaining original-prefix gain.
