# Independent audit of the absolute martingale-color current estimate

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.

CANDIDATE_VERSION: `square_root_leverage_current_20261026b.md`,
Git blob hash `5792e92d0f6dd3fe02f0cc4a0b5f87058ac9a990`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate live agent; complete source
and SIC current interface read, with prior direct reconstruction of
TCG3's copied-clock negative moments and HCF's Gaussian score formulas.
This is additional LLM scrutiny, not formal verification or expert
certification.
VERDICT: NO_GAP_FOUND in SLC1--4's stated auxiliary scope.

## Square-root leverage

The current-clock tail is exactly
`integral_rho^infinity nu(dq)=(c_alpha/alpha)rho^(-alpha)`.
Tonelli therefore gives the displayed equality in SLC1.1. Single-h
distributional scaling, used only inside the expectation defining M,
gives

`M_H(H^(1/alpha)y)=H^(1-1/(2alpha))M_1(y)`.

After squaring and changing rho, the weighted integral acquires the
factor `H^(2-1/alpha) H^(1/alpha-1)=H`. No joint-in-h random scaling
identity is required.

For small rho, splitting the h integral at rho^alpha gives exactly the
three displayed bounds: rho^(alpha-1/2) below alpha=1/2, one logarithm
at equality, and a constant above. Their squares multiplied by
rho^(-alpha) are integrable: the worst power below the threshold is
rho^(alpha-1), and above it is rho^(-alpha). At infinity the integrand
is bounded by rho^(-1-alpha). Thus the calculation covers every
0<alpha<1, with no lost sigma=1 case.

There is also a direct check of the same conclusion. Minkowski in
L2(rho^(-alpha)drho) gives

`||M_H||2 <= integral_0^H E|| (rho+A_h)^(-1/2)||2 dh
 <=C integral_0^H E A_h^(-alpha/2) dh <=C sqrt(H)`.

Here `integral_0^infinity rho^(-alpha)/(rho+A)drho=C_alpha A^(-alpha)`
for 0<alpha<1. The required negative moment follows from the candidate's
E A1^(-1/2)<infinity, since alpha/2<1/2, or directly from TCG3.
This verifies the square-root leverage by a second elementary route.

## Absolute Gaussian current pairing

Condition on the actual pre-prior, current clock, Brownian current state,
and copied covariance in the order stated in SLC2. The external Gaussian
is independent of the hidden current labels. For the bounded martingale
color, quotient differentiation gives
`|m_v|<=2 E[|S1||observation]`. Conditional Jensen and the Gaussian score
second moment yield `integral p|m_v|^2<=4ell`.

With `J=p E[a_s b_s|observation]`, conditional Jensen yields
`integral J^2/p<=E[a_s^2 b_s^2]<=L^2 E b_s^2`.
Cauchy--Schwarz applies to the ABSOLUTE spatial integral and gives

`integral |2J m_v|<=C L sqrt(E b_s^2)/sqrt(rho+A_h)`.

Thus the candidate has not merely bounded the signed integral or spent
any part of the passive diffusion to obtain this estimate. The fixed
positive amplitude range absorbs the factor (2a)^(-1/2).

## All-current energy aggregation

The legitimate initial Brownian color is E[f(post)|prestate], not
f(prestate). Brownian isometry nevertheless gives exactly

`integral_0^q E b_s^2 ds
 =E Var(f(post)|prestate)<=e_q(P)`.

The original-kernel clock representation identifies
`integral e_q(P)nu(dq)=Gamma_P`. Because the copied future covariance is
independent of the actual current variables, its expectation and h
integral produce the deterministic weight M_H(rho). Cauchy--Schwarz in
(q,s), followed by SLC1.1, proves C sqrt(H Gamma_P). All relevant
integrands have been made nonnegative; finite cutoffs and Tonelli
justify the exchanges. Conditioning at each physical pre-prior and
Cauchy--Schwarz over a horizon T then prove C sqrt(H T E).

An actual finite current annulus restricts the first energy factor;
the second factor can be bounded on the whole clock. The copied future
covariance still requires its stated positive full-clock Schur
complement. No inverse-moment assertion for a truncated copy is made.

## Scope and remaining terms

SCOPE_CHECKED_AND_NOT_CHECKED: the complete scalar current estimate,
all clock sizes, all auxiliary horizons 0<h<H, fixed amplitude averages,
and actual energy aggregation were checked. Earlier process existence,
killing/cemetery normalization and exact stopped-record interfaces remain
the stated application premises; the note explicitly does not replace
them by an unsupported probability normalization.

The new bound preserves the ENTIRE passive diffusion coefficient. It
does not establish the sign or size of the surviving attached-prestate
coefficient/Hessian current, pay omitted copied-clock charge, or control
physical entropy exits. It is therefore an auxiliary estimate, not a
proof of the unrestricted Holder target. The directional extension is
correctly conditional on the corresponding positive copied covariance
and its uniform directional negative moments.

ISSUES: no material gap found.
NEXT OBLIGATION: combine the retained full diffusion with the exact
clock-mixture defect and remaining attached-color current, keeping the
actual boundaries and source record.
