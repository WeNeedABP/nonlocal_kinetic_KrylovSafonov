# Common invariant weights and the infinite square-sector example are compatible

Date: 2026-11-08. Author: /root. Abbreviation: ISR.
Status: **WRITTEN SCOPE RECONCILIATION; independent audit requested.**

The exact target remains unresolved. This note resolves a bounded source-comparison question, OPEN-5. It does not construct an invariant weight for a general target kernel, or re-prove the entire inherited regularity theorem. The mathematical distinction below is reconstructed directly; the full proper-class theorem retains its already recorded independent audit and proof dependencies.

## 1. Exact sources and the question

All versions below are present in commit `572fc43cbc669f0d78357a9a74655971cf309b3c`; the blobs are unchanged from the earlier archive.

| Label | Source path | Git blob |
|---|---|---|
| Guardrail | `research/2026-11-03-evening/root_recovered_scope_reconciliation.md` | `4f959a921fed923de738aa06ea1e17f61404dd7c` |
| CIW | `research/legacy-root/notes/2026-10-25c/common_invariant_weight_holder_20261025c.md` | `f959beb32d7a3d1829592ef7bb332c602b36dae5` |
| CIW audit | `research/legacy-root/notes/2026-10-25c/common_invariant_weight_holder_audit_20261025c.md` | `c2978028050081cf390335657463986a5c88279e` |
| IWS | `research/2026-11-02-window/current_invariant_weight_dyadic_form.md` | `a0d9b9fb6d8b16c3e723e1af2b45b839e0a61666` |
| IWS audit | `research/2026-11-02-window/direct_audit_invariant_weight_dyadic_form.md` | `b0117366ccf338c7b5d2b2bec7af85e78cbde42c` |
| IWE | `research/2026-11-02-window/current_invariant_infinite_sector_example.md` | `f45bd91101f826f2b5f1c43dab8a1ee10c118616` |
| IWE audit | `research/2026-11-02-window/direct_audit_invariant_infinite_sector_example.md` | `7694017cd1afba4bec29138e1c3ecac4cd60471e` |

The guardrail withholds broad invariant-weight promotion until CIW is reconciled with IWE. Reading the exact hypotheses gives **harmless coexistence**, not a counterexample to CIW. The word "sector" refers to two different estimates in this chain. IWE itself expressly distinguishes them.

## 2. What CIW assumes and proves

CIW1 assumes a global velocity extension that preserves all original rows, the same stable bounds and increment evenness. It additionally assumes ONE measurable velocity weight, independent of time and space,

    0<c_q<=q(v)<=C_q<infinity,
    integral q(v)L_(t,x)phi(v)dv=0

for every compact smooth test and almost every `(t,x)`. The conclusion is the target-shaped interior Holder estimate, with additional dependence on `C_q/c_q`. The exact target does not contain this common-weight assumption.

CIW2 uses the bilinear form

    E_q(f,g)=-integral q(Lf)g,
    |E_q(f,g)|<=C ||f||_(dot H^(sigma/2))
                         ||g||_(dot H^(sigma/2)).       (ISR1)

It also proves quadratic coercivity. Neither CIW1 nor CIW2 assumes

    sup_v integral (J_a^q(v,v'))^2/J_s^q(v,v')dv'<infinity, (ISR2)

where `J^q=qK` and `J_s^q,J_a^q` are its receiver-symmetric and antisymmetric parts. It does not assume a uniformly bounded transposed first moment. It does not assert that a bounded rough `q` is an `H^s` multiplier, or that `L` alone maps `H^s` to `H^(-s)`.

The remaining CIW argument uses weighted transport, the exact equality for an energy comparison solution, velocity averaging of `qF`, and recovery by the positive averages `S_epsilon(qF)/S_epsilon q`. Those are separate analytic steps, included in CIW3--6 and its matching audit. IWS alone does not construct the evolution or prove Holder regularity.

## 3. Direct check of the bilinear distinction

Put `s=sigma/2`. For Littlewood--Paley pieces `f_j,g_k`, original increment evenness and the stable upper bound give

    ||q L f_j||_2<=C 2^(sigma j)||f_j||_2.             (ISR3)

When `j<=k`, this direct bound, normalized by `2^(sj)2^(sk)`, decays as `2^(-s(k-j))`. It does not use regularity of the coefficient or of `q`.

For the other orientation use the invariant product identity

    E_q(f_j,g_k)+E_q(g_k,f_j)=integral q Gamma_K(f_j,g_k).

The low-input transposed term has the preceding direct bound. The mixed increment term is bounded by the product of the `L^2` norms times

    I_jk=int_0^infinity min(2^j r,1)min(2^k r,1)
                                      r^(-1-sigma)dr.

For `j>=k`, splitting at `2^(-j)` and `2^(-k)` gives

    I_jk <= C 2^(sigma k),                         0<sigma<1;
    I_jk <= C(1+j-k)2^k,                           sigma=1;
    I_jk <= C 2^(k+(sigma-1)j),                     1<sigma<2.

After division by `2^(sj)2^(sk)`, all three kernels are summable in `j-k`: respectively exponential decay of rate `s`, exponential decay with the harmless linear factor at the midpoint, and rate `1-s`. Summation proves ISR1. No pointwise square of the receiver-antisymmetric kernel occurs.

The quadratic product identity and invariance give

    E_q(f,f)=(1/2) integral integral q(v)K(v,v+w)
                                      |f(v+w)-f(v)|^2 dw dv,

so the stable lower bound gives coercivity. IWS supplies the corresponding inhomogeneous calculation with a bounded distributional adjoint defect. Its hard-cutoff warning remains valid: arbitrary truncations need not preserve a merely distributional invariant weight. The full-form argument does not assume that they do.

## 4. IWE meets the exact additional hypothesis of CIW

For `d>=2`, IWE defines on the unit sphere

    f(theta)=1-cos(theta_1),     g(theta)=theta_1 sin(theta_1),
    c=<f,g>/<f,f>,              a=(g-cf)/||g-cf||_infinity.

Then `a` is even, nonzero, bounded by one, and

    integral a(theta)[1-cos(theta_1)]dtheta=0,
    C_a=integral a(theta)theta_1 sin(theta_1)dtheta>0.

For `0<epsilon<1/2` and arbitrary Borel `b(t,x)` in `[1/2,1]`, its GLOBAL kernel is

    K(t,x,v,v+w)=|w|^(-d-sigma)
       [1+epsilon b(t,x)a(w/|w|)sin(v_1/|w|)],   |w|<1,

and the unperturbed stable kernel for `|w|>=1`. Thus the global-extension condition is already satisfied, the stable bounds are `1-epsilon,1+epsilon`, and increments are even.

For a radius `r<1` and `z=v_1/r`, its adjoint angular defect is

    integral a(theta)[sin(z-theta_1)-sin(z)]dtheta=0.

The cosine term vanishes by the defining orthogonality; the sine term vanishes by oddness. Consequently every radial hard cutoff preserves Lebesgue measure. Passing through the paired smooth-test integral gives `L^*1=0` distributionally. Hence IWE satisfies CIW1 with the SAME weight `q=1` for all `(t,x)`, and with ratio one, even when `b` has arbitrary measurable spacetime dependence.

IWE separately proves that ISR2 is infinite for every bounded positive weight at almost every interior velocity. For `sigma>=1` its transposed first moment is essentially unbounded near `v_1=0`; its exact radial factor is

    -epsilon b C_a e_1 int_delta^R r^(-sigma)cos(v_1/r)dr.

Neither failure contradicts ISR1 or any stated premise of CIW. IWE is an example INSIDE the common-invariant-weight class and OUTSIDE the bounded-square-sector class. Its own text states this distinction explicitly. It is not a Holder counterexample.

## 5. Correct status and remaining limits

After independent review of this reconciliation, OPEN-5 can be marked closed as a scope-audit task. The appropriate theorem label is:

> Checked proper-class result under a globally admissible extension and one common bounded positive invariant velocity weight; exact source CIW and matching audit above. The infinite-square-sector example is compatible with this result and satisfies its additional hypothesis.

This does not justify the phrase "all invariant-weight kernels" without its qualifiers. Weights depending on `(t,x)`, different weights for different source parameters, local weights with no admissible extension, weights lacking two-sided bounds, and general target kernels are not included. Nor should IWS's bounded-defect form estimate alone be listed as a completed evolution theorem.

No historical theorem, audit or example needs to be changed. The downstream correction is to remove only the unresolved CIW-versus-IWE contradiction guardrail from the live navigation, while retaining all theorem premises and the general target's unresolved status. The principal open bottlenecks in native occupation overlap and source-controlled transport remain unchanged.
