# Independent audit of the original-law spatial tag and first receiver

Date: 2026-10-29. Auditor: `/root`.

Sources read in full:

- `binary_original_law_spatial_tag_upgrade.md`, Git blob
  `dff516979027fa63cb85d0d789f7e5fd17514f06` (OLU1--6).
- `binary_first_source_sharp_age_rate.md`, Git blob
  `6fb7eaad472123708ea8e09d8c73de2dd1147381` (FSR1--5).
- `binary_trace_scope_reconciliation.md`, Git blob
  `72f8604f0bff25588f29049db7b597616e5021cd`.
- `../../near_binary_uniform_microscopic_copy_budget_20261027a.md`,
  Git blob `fb6d9edbeccc4dc30efbe578a274903e74ef5add` (NBM1--5).

Verdict: **NO_GAP_FOUND in OLU and FSR using their stated inherited
MRP/LSP compactness interfaces**. The new original-law spatial
classification and first-source calculations were reconstructed
below. The exact target and positive-age mixed upper bound remain
unresolved.

## 1. Scope correction to the earlier ORT/CAR interpretation

NBM2--3 already give a C/s full-phase observation risk for the sharp
near-binary family, uniformly on 1<=s<=sigma/alpha, and NBM5 pays
the associated microscopic mixed current. Thus the full-phase
finite-cutoff affordability issue isolated earlier in ARE was
already resolved before this window. ORT's valid trace corollary
is weaker in that setting. The phrase in my earlier ORT audit that
it resolves that separate issue is a mathematical implication, not
a valid novelty claim; this addendum explicitly corrects its
research-state interpretation without replacing its frozen proof.

The new content is the receiver optional-sampling argument on the
original law, POSITION-ONLY classification without suppressing a
channel, and its source-cohort consequences. OLU improves the
receiver estimate enough to retain the original law and original
ellipticity constants in the spatial-tag limit. FSR uses NBM's
already established stronger phase rate, rather than reclaiming it.

## 2. Capping the recorded count pays the spatial estimate

For each of the first n selected stopping times, optional sampling
of d^u=I+(1-2I)M gives its value at that time as the expectation of
the terminal value on the same stopping-time event. Summing gives
the exact factor N_T wedge n. Its bounded clipped part costs
n E|b_T-I|=O(n alpha), while its overshoot is still O(alpha) using
N_T's uniform second moment. The sum of receiver overshoots is
bounded by the uncapped O(alpha) estimate. Compensation therefore
gives OLU1.2 with the past-measurable cap 1_(N_(t-)<n). No physical
jump is suppressed, even after the cap is reached.

For the spatial classifier, divide this receiver estimate by
epsilon=alpha s/(16p), restrict departure velocities to B_R, and
pay the remaining velocity and count-tail events separately.
The common level sets retain the sharp spatial modulus and have
separation at least exp(-p C1-s/4). A spatial Gaussian of standard
deviation exp(-s) crosses that gap with probability at most
C exp(-3s/4), by its first moment. The count Chernoff estimate is
valid without independence from the physical state. Choosing
n of order log s/log log s and then balancing the R powers gives
exactly [ell(s)/s]^theta0. For each fixed s, this n is fixed BEFORE
alpha tends to zero. This is the essential quantified improvement.

## 3. What passes to the limit

The weak-star control space uses the finite measure
(1 wedge |w|^2)|w|^(-d-sigma)dw and is compact metrizable. For a
compact smooth test, its centered jump integrand normalized by
1 wedge |w|^2 depends continuously on phase in L1 of that measure.
Together with the inherited joint path/control tightness, the
atomless time marginal passes the integrated generator and past
martingale tests. Retaining I in those tests preserves the
immutable initial tag. The small-jump quadratic mass vanishes as
r^(2-sigma), so no Brownian covariance is inserted. All limiting
controls remain in the ORIGINAL interval [lambda,Lambda].

Position paths converge continuously under this compactness.
At a fixed Gaussian scale, their tagged smoothed densities
therefore converge pointwise and in L1 over time-space; the fixed
tag masses justify Scheffe's lemma. The functional
p0 p1/(p0+p1) is Lipschitz on the nonnegative quadrant, with both
partial derivatives in [0,1]. Thus the time-visible spatial risk
passes to the limit. Zero-noise approximation by bounded continuous
functions then gives I=chi(t,X_t) for dt times law almost everywhere.
Weak occupation convergence alone would not have justified this
information passage; the proof retains the needed path convergence.

Once I is readable from position, conditioning the control flux on
(t,z) gives the same Borel multiplier for both tagged forward
equations: multiplying the uncolored flux by 1_(chi(t,x)=i) exactly
recovers each tagged flux. The Borel Radon--Nikodym construction and
even symmetrization preserve the bounds. This is the stated
one-time equation conclusion, not a common Markov semigroup or a
uniqueness assertion.

## 4. A first receiver is enough for the source construction

Choose the departure velocity cutoff with tail at most p_*/4 and
thin only the marker so qT<=p_*/4. The union bound then leaves each
tag at least p_*/2 before the first selected jump while inside the
cutoff, uniformly at deterministic birth times. The new receiving
velocity still has its independent common density because the
no-earlier-selection factor is past-measurable. Source normalization
is bounded by the uniform positive total mass.

For this single birth, terminal clipped error and both overshoot
errors are O(alpha), without a count logarithm. Optional sampling
of the original martingale on the full future cohort supplies the
stated later deficit and bracket bounds. Recording at most one
birth makes the cohort occupation loss at most the original loss
under the same bounded NBM classifier. This proves the C/s source
trace directly, without comparing Bayes risks under different
conditioned laws.

All CAR triangle and logarithmic-strip identities remain unchanged.
The C/s bottom-edge bound and uniform source overlap give exactly
S(H-a0) log s-C for the normalized interior current and a positive
triangle current up to C/s. The finite fresh-source edge remains
an age-zero estimate. Neither it nor the directed entropy equation
supplies the missing upper bound at positive age.
