# Independent audit of chronological terminal entropy excision

Date: 2026-11-03. Auditor: `/root/communication2`.
Candidate read in full:
`defect_chronological_terminal_entropy_excision.md`, frozen Git blob
`b5aaf6ee0ede260003cdbc462d053ac17ff187f6` (CTE).

Verdict: **NO_GAP_FOUND** in the stated uniform terminal-strip removal
and the resulting fixed-buffer signed-excess obligation. This is an
independent mathematical reconstruction, not formal verification.
The earlier buffered excess remains unbounded by the sharp-profile
budgets; no overlap theorem or target resolution follows from CTE.

## 1. The same terminal selection and population are retained

CTE chooses one deterministic time tau from a fixed positive-length
interval using the OWN-law ordinary spatial-copy risk. This selection
precedes every deterministic additive reference. Neither the reference
coefficient nor the label is used to choose tau. The original-law GRB
rate and controlled-law UCT rate are not interchanged.

The posterior b in CTE6 is the actual tagged posterior for Gaussian
width 2 ell_0. Gaussian comparison
`g_(ell_0) <= 2^d g_(2 ell_0)` and binary posterior absolute loss
`E|I-b|=2 E Var(I|observation)` give exactly the factor `2^(d+1)`
in CTE8. The further convolution defines ONE common deterministic F;
it does not introduce a new physical population. Its derivative and
small-exponent Holder bounds follow from the Gaussian convolution and
`min(1,Lr)<=L^a r^a`. The allowed range `alpha s_0<=1+sigma` is
sufficient for the asserted uniform kinetic-alpha modulus.

## 2. The chronological comparison includes the full reference tail

For every deterministic incoming time in the last strip, the actual
conditional stable maximal estimate gives an actual displacement from
`X_t+(tau-t)V_t` of at most `K_* ell_0` with conditional probability
at least one half. Applying the Gaussian LOWER translation inequality
to the future copy of width `2 ell_0` produces width `sqrt(2) ell_0`
at that ballistic center. Multiplication by either immutable tag
indicator is legitimate before taking the conditional expectation.

The additive reference noise is a stochastic integral with deterministic
factor `tau-s`. Its image Levy measure is bounded by
`a_+ h^(1+sigma)/(1+sigma)` times the standard stable measure.
Large-mark probability plus the compensated small-mark second moment
therefore gives `C K^(-sigma)` at radius `K ell_0`, uniformly for
`h<=h_0`. Evenness supplies the zero annular compensation. This proof
does not require a first moment or omit large marks.

On the retained reference-noise event the Gaussian UPPER translation
inequality costs `2^(d/2) exp(K^2/2)`. The resulting tagged observed
submeasure is dominated by the actual future tagged observation.
Applying the NONNEGATIVE loss of the SAME posterior b, then adding
the full reference tail, proves CTE15. This is an upper bound on the
expectation at each deterministic time; no pathwise supremum is used.
The argument is uniform over all deterministic additive rows in the
stated interval, including different rows for the two labels.

For small positive r, `K^2=log(1/r)` makes the first error `C sqrt(r)`
and the second `C(log(1/r))^(-sigma/2)`. Thus CTE17 follows with the
claimed slow logarithmic modulus. The cases r=0 and non-small r are
handled correctly by the limit and by the trivial bound one.

## 3. The entropy sign, heat, and regularization are correct

For fixed positive h_0 and delta, F is smooth with bounded derivatives.
Its reference continuation has velocity differences bounded by
`C min(h|w|/ell_0,1)` and centered second differences bounded by
`C min(h^2|w|^2/ell_0^2,1)`. Their stable integrals are bounded by
`C h^sigma ell_0^(-sigma)<=C/h_0` on the strip. The convex logarithm
has bounded derivatives for fixed delta. This justifies its jump
drift and heat integrals through the terminal endpoint.

The combined material derivative of u is `-L_a u`. After localization
on the actual cadlag phase path it cancels transport in the kinetic
Ito formula, so no global first moment of `v.grad_x u` is required.
The resulting identity is
`d E phi_I(u)/dt = E phi_I'(u)(L_k-L_a)u + H_delta`.
Consequently CTE20 has the correct NEGATIVE sign and CTE22 is exact.
The heat is nonnegative but is retained on the left side, as required.

The chord bound in CTE23 is valid because the two endpoint values are
`log((1+2delta)/(1+delta))` and `log((1+2delta)/delta)`.
Both entropy expectations in CTE22 lie between zero and the SAME bound
`delta+eta(r_alpha)L_delta`. Their difference therefore has absolute
value at most that bound, without an extra factor two. This proves
CTE24 for the whole strip and each deterministic subinterval. It does
not estimate the entropy drift or heat separately.

## 4. The positive earlier excess and the order of limits

BOR5--6 were checked directly at frozen
`cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`. The additive stable
baseline, compact initial supports and tight independent residual
give the common endpoint mass for two different reference rows. The
same argument is uniform for tau in the fixed interval bounded away
from zero. Spatial projection preserves a common component.

For a balanced mixture and any common F in [0,1], this common mass
gives mean wrong-label value at least m_*/2. The elementary inequality
`-log q>=1-q` then gives CTE25 with its displayed denominator.
Subtracting the bounded entropy at `tau-h_0` in the exact identity
proves CTE26. No reference occupation has been substituted for an
actual occupation.

The parameter order is essential and correctly stated: choose delta,
then h_0 to make its trace modulus small enough, then alpha in the
permitted range. Fixed h_0 alone does not cause the trace error to
vanish as alpha tends to zero. At these fixed parameters the remaining
positive excess is a bounded smooth-test observable at a positive
remaining reference age. Small curvature of the DIFFERENT exact
profile U does not yet bound that observable.
