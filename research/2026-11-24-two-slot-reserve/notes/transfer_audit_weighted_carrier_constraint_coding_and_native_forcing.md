# Independent audit of weighted-carrier source coding with its native forcing

Date: 24 November 2026 UTC. Reviewer: `/root/current_transfer`.
Candidates read in full:

- WSC38 version 2, `reserve_weighted_carrier_instantaneous_constraint_coding.md`,
  exact blob **5377f66336968d157aa9082a33ba8b4ff422d45b**;
- WSF38 version 2, `reserve_weighted_carrier_constraint_coding_with_native_forcing.md`,
  exact blob **a4ab8458980a328d6cdc93c33a30e5801e9eabe8**.

Verdict: **NO_GAP_FOUND in the finite-prior, instantaneous source-constraint
scope of these corrected versions**. Neither candidate realizes global
source feasibility, the prescribed native fixed horizon, or an actual
cohort entrance/evolution history. Those limitations are decisive.

## 1. Correction made during review

WSC38 version 1, blob d42694b71e331b16b0cae844fa699243d5d0f045,
used only 2v(Phi-1)Yv after writing the already completed physical
current P_Z. The exact WCM identity at that point requires the FULL
material term 2v(Phi-1)A_qv. I reported this mismatch before issuing
a verdict. Version 2 preserves the earlier bytes separately and adds
the missing jump part explicitly:

    -2 epsilon sum_j mu_j r_j (Phi_i(z_j)-1) I_q,j.

Since |I_q,j|<=Q J_Phi,j, its absolute value is at most
2 epsilon C_k Q sum_j mu_j J_Phi,j. This tends to zero at fixed
p,k, uniformly over the selected row box. Thus the correction is
essential to the identity and preserves the strict negative-current
conclusion. The present verdict applies to the corrected hashes above,
not to the uncorrected full-current assertion in version 1.

## 2. Canonical carrier and binary reference

The canonical Phi_i used here are WCM38's actual one-hot insertion
functions for nu_i=v_i^2 mu, with 1<=Phi_i<=C_k=c(2+k). WCM38's
exact source/current derivation was checked in this run; its candidate
hash is 907571e07a7901c9c772233e6f7481659d82c686. The native source
definitions were rechecked against the complete VSL37 source, hash
2e9f66627ea66e4c359768e9340fdaa44491b746. In particular B_i is the
original full unweighted convex-power birth, not a substituted quadratic
energy, and the reference inequality is imposed first on u_i.

For the binary four-atom reference, the central common source has a
strict negative paired curvature on a fixed receiving interval. The
limits in WSC equation (S5) follow directly from the Gaussian distance
differences: they equal four at the central source and 4+2h-1 for
h in [2,3]. Multiplication by p leaves the displayed finite exponential
limits. Gaussian tail domination is valid because 0<=rho^p<=1.
The common slot's own matched test has vanishing global oscillation
by BTS38, hash ca092a81452f55442423ef22fa781121cb8b96a4.

The full absolute paired-curvature norm is uniformly bounded for
sigma<1: integrating min(h^2/p,|h|,1) against the stable measure is
bounded uniformly in p, and the complementary BTS bound is also an
absolute paired estimate. Adding the distant balancing single-color
block at each fixed p changes these norms arbitrarily little by the
stated local C2 convergence and bounded full-tail splitting. The
two cohort masses can consequently be exactly one half while a
strict negative-part lower bound and a positive gap remain.

Choosing one sufficiently large finite Lambda/lambda from these
uniform bounds makes the weighted sum of I_ref+delta J_Phi strictly
negative. The structural contrast is fixed before p tends to zero.
This is not a varying-ellipticity counterexample.

## 3. Fixed point, source chain and selector scope

At fixed p,k and finite prior, the source convex program has a unique
minimizer, and its insertion functions depend continuously on positive
source masses, locally in C2. The map

    r_j -> 1-epsilon Phi_(i(j))^r(z_j)

maps the declared compact cube into itself. Brouwer therefore supplies
a source vector whose actual carrier exactly agrees with the native
source values. It is not necessary to choose a unique fixed point.
Every such fixed point tends to the binary source vector as epsilon
tends to zero; strict variational uniqueness then gives the claimed
canonical convergence. Bounded full tails upgrade it to convergence
of the paired-curvature norms needed here.

Different colors lie on distinct parallel physical source sheets.
Thus the prescribed own-sheet values 1-epsilon Phi_i and the zero
opposite-color values have smooth disjoint transverse extensions.
The finite source values lie strictly between zero and one. The
specified u_i time jets can be realized by smooth bumps on some
sufficiently short interval. This proves only the stated local jet
assertion, not a uniform temporal persistence assertion.

Prescribing Yu_i=-L_ref u_i+delta J_ui proves the ORIGINAL reference
inequality with equality at every active prior atom. The exact VSL
chain identity supplies the stronger powered reference including
2 delta_v J_vi+2 rho_v B_i. The inactive sheet has zero receiving
values and zero native birth; its zero jet is legal. Hence the
reference is a feasible row for the selected source program with
its declared strict margin.

The Taylor estimates are valid because the uncut own-sheet native
values stay at least 3/4. They give J_vi=epsilon J_Phi exactly and
the two convex-power birth bounds O(epsilon^2 E_Phi). Combining
these estimates with the selected inequality gives (S13), with the
nonnegative selected births dropped in the correct direction. The
error eta/epsilon vanishes under the stated order of choices. This
bounds EVERY source-feasible row, not merely a conveniently chosen
row or a posterior-transferred comparison.

## 4. Full current and true collars

Substitution Delta v=-epsilon Delta Phi into WCM's exact completion
gives (S15). Its quadratic coefficient is nonpositive under the stated
epsilon C_k condition. The factor r_j^2 may then be replaced by one
at an error tending to zero uniformly in the row box, because the
full absolute insertion currents are uniformly bounded at fixed p,k.
The corrected FULL material term tends to zero as detailed in
Section 1. The strict negative margin survives.

Multiplying the underlying u_i by true compact receiving cutoffs
does not change any source value, the carrier or its canonical Phi.
It changes native source increments only in the actual far mark
tails. The resulting source error is O(R^-sigma/epsilon), and the
matched-current error is O(k R^-sigma). The order of choices permits
both to vanish. The far chain birth is O(R^-sigma), as explicitly
stated; it is not incorrectly absorbed into O(epsilon^2).

The full raw coefficient and constraint functions are integrable in
the paired mark convention. The even bounded row box is weak-star
compact, its source-feasible set is a nonempty closed intersection of
halfspaces, and its linear raw objective attains its maximum. This
proves existence of a raw maximizer at the finite prior. No assertion
about a globally self-consistent evolution follows from that fact.

## 5. Exact native-forcing cancellation

WSF38 must change the ORIGINAL reference jet by -epsilon_H before
applying the selected source inequality. Its chain identity then gives
the residual forcing term

    alpha [1-u_i^(alpha-1)] epsilon_H/epsilon.

At the same self-consistent source, v_i=1-epsilon Phi_i and v_i>=3/4.
The mean-value theorem bounds this by C_alpha Phi_i epsilon_H.
The apparent inverse epsilon is therefore canceled exactly. Bounding
it before using the native source identity would give a false error.

The claimed mass bound is valid: the binary trial gives Q_car<=2U,
homogeneity gives Q_car=sum mu_j v_i^2 Phi_i, and v_i^2>=9/16 gives
sum mu_j Phi_i<=4M. The residual total forcing error is consequently
O(epsilon_H M), uniformly in k. The additional FULL material term
caused by the changed jet is nonpositive because Phi_i>=1. The
shrinking covariance copy is also nonpositive and is neither omitted
nor counted as a source budget.

Thus literal epsilon_H=C/H is compatible with arbitrarily small
honest own-height defects after H,p,k are fixed. The construction
does not acquire a uniform interval of validity by making those
defects small. Both corrected candidates preserve this limitation.

No further correction to the reviewed version-2 bytes is requested.
