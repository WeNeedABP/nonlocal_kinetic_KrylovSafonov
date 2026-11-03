# Independent reconstruction of the original-law plateau signed criterion

Date: 3 November 2026. Auditor: `/root/communication`.
Source: `defect_plateau_stopped_signed_criterion.md` (PSC).
Frozen source blob: `3b63886f1a8a8c7c66ea6faf4d9c2e27228b55bb`.
Verdict: **NO_GAP_FOUND in the stated conservative original-law reduction
and terminal interface. The alive residual remains unproved.**

## 1. Weighted additive derivative bounds

I reconstructed the subordinator-mixture argument for the isotropic
constant reference. Conditional on the positive sigma/2-stable
subordinator, the kinetic increment is Gaussian with covariance

    integral_0^1 [(1-r)^2, 1-r; 1-r, 1] dS_r

in each spatial coordinate. The contributions from r in [0,1/4]
and [3/4,1] have separated transport slopes. Their sum bounds the
smallest eigenvalue from below by c min(Delta_0,Delta_1), while
the largest eigenvalue is at most C S_1. This lower bound does not
replace the actual subordinator by a deterministic clock.

Gaussian first and second derivative formulas give the weighted L1
bound min(Delta_0,Delta_1)^(-m/2)(1+S_1^(alpha/2)). To check its
expectation, bound the inverse minimum by the sum of the two inverse
powers and split S_1 into three independent increments. Same-increment
products have negative exponent (alpha-m)/2; cross products use
independence, finite negative moments, and a positive moment below
sigma/2. These moments remain uniformly bounded as alpha decreases
to zero in the stipulated range.

The initial-velocity direction is (h e,e). Under kinetic scaling both
components contribute h^(-1/sigma). Subtraction of the terminal value
at the affine center and the given kinetic-alpha modulus contribute
h^(alpha/sigma). This verifies PSC4 without an original derivative
norm. For |w|>=h^(1/sigma), the kinetic length of (h w,w) is at most
2|w|. The small-mark derivative estimate and the full large-mark
modulus estimate therefore give exactly the two powers in PSC5.
The tail factors 1/(sigma-alpha) and 1/(sigma-2alpha) are uniform;
the time integrals have the explicitly retained 1/alpha behavior.

## 2. Terminal Dynkin interface and the signed tail

For each fixed positive alpha both PSC5 powers are integrable in
terminal age. The martingale term is L2 Cauchy and the drift is L1
Cauchy. The reference convolution converges locally uniformly to the
bounded continuous terminal payoff. Actual kinetic paths have no
fixed-time jump because their jump compensator has Lebesgue time
intensity, and position is continuous. This yields the stated L2
terminal convergence after ordinary localization. The time/transport
terms cancel through the reference equation before localization is
removed; no first velocity moment of the original law is required.

The conditional increment estimate in PSC6 also checks for arbitrary
retained predictable rows. Split marks at delta^(1/sigma). The small
compensated part has second moment C delta^(2/sigma). The expected
sum of beta powers of larger jumps is C delta^(beta/sigma), and
beta<1 permits its subadditive bound. Evenness cancels the finite
intermediate truncation drift. The position bound follows from the
actual transport integral. Jensen at alpha<beta and the terminal
modulus give a uniform C delta^(alpha/sigma) comparison for the two
chosen conditional payoff expectations. It does not identify the
two phase laws. Conditional Dynkin then proves the signed tail PSC8
without taking an absolute value inside the time integral.

## 3. Original profile exits and the plateau response

The initial error plus martingale is square-integrable with terminal
second moment Delta_i+E_i^N. The maximal inequality at threshold
eta/2 and the separate total-variation event of the continuous source
give PSC10, including initial exits. The terminal payoff error PSC11
follows by applying the global quadratic error bound for psi around
each fixed label to M_0+N_T, then paying A_T through psi's Lipschitz
constant. No squared source-variation budget is needed.

At an alive source, its distance from the plateau threshold is fixed
and positive. Taylor's formula for psi at that source gives PSC12.
In addition, continuity of U itself makes b=psi(U) locally constant
in all physical variables at that source. Thus its full jump integral
is pointwise absolutely convergent, even if Gamma U is not known
finite at every source off the occupied set. On occupied sources the
given J_i budget pays its absolute generator difference as in PSC13.
The time and transport derivatives of b vanish locally; no derivative
of U is used in that assertion.

## 4. Exact stopped decomposition and its orientation

Write sigma_i=tau_i wedge (T-delta). Decompose the original signed
drift of u into the pre-sigma_i response of u-b, the pre-sigma_i
response of b, and the signed remaining response of u. The second
term is paid by PSC13. On {tau_i<=T-delta}, conditional Dynkin
identifies the last term with

    E[f(Z_T)|F_(tau_i)]-u(tau_i,Z_(tau_i)),

whose magnitude is at most one. The event is measured at the genuine
post-jump state and costs at most the actual early-exit probability.
On the complementary event the conditional signed terminal-tail
bound applies at T-delta. This gives PSC15 with both true faces
retained. It requires the supplied conservative future, as the source
correctly states.

For f in [0,1], additive overlap m implies that the reference branch
one minus branch zero payoff difference is at most 1-m. The actual
payoffs differ by at least one minus their two original terminal
label errors. Consequently the correct defect orientation is
d_1-d_0>=m-errors. Combining this with PSC15 gives PSC16 and the
residual orientation R_1-R_0, with the displayed signs.

## 5. Critical range and limitation

The choice delta_alpha=min(1,T)exp(-L/alpha) makes the signed terminal
tail uniformly as small as prescribed by fixing L large enough. The
remaining number of dyadic terminal-age bands is L/(alpha log 2)+O(1).
It is not a claim that the tail tends to zero for that fixed L.
At fixed tolerance the paid original budgets tend to zero, leaving
the explicit positive contrast lower bound on the alive residual.

The nonnegative reference risk (1-2i)(u-i) is reference harmonic.
The apparently similar quantity (1-2i)(u-b) can have a negative true
post-exit value; its reference plateau source must stay with that
boundary term. PSC6 correctly keeps this distinction. Original exit
probabilities have not been substituted for reference exit probabilities.

This receipt checks the new derivative, terminal, stopping, and
plateau calculations. It does not prove the alive residual is o(1),
transfer any original occupation budget to a different law, or remove
the stated PDE-domain exit face in the local version.
