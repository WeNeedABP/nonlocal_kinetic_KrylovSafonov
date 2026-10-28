# Independent audit of the tolerant-current certificate

CANDIDATE_VERSION: `entropy_approximation_tolerant_current_certificate.md`,
Git blob `3461dc092a43c18a82e0950b93064ca05f48ee93`; source-budget extension
in `entropy_approximation_color_directed_thinning.md`, Git blob
`f6827e3e7a5f898b436d9e010af65258d643cccd` (including the explicit
finite-variation localization clarification requested during this audit).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separate running
agent, reconstructed the full displayed estimates from the written sources.
The complete inherited NBM proof and FMC2's relative-derivative/current
formula were read. This is not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: CDT2.3, TCC1--3 and its exact obstruction scope.
The scalar-defect certificate is checked; no lower bound on the actual
mixed current and no unrestricted-target claim is checked or asserted.

VERDICT: NO_GAP_FOUND within this scope.

## Reconstructed source-budget extension

For a continuous finite-variation original source $B$, set $R=\operatorname{TV}B$
and
$A=R-(1-2I)B+\int(1-2I)L_JF\,dt$.
The sign condition makes $A$ increasing. Then
$dU=dN+dR-dA$, with $U\in[0,1]$. If only $E_QR_T<\infty$ is known,
first stop when $R$ reaches an integer. The stopped martingale is bounded
by the bounded field and bounded stopped finite-variation terms.
The first and square identities give the same uniform bounds as in CDT2;
Fatou and monotone convergence remove the stops and establish the integrable
bracket, hence the required square-integrability. This supplies the routine
localization behind the displayed extension. It does not transfer a
$P$-occupation source bound to $Q$.

## Reconstructed current estimate

The actual tolerant law has $E_QU_t\le\alpha(D+H_0t+L\kappa_\omega t)$.
The retained channel lies inside $\{U>L\alpha\omega(w)/2\}$, giving exactly
the probability bound in TCC1.1. FMC2's prior-uniform second derivatives of
the old posterior yield the envelope
$\beta_h(w)=\min(1,|w|^2h^{-2/\sigma})$ with the hidden value $F(z)$ held
fixed. Thus multiplying that envelope by the actual retained probability
is legitimate even when the coefficient retains the initial tag.

The constant residual baseline has nonpositive current: after conditioning
the old hidden color on its old observation, the utility difference is
$-\int p(o)[m(o+w)-m(o)]^2do$. Only the variable remainder needs the
absolute envelope. Small/large marks outside the annulus give respectively
$Cr^{2-\sigma}h^{-2/\sigma}$ and $CR^{-\sigma}$.

Integration gives
$\int_0^TD_t/L\,dt=(DT+H_0T^2/2)/L+\kappa_\omega T^2/2$ and
$\int_\varepsilon^Hh^{-2/\sigma}dh\le C_\sigma
\varepsilon^{-(2-\sigma)/\sigma}$, proving TCC2.1.
NBM3's risk constant and NBM4's block estimate are linear in the fixed
near-binary constant, so TCC2.2's displayed dependence is valid after the
prescribed $\alpha\to0$ limit. The tolerance, annulus and $L$ must indeed
be fixed before that limit.

## Optimization and scope

With $\beta=\int_\varepsilon^H\beta_hdh$, Cauchy--Schwarz gives

$$
(\int_E\omega\,d\nu)(\int_E\beta/\omega\,d\nu)
\ge(\int_E\sqrt\beta\,d\nu)^2.
$$

On a fixed finite annulus, $\beta>0$ and finite, so
$\omega=c\sqrt\beta$ realizes equality. On the active annulus
$\varepsilon^{1/\sigma}\le|w|\le2\varepsilon^{1/\sigma}$, with
$H\ge2\varepsilon$, one has $\beta\ge c_\sigma\varepsilon$ and
$\nu$-mass $c_{d,\sigma}\varepsilon^{-1}$. This proves
$\kappa_\omega B_\omega\ge c\Delta/\varepsilon$.
Multiplying by the displayed outside factor $\Delta T^2$ produces the
claimed $c\Delta^2T^2/\varepsilon$ lower bound on that **upper-bound term**.

The candidate explicitly fixes $T>0$ and correctly says this is a failure
of the particular scalar first-moment certificate, not a lower bound on
the actual current. Signed cancellation, conditional defect distributions,
different physical-time scalings, or a different argument remain open.
