# Audit of the actual raw-posterior energy and regression-tail identity

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate read in full: `notes/duality_raw_posterior_energy_and_regression_tail.md`,
exact Git blob **8b5104804d244ab94f9702aa14a9b06238b33dad**.
Outcome: **NO_GAP_FOUND in the declared finite-stage common-Markov,
native mean-source and finite-tail scope.** The surviving adjoint
regression-square action remains unsigned.

The complete candidate and its GOT34/GST34, PTS34, NTR34, IFA34,
TDP34 and SWQ34 dependencies were read. This auditor authored
GOT/PTS and separately audited GST; those dependencies are not
represented as newly independent results here.

## 1. Exact information identity

The state-only frozen row is essential. Conditional independence of
the future from the immutable label given Z_s gives

    E[r_s(Z_s) P_(s,t)r_t(Z_s)] = E[r_t(Z_t)^2].

Expanding the first square in R4 and adding the conditional variance
gives exactly `E r_s^2-E r_t^2=Q(t)-Q(s)`. Both terms are nonnegative;
there is no missing factor two. The same Markov property proves
monotonicity of Q. A history-flag or label-dependent continuation
would require another proof and is correctly excluded.

## 2. Jump bracket without smoothing the actual law

At fixed finite annular proposal cutoff the frozen process has an
additive constant stable baseline and a finite exogenous proposal
clock. The no-proposal event gives R2 with its exact exponentially
small finite-stage constant. The last free baseline interval gives
absolute continuity at every positive time. This is a fact about
this constructed law, not a uniform rough heat-kernel assertion.

For the forward bounded Doob martingale of r_t(Z_t), the strong
Markov representation holds at every finite-annulus jump time.
Its predictable pre-jump value agrees with `u(v,Z_(v-))` on the
dt-times-source carrier by Fubini from deterministic-time Markov
representations. The difference is predictable; compensation
therefore transfers this equality to the finite-annulus jump
intensity. The post-jump value is the same potential at the true
receiver. Thus the actual jump square is the displayed square
difference of u. Expected bracket equals the martingale variance
increment; discarding any other bracket is favorable. Exhausting
finite annuli gives R5 without a posterior derivative assumption.

For the piecewise terminal potentials u_n, R4 at the interior time
v implies the L2(dt mu_t) estimate R6, because the integral of each
monotone information increment is bounded by its interval length
times the endpoint increment. The sum is at most the mesh times
Q(T1)-Q(0). A subsequence therefore converges dt mu_t almost
everywhere. Strict positivity of the actual positive-time density
transfers that convergence to Lebesgue almost everywhere; translation
and Fubini then transfer it to the receiving arguments on every
finite original annulus. Fatou followed by annular exhaustion is
legitimate and yields R7 with coefficient one. No changed row or
changed law enters this passage.

## 3. Native mean source and the shorter wedge

The raw posterior minimizes physical classification mean-square
loss. Clipped W is a valid comparison, and its literal live error is
bounded by alpha H_I+c0 alpha; exited paths cost at most their true
mass. GOT therefore pays Q pointwise in time. GST pays only its
time integral, but Q is nondecreasing, so

    Q(T1) <= [int_0^T Q(t)dt]/(T-T1).

Taking the wedge closing time at most T/2 gives R10. This restores
the posterior energy on that wedge while preserving GST's weaker
resource scope. It does not restore W square work, conditional
height estimates, or an inverse-power source ledger. The conservative
posterior in this auxiliary calculation does not replace the LIVE
posterior used in the selected source constraint.

## 4. Tail algebra and parameters

For the canonical regression square, conditioning gives exactly
`int R_h dmu=M_h-Q`, including its stated mass normalization. The
finite-tail product rules give R15 with signs

    -2(r-A_h)L_R r - Gamma_R r + 2 Gamma_R(r,A_h).

Since the true positive tail is a subkernel of the selected original
row, its posterior energy is bounded by R7. Its finite rate and
bounded r,A_h give the two Cauchy terms with total coefficient four
in R16. Integrating h^(-1/2) against (H/h)^delta yields exactly
H^(1/2)/(1/2-delta); integrating one yields H/(1-delta). This
checks R17 and its uniformity in the fine age. There is no hidden
critical-age fidelity remainder.

The faster passive diagonal R19 satisfies alpha*m->0 and has
`kappa^(-sigma/2) sqrt(alpha)->0` precisely under the displayed
restriction beta<(4-2sigma)/sigma. It is correctly separated from
other comparisons that carry inverse-fine-age constants.

Finally, the native energy controls the error around the NONNEGATIVE
regression square, not its adjoint generator sign. Nonnegative R_h
can have negative original-row action on the actual nonstationary
source measure. The candidate correctly retains that obligation.
