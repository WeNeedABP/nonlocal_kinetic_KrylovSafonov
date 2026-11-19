# Independent audit: square-root endpoint births and the literal sender

Date: 2026-11-19. Auditor: `/root`.

Reviewed source: `../notes/duality_square_root_endpoint_birth_and_literal_sender_source.md`, exact Git blob `e9dc71a33a7e8d0e469b9fce080e7cac1088e179`. The complete source was read. Its single-bridge input is the already established actual Stein realization, and its arbitrary-observer covariance input is W4/W8 of the completely read and independently audited `challenge_quadratic_weighted_stein_currents.md`, `3ae3d26ac5e716c49ea0f886889981985a5e7a92`.

Verdict: **NO GAP FOUND in B1–B9 and the stated finite-accepted-mass summation criterion.** The signed native drift correction remains an obligation of any application.

## Reconstruction

The proof uses the backward martingale equation for h and the forward equation for p. Product differentiation gives

    partial_s(p h^2)=A_s^*(p h^2)
        -2 div(p h C_s grad h)+p grad h.C_s grad h.

Substitution of `div(C_s p_s)=-W p_s/s` into the first term returns exactly one of the two gradient currents. Thus B3 has the coefficient one in front of J, as claimed. Integrating that identity, or applying the bounded-martingale bracket identity, proves B4 and B5. The left population and the entire interior source sum to the original accepted mass; neither requires a finite total unaccepted mark intensity.

The own-carrier bound B6 follows from `C_s^2<=C q C_s` and does not divide by the total population of the other colour. Conditional Cauchy–Schwarz commutes this inequality with every common observation channel. The homogeneous Brier current is then bounded by the sum of those own-carrier energies. W4/W8 pays the separate within-component covariance term with the same endpoint variance, including its full fraction interval.

For the existing sender a, its value is fixed under the incoming-history conditioning. The mean minimizes squared error, proving the first inequality of B8. For a positive, writing `z=sqrt(b/a)` gives

    b-a-a log(b/a)-(sqrt(b)-sqrt(a))^2
       =2a[z-1-log z]>=0.

The lower-semicontinuous endpoint conventions give the same inequality for a or b equal to zero. B9 is the exact identity `E b-Var(sqrt b)-a`. Adding its signed mass to the positive interior variance restores the original conditional change `E(b-a)`.

The example of a deterministic change `b=a+epsilon` with a fixed positive a confirms the claimed limitation: the drift is order epsilon while the reverse capacity is order epsilon squared. Consequently the sender correction cannot be discarded or estimated in absolute value using only B8.

## Correction retained in provenance

The earlier draft `8b3a2a68586bc29304f86746f0c992db3609c1e7`, preserved in `../versions/duality_square_root_endpoint_birth_8b3a2a6.md`, had an imprecise sentence allowing further endpoint randomness while retaining `h_1^2=b`. The reviewed revision explicitly requires endpoint-state/history measurability for B4/B8. It records the additional conditional-variance birth needed if a later revelation is introduced. That extension is understood after averaging that extra revelation into the stated W-endpoint population; an observation that itself reveals additional data must retain its corresponding joint history. The main endpoint-measurable theorem needs no such extension.

## Scope

Finite selections of the original marks justify the identities first; nonnegative source and energy limits then apply when the actual total accepted mass or reverse capacity is finite. A signed-source limit is separately required for B9. The argument does not replace the original process by a truncated law, turn an operational birth into an earlier physical birth, or pay an across-history communication term. The unrestricted target is still open.
