# Independent reconstruction of the odd-shell dense-focus law

Date: 2026-10-29. Reviewer: /root.
Candidate: trace_odd_shell_dense_focal_actual_law.md, ODF1--9,
Git blob 26f0baa47e3f371b0808a1996816069b6e59013d.
Verdict: NO_GAP_FOUND within the endpoint-only scope.

Read the full candidate and the full inherited GFD source
../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md,
efcc403996c11ec64ed7254e4ba93ea088fe686f. The reviewer also independently
recognized the dense-G_delta consequence during discussion. This is
reconstruction after that shared observation; the author derived the
actual Fourier sign and common-kernel construction.

## 1. The finite-law series really has one sign

For the source-dependent shell multiplier, the adjoint perturbation is
I_j(cos(phase_j)rho). Thus the shell multiplier ell_j is evaluated at
the OUTPUT Fourier velocity frequency, before the cosine shift. This
order is essential and is correct in ODF3.3--3.6.

The additive kinetic propagator shifts eta to eta+r n and multiplies
by a positive real damping exponential. The initial uniform physical
cell kills every nonzero INTEGER spatial Fourier mode, while the
Gaussian velocity characteristic is positive. All intermediate spatial
frequencies remain integers. Each surviving r-interaction word therefore
has sign (-1)^r and satisfies n=sum zeta_l n_j_l. Odd shell frequencies
force r=n modulo two. There are no omitted complex phase factors:
the cosines have zero extra phase and the initial characteristic is real.

For fixed finite N the perturbations are bounded on finite signed
measures. Their absolute Duhamel series converges with an N-dependent
bound, so termwise sign comparison is legitimate. No uniform absolute
series bound is assumed in ODF. The real initial cell is retained;
only its integer Fourier evaluations are used.

## 2. The single-focus bias has the correct scale and constants

On the cycle immediately before its assigned focus, one interaction
has eta_initial=0. The earlier free propagation therefore contributes
exactly one, rather than a Gaussian penalty. The later damping is
exp[-a0 c_sigma n_j^sigma r^(1+sigma)/(1+sigma)].

With r=(M_j/n_j)u and ell_j(n_j r)=M_j^sigma ell(u), the integral is

    d_j int_0^1 ell(u)
          exp[-a0 c_sigma d_j u^(1+sigma)/(1+sigma)]du,
    d_j=M_j^(1+sigma)/n_j in [1/2,1].

This gives the stated fixed positive c_*. Since every other surviving
odd-output term is negative, the estimate is nonlinear and has no
perturbative remainder. Infinitely many indices assigned to each positive
focus eventually have a complete source cycle after time zero.

## 3. The limit retains one explicit coefficient

For each compact smooth phase test the omitted shells are inside
|w|<2/M_(N+1). Taylor's centered bound gives uniform test-generator
error C||D_v^2 phi|| M_(N+1)^(sigma-2). Finite heads are continuous
in phase and continuous in time off their finite reset sets. Their
uniform limit is continuous off the union of reset times, a countable
set of zero physical-time measure.

The stable upper bound gives cadlag velocity tightness and a beta moment
of its supremum for beta<min(1,sigma). Position paths have tight suprema
and Lipschitz constants, so their continuous-path convergence is retained.
In a Skorokhod representation, phase evaluation converges at almost
every time, and the bounded test-generator integrals pass outside the
countable deterministic reset set. The uniform tail error pays A_N to A.

The original martingale identities and a countable smooth core identify
the explicit limiting generator. Annular jump tests retain its compensator;
the small-jump quadratic remainder tends to zero, excluding a continuous
velocity covariance. Symmetry keeps the symmetric-truncation drift zero.
No state-averaged substitute kernel is inserted.

Continuous position evaluation passes the Fourier inequalities at every
fixed focus simultaneously. The absolutely continuous part of a real
spatial marginal has vanishing Fourier transform at infinity. Its
remaining singular mass is therefore at least c_* at each assigned focus.

## 4. Category and time measure are kept distinct

Each a_j(t)=E cos(n_j X_t) is continuous. Every open union of threshold
sets over j>=K contains every prescribed focus, hence is dense when
those foci are dense. Their intersection is a dense G_delta. At each
point in it a subsequence of Fourier coefficients stays away from zero,
giving singular mass at least c_*/2.

GFD4 applies to two independent copies: their difference is an actual
kinetic process with doubled stable bounds, and its spatial characteristic
is |E exp(inX_t)|^2, a nonnegative number. Its time-integrated power bound
therefore has no hidden cancellation between times. Summability over the
geometric n_j implies a_j(t)->0 for almost every time, so the displayed
G_delta is null.

For the dimension bound, the beta moment of sup|V| gives
|a_j(t)-a_j(s)|<=C(n_j|t-s|)^beta. A threshold point has a fixed-height
neighborhood of radius c/n_j. A maximal separated collection of such
points has at most C n_j^(1-epsilon_F) members by GFD4. Enlarged intervals
cover the threshold set. Summing their s-powers for s>1-epsilon_F and
using the elementary limsup covering criterion gives the claimed
Hausdorff bound, after decreasing epsilon_F below one if needed.
The argument bounds this particular residual set, not every possible
non-AC time of the law.

## 5. Scope retained

This is an actual one-kernel forward endpoint construction at fixed
order and strict contrast. It does not give a singular spatial
occupation, a conserved spatial tag, a common classical nearbinary field,
or failure of a backward Holder estimate. A dense null set of singular
endpoint times is explicitly compatible with its paid time-averaged
Fourier decay. The proposed Fourier uniqueness extension is separate
and is not needed for this audit's verdict.
