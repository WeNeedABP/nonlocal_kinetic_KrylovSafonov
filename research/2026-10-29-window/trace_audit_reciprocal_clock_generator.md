# Independent audit of reciprocal position-clock identities

Date: 2026-10-29. Reviewer: `/root/receiver_trace`.
Frozen source: `coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3`.
Verdict: **NO_GAP_FOUND** in RCG1--5 at their stated stopped-generator
scope. This audit does not assert the still separate law-equivalence
or common-state continuation steps.

I read the complete source and independently reconstructed the following.

1. With `r=1/v`, the reciprocal increment and its inverse are
   `z=-r^2 w/(1+rw)` and `w=-z/[r(r+z)]`. The clock change multiplies
   intensity by `r`, while `|dw/dz|=(r+z)^(-2)`. The transformed stable
   row is exactly `r^(2+sigma)|r+z|^(sigma-1)k(w_r(z))`.
   In particular the factor is globally `r^3` at `sigma=1`.

2. The image of the original symmetric deleted interval has endpoints
   `-r^2 epsilon/(1+r epsilon)` and
   `r^2 epsilon/(1-r epsilon)`. Its discrepancy from the symmetric
   reciprocal interval has length `O(epsilon^2)`. Multiplying by a
   smooth increment `O(epsilon)` and the kernel
   `O(epsilon^(-1-sigma))` gives `O(epsilon^(2-sigma))`, which tends
   to zero for every stated `sigma`. This proves equality of the two
   principal values. It does not discard the reciprocal truncation drift.

3. Original reflection sends `z` to `phi_r(z)=-rz/(r+2z)`; direct
   substitution gives `phi_r(phi_r(z))=z`. At `sigma=1`, original
   evenness is therefore exactly the asserted Mobius balance. Pullback
   gives `k(t,x,v,w)=v^3 a(x,t,1/v,1/(v+w)-1/v)`, with the stated
   positive bounds on the live cone. Exceptional isolated receiving
   marks are Levy-null and can be assigned paired values.

4. For an even reference row, the difference integral
   `int_(|z|<=1) z(a_M-a0)|z|^(-2)dz`, when absolutely convergent,
   is exactly the truncation drift required by `PV(a_M)`. This agrees
   with the ordinary change-of-compensator drift under a jump likelihood.
   Setting it to zero would be incorrect; the source explicitly retains it.

5. The even linearized mark is `-r^2w`, so its row after the clock
   change is `r^(1+2sigma)k(-z/r^2)`. On a fixed live cone the nonlinear
   mark differs from it by `O(w^2)` for sufficiently small original
   marks. The bound on the receiving-value difference is
   `min(2A,C B w^2)`, where `A=||g|| infinity` and `B=Lip(g)`.
   Its complete radial integral scales as
   `A^(1-sigma/2) B^(sigma/2)`. The complementary original marks have
   finite intensity and cost `C A`, including marks near the reciprocal
   pole. No derivative or modulus of continuity of the row was used.

6. A focal test `G(n_j T,M_j r)` has reciprocal-velocity Lipschitz
   constant `O(M_j)`, independently of `n_j`. Thus its integrated
   remainder over `L M_j^(-sigma)` is `O_L(M_j^(-sigma/2))`, as stated.

For test-domain clarity, compact smooth tests supported in the live
reciprocal cone pull back to legitimate local smooth original tests.
The broader bounded receiving-tail uses in RCG4 can also be interpreted
through the original semimartingale jump formula: before cone exit the
small-mark composition is smooth near the current state, while all
marks capable of reaching its remote pole have uniformly finite
intensity. Bounded tail approximation then pays that part without
claiming global smoothness of `g(1/v)` at `v=0`.

The source correctly separates stopped reciprocal identities from a
global Borel state-kernel extension. A predictable additive continuation
after the first exit preserves stable bounds but can retain the exit
history on reentry; that fact alone does not create a common-state law.
Neither a singular hitting-time conclusion nor a resolution of the
exact Holder target is supplied by this audit in isolation.
