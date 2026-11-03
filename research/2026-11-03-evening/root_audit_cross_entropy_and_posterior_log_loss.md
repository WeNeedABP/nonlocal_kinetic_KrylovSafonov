# Root audit of the cross-entropy ledger and posterior log-loss bridge

Date: 3 November 2026. Reviewer: `/root`.
Sources:

* CEP, `defect_cross_entropy_pair_potential_ledger.md`, Git blob
  `6cdc1da696c7e1255299dbc16a53c3d732803227`.
* PLT, `defect_posterior_log_loss_terminal_bridge.md`, Git blob
  `d378a347f10ea03729184faabd2d9c956a8f7633`.

Verdict: **NO_GAP_FOUND in CEP1--5 and PLT1--5 under their explicitly
retained MRP, ERC, CPT and EBC inputs.** These are signed reductions and
terminal-test bridges. Neither proves an upper bound on the surviving
coefficient correlation. The nonnegative receiving heat remains present.

## Exact two-variable chain rule

The regularized cross entropy is affine in c and convex in u. Expanding
first in u at fixed PRE-jump c, then in c, gives exactly the nonnegative
u-Bregman remainder plus

    Delta c [Phi_c(u')-Phi_c(u)].

The latter is bounded in absolute value by 2|Delta c Delta u|/delta.
It is paid by ERC on the ORIGINAL receiving row. There is no receiver-row
transpose or replacement of the pre-jump color in the positive term.
The displayed derivatives of Phi are correct; |Phi_c| is logarithmic and
its u-Lipschitz constant is at most 2/delta.

For fixed alpha, preterminal smoothness and the additive receiving
estimates give integrable drift and finite actual u-jump energy up to the
terminal time. The smooth preterminal u martingale has no continuous
part. Its L2 terminal limit retains this property. A possible continuous
martingale part of c produces no second-order term because Phi_cc=0 and
the continuous covariation with u is zero. The continuous BV source
contributes precisely the stated Stieltjes integral. Thus the cutoff and
terminal passages used for CEP10 are paid for fixed alpha and delta.

Rearranging terminal-minus-initial gives

    -E integral Phi_u D u
       = initial cross entropy + nonnegative u heat + paid errors.

This verifies the sign of CEP14. The initial c-to-label replacement costs
O(alpha log(e/delta)). The terminal estimate uses the TWO conditional
wrong-color means, not the balanced unconditional mean. Entropy concavity
then gives O(alpha log(e/alpha)+delta). With delta=sqrt(kappa_alpha), the
mixed error is sqrt(kappa_alpha), yielding the advertised all-order rate.

The common additive endpoint component pays an initial gap because
-log q_delta(u)>=p_delta(u)>=u/(1+2delta), and the complementary inequality
holds for label one. The factor one half is the genuine balanced mixture.
The auxiliary square identity has the same sign and confirms that merely
combining it with u(1-u) returns the original signed boundary identity.

## Bayes log loss for the same copied population

PLT uses the exact posterior b=p_1/p of one common weighted alive measure.
Jensen in the independent copy, then Tonelli, gives

    integral CE(I,F(X)) dmu <= integral p H(b).

This remains true with extended endpoint values; zero-density sets carry
no mass. For q=z(1-z), symmetry, z<=2q on z<=1/2, and concavity of
q log(e/q) give the finite-measure bound 2R log(eM/R). Normalizing the
measure first gives the same formula. No inverse density is introduced.

On alive paths only, the positive weight lower bound converts this entropy
to the conservative original law. The regularization addition 2delta is
then bounded under the ordinary probability law, so it does not acquire
an unnecessary inverse-weight factor. True dead paths contribute at most
C p_d log(e/delta), not p_d/delta. Affinity in c adds the original
O(alpha log(e/delta)) fidelity error.

The simultaneous deterministic-time selection is valid: each of the mass
and risk exceptional sets has at most one quarter of the buffered
interval's measure. Their good sets therefore intersect in measure at
least one half. The back-smoothed F inherits CPT's structural alpha modulus
when alpha log(1/ell) is bounded. ERC is uniform over this terminal-test
class, so the same full-horizon mixed estimate applies. The spatial
additive endpoint overlap is also uniform over the buffered time interval.

## Limits and retained obligation

PLT9 is the CEP chain rule with its actual spatial terminal value, paid by
the Bayes entropy bound. A fixed sufficiently small delta, then a genuine
stop with sufficiently small death probability, then alpha->0 preserves
the initial gap. The separately described zero-error diagonal is also
legal: choose stops, then delta, then alpha small enough for every fixed
stop constant. It does not supply a uniform growing-stop rate or erase the
known truncated-law classifier-ratio obstruction.

Both notes correctly retain the entropy-weighted signed coefficient
correlation and its positive receiving heat. A bound for that correlation
would be new mathematical input; no such bound follows merely from the
identities audited here.
