# Independent audit of the retained Gaussian Bregman budget

Date: 2026-11-06. Reviewer: `/root/receiving_pressure`.

CANDIDATE_VERSION: `../notes/root_native_gaussian_bregman_budget.md`,
Git blob `4e800bf771666424f65c879bafbe8883890a53a2`.

COMPLETE_SUPPORTING_INPUTS_READ: NSE,
`../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
blob `15ac751466206b6d6582058b09d1e3eaa28de537`, and its independent
audit `../../2026-11-04-window/root_audit_native_stochastic_envelope.md`,
blob `a2c053e34eef9ea3d125d9ea1804514f7e12084d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete independent reconstruction
of the finite-step identity, conditional expectations, stopped ledger,
heat-measure representation, and positive-measure limit. This is a
written review, not formal verification.

VERDICT: **NO_GAP_FOUND in the stated finite-mesh and retained-work scope.**

## 1. Convex slice, post-flight selection, and exact signs

The envelope formula gives

    Phi(c)=sup_v [c dot v+(F(v)-B|v|^2)/(2B)],

at a fixed time-position source. Hence it is convex and every active
winner is a subgradient. The upper bound `G<=M` gives quadratic upper
growth; one fixed competitor gives an affine lower bound. In particular
the fresh Gaussian expectation is finite, including its possibly large
exit increment.

Expanding `G=2B Phi-B|c|^2` gives exactly

    Delta G=2B(u_j-C_j) dot xi_j-B|xi_j|^2+2B R_j.

The Bregman gap is nonnegative for every increment. The new winner
`u_j` is chosen at the post-flight source with the OLD center, before
the fresh increment is exposed. It is therefore predictable for this
conditional expectation; it need not equal the velocity of the
preceding spatial flight. The linear Gaussian term has conditional
mean zero and the quadratic term has conditional mean `2dBh_j`.

## 2. Stopping and the native order

At a compact localization, the alive indicator is determined before
the fresh Gaussian. Including the full last increment and then freezing
preserves its mean-zero linear term even when it causes the exit.
Truncating that increment at the exit would not preserve this argument;
the candidate does not do so. The small spatial flight overshoot is
covered by an enlarged source compact fixed before the native index.

Summing the displayed maximum increments gives the actual stopped
endpoint increment, bounded by NSE's deterministic `C alpha` bound.
Discarding the Bregman term first recovers the inherited stopped
Bihari estimate. Reinserting that estimate pays its fractional term
because

    B^(sigma/2) alpha^(1-sigma/2)=b^(sigma/2) alpha.

Thus NBG5 follows simultaneously with the previous height and receiving
curvature bounds. Dividing by `2B=2b alpha` yields NBG6. The summed
Taylor remainder is sent to zero at each FIXED native field and alpha
before this division is used in a native limit. No uniform modulus
of differentiability in the native index is needed.

The active velocity in the original receiving budget is the pre-flight
winner. The Bregman subgradient is a post-flight winner. The proof does
not identify them or transfer an original-source equation to the
newly shifted Gaussian-center winner outside the stopping region.

## 3. Heat potential and the exact comparison constant

With covariance `2s I`, the center heat generator is `Delta`, so

    E(R_j|past)=P_h phi_j(C_j)-phi_j(C_j)
              =int_0^h P_s Delta phi_j(C_j)ds.

There is no factor one half in the last expression. A direct rigorous
verification differentiates `P_s phi_j` for `s>0`, integrates from
`epsilon` to `h`, and sends `epsilon` down to zero. Convexity gives a
positive Hessian trace measure, quadratic growth gives finite Gaussian
integrals, and continuity gives `P_epsilon phi_j->phi_j`. This also
justifies the equivalent smoothing argument in the candidate.

For `h/2<=s<=h`,

    p_s(z)/p_(h/2)(z)
       =(h/(2s))^(d/2)
         exp[|z|^2(1/(2h)-1/(4s))]>=2^(-d/2).

Integration on this half interval therefore gives
`E(R_j|past)>=(h/2)2^(-d/2)P_(h/2)Delta phi_j(C_j)`.
The factor `2^(1+d/2)` in NBG8 is correct.

## 4. Positive work measure and its deliberate trace limitation

The base atom of NBG9 is at the old center and post-flight spatial
source, both known before the increment. It stays in the fixed compact
up to the already controlled vanishing spatial overshoot. Its total
expected mass equals the expected sum of Bregman gaps. Positive finite
measure compactness therefore permits a further extraction along the
same selected law/field subsequence.

The retained ledger is interpreted first on continuity time sets of
the positive limiting measure, and then with the usual one-sided
measure bounds if an endpoint carries mass. This is compatible with
the candidate's measure formulation. Bounded expected random mass
also gives tightness of the random work measures after localization.

No product of the limiting occupation and a singular Hessian is
identified. In the genuinely smooth-envelope case, the ordinary Ito
trace agrees with the heat limit. Smoothness of the original potential
alone need not make its hard envelope smooth; that case continues to
require the retained positive measure formulation. This is the meaning
of the smooth-data exception used in this audit.

## 5. Diagnostic and surviving conclusion

For the adapted slice `|c-C_j|` and subgradient zero, the exact gap is
`|xi_j|`. A one-dimensional Gaussian with variance `2h` has expected
absolute value `2sqrt(h/pi)`. The total over `H/h` steps diverges as
`2H/(sqrt(pi)sqrt(h))`, as stated. This diagnostic tests the actual
fresh-increment work and does not purport to be a native example.

NBG therefore retains a real additional positive budget on the actual
NSE approximation. It does not yet control the derivative of the
physical endpoint with respect to a conditioned Gaussian parameter,
nor pay an arbitrary feedback population. Those remain separate
mathematical obligations.

ISSUES: no material gap found. The smooth-envelope qualification above
is retained explicitly when discussing an ordinary Ito identification.
