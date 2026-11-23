# A wider residual obstacle pays full physical curvature

Date: 22 November 2026. Authors: `/root/contact_envelope` (strict auxiliary-floor split) and `/root/proof_challenge` (combined ledger).
Identifier: **SOCN35**. Status: **written auxiliary corollary; independent audit requested**.

This is a separate strengthening of SOC35, `challenge_residual_stable_obstacle_contact_and_clock.md`, exact `c24f9d92cdc55c8d19b2bd5baf468d1240afd47f`, independently audited at `50f1bcb45bd5044ead2add25f1156beacc94dd7b`. All finite uniformization, honest physical/auxiliary exits, Borel attainment, original-source scope, and approximation/mesh orders from that source remain in force. No spatial communication or infinite-activity auxiliary limit is inferred.

## 1. Strict residual floor

Keep the physical constant stable reference c in (0,lambda), but let the auxiliary obstacle optimize over the WIDER interval

    a in [eta_0,M],
    0<eta_0<lambda-c,    M=Lambda-c,
    eta_1=(lambda-c)-eta_0>0.                       (C1)

The auxiliary lower bound remains strictly positive. The original residual row k-c belongs to [lambda-c,M], a smaller class.

Use the full paired original-field quantities

    P_G=(1/2) int (delta_w^2 G)_+ nu(dw),
    N_G=(1/2) int (delta_w^2 G)_- nu(dw).             (C2)

The full auxiliary extremal operator is exactly M P_G-eta_0 N_G. At an exact full obstacle contact it is at most q. In the finite SOC construction, the contact approximation and physical mesh supply the integrated debit

    E int_physical [M P_G-eta_0 N_G-q]_+ dr<=epsilon, (C3)

where epsilon includes epsilon_J T and epsilon_mesh. This is the same finite-stage modulus statement as SOC, with only the positive constants in the residual interval changed.

The original native source gives everywhere it is valid

    A_c G >= B-e-M P_G+(lambda-c)N_G
            = B-e-(M P_G-eta_0 N_G)+eta_1 N_G,
    A_c=Y+L_c.                                    (C4)

Combining C3--4 yields the exact positive reserve B+eta_1 N_G. The original row and all its receiving tails are unchanged.

## 2. Deficit, natural clock, and both curvature signs

Write

    K=D_0+(e+q)T+epsilon,
    D_0=E[1-G(initial)].                           (C5)

The same stopped chain as SOC O14 gives

    E[1-G(terminal)]
       +E int_physical (B+eta_1 N_G) dr
       +E sum_resets W+q E U_aux <=K.              (C6)

Here W is the attained auxiliary obstacle gap, U_aux is its actual total discrete auxiliary duration, and the last auxiliary step/receiver is included if it causes exit. In particular,

    E int_physical N_G dr<=K/eta_1,
    E U_aux<=T+[D_0+eT+epsilon]/q.                  (C7)

The algebraic identity defining C3 also gives

    M P_G<=q+eta_0 N_G+[M P_G-eta_0 N_G-q]_+.

Thus

    E int_physical P_G dr
       <=[qT+eta_0 K/eta_1+epsilon]/M=:Pi.          (C8)

Both full curvature signs are paid on the SAME physical law. In particular,

    E int_physical (P_G+N_G) dr<=Pi+K/eta_1,
    E int_physical |L_k G| dr<=Lambda(Pi+K/eta_1).  (C9)

No source-receiver symmetry or differentiability of the original row has entered.

## 3. Absolute material derivative and original source action

Exact stopped Dynkin for the original G, including all auxiliary gains, gives

    E int_physical A_c G dr
       =D_0-E[1-G(terminal)]
          -E sum_resets W-q E U_aux <=D_0.          (C10)

From C4, (A_c G)_-<=e+M P_G. Therefore

    E int_physical |A_c G| dr<=D_0+2eT+2M Pi.       (C11)

Since |L_c G|<=c(P_G+N_G),

    E int_physical |YG| dr
       <=D_0+2eT+2M Pi+c(Pi+K/eta_1).              (C12)

Together with C9 this pays the absolute original material-plus-collision action |(Y+L_k)G| on the physical pieces. It is derived from the one-sided source and the paid two curvature signs; a two-sided native equality is not silently assumed.

For a native exponential with Gamma_k(G)<=4B, C6 also gives

    E int_physical Gamma_k(G) dr<=4K.               (C13)

SOC's original-field squared chain continues to pay the physical reference jump energy, auxiliary Snell-value energy, and obstacle-entry squares. Indeed C4 only adds a nonnegative reserve to that calculation. The forced original-feature stop still gives maximal native tag-loss probability at most K/zeta. Auxiliary original-field energy is a separate matter; C13 applies only to PHYSICAL pieces.

## 4. Rate and exact surviving obligation

If D_0,e=O(alpha), q->0, alpha/q->0, and epsilon=o(q), then K=O(q), Pi=O(q). Every physical resource C6 and C9--13 tends to zero at this algebraic rate, while

    E U_aux<=T+o(1).

This improves the form of the physical curvature budget relative to a quadratic-contact inverse-logarithmic estimate, but changes the auxiliary law and its resource. There is no small quadratic displacement conclusion: after full stable tails are restored, SRT35 shows that each nontrivial finite-mean excursion has infinite sigma receiving moment. The natural auxiliary clock is bounded, not vanishing.

The target-facing obligation remains communication using these particular stable-obstacle excursions together with the global original source or full native height/receiving structure. SOC's outward-velocity clock-selection diagnostic prevents promoting bounded clock alone to such a theorem.
