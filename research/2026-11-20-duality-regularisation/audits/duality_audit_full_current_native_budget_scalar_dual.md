# Independent audit: the full-current budget and exact scalar dual

Date: 20 November 2026. Reviewer: `/root/duality_bridge`.
Candidate: FUC34,
`notes/root_full_current_native_budget_and_scalar_dual.md`,
exact blob **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**.
Verdict: **NO_GAP_FOUND in the declared actual-law budget, unweighted
wedge and finite scalar-dual scope.** The positive parallel mode is
not resolved by this audit.

## Exact inputs

The complete candidate and RDI34
**4903daad66fdd056082233bfc6006885d3450e89** were read, including RDI's
all-mark output-cutoff envelope. TDP, TQB, HLC, SWQ and GST were
already read at the candidate's stated versions. The complete current
UNW text was also read with its correction requiring
`m0>=max(1,c0)` in the native height layer cake. That condition is
retained here when applying FUC's bulk premise. FUC does not introduce
its own conflicting choice of m0; its citation of the earlier UNW
read-version is provenance rather than a different core restriction.

## Reconstruction

1. **The positive test derivative is relative to the right carrier.**
   TDP gives pointwise derivative/shift bounds for K_h. Integrating
   those bounds against the nonnegative bounded actual T_i transfers
   them directly to phi_i=K_h^*T_i. On |w|<=h^(1/sigma), the segment
   shift ratio is bounded, so Taylor's paired formula proves F2.
   The source row is never differentiated.

2. **The full residual lower bound retains all marks.** The small
   mark integral of |w|^2 nu is C h^((2-sigma)/sigma), giving
   C h^(-1)phi_i after the Hessian scale. On the large complement,
   dropping the nonnegative receiving gain leaves at most the real
   outgoing rate C h^(-1) times phi_i. Mark evenness identifies this
   unpaired calculation with the full paired generator. Summing on
   the actual source gives F3 because sum_i int phi_i dmu_i=M.

3. **The coefficient's absolute budget has the stated normalization.**
   On a symmetric large-mark region E,
   `(1/2)int sum_i mu_i|delta^2 phi_i|nu` is at most the common
   action A_E plus `2 nu(E) M`. The common-channel quadratic action
   is exactly int a int_E|pi(y+w)-pi(y)|^2nu and is nonnegative.
   Its value on E is bounded by its full value A_0. The small-mark
   F2 calculation completes F4. Triangle inequality before the
   age/time integrals proves F5 with the literal source posterior.

4. **No split parameter is hidden in the direct wedge.** The exact
   triangular transport identity contributes -b S_0+Jcal_h/h. Reserving
   lambda_b of the real selected row therefore leaves
   `(lambda_b-b)A_0+C_(q-lambda_b)+A_(Jcal_h)/h` as in F6.
   The shrinking-wedge conormal produces Initial+(1-zeta)Sloping
   on the left of F7, with the stated signs of the physical current
   and source. The live exit is still a genuine negative source.

5. **The native uniform budget follows without a multiplier estimate.**
   HLC/UNW with m0>=max(1,c0) and the declared alpha*m(h) restriction
   supplies int M/h<=B_* along the actual j-first sequence. Insert
   F3 into F7, retain the fine/exit debts until their prescribed
   limits, and drop only nonnegative terms. This bounds int A_0.
   F5 then bounds the complete absolute c coefficient. The fixed
   positive initial overlap separately forces F9. These arguments
   do not claim the finite tail and the full residual are identical.

6. **The full-current feedback has a legitimate finite preliminary
   bound.** At fixed positive ages, bounded tests and the relative
   Hessian give an all-mark absolute coefficient bound C/h, even
   before using native overlap. Integrating gives C log(H/e), which
   suffices in GST's finite penalty construction. RDI's L1 kernel
   envelope for paired differences controls the removed output tails:
   small marks use the integrable second derivative, intermediate
   marks use translated-kernel tightness, and large marks use their
   finite stable tail. Compact positivity removes padding afterwards.
   No uniform actual native bound is assigned to arbitrary candidate
   flows in the preliminary fixed-point domain.

7. **The exact scalar dual factors check.** For a fixed candidate
   live flow, write q=m_c+v, |v|<=d_c. The Lagrangian of the
   objective `(1/2)int(q-lambda_b)c` with source inequality
   `(1/2)int(q-k_*)b<=d_alpha` is

       (m_c-lambda_b)C_A/2
         +tau[d_alpha+B_A/2]
         +(1/2)int v(c-tau b).

   Its interval supremum is `(d_c/2)int|c-tau b|`. The exterior
   constant-row action is E_out>=0. This reconstructs F10 exactly.
   C_A>=0 is twice the common annular action, and the algebraic
   condition B_A/2+d_alpha>=0 is exactly feasibility of the
   constant midpoint row. Hence F11 is valid.

The nonnegativity statements C_A>=0 and E_out>=0 concern the
genuine unpadded posterior tests. A preliminary cutoff/padded
objective need not have that exact sign. FUC's declared removal at
fixed positive ages gives the genuine finite comparison with its
controlled error; it must be retained in an implementation of the
limit rather than asserted for arbitrary padded tests.

The audit establishes the finite absolute current budget and the
precise remaining one-ray competition. It does not turn a bounded
L1 coefficient into a bound for tau when the source coefficient
degenerates, and it does not establish midpoint feasibility.
