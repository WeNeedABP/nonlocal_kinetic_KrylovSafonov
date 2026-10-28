# The L1 obstruction also defeats adaptive scalar references

Date: 2026-10-28. Author: `/root/label_rigidity`.
This is a separate corollary of LRO, frozen source
`label_rigidity_actual_l1_replacement_obstruction.md`, blob
`7ff2d4eb1b2a0905716bd54c8a040c8f9ecd7deb`. That source is unchanged.

Fix positive constants 0<c_-<=c_+<infinity. In LRO replace the fixed
scalar c by ANY predictable scalar reference c_t(omega) in [c_-,c_+].
It may depend on the current state, the whole past, and the selected
index N. Interpret its comparison generator at that actual state as
c_t L_1. It remains scalar in the physical increment.

LRO gives L_k g_N=f_N and L_1 g_N=H_N. Pointwise, without any independence
between c_t and V_t,

    |c_t H_N(V_t)-f_N(V_t)|
                   >=c_- |H_N(V_t)|-|f_N(V_t)|.

The SAME actual law has Haar velocity modulo 2pi, so

    E int_0^T |(c_t L_1-L_k)b_(alpha,N)(V_t)|dt
             >=alpha T[c_- ||H_N||L1-2].               (ASR1)

Since ||H_N||L1 is unbounded, select N after alpha to make this lower
bound arbitrarily large, uniformly over ALL such predictable scalar
choices. The original source, energy, range and Holder bounds of LRO
remain unchanged. Thus adaptively selecting a positive scalar stable
baseline does not repair the budget-only replacement estimate.

The restriction to scalar increment dependence is essential. Choosing
the actual deterministic profile k(w) as reference gives zero error in
this example. The construction still supplies only one-color budgets,
not the sharp two-anchor/nontrivial-tag data of the full target route.
