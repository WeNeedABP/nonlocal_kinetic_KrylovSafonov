# Independent audit of the coupled simplex receiver and soft rare calibration

Date: 24 November 2026 UTC. Auditor: `/root`.

CANDIDATE_VERSION:

- SCR38: `../notes/challenge_simplex_coupled_receiver_relaxation.md`,
  `97fd9e363bef586c86497583001e41d66cae984c`.
- SRC38: `../notes/challenge_soft_rare_simplex_complementary_credit.md`,
  `a22c1a5a11b94c90086e0d35d31a1874ed38c1c4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by the
root of two collaborating-agent proofs. The root proposed simplex completion;
the author supplied these receiver and soft-source calculations. This is
not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: exact finite-mark algebra, the positive-source
local Hessian, and the stated static two-atom soft-simplex family with full
tails. No general-simplex reserve or native-history theorem is included.

VERDICT: NO_GAP_FOUND in the displayed scopes.

## SCR38

Decompose x-s into its tangent part orthogonal to the all-ones vector and
its common component. Minimizing c k|x-s-d|^2+C_E k|d|^2 over sum d=0
leaves c k theta on the tangent part and c k on the common part, with
theta=C_E/(c+C_E). This is exactly S3. Dropping the true native box
constraints and then minimizing over nonnegative receiving sources is a
valid lower relaxation; it does not invent an admissible physical receiver.

At a positive old source the receiving Hessian is
2[diag((m-1)chi_i+k theta)+eta 11^T] and the mixed derivative is
2(s_i^(m-1)B_i Dlog B_i)_i. The Schur complement and
Sherman--Morrison formula give S5-S6, with the stated positive sign
and denominator. Boundary source slots require the retained orthant
constraint, as the candidate explicitly says. The rank-one square can
vanish by cancellation, so it is correctly not called a full reserve.

## SRC38: source optimization and the annular credit

For the positive complementary slot, both source amplitudes are bounded
away from zero by choosing the fixed A_0 small. On a fixed own-source
Gaussian ball the opposite likelihood is exponentially small in 1/p.
The ratio of colored source powers adds at most exp(C A_0/p); a smaller
A_0 preserves a strict negative exponent. Outside those balls the base
Gaussian probability is exponentially small and the conditional power
mean is bounded by one. This proves the uniform value error (6).

Completing the Jensen lower quadratic about b/c shows that the actual
source vector differs from b/c by an exponentially small weighted L2
amount. The rare weight 1/k only costs a polynomial factor since
k<=c0/p. Thus each individual source and each nonnegative old Euler
gap has the exponential estimate stated in (8)-(9). A frozen-B
receiver derivative would not justify this source result and is not used.

On the fixed receiving annulus the common source's observation moves to
the rare posterior side with a fixed Gaussian margin. The same source-power
ratio estimate gives B_receiver>=(1-e_p)s_r^(2-m). At the trial
x_0=(1-A/2)/c, direct Bernoulli expansion yields

    x_0+(s_r^(2-m)/k)x_0^(m-1)
       >=1+A(m-k-3)/(2(k+1))

before exponentially small source errors. For the stated small fixed c0
and polynomially nonvanishing A this excess is positive and dominates
those errors. Monotonicity of the scalar source equation then gives
x<=x_0. The exact D^2/k part of the gap is therefore >=kA^2/4.

## SRC38: full stable remainder and Fisher

The native features are constant along the physical line, so the completed
coefficient is the true gap increment. All receiver gaps are nonnegative.
Near zero marks its paired negative part is bounded by a fixed polynomial
in p^(-1),k times h^2; at every mark it is at most twice the old gap.
Integrating min(Ckh^2/p,2g_old) gives
C(k/p)^(sigma/2)g_old^(1-sigma/2). Its exponential smallness follows
for every sigma<2, including the infinite tail. The positive annular
credit is not substituted for that remainder; both are retained.

The first slot is exactly A^2 times the earlier one-slot calculation.
For the complementary Fisher, colored and base posterior scores agree
up to exponential errors on each own-source ball; off those balls the
score is O(1/p) and the base probability is exponentially small. This
proves the stated Fisher bound. The final condition a_exp>sigma-1
is precisely what makes I_sigma(p)=o(k), with the appropriate bounded
and logarithmic interpretations for sigma<=1.

This validates a static calibration with genuine soft overlap. It does
not rule out more complicated interacting simplex configurations.
