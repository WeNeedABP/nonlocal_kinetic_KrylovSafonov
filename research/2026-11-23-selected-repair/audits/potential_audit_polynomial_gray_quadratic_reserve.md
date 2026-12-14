# Independent audit of the polynomial gray quadratic reserve

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.
Verdict: **NO_GAP_FOUND in the stated auxiliary reserve and current scope**.
This is a written mathematical audit, not formal verification or a proof
of the unrestricted target.

## Exact source and dependencies reviewed

Source: PQP37, `../notes/root_polynomial_gray_penalty_for_quadratic_risk.md`,
exact Git blob `8d866f346c830f9076802b04af054106f4930afb`, checked
directly from its bytes. The full source was read. I also re-read the
complete QRC37 source,
`../notes/repair_quadratic_risk_complete_weighted_current.md`, exact
`6087ed009d4a9b09f7e37628c709143ababd3f6b`, including its finite-copy
identity, receiving product, half-energy allocation, and coarse/fine
comparison. ACP37 and PMI37 are the previously inspected full actual
field-action and kernel-increment inputs at
`b05326efae305434232da62cc60ed8a8ceca355e` and
`68cb258ad218967e85a6f72472db5ad08a960540`.

## Reconstruction

1. With the CONSTANT A=H+u_0, both affine features are nonnegative,
   including the inactive cap. At the active source write y=D+u.
   Direct expansion gives

       A^2 e_poly=2Ay-y^2+2u_0u-u^2.

   The last two terms are nonnegative, 0<=y<=A, and u<=y. Hence
   y/A<=e_poly<=4y/A. The constant object in source section 1 is
   c_*=1+(u_0/A)^2; E_poly(t) itself is the evolving deficit.

2. For fixed B, the two pieces of the exponential deficit are
   comparable to u/H and D/H on their bounded parameter interval.
   Thus polynomial and shifted exponential deficits are comparable
   uniformly in H and the classical stage when H>=u_0. This is
   enough for the inherited endpoint comparisons after a fixed
   rescaling of the penalty, and adds no arbitrary-prior overlap.

3. The source inequality gives A_q a_i>= (eta+delta J_i)/A.
   The exact full-mark square chain rule supplies
   2a_i A_q a_i+Gamma_q(f_i)/A^2, with both terms nonnegative.
   The deterministic baseline contributes no derivative. The
   future-buffer value was already included in the deficit.

4. For EVERY receiving mark,

       (Delta f_0)^2+(Delta f_1)^2
          >=((Delta f_1)-(Delta f_0))^2/2
          =2H^2(Delta xi)^2.

   The coefficient 2H^2/(H+u_0)^2 is at least 1/2 for H>=u_0.
   This is a full receiving energy, not an invalid replacement of
   first increments by paired second differences.

5. In QRC Q11 the source bound is independent of the gray choice.
   PMI's literal Delta(Kw), integrated over output, together with
   Young's inequality spends one half of the new energy and leaves
   C/[R(T-t)]. The full radial integral includes both small and
   large physical marks. The other half, all favorable cap sources,
   the nonnegative receiving square, and the actual copy-adaptation
   square are retained exactly as in PQP P11.

6. Integrating the displayed debit to a polynomial age floor gives
   O(log(H)^2/H) for R=H/(kappa log H); the original affine-field
   material action adds O(1/H). These estimates do not bound the
   remaining weighted-kernel term. PQP explicitly keeps that term
   and prevents spending the same floor or gray energy twice in
   the alternative constant-floor decomposition.

## Scope boundary

The new polynomial penalty improves the constants and makes the
full quadratic cap-contrast energy transparent. It does not pay the
order-one loss multiplying Gamma_q(K,w), alter the actual copy, or
make an old optimizer optimal for a changed objective. The source
retains all three qualifications. No correction is requested.
