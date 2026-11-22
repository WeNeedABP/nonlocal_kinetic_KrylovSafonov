# Independent audit: terminal-height receivers on operational occupation

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `../notes/communication_full_exit_height_operational_receivers.md`,
exact `2f43706812ae8805c856dad27914eac436af7321`.
Verdict: **NO_GAP_FOUND in the stated full-tail finite-law and weak-limit
scope. No positive overlap or crossing trace follows from the result.**

The reviewer authored HSC35/NHC35, but independently reconstructed this
new terminal-channel compensation and asynchronous weak-limit argument.
The exact native ZBU32 and MAP29 sources were also read in full at the
used interfaces: `13364903477669cc33c67f721b252a011b191c57` and
`e9f02d2a93d73c5b5c2eb4af031deccbac603d63`.

## 1. The killed receiving compensator retains the actual exit

At every preterminal operational source the velocity lies in the outer
guard, and the chosen ball U lies strictly outside that guard. Any jump
into U therefore terminates the ENTIRE law. There can be at most one
counted jump, and its original height is exactly the terminal height.
If a different jump or a continuous event causes termination, the
counted sum is zero. This proves the pathwise nonnegative inequality
TA4; it is not merely an expectation estimate.

The mark integrand uses the preterminal velocity and the actual calendar
time and position. The latter two coordinates are continuous, including
at an auxiliary or physical terminal jump, and hence predictable. A
Borel original F composed with these predictable coordinates and a
mark is a legitimate predictable mark integrand. The stochastic
interval includes the first exit mark: one may use the predictable
indicator `1_{s<=tau}` in the counting identity, whose ds integral is
the usual integral up to tau. Writing a strict pre-exit jump sum would
incorrectly remove precisely the receiver being charged; the candidate
does not make that error.

Apply compensation first to bounded nonnegative rewards, then use
monotone convergence. TA2 supplies the finite bound on the resulting
full reward. No original source inequality or derivative of F is used
during paused auxiliary time, and there is no uniform-integrability
assumption on an unbounded terminal height beyond the already proved
first-height bound.

For `u in U` and every live v,
`|u-v|<=L+2R`. The lower full jump row therefore bounds the receiving
density below by `lambda_*(L+2R)^(-d-sigma)`. This reconstructs TA6 and,
after division by |U|, exactly the C_R in TA7. The constants depend on
the fixed source/receiver radii and lower row, but not the height guard,
mesh count, observation length or native derivative.

The argument in fact remains valid for the drift-augmented DAH laws:
their additional continuous velocity drift changes neither the jump
compensator nor the full true-terminal-height inequality. No such
extension is needed for the candidate's stated HSC/NHC application.

## 2. Native receiving algebra and the prelimit common-mass estimate

At every relevant receiver, the complete original heights are

    F_i=[i+(1-2i)W_j+B_i+E_j]/alpha,
    B_i>=-c_0 alpha, E_j>=0.

The fixed receiver ball U must lie in the classical approximation
box before the native modulus is used. Because R and U are fixed and
R_j grows, the declared sufficiently accurate classical stage provides
this; it does not require the PDE source to hold at the terminal
receiver. Its full original value alone is used.

At equal calendar time and a common receiving velocity u, subtracting
the two W_j values and using the coefficient-one native same-time
modulus yields TA9, including the `2delta_j/alpha` debit. If the kinetic
spatial radius exceeds one, the clipped cost is zero and nonnegativity
of F makes the inequality automatic.

For a subcoupling, both marginals are dominated by the actual operational
base measures. Nonnegativity of the receiver heights lets TA7 bound
their two integrals without reweighting the actual laws. Averaging the
SAME independent receiver u against psi_U gives TA10. Placing a common
submeasure on the exact spacetime diagonal gives cost `1/alpha` per
unit mass. Moving the two error terms to the left gives precisely

    common mass <=alpha C_R(K_0+K_1)
                      /(1-2c_0 alpha-2delta_j).

The denominator condition is correctly retained. The measure includes
physical and paused auxiliary occupation with their true calendar
coordinate; no replacement by endpoint quadrature appears.

## 3. The asynchronous comparison is the right limiting repair

For the same receiving u at possibly distinct times, MAP29's space-time
gauge has spatial term `x-y-(t-s)u`. Since |u|<=L, its magnitude is at
most `|x-y|+L|t-s|`, so D_R dominates the full gauge. D_R is continuous
and vanishes exactly on the base diagonal.

When D_R<=1, the extra coefficient `1+C_s alpha` in the native modulus
contributes at most C_s after division by alpha. The barrier debit is
2c_0 and the two classical errors contribute `2delta_j/alpha`. When
D_R>1, the cost is again zero. This reconstructs TA13 and the
all-subcoupling inequality TA14. Calendar time is retained quantitatively
in D_R; it has not been forgotten before comparison.

This strengthening is necessary for the proposed weak-limit use. Two
distinct prelimit calendar atoms can converge to the same atom, so an
arbitrary limiting time-diagonal coupling need not admit prelimit
time-diagonal approximants. TA14 legitimately removes that restriction
BEFORE taking limits.

## 4. Subcoupling approximation and the logarithmic limit

The base `[0,T] times closed B_R` is compact and the occupation masses
are bounded by the expected operational clocks. Thus subsequential
weak compactness of these finite measures follows from bounded masses;
uniform integrability of the random clock variables is not needed for
this statement.

The candidate's subcoupling approximation can be made explicit. Add an
isolated cemetery point and enough cemetery mass that all prelimit and
limit marginal measures have a common fixed total mass. Weak convergence
admits couplings between each limit marginal and its prelimit marginal
whose mass away from the diagonal tends to zero. Disintegrate these
couplings against the two marginals of the selected limit subcoupling,
then compose. The resulting prelimit joint measure has marginals
dominated by the prelimit extended measures and converges to the desired
subcoupling. Remove any outcome at the cemetery point; its lost mass
tends to zero because the selected limiting subcoupling lives on the
ordinary compact base. This proves the approximation claimed in TA14's
passage without imposing a false same-time condition.

For fixed alpha, Phi_alpha(D_R) is bounded continuous, including on the
diagonal when assigned the value 1/alpha. Hence the fixed-alpha
classical/finite-stage passage is legitimate once delta_j/alpha tends
to zero and the terminal budgets are bounded by their limsups.

For any finite M, the functions
`min(Phi_alpha(r),M)` converge uniformly on all r>=0 to
`min(log_+(1/r),M)`. For logarithmic distance L<=M, the error is at most
`alpha M^2/2`. For L>=M, monotonicity bounds the clipped approximate
cost below by its value at L=M, giving the same error; r>1 has zero
cost. The limiting clipped cost, assigned M on the diagonal, is bounded
continuous in D_R. Thus weak convergence of the approximating
subcouplings and uniform convergence of these costs pass TA14 to each
finite M. Monotone convergence in M then gives TA15.

Any nonzero common submeasure of the two limiting base occupations
would yield a diagonal subcoupling with infinite logarithmic integral,
contradicting TA15's finite right side. The resulting mutual singularity
claim is therefore justified for arbitrary weak limits in the declared
order, including limits whose calendar atoms coalesce.

## 5. Precise remaining scope

TA7 is a first-height receiving estimate on the ENTIRE actual operational
occupation. It does not require or imply complete tiny-mark original
energy on auxiliary intervals. It preserves actual terminal values and
does not use the kinetic PDE on a paused source.

The logarithmic inequalities are upper comparison estimates. A spatial
crossing of two completed paths is not a nonzero common occupation
submeasure, and the present compensator cannot be evaluated at an
arbitrary possibly singular crossing time. The candidate explicitly
retains the needed lower-overlap or paid-trace obligation. No repair is
needed within its stated scope.
