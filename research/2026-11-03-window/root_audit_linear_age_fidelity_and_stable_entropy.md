# Root audit of age-uniform fidelity and the exact stable observation

Date: 3 November 2026. Reviewer: `/root`.
Status: independent reconstruction; NO_GAP_FOUND in the exact stated
auxiliary scopes. This is not formal verification or a target proof.

Frozen objects read completely:

* LAF: `alternative_linear_age_original_profile_fidelity.md`,
  b97bed3a45f1e921baa195ee582024fc0d9a3177.
* ACS: `alternative_audit_age_entropy_and_stable_copy_extension.md`,
  4d432485ec57590189b82210ab8779f74d39a987.

## LAF reconstruction and its exact tail premise

For the true original martingale Y=M-I, optional sampling of Y^2 at a
genuine source stop tau and at (tau+u) wedge T gives the conditional
terminal-square bound. Its actual truncated exponential integral has
mass at most one. Summing genuine stopping times then yields exactly

    E sum_(tau<=T) E[Y_T^2 | F_tau]=E[N_T Y_T^2].

No independence of N_T and Y_T, and no future-count-conditioned
compensator, occurs. The seeded term is at most lambda_0 min(eta,T)
Delta. This verifies the age-uniform TIME-INTEGRATED estimate LAF5.

I checked both tail payments. Splitting at n and using Poisson
exponential moments gives n Delta plus an exponentially small tail;
under a fixed terminal bound B, take n of order log(e B^2/Delta).
Under a fourth moment F4, Cauchy--Schwarz changes the tail to
C sqrt(F4) exp(-n/2), so n of order log(e sqrt(F4)/Delta) suffices.
The resulting logarithmic estimates have exactly the displayed
dependence. A uniform terminal tail payment is an EXTRA PREMISE when
this abstract lemma is applied. If B or F4 varies in a sharp family,
that displayed variation must be kept; it is not replaced by a
structural constant without checking the original profile bounds.

The forcing term is paid by E T_eta=lambda_0. A genuine alive
restriction decreases the positive time integral. If a stopped
martingale is used, its true postevent overshoot enters Delta and F4.
The note correctly requires those quantities to be paid separately.

For weighted quadratic variation, T_pre contains only earlier sources.
Its source contribution after tau is bounded by
eta^(-1)([M]_T-[M]_tau). Conditional isometry at the TRUE POSTsource
time and the same stopping-time sum give LAF9. The factor eta^(-1)
is real and retained. Only eta times this energy has the corresponding
uniform bound. Thus LAF does not automatically remove every short-age
loss in a receiver or chart-work argument.

## ACS: primary input checked and the actual tag retained

I directly opened the primary paper:
Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
arXiv:2410.18614v2, dated 4 December 2024,
https://arxiv.org/html/2410.18614v2 .
Theorem 1.1, (1.13)--(1.14), allows every nonnegative derivative order.
At unit time and constant coefficient, its lower bound and velocity
derivatives of orders one and two use the same joint profile. Lemma
1.5, (1.17), at beta=d+sigma and q=0, integrates that profile in x to
a quantity comparable to (1+|v|)^(-d-sigma). These exact parameter
choices verify ACS1 for the additive stable marginal. They assert
nothing about a transition density for the original measurable row.

The rest of ACS is a direct deduction. Division by the positive stable
lower bound controls the score and log-Hessian. The score integral is
zero because the density derivatives are integrable. Taylor expansion
therefore gives quadratic small-shift KL. The two-sided polynomial
tails give logarithmic large-shift KL, bounded by C_q|delta|^q for every
q>0. The compatible EWR spatial scale is the explicitly computed
ell_tau proportional to tau^(1+1/sigma).

ACE's actual source PREhistory coupling keeps an initial-measurable
I exactly. Common-latent data processing therefore applies to the
JOINT observed position and I. The KL chain rule has the displayed
source-age marginal as its reference weight for the conditional binary
KL. Both mass corrections cancel in that chain rule. This yields ACS9's
age-weighted posterior square with the stated factor two.

The seeded variant uses an identical ordinary branch of zero coupling
cost, so there is no missing-mass term and the initial face agrees
exactly. Arbitrary current or future tags are not licensed by the
preserved initial-tag argument.

The original source age h and copy horizon tau remain distinct. The
fine limit tau->0 at FIXED h is unbounded in the displayed estimate.
Neither ACS nor LAF identifies the nonlinear posterior-age population
with CST's linear source-age population. The original-current sign and
whole-graph entropy gate remain unresolved.
