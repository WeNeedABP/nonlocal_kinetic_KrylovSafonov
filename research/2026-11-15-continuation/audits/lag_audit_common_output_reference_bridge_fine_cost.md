# Independent audit of the common-output bridge fine cost

Date: 2026-11-15 UTC. Auditor: /root/lag_flux.

CANDIDATE_VERSION: COF v1,
`../notes/common_output_reference_bridge_has_an_unavoidable_logarithmic_fine_cost.md`,
Git blob `5532ff28a3cc34892bb816c4f4af2ebf6cfdeb43`.

DEPENDENCY_VERSION: KCO v2,
`../notes/lag_critical_reference_kernel_has_a_conservative_convolution_flow.md`,
Git blob `7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of COF's
bridge identities, conditional-risk sign, complete common-component
lower bound, and kinetic fine-scale integration. The auditor authored
KCO's convolution proof; this is not a separate independent proof of
that input. Root proposed the common-output adaptation and wrote COF.
Written mathematical review only, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: COF1--14 and their stated compact-color-
mass conditional scope. No assertion that every weighted native
population meets that premise, no velocity-bridge reaction payment,
and no target-admissible PDE counterexample were checked as proved.

VERDICT: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**

## Bridge and observed-coordinate check

Symmetry of Q_(a,b), K_b=Q_(a,b)*K_a, and positive Fubini give
K_a*h_a=K_(b_*)*h_*=Z_*. Thus Xi_a is a probability kernel. The
identity h_a=Q_(a,b)*h_b proves that H_(a,b) is a probability kernel
at every observed F, and direct multiplication of its numerator by
Xi_a gives Xi_b after integrating the intermediate F. The transition
depends only on the observed output, in contrast to a hidden-W bridge.

For the coupled finite-measure experiment, I -> F_a -> F_b is a
genuine Markov chain. Conditional projection gives
E[I|F_b]=E[u_a(F_a)|F_b]. Expanding the two squared errors and using
orthogonality proves COF4 with exactly the stated NONNEGATIVE sign.
No normalization by total mass is needed. The finite identity is
sufficient to fix the sign even when an instantaneous generator
formula is not separately used. COF5 correctly retains both parts
of KCO's conservative generator.

## Most fragile lower bound reconstructed

For the positive soft-exponential h_*, the paired small stable
action is bounded below by -C h_* using its bounded relative first
two derivatives. The large action is bounded below by its finite
outgoing rate times -h_*. Therefore L_0h_*>=-C h_* globally.

The positive semigroup implication P_t h_*>=e^(-Ct)h_* follows by
differentiating e^(Ct)P_t h_*. Evaluating this at the FULL random
stable time from KCO, without discarding any Poisson or stable
receiver, gives

    Q_(a,b_*)h_*>=h_* E_1(Cb_*)/E_1(Ca).

All factors and the direction of this inequality agree with COF7.
On compact parent and output sets, K_a>=K_(b_*) supplies a uniform
positive minimum directly. The finite maximum of Z_* and positive
minimum of h_* then yield COF8. Thus no unproved asymptotic for the
Q density, uniform high moment, or hidden-state transfer is used.

The Brier density xy/(x+y) is coordinatewise increasing on the
nonnegative quadrant. Substitution of the two complete colored
lower densities gives COF9, including its homogeneous factor
m_0m_1/(m_0+m_1). If m_0,m_1>=m_*, that factor is at least m_*/2;
additional mass and unbounded tails cannot reduce the lower bound.

## Kinetic scaling, fine integral, and scope

Stable scaling gives tau^(-d)K_a((F-S)/tau)=K_(a tau^sigma)(F-S)
with the same stable normalization constant. Hence a_vel=A tau
becomes eta=A tau^(sigma+1). Taking delta small enough ensures
eta<=b_* throughout the fine range. The bound
E_1(C eta)<=C_0+(sigma+1)log(1/tau) follows by splitting its
defining integral at one, as written.

Under the explicitly assumed SAME-population compact color masses,
COF13 follows immediately. Positive Fubini and T=t+tau, whose
Jacobian is one, give the exact logarithmic integral in COF14.
The assumption that J+tau stays inside the allowed horizon strip is
retained. There is no selection of favorable physical times or
substitution of a frozen prior for an asserted actual-law premise.

The frozen two-point example is valid as a complete calibration of
this observation family. It is correctly not promoted to a classical
kinetic PDE counterexample. The constant fine moment of KCO's
different velocity bridge does not transfer to the common-F bridge;
COF states this distinction correctly. No correction is requested.

## Remaining mathematical obligation

The positive convolution construction is preserved, while the
particular common-output alternative has a critical fine cost under
its stated mass premise. The native velocity-bridge dilation and
coevolving-terminal force remain a separate signed-current problem.
This audit establishes neither the target estimate nor its negation.
