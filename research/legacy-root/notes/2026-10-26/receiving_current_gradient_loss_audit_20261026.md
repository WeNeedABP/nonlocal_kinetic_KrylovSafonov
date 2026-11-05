# Independent auxiliary audit of the receiving-current gradient loss

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  receiving_current_gradient_loss_20261026.md
  Git blob 60261a2f337a1094c2bba3bb54a4750490f7fda1
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent review requested by /root/clock_variance. Complete source
  inspected and all estimates reconstructed. The reviewer authored the
  earlier snapshot receiving-energy diagnostic, but did not author this
  actual-PDE/current extension. This is not a fresh-context whole-target
  audit or formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked RGL1--RGL3 and exact-scope paragraph for fixed d=1, 0<sigma<1,
  constant kernel, actual stopped stable law, and the specified currents.
  The conclusion concerns replacing the SWG gradient-test defect by a
  uniformly bounded finite-measure divergence from the stated budgets.
  Not asserted: failure of COR2, a high/low near-extremal pair construction,
  a target Holder counterexample, or an all-sigma obstruction.
VERDICT: NO_GAP_FOUND
ISSUES:
  No material gap found within the stated scope.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Projecting the full divergence onto u kills the other current components
  using a cutoff equal to one near the complete compact current support.
  The resulting density is -[q f_n-A_n]', where q is independent of n,
  uniformly positive on a fixed interval, and in W^(1,1). Its oscillatory
  derivative grows like a_n n while the A_n derivative is only O(a_n).
SOURCE_AND_HYPOTHESIS_CHECKS:
  signed_endpoint_galilean_current_20261025c.md
    7540ebce62b34e188d41aa0c0a4dadaff125c4c8
  solution_weighted_galilean_current_20261025c.md
    1c02db07386fbc5d610fba530fecf2d691c95664
  Complete SWG source and its three-current formulas inspected previously;
  the u-projection and sign are reconstructed directly below.
  Exact target read in checkpoint.md; the example is an admissible PDE
  family but does not violate the target's desired regularity conclusion.
```

## 1. Admissible PDE and actual energy budgets

For sigma<b<1 and a_n=n^(-b), the smooth compactly supported velocity
profile has uniformly bounded second differences by
C a_n min(n^2|w|^2,1). The symmetric stable integral split at 1/n is
therefore at most C a_n n^sigma in absolute value. The analogous first
difference squared estimate bounds Gamma pointwise by
C a_n^2 n^sigma. Both bounds hold on all velocities, including the
cutoff transition regions. Thus the stationary, spatially constant
choice h_n=-L_K f_n solves the exact target equation with h_n tending
uniformly to zero. Its norm f_n also tends to zero.

The actual process and the velocity-exit stop are independent of n.
Before stopping, |X_r|<=RT<1, physical time is positive, and |V_r|<R<1.
The PDE and original-energy identities are therefore used only at
admissible source states. Càdlàg right continuity at zero gives tau>0
almost surely, hence E tau>0. Integrating the pointwise Gamma bound
proves the stated E_n estimate. An exit overshoot is retained for stopped
identities but has no effect on the dr occupation integrals.

## 2. The flux's receiving derivative is integrable only in the stated range

For z>0 inside (0,L), differentiating the displayed positive flux gives

    B'(z)=-(2/sigma)(z^(-sigma)-L^(-sigma)).

Evenness gives the negative-z formula. For sigma<1, B is finite and
continuous at zero, continuous with value zero at +/-L, and its weak
derivative is integrable. Thus B belongs to W^(1,1)(R) and is bounded;
there are no omitted boundary atoms. The condition L>2(R+sup|J|)
places all receiving differences in a compact subset of (-L,L), where
B has a strictly positive lower bound.

Tonelli then bounds the receiving derivatives of the occupation
convolutions by ||B'||_L1 E tau. Product differentiation with H gives
the q' bound. The extra multiplier f_n(V_r), independent of u and at
most a_n, gives the A_n' bound. No source-velocity density or hidden
regularity is used. Positivity gives q>=b_0 E tau H, and q itself is
independent of n because the law, H, B and stop are fixed.

## 3. Projection of the full current divergence

All current integrals have S in [s_0-T,s_0], bounded pre-stop X, and
u in the fixed compact support of H. Their (s,y,u) support is compact.
Choose a smooth (s,y) cutoff equal to one on a neighborhood of that
support, with first derivatives zero there. Testing against that cutoff
times phi(u) leaves only the u current. Since its projected density is
-w_n, the distributional sign calculation is

    <div D_n,phi>=-<-w_n,phi'>=integral w_n phi'
                          =<-w_n',phi>.

The other current components and cutoff derivatives contribute exactly
zero. Since q,A_n are in W^(1,1) and f_n is smooth, this projected
divergence is the finite signed measure -w_n' du. If the full divergence
were a finite measure, coordinate projection would contract its total
variation and thus dominate the projected norm just calculated.

## 4. Divergence blow-up despite all vanishing budgets

The support of q lies where chi=1. Its product derivative therefore
has the term (a_n n/2)q cos(nu); the remaining q' term has L1 norm
at most a_n||q'||_L1. On the fixed interval I, q is bounded below by
a positive constant, and the integral of |cos(nu)| is bounded below
by a positive constant for large n. Consequently

    ||(q f_n)'||_L1>=c a_n n-Ca_n.

Subtracting ||A_n'||_L1 changes only the O(a_n) remainder. Because b<1,
a_n n tends to infinity. Meanwhile the total variation of each current
component difference is O(a_n), since receiving/outgoing values differ
by at most a_n and all current weights have bounded mass. Thus the
small full current defect really can have an arbitrarily large projected
divergence on these actual PDE laws, even though its source norm and
actual Gamma budget vanish.

The example has only a low label and a uniformly vanishing solution.
It accordingly refutes the proposed norm upgrade of this weak-current
interface, not the separate two-label physical-clock comparison or the
target Holder estimate. The source states precisely that distinction.
