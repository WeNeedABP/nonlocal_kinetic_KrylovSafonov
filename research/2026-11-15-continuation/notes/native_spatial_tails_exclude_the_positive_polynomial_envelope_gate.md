# The actual spatial tails exclude the positive polynomial envelope gate

Date: 2026-11-15 UTC. Author: /root.
Abbreviation: **PTE**, version 1. Status: proved corollary of OST and CPF;
independent written review requested. No target conclusion is claimed.

CPF gives a valid compact-parent polynomial approximation theorem and
isolates a positive tail envelope as a sufficient condition for extending
it. OST proves that this particular envelope condition fails for the
complete native old-source population. The actual polynomial regression
defect is a different quantity and remains open.

## 1. Same observation, same complete population

Use CPF's choices

    beta=3/4,  g(v)=exp(-<v>^beta),  h(f)=exp(-<f>^beta),
    F=X+tau V+epsilon Z,      0<epsilon<=tau<=H,

and the genuine original first-product population M_t, with all later
marks retained. Take a fixed old-source observation strip separated by
h_0>0 from a compact birth subpopulation of positive structural mass.
NCM verifies this birth input, and OST applies to its complete futures.

Fix a spatial cube radius R_0>=1 and put R_c=R_0+2. CPF12 is

    T_(R_0,n)(t,tau)
      =a_0^(-1) E_M,Z g(V)h(F)
         [1+max(1,|F|_infinity/R_c)^(2dn)]
                               1_(|X|_infinity>R_0).       (PTE1)

The auxiliary Y in CPF is absent only because its independent law
integrates to one in this expression. No observation or actual path
has been changed.

## 2. Uniform factorial-scale lower growth

There are constants C_1,C_2,C_3 and n_0, depending on the fixed
structural data and R_0, such that for all n>=n_0,

    log T_(R_0,n)
      >=(2d/beta)n log n-C_1 n-C_2 log n-C_3.          (PTE2)

The constants are uniform over the native smooth rows, their individual
derivative norms, the classical index, the permitted observation times,
and the Gaussian widths above.

Proof. OST's selected event has, for every sufficiently large L,

    c_X L<=|X|<=C_X L,   |V|<=R_1,
    mass >=c L^(-p),           p=d+2sigma.

Intersect with the independent event |Z|<=1. Since tau<=H and
epsilon<=1 (enlarge a harmless fixed bound if H>1), the displacement
|F-X| is bounded by a structural constant. For large L this gives

    |X|_infinity>R_0,
    |F|_infinity>=c_0 L,
    |F|<=C_0 L,
    g(V)>=c_g,
    h(F)>=exp(-C_h L^beta).

Here the Euclidean lower annulus gives the infinity-norm lower bound
after division by sqrt(d). The resulting lower bound on PTE1 is

    T_(R_0,n)>=c L^(-p) exp(-C_h L^beta)
                                  (c_0 L/R_c)^(2dn).      (PTE3)

Choose L=L_0 n^(1/beta), with a fixed L_0>0, and increase n_0 so
all preceding annular restrictions hold. Taking logarithms gives

    (2d/beta)n log n
     +[2d log(c_0 L_0/R_c)-C_h L_0^beta]n
     -(p/beta)log n+log c-p log L_0.

This is PTE2. In particular no upper-tail estimate or moment-determinacy
criterion has been used: PTE2 follows from positive actual event mass.

## 3. CPF's fixed-cube integrated envelope premise is false

CPF chooses n_z=ceil(exp(5z/8)). PTE2 implies, for all sufficiently
large z in its permitted fine range,

    T_(R_0,n_z)(T-exp(-z),exp(-z))
                           >=exp(c_* z exp(5z/8)),         (PTE4)

with one fixed c_*>0 after increasing the lower z threshold. The
right side is independent of the native indices. A fixed terminal
interval [T_-,T_+] lies in the old-source strip when z is large enough.
Integration in T therefore multiplies this lower bound by a fixed
positive interval length.

For every fixed finite prefix M the native order allows alpha small
enough that M<=c_f/alpha, followed by the prescribed classical passage.
The uniform positive lower bound survives those passages. Letting the
arbitrary finite prefix M increase then shows

    sup_M liminf_native int_(z_*)^M int_(T_-)^(T_+)
                     T_(R_0,n_z)(T-exp(-z),exp(-z)) dT dz
                                                    =infinity. (PTE5)

Thus CPF14 cannot hold with one fixed structural R_0 for the actual
complete old-source population. This is stronger than observing that
ordinary tightness does not imply CPF14.

## 4. What is and is not ruled out

PTE1 is a positive worst-case growth envelope for a Bernstein
polynomial. It is not the loss of the actual optimal polynomial.
Indeed JBP's optimal risk is always at most one quarter of its finite
observation mass, because the constant predictor 1/2 is available.
No divergence of that risk is asserted by PTE4.

A specially constructed polynomial may have a much smaller far-field
loss than its absolute growth envelope, or one may use a different
approximation whose constants and tail cancellation are actually
proved. Such a construction would have to estimate the literal
native color loss. The positive envelope PTE1, compact birth support,
and a growing CPB stopping box cannot provide that estimate.

This does not create a native sharp-failure sequence or disprove the
original Euclidean Hölder estimate. It closes one specific sufficient
tail gate in the proposed polynomial proof.

## Exact source bindings

- OST v1, `original_old_source_spatial_tails_survive_endpoint_velocity_weights.md`,
  blob `3bd49074f5e5ad1b9a9618480194cf3369b96b99`;
  independent audit `../audits/alternate_audit_original_old_source_spatial_tails.md`,
  blob `6328b109ead3782cebed9bb2d480ae16cd1e1e27`.
- CPF v1, `lag_compact_parent_polynomial_fine_approximation_and_its_native_tail_gate.md`,
  blob `d1270639a0d174f3f426333ec7afe93c6d728c79`;
  independent audit `../audits/alternate_audit_compact_parent_polynomial_fine_approximation.md`,
  blob `ed29bbf251b7fe10b59c0289f8e66434b81695da`.
- NCM v1, `native_compact_color_mass_and_the_actual_output_bridge_cost.md`,
  blob `31486bd63d25acf9b11c776f089dc4fd977e7c5e`.

The proof and failure claim concern precisely the positive CPF12
envelope; they do not replace its unresolved polynomial color-loss
question by a stronger statement.
