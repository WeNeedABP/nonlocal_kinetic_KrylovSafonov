# Root audit: the disjoint convex crossing pair

Date: 2026-11-17 UTC. Auditor: `/root`.
Source read completely: DCP26 v1,
`../notes/challenge_disjoint_convex_pair_and_exact_crossing_ledger.md`,
Git blob **69f30d2c08fef67dfab53908c2638bd91c4e1ecb**.

## Verdict and independence

**NO GAP FOUND in the stated elementary identity and actual ordinary/count
budgets. The fresh-source estimate remains OPEN.** This is a written
internal reconstruction, not external certification. The author supplied
the pair and calculation; the root requested its off-diagonal test and
audited the frozen proof. No off-diagonal source closure is imported.

## Reconstructed obligations

1. The normalized integrated hinges are smooth, convex, linear near the
   corresponding nonzero bit endpoint, and have the stated endpoint
   values. Convex chord bounds give `0<=f0<=1-u`, `0<=f1<=u` on `[0,1]`.
   The strictly separated supports imply `f0*f1=0` pointwise. The
   supporting-line defect at either immutable bit is nonnegative and
   at most a fixed constant times the distance to that bit.

2. For any two endpoint values, expanding the product of the two
   increments and using the two zero endpoint products gives
   `-Delta f0 Delta f1=f0(u)f1(u')+f1(u)f0(u')>=0` exactly. The full
   generator product formula, including transport and the canonical
   natural drift, then gives `C=f0(U)J1+f1(U)J0`. The derivative part
   cancels because the derivative of the identically zero product is
   zero. Each `Jj` is the full convex jump remainder, so it is
   nonnegative. No sender/receiver symmetry is needed.

3. The lower crossing bound uses two stricter levels, outside the
   transition supports. The product of their strictly positive endpoint
   values is a fixed positive lower constant. The upper bound uses the
   larger separated support sets. Thus the calculation neither takes
   a zero-gap limit nor charges gray oscillations confined to one side.

4. On the whole reward horizon the martingale is `M=Racc+U`, whose jump
   is `Delta U`. At a genuine reset its receiving value is
   `Racc+U(t,X,v)`. It remains in `[0,1]`, since past and remaining
   normalized time-average masses add to at most one. Applying the
   count-times-defect product formula gives exactly
   `E[C_H F(Y)]=E int C_- Jhat + a_* E int eta F(M_received)`.
   The cross jump supplies the receiving, rather than departing, value.
   Both right-hand terms are nonnegative. Initial count is zero.
   The terminal bit-relative fidelity therefore pays both ordinary
   and count-weighted drift. A terminal-count weight is obtained from
   the deterministic conditional remaining count mean; it is not
   substituted inside the original generator identity.

5. Before the reward strip `M=U`, so the full mixed crossing occupation
   inherits this budget. The literal fresh product source of `C` is a
   different measure. The count identity controls the receiving VALUE
   of the supporting-line defect, not the receiving drift `Jj`.
   Consequently DCP16 cannot be paid by citing DCP15 alone. The note
   explicitly retains that obligation.

## Scope

This provides a signed, full-tail level-crossing object with an exact
native path budget. It does not close its age-zero receiving trace or
the JSG source-minus-square inequality. The forthcoming posterior
calculation must keep its own current predictor and exact source prior;
the pointwise identity does not predetermine that calculation's sign.
