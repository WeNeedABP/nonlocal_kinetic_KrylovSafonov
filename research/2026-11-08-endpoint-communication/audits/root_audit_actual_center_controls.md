# Independent audit: actual center controls and characteristic variation

Date: 2026-11-08. Auditor: /root. Verdict: **NO_GAP_FOUND under the stated coherent-law and original-source hypotheses.**

Frozen source: `notes/scalar_actual_center_controls_and_variation.md` (CEC), Git blob `197fb773018e70af70517f0f6131c9dc064deea5`.

The complete source was read. SCJ was previously independently audited at its frozen source. This review reconstructs the new Gaussian and derivative calculations, and keeps NSE/SOF's original source, receiving and passage requirements as hypotheses.

## 1. Initialization and likelihood

The receiving seed is nonnegative after subtracting its genuine minimum. On the sampled ball its unweighted integral is at most the seed times `(R+M)^{d+sigma}`. Dividing by the sampling volume gives the claimed `R^sigma` mean height. The chosen receiver radius precedes the native index; no global limiting receiver assertion is required.

The Gaussian ratio for mean `h u` and covariance `2h I` is exactly `exp(u.xi/2-h|u|^2/4)`. Predictable feedback can be retained by successive conditional integration. Raising this likelihood to the power `p` leaves a Gaussian exponential martingale and the factor `exp(p(p-1)sum h|u|^2/4)`. The pathwise cap pays it. Under the controlled law the inverse calculation uses the centered increments and gives the same bound.

The resulting two-way Holder inequalities pass to jointly retained occupation limits using bounded continuous tests and then Borel approximation. They give reciprocal absolute continuity with the claimed `L^p` bounds. This passage requires the same causal minimizer policy, actual stops, and a coherent observation space; these are explicit. It does not confer a source estimate on a different profile or replace a marked joint limit by an unrelated spatial marginal.

## 2. Controlled source ledger

The original flight estimate is reused only for the actual controlled path, before its fresh center increment. The exact Bregman identity holds for any increment. Nonnegativity gives `b|C-w|^2<=D^+`. The extra mean cross term obeys

    2b h |C-w||u| <= h D^+ + b h|u|^2.

The Gaussian square contributes `2bdh+b h^2|u|^2`. This is precisely CEC13. Its last term sums to at most `b U max h`; the other control term costs `bU`. The stated Gronwall bound therefore follows with constants depending on `b,T` and the original source data. The last exit-causing increment and predictable alive indicator remain included. This proves an actual controlled ledger rather than inferring an `L^1` budget from an `L^p` change of law.

## 3. SCJ and the formal drift cancellation

For SCJ, the original own-characteristic derivative is nonpositive. The smooth envelope theorem along its actual flow gives CEC15. Since `D_cc=1-g_c` lies between zero and one half, stopped Ito expectation and the recorded uniform moment bounds give CEC16. Thus an ordinary absolute-characteristic-variation bound is indeed compatible with SCJ's singular endpoint expansion. The source retains the distinction from a two-sided off-contact bound.

Finally, stationarity gives `g_t+g g_x=-(partial_v(Th)-h_x)/A` and `g_cc=-(2b)^2 h_vvv/A^3`. Dividing their negative sum by `g_c=2b/A` yields CEC17 with the displayed sign and factor. Its quadratic energy and the response nondegeneracy are not paid; the source labels it as a formal chart identity only.

## Disposition

The averaged initialization, actual energy-capped likelihood comparison, controlled ledger and SCJ variation guard can be used as checked auxiliary results. The remaining obligation is to construct an admissible, uniformly energy-capped control that produces an actual common occupation component. No such construction or unrestricted endpoint regularity is asserted.
