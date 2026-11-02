# Running-source separation with current velocity slope one and frozen history

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact adapted-control extension of BRS/TMR. The transport is
altered and its spatial drift uses frozen history. This is not an
original-row example or a deterministic memoryless coefficient claim.

## RSD1. Assumptions and conclusion

Let C be the same fixed scalar full stable center as in BRS, of order
0<sigma<2. Fix r,K>0. Let omega be a continuous nondecreasing concave
modulus with omega(0)=0, omega(h)>0 for h>0, and

    h/[omega(h)]^(1+sigma) -> 0 as h -> 0.                  (RSD1)

Then the smooth complementary running-cost conclusion BRS1 holds for
predictable spatial drift fields b_s(x) satisfying

    |b_s(x)|<=5r/8,
    |b_s(x)-b_s(y)|<=2K omega(|x-y|).

These fields do not depend on the CURRENT velocity argument at all:
conditionally on the frozen history, the transport is c+b_s(x) and
its derivative with respect to c is exactly one. The fields do depend
on C and X recorded at preceding deterministic cell times. This last
qualification is essential; there is no assertion about a single
deterministic coefficient of (s,x,c) without memory.

For omega(h)=h^alpha, RSD1 holds exactly when

    alpha<1/(1+sigma).

Thus the conclusion includes a fixed Holder constant K below that
kinetic threshold. No assertion is made at or above the threshold.

## RSD2. Feedback using only the frozen center

Take equal deterministic time cells of length Delta=T/N. Fix velocity
mesh d_0=r/4 and spatial mesh ell. At time t_i choose a nearest
c_i in d_0 Z to C_(t_i) and a nearest a+ell k_i to X_(t_i), where
a is zero for one control and ell/2 for the other. Keep these choices
fixed over the cell and write

    L_i(s)=a+ell k_i+c_i(s-t_i),
    u(y)=sign(y) min(K omega(|y|),r/2),
    b_s(x)=c_i-C_(t_i)-u(x-L_i(s)).                         (RSD2)

Because |c_i-C_(t_i)|<=r/8, the drift is globally bounded by 5r/8.
The modulus estimate follows exactly as in TMR from concavity and
clipping of u. No current-C cancellation or clipping of the full
feedback is present. The error Y_s=X_s-L_i(s) satisfies

    Y'_s=C_s-C_(t_i)-u(Y_s).                               (RSD3)

The continuous, nonincreasing spatial vector field gives pathwise
Caratheodory existence and uniqueness by the same monotonicity
argument as BRS. The construction is nonanticipative. Its bounded
control and cadlag center also give an absolutely continuous spatial
path up to the fixed horizon.

## RSD3. Quiet-cell capture and its two competing time scales

Fix eta in (0,1/16), to be chosen small after a center truncation M.
For sufficiently small ell the cap in u is inactive on |y|<=ell/2.
Set

    rho_ell=(K/4)omega(eta ell),
    E_i={sup_(cell i)|C_s-C_(t_i)|<=rho_ell}.

On E_i, at Y=eta ell the drift is at most
rho_ell-K omega(eta ell)=-3rho_ell; at Y=-eta ell it is at least
3rho_ell. Hence the tube |Y|<=eta ell is invariant. Outside that tube
and until first entry, the absolute error decreases at rate at least
3rho_ell, since u is nondecreasing in |y|. Initially |Y|<=ell/2,
so the time needed for entry is at most

    tau_ell=ell/(6rho_ell)
            <=C_K ell/omega(eta ell).                     (RSD4)

The conditional stable upper maximal bound gives

    P(E_i^c | F_(t_i))<=C Delta rho_ell^{-sigma}.           (RSD5)

Counting entire noisy cells and all capture intervals, the expected
time not certified to lie in the eta ell tubes is at most

    C T Delta rho_ell^{-sigma}+T tau_ell/Delta.             (RSD6)

Both terms tend to zero provided

    ell/omega(eta ell) << Delta << [omega(eta ell)]^sigma.  (RSD7)

This interval of admissible scales is nonempty by RSD1: concavity gives
omega(eta ell)>=eta omega(ell), so
ell/[omega(eta ell)]^(1+sigma)->0 for every fixed eta>0. One can
choose an intermediate Delta tending to zero and then round T/Delta
to an integer; the asymptotic inequalities are unchanged. They also
imply ell/Delta->0. For a Holder modulus, the explicit choice
Delta comparable to ell^beta works whenever

    alpha sigma<beta<1-alpha.

## RSD4. Full smooth complementary source and the quantitative error

On sup|C|<=M the rounded slopes belong to a fixed finite subset S of
d_0 Z, of size L depending only on M/r. Bounded control bounds the
spatial intercepts on that event. The two tube families have the same
geometry as TMR. In each cell, the bad times at which opposite shifted
lattices with slopes c,c' in S lie within 4eta ell have total measure
at most

    C L^2 T eta[1+ell/(d_0 Delta)]

after summing over all cells. This estimate follows by measuring
dist((c-c')(s-t_i),ell(Z+1/2)); no count of spatial intercept pairs is
needed. Excluding these times, cell boundaries, and an extra open
time set of measure zeta leaves disjoint compact tube families.
Choose one smooth A_0 in [0,1] equal zero near the first and one near
the second, and put A_1=1-A_0.

The two controlled source integrals are bounded by

    T P(sup|C|>M)
      + C T Delta rho_ell^{-sigma} + T tau_ell/Delta
      + C L^2 T eta[1+ell/(d_0 Delta)] + zeta.              (RSD8)

Choose M large, eta and zeta small, then ell and Delta according to
RSD7. Every term can be made arbitrarily small. As before, setting
f=1-2A_0, independent of v, realizes these two complementary costs
as the actual velocity averages over a fixed receiving ball of
1-f+delta and 1+f+delta. The sources have their exact constant sum.

## RSD5. Scope of the instantaneous slope statement

On each time cell the current spatial velocity is C_s+b_s(X_s).
For the same frozen history, the map c -> c+b_s(x) has derivative
one. This is stronger than BRS's rank-zero cancellation of the current
center, but it is not a statement about differentiating through the
history-dependent rounding map or about a Markovian flow in (x,c).

The constructed smooth f is not claimed to solve the original PDE
with a uniformly small source. The actual kinetic equation has no
extra spatial drift b. Therefore the conclusion isolates a remaining
comparison interface: retaining instantaneous transport monotonicity,
a full stable center, and a rough predictable spatial modulus below
the displayed threshold still does not by itself give a coercive
complementary-running-source estimate for the relaxed model.
