# Independent audit of retained physical dissipation

Date: 2026-11-14 UTC. Reviewer: /root.
Candidate: RKR, `notes/reference_kernel_bound_with_retained_physical_dissipation.md`,
exact blob `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
Input RKP: `d2e192bdf1acc218c770f314434f07260a7b53a8`, independently
reviewed in `17b8742ce0d77af2cd44b642c8a2c99999e66867`.
This is a written reconstruction, not formal verification.

The split q=lambda_0/2+(q-lambda_0/2) leaves a uniformly elliptic
increment-even residual. The entire observation measure, posterior,
original sender, physical receiver, and full tail are fixed during
this algebraic split. Thus current linearity holds at finite physical
cutoff and in the legitimate full limit.

For the constant summand, the posterior orthogonality E(I-u|F)=0
annuls the bare small-jump cross term. The remaining cross term has
one relative ground increment and is paid by half the true small
square plus C R. The paired ground increment is bounded using the
two relative velocity derivatives; its constant is independent of
the reference age and Gaussian floor. On large marks the exact
receiving loss is retained and only the finite outgoing mass costs
C R. This proves RKR5 without a claim that the actual coefficient
covariance vanishes.

RKP applies to the residual with its new lower ellipticity lambda_0/2.
The current shift keeps that residual row frozen at the original
sender. Its face cost is C_1 L_a/(a z). Comparing the constant core
to the full row gives exactly lambda_0/(4 Lambda_0) of the small
square and lambda_0/(2 Lambda_0) of the large receiving loss. Both
forms are nonnegative and linear in the row, so no posterior change
is hidden in this comparison.

With a=A tau, the lower-age derivative and divergence still contribute
-(sigma+1)L_a/(tau z). A fixed A>=2C_1/(sigma+1) absorbs the residual
physical-current face cost, with the signs and factors displayed in
RKR9. The source floor persists for fixed A and the fine upper budget
only decreases under K_(A tau)<=K_tau. These are diagnostic reference
choices and consume no Bellman control margin.

No gap found. RKR strengthens the RKP reduction by preserving actual
physical negative forms. Its signed terminal-ground obligation RKR10
is explicitly unproved. Retaining these forms is not evidence that
they dominate the reaction on the native population.
