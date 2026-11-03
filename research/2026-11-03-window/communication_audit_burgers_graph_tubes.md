# Audit: actual Burgers straightening and terminal graph tubes

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND at the stated full-row, regular-terminal-graph
scope. No arbitrary Borel graph theorem or target resolution follows.

Audited in full:
pairing_burgers_straightening_graph_tubes.md,
a935b84da29d86a1e3d7c55344cef92f1fe33aad.

## ABG1. The backward field and matrix order

For x=y-(T-t)g(y), contraction applies because (T-t)L<=1/4.
Differentiation gives

    y_t=-(I-(T-t)Dg)^(-1)g,
    Db=Dg(I-(T-t)Dg)^(-1),
    b_t=-(Db)b.

The inverse commutes with Dg, but the subsequent adapted integrating
matrix is correctly placed on the LEFT: A'=A Db. With
Y=V-b(t,X), the actual finite-variation chain rule gives
dY=dV-Db Y dt and hence d(AY)=A dV. No kinetic drift remainder,
spatial coefficient continuity or independent-noise substitution
is present.

The bound ||Db||<=2L gives ||A||,||A^-1||<=exp(1/2).
Localization suffices when g grows linearly; each actual phase path
is finite on a compact interval, and no initial moment is required
by the final scalar PTC argument.

## ABG2. Exact transformed characteristics

Because A is continuous, adapted and finite variation, it is
predictable and has no jump product correction. The transformed
jump density is exactly

    |det A|^-1 K(A^-1 z).

It is increment-even. Combining singular values and determinant
bounds gives the stated valid constants
lambda exp(-d-sigma/2) and Lambda exp(d+sigma/2).
The odd truncation correction integrates to zero on the symmetric
difference of the two truncation regions. This preserves zero
symmetric-truncation drift at all stable orders, without using an
ordinary first moment for large jumps.

The transformed process need not be a velocity for the original
position. PTC1 is a scalar semimartingale statement; projecting
A(V-b) onto one fixed direction is sufficient and retains the
uniform stable bounds.

## ABG3. Terminal event and conditional scope

On the graph tube, |V_T-g(X_T)|<=r, the chosen scalar projection
of A_T(V_T-g(X_T)) lies in the fixed interval of radius exp(1/2)r.
This inclusion uses only a deterministic matrix norm bound.
It does not condition on A_T, on X_T, or on any terminal graph
value. Conditional PTC after the left endpoint therefore applies
exactly as stated, even with an arbitrary incoming phase law.

For a graph fixed by a stopping-time starting history, the
contraction map and subsequent matrix ODE are measurable from
that known graph and the actual future path. Their predictable
characteristic calculation is unchanged. A graph selected after
seeing the future would be a different, unpaid statement; BGS
does not make it.

A globally Lipschitz graph can be mollified with uniform error
tending to zero on the whole space and with unchanged Lipschitz
constant. The tube inclusion then proves the nonsmooth result
without differentiating that graph along the path.

## ABG4. Holder threshold, critical modulus, and decoding cost

With graph approximation error O(Ha^gamma) and slope
O(Ha^(gamma-1)), the normalized terminal tube radius is

    O(r T^(-1/sigma)+r
           +H^(1/(gamma sigma))
               r^[1-(1-gamma)/(gamma sigma)]).

Thus the exponent
beta[gamma(1+sigma)-1]/(gamma sigma)
is positive precisely in the displayed strict range.
At gamma=1/(1+sigma), the little-Holder factor contributes
omega(a)^(1+1/sigma), which tends to zero; the power of a cancels.
A fixed nonzero critical Holder constant gives no such conclusion,
as BGS explicitly records.

Applying the terminal theorem separately at deterministic times
requires no time regularity of the graph. The bounded convergence-
in-measure argument in BGS21 is valid on a finite time interval.
The lower slope cost follows by solving the tube estimate for
1+L once the fixed positive terminal-time term is negligible.

The local extension comment retains the extension norm. No
uncontrolled modulus or Lipschitz decomposition of a Borel graph
has been inserted. The JFG comparison is consistent: its Borel
decoder need not admit the paid approximation rate.

A separate bounded-jump extension can be proved by completing
ONLY the transformed semimartingale's small-mark floor. It is
written separately rather than changing this frozen theorem.
