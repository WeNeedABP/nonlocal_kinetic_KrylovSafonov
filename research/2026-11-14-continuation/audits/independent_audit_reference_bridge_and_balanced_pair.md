# Independent audit of the reference bridge and balanced pair

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.

Exact files audited:

- RBE v1, `../notes/reference_square_root_energy_and_paid_fixed_output_bridge.md`,
  blob `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`.
- BCP v1, `../notes/balanced_two_copy_posterior_current_and_source_interface.md`,
  blob `0e45c9f2b441592c7095ef49ecd4ad0278c4c13b`.

Verdict: **PASS at both files' stated auxiliary scopes**. I read both
complete files and independently reconstructed the following points.
No correction to either pinned version is requested.

## 1. Full reference energy and receiving work

The square root of K_1 is not in L2, but its full stable difference
energy is finite. In RBE5 the inner Taylor region yields the integrable
bound <y>^(-d-sigma). In the outer receiving term, y'=y-w and the
outer restriction imply |w|>(1+|y'|)/3, so the changed-variable bound
is int K_1(y')<y'>^(-sigma)dy'. This is also finite. Scaling both y
and w gives exactly E_a=E_1/a; there is no missing reference-mass
normalization.

For RBE8, small physical marks use the bounded ground ratio and that
full energy. Large marks require BOTH K_a(W-V-w) and K_a(W-V).
Their convolutions against k are bounded by Cz at their respective
centers, after which the full natural large receiving rate is bounded
by Cg(V). The analogous receiving square leaves exactly the original
Gamma_g B after W is integrated. Thus the Cauchy factorization of
Delta K=(Delta sqrt K)(sqrt K'+sqrt K) uses genuine receiving work;
it does not replace it by a sending-only chi-square estimate.

The difference of the gK and g generators is RBE10 including its
canonical drift correction. The two first increments make its small
mark pairing integrable. Cauchy then proves RBE11 for every bounded
measurable test, even one depending on the actual posterior and bit.
The passage retains all physical and reference tails.

RBE13 correctly corresponds to omega=1. The critical clock is a
different estimate, as explicitly stated in RBE14. Its displayed
C z_f sqrt(d_j) bound is sufficient and valid. Horizon averaging can
in fact improve that particular sufficient bound to
C sqrt(d_j(1+z_f)): the first squared factor has integral
int z(tau)d tau<infinity after the T-to-t change of variables, while
the second has only the remaining int d tau/tau. This optional
improvement is not needed for validity of the pinned version and
does not itself close a current.

## 2. Conservative fixed-output Doob construction

At fixed F,Z, the definitions W=(F-X-epsilon Z)/tau and y=W-V give
(partial_t+V.grad_x)W=y/tau. Differentiating the tau^(-d) Jacobian,
the moving age A tau, and y therefore yields precisely
(sigma+1)p_(A tau)/(tau K_(A tau)) in ell_0. The physical velocity
generator acts with W fixed. RKP supplies ell_0>=-C_0 with the stated
structural A.

On every positive fine prefix H_0 is globally bounded and positive.
The local likelihood RBE19 is bounded above by
exp(C_0 H) sup H_0/H_0(s,z), a finite deterministic bound for its
fixed starting phase. Its localized martingales are consequently
uniformly integrable. This proves true expectation one and the
conservative Doob law; no future-event conditioning is substituted
for this argument. The drift formula RBE20 is absolutely convergent
because its small numerator is O(|w|), and the displayed extra w
produces the integrable quadratic factor.

RBE21 follows from the same likelihood before any normalization is
discarded. A test may include h(F)k(W_r)/z(r), but that keeps the
terminal selection; it does not identify a new bridge population
with the original factorized IRA population or supply its fine face.
Those limitations are correctly stated.

## 3. Full fixed-output potential, sources, and pair denominator

Multiplying the H_0 transform by k(W)/z adds exactly
y.grad log k(W)/tau-1/(tau z) to the forward potential. Since W is
fixed under a physical velocity jump, it adds no velocity-jump tilt.
This verifies RBE23, including the reaction sign.

For Pi=n_0 n_1/p at a common F, the two physical operators act on
separate latent coordinates and do not differentiate p(F). Its
time derivative does. The result is exactly RBE24 with both
-bar ell Pi and -(s/p)Pi. Integrating the potential line gives
u^2 int ell n_0+(1-u)^2 int ell n_1; integrating the source line
gives u^2 s_0+(1-u)^2 s_1. Thus the original squared-loss source
and terminal reaction are recovered without changing the posterior.
The pair is not falsely declared an autonomous conservative law.

I also checked that the native harmonic field referred to in RBE is
the SAME natural-law future value from NLA/NGB. For classical Bellman
approximants its existing native drift/work is additionally retained;
the limiting envelope is not newly declared classical.

## 4. Common-channel Brier remainder and source calibration

BCP5 is the exact degree-one concavity remainder
grad Psi(p).p'-Psi(p')=p'(u'-u)^2. Using this before integration
produces the positive incoming source BCP6 for arbitrary common
forward jump rates. The outgoing homogeneity cancellation and the
integrated BCP7 signs are correct. Expanding the two distinct colored
rates gives the signed -2c Delta u in BCP9, so no color covariance
has disappeared from the residual row.

The proposed balanced source has mass 2 beta R and its original-u
loss lies between beta R/2 and beta R. This is a same-output
calculation. The binary symmetric resampling test is exact: for
each parent Er_i=2R and Er_i^2=R, giving 2R^2 after independent
resampling instead of the coupled R(1-2R). Thus retaining or
redrawing the selected reference genuinely changes the source gain.

The common-core Jensen square is represented differently in the
fixed-output kernel/potential ledger and the moving-output ledger.
The warning against subtracting it twice is necessary and correct.

These proofs establish the auxiliary bridge, full-mark work estimates,
and exact pair/source algebra. They do not supply the signed receiver
transport estimate, terminal-ground reaction payment, fidelity of a
new correlated child population, or resolution of the exact target.
