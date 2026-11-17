# Independent audit of the ordinary pressure/damping separation

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: ORD26 v1, Git blob 3e06d21687b49c4e3a911c4e287428366727c9b3
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate LLM worker; complete source reconstruction.
SCOPE_CHECKED_AND_NOT_CHECKED: Fixed q=1 natural law, d=1, 3/2<sigma<2,
 fixed positive Student position width and 1<b_obs<2sigma-1;
 actual ordinary affine risk, weighted residual pressure, and retained
 feature damping. No target-level theorem, signed-current separation,
 uniform zero-noise estimate, or two-color communication is checked.
VERDICT: NO_GAP_FOUND
```

The reviewer had no role in the preceding window's derivation. The
inherited conversation supplied its stated status and requested audit;
this is not a blind review. The source and every load-bearing statement
were read before the verdict. This is a written mathematical review,
not formal verification.

## Frozen sources and exact dependency graph

- ORD26 v1: `research/2026-11-16-evening-continuation/notes/root_ordinary_affine_pressure_exceeds_risk_and_retained_damping.md`, blob `3e06d21687b49c4e3a911c4e287428366727c9b3`.
- OAF26 v2: `research/2026-11-16-evening-continuation/notes/challenge_ordinary_fixed_gap_affine_pressure_failure.md`, blob `276cefb0132555929a2162d4cd1ed17e960a2e15`.
- HVL26 v1: `research/2026-11-16-evening-continuation/notes/native_actual_high_velocity_excursion_semigroup_limit.md`, blob `b4cb41e42319580b8af56a9bf74a7d56f3054fe2`.
- NML v2: `research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md`, blob `4e3c82f3e99140dcb5623cce6f500514d923e758`.
- MAL26 v2: `research/2026-11-16-evening-continuation/notes/native_multiscale_annular_covariance_and_critical_log_gain.md`, blob `339fb2fb8f461747a991a78c011f0af2b1660066`.

The matching OAF audit (`c8c2bdc2602f096e7b0fd5b6ee508b134b7a193d`),
HVL audit (`8a58f661839f50b0edaff92cec41e6b0a525b6e9`), and MAL v1 audit
(`e4d7a5ff54cbd3a5cc73ad3f56fe06fbe0a12d0d`) were read. MAL v2's complete
text explicitly changes only provenance, and its proof was independently
read here. HVE26 (`b2c463536e2c4fe906ec761c9166c6babe292dff`) and its
review (`2803d932c9fbf8ef4d5c3a40fc2c77fed4c2caee`) were also read.
**HVE is not load-bearing for ORD:** OAF supplies a finite-D joint-density
minorant directly, avoiding the optimized-risk passage from HVE's weak
limit. No such passage is silently accepted by this audit.

## 1. The new every-output moment calculation

Put `P_*=1+2sigma`, `b=b_obs`, and `k=k_epsilon0`, with epsilon0 fixed.
For the declared Student density, the triangle inequality gives

    k(y-x) <= C_epsilon0 <x>^b k(y).

The constant is independent of both x and y. Choosing a fixed compact
position ball with probability at least one half yields

    m(y)=E k(y-X_1) >= c k(y)

for every y, because bounded shifts of this fixed Student profile are
uniformly comparable. Neither statement uses independence of X_1 and V_1.

Compact initial X and the kinetic identity imply

    <X_1> <= C(1+sup_(s<=1)|V_s|).

NML's actual product-born path bound gives finite moments of every order
strictly below P_*. The strict condition b+2<P_* therefore proves

    sup_y E[<V_1>^2 | Y=y]
      <= C E[<V_1>^2 <X_1>^b] < infinity.

The endpoint b=P_*-2 is not included. Constants can depend on the fixed
width and may diverge when it decreases. The source states both limits
correctly. This is the principal new inference in ORD, and it checks.

## 2. Reconstruction of the complete feature bracket bound

In this one-dimensional q=1 law,

    Gamma_Q(V)(v)
      = 1/g(v) int_R |w|^(1-sigma) g(v+w) dw.

This formula includes all receiving marks; the canonical drift does not
contribute to the quadratic bracket. Set R=<v>. On |w|<=R/2 the ground
ratio is bounded by a structural constant, so this part is at most
C R^(2-sigma). On |w|>R/2, since sigma>1,

    |w|^(1-sigma) <= C R^(1-sigma),

and hence that part is at most

    C R^(1-sigma) (int g)/g(v) <= C R^2.

Thus `Gamma_Q(V)(v)<=C<v>^2`, with a finite full-tail integral. This
reconstructs the exact bound needed in ORD without relying on an unread
summary of the more general NVR directional theorem.

MAL applies at t=1, at a sufficiently small fixed positive width, and
gives Sigma(y)>=kappa>0 at every y. Conditional Schur/Cauchy gives

    b_D(y)^2 <= Var(U_D|Y=y)/Sigma(y)
               <= kappa^(-1) E[U_D^2|Y=y].

Therefore

    J_D = int m(y)b_D(y)^2 E[Gamma_Q(V)|Y=y]dy
         <= C E U_D^2 <= C D^(-P_*).

No conditional upper moment of a different law or source enters.

## 3. OAF's finite-D lower bounds and HVL interface

The product-born likelihood in OAF is correctly normalized by
`a_g=(int g^2)/(int g)`. Multiplication of the initial tilt and dynamic
ground likelihood leaves `g(V_1)/a_g` times a bounded positive Feynman--Kac
factor. This gives a positive actual-law endpoint minorant.

Under the original additive law, restrict to exactly one mark >1 and a
fixed positive-probability bounded initial/small-path event. The exact map

    (tau,w) -> (C_x+(1-tau)w, C_v+w)

has determinant |w|. On OAF's stated compact scaled rectangles the inverse
age stays strictly inside (0,1), uniformly as D grows. The original joint
density is at least c D^(-2-sigma); multiplication by the endpoint ground
gives c D^(-3-2sigma)=c D^(-P_*-2).

HVL's stopped core-channel proof is consistent: the core channel is finite
only before the core return/tube exit, its rate converges to kappa_R,
unwanted macroscopic receiving marks have rate at most C int_(|u|>R)g(u),
and the scaled small-jump quadratic rate and canonical drift are
O(D^(-sigma)). The strong Markov ground-likelihood estimate after core
reception retains later tails. The order D->infinity, then R->infinity,
then tolerance->0 gives its declared compact-uniform payoff limit.

That limit makes the two low velocity intervals uniformly near zero
reward and the third uniformly positive for the fixed-gap spatial payoff.
The two separated low intervals have a uniformly positive affine Gram
matrix. Removing a fixed small neighborhood of an arbitrary pressure
center leaves positive mass and separation. Thus the nonaffinity lower
bounds hold for every current affine predictor and every conditional
center, including the actual output-dependent ones. Integrating the
finite-D observed submeasure gives

    R_D >= c D^(-P_*),   M_D >= c D^(2-P_*).

Conditional Jensen and the full path excursion estimate give
`R_D<=E U_D^2<=C D^(-P_*)`. The fourth moment is finite because P_*>4;
the fixed-noise covariance floor then gives finite M_D. None of these
bounds involves a weak-convergence/optimization interchange.

## 4. Verdict and exact surviving obligation

Together these facts prove precisely

    M_D/(R_D+J_D) >= c D^2 -> infinity

for the fixed law, fixed positive-width Student profile and varying remote
spatial reward family declared in ORD. The strongest unsigned intermediate
payment in that statement is therefore false. The exact hypothesis
`1<b_obs<2sigma-1` is essential to its written proof and is retained.

There is no inference that the joint signed current

    T_D=2 int m(y) E[e_D(V-vbar)^2|Y=y] partial_y b_D(y)dy

is large. It contains a second reward-dependent factor, and the Student
score can suppress the same remote velocities that enlarge M_D.
The immutable color in this calibration is I=0. This audit neither
supplies a nondegenerate two-color coarse face nor changes the unresolved
status of the exact kinetic Holder target.

Next mathematical action: bound or compute the joint signed current of
this same family, keeping its exact regression slope and observation
score. An unsigned pressure norm alone does not decide that question.
