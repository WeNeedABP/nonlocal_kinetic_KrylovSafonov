# SC-RPC30-A1 — Independent audit of the intrinsic radial feature budget

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND.**

Audited source: RPC30, \`root_intrinsic_radial_feature_budget_obstruction.md\`, blob \`ab637eabefe1e31384567f4442c5cd510f66e616\`.

The weighted sign-vector strengthening was contributed by this auditor after independently checking the root's equal-amplitude argument. This is a checked elementary obstruction to a coefficient-only factorization route, not an independent formal verification or a target counterexample.

## 1. Exact finite table estimate

Replacing \(A_s\) by \(C_s=(A_s-A_{-s})/2\) removes both deterministic baselines and preserves \(\|C_s\|\le R\). Therefore
\[
 \langle B_l,C_s\rangle=\varepsilon_l s_l.
\]
For deterministic weights \(u_l\), independent uniform signs give
\[
 \sum_lu_l\varepsilon_l
 =E_s\langle\sum_lu_ls_lB_l,C_s\rangle
 \le R\big(\sum_lu_l^2\|B_l\|^2\big)^{1/2}
 \le RB\|u\|_2.
\]
The cross terms vanish exactly in the Hilbert norm square; no independence of \(C_s\) from the signs is used. Choosing \(u_l=\varepsilon_l\) gives \(B^2R^2\ge\sum_l\varepsilon_l^2\). The argument is valid in any real Hilbert space and makes no linearity assumption on the feature assignment.

## 2. Almost-everywhere kernel representation

The time-independent Rademacher kernel in RPC(3) is measurable, increment even, and obeys the same fixed \(\lambda,\Lambda\) for every number of shells. It is a valid target kernel, without asserting any corresponding regularity-violating solution.

After choosing a good time and direction by Fubini, the representation holds for almost every phase and radius. Averaging over a positive-width shell is legitimate: the Hilbert profile is bounded and strongly measurable, so it is Bochner integrable, and its average has norm at most \(B\). The deterministic baseline is integrable too; the representation and the actual row bound imply \(|q_0|\le\Lambda+BR\) almost everywhere on the relevant variables.

Countably many shell identities share a common full-measure set of phases. Every finite Rademacher sign pattern occurs on positive phase measure, so one may choose a representative for each pattern from that full-measure set. This produces the finite table without requiring a pointwise identity at any specially chosen radius.

Thus a single finite budget for the infinite fixed-amplitude kernel would imply \(B^2R^2\ge N\varepsilon^2\) for every \(N\), a contradiction.

## 3. HFC identification and sharpness

HFC maps to the Hilbert representation by \(B=(b_j/\sqrt{c_j})_j\) and \(A=(\sqrt{c_j}a_j)_j\), with bounds \(K^{1/2}\) and \(C_f^{1/2}\). Hence \(KC_f\ge\sum_{l\le N}\varepsilon_l^2\), even after changing the factorization or deterministic baseline.

For disjoint shells with square-summable amplitudes, the natural HFC factorization has exactly \(K=1\), \(C_f=\sum_l\varepsilon_l^2\). The necessity and sufficiency agree for this independent-sign family.

The finite-\(N\) smooth-phase version is also valid: disjoint smaller balls retain each exact sign pattern while smooth interpolations stay in \([-1,1]\). Fixed ellipticity is preserved and the same lower bound applies.

## Scope

This rules out obtaining a structural Hilbert feature budget from boundedness and increment evenness alone. It does not rule out the unrestricted Hölder theorem or a method using actual physical-time evolution, projected occupation, or contact geometry. No solution-level counterexample is constructed.
