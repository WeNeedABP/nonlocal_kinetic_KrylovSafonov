# Independent audit of the pressure chart and resolvent advances

Date: 2026-11-02. Reviewer: `/root`.
Status: NO_GAP_FOUND in the explicit auxiliary scopes below. This is not
an audit of a complete proof of the target, which remains open.

## 1. Frozen inputs

| Note | Git blob reviewed |
| --- | --- |
| `rank_minty_chart_complementarity.md` (MCC) | `1e5e42cd8c2543a28d7f0694b9035fe44f1d80cd` |
| `rank_hinge_entropy_bv_chart.md` (HBC) | `d38193a80c5581bb3b5692dc86c2a05a9973cee0` |
| `rank_pressure_pair_anchor.md` (PPA1--13) | `105fd6c100f9f6b6d0fea77b477544cf5b369a7f` |
| `direct_gamma_resolvent_collision_hierarchy.md` (GRC) | `92222a04704dc070d83d1c82ebc90570c04ba934` |
| `direct_gamma_power_contact_gain.md` (GPC) | `9243a0e5822a7526a92e0066e4a408e6f49c6e51` |

The earlier CPP, WCP, BHS and PWM proofs and audits retain their own
moment, whole-graph, nonatomic-law and actual-process assumptions.
The rank assertions here are scalar auxiliary statements, not the
original all-dimensional PDE theorem.

## 2. MCC: full product vanishing and strong direct inverse gradients

I reconstructed the inverse matrix, ordinary-mass pushforward and both
determinant identities. For direct mollifications of H, CPP gives
pi_e q_e -> 0 in L1 and u_e -> u in L2. The exact identity

    det(I-Dz_e)=(u_e^2+pi_e q_e)/D_e

therefore passes as a measure on a common buffered chart. Together with
beta=u(z)J and J=alpha delta+beta^2 it yields

    (alpha-J)(delta-J)=0.

On J=0 it forces the two extreme coordinate projections, rather than
arbitrary fractional diagonal contractions. The normalized full product
is essential; the earlier harmonic-overlap bound alone would not suffice.

The strengthened MCC6 passage also checks. At almost every base point x,
the local maximal density of the finite BV measure DS is finite.
BV Poincare and telescoping ball averages give

    average_(B_r(x)) |S-S(x)| <= C_x r.

Thus direct convolution displaces S(x) by O_x(e), and the 1-Lipschitz
inverse displaces the corresponding inverse center by O_x(e). Lebesgue
differentiation of u and of the absolutely continuous and singular
parts of Pi,Z then applies at this moving center. On the collapsed
part, weak convergence of bounded entries to the extreme values 0 or 1
is strong in L1; firm nonexpansiveness controls the off-diagonal entry.
This proves strong finite-Lr convergence of these DIRECT inverse
gradients. It is not automatically a statement about a different
nonlinear physical-observation regularization.

## 3. PPA: actual pressure labels and Sobolev entropy primitives

The new proof correctly uses physical Gaussian observation, rather
than importing MCC6. For the conditional velocity law nu_e,

    pi_e q_e=Var(nu_e),
    lambda_e=(pi_e/D_e) (v-v')^2 nu_e tensor nu_e/(2 Var(nu_e)).

The base marginal of lambda_e is at most one. Its label moments are
exactly the Gaussian two-copy overlap integrals paid by PWM, since
dm=rho_e dx and the overlap of two observation kernels is
g_(sqrt(2)e)(X-X'). This identity keeps the actual two velocity labels.
The PWM tail argument gives uniform integrability of the required label
moments, not only a bound on total pressure.

For smooth Lipschitz eta the exact chart derivatives are

    c_a=G_e alpha_e-b_e beta_e-j_e alpha_e,
    c_b=G_e beta_e+b_e J_e+integral L_eta(v,v';0) dlambda_e.

Here |j_e|<=Lip(eta) pi_e, pi_e(1+q_e)<=D_e, and
D_e>=1+a_e^2+Var(nu_e). These pay the first derivative uniformly.
Jensen and the second pressure-label moment pay the second in L2.
Uniform convergence of cumulative entropy values therefore identifies
a W1,2 limit C_eta composed with z. This legitimately removes HBC's
possible singular second derivative under the stronger PWM moments.

The two Jacobians

    Jac(t_e,c_e)=b_e J_e,
    Jac(m_e,c_e)=ell_eta,e-G_e J_e

pass distributionally using uniform potentials and bounded/Sobolev
gradients. In particular no a.e. inverse-matrix value is evaluated on a
singular BV derivative. Comparison with the direct second-derivative
formula gives, on J>0 and c=u(z),

    integral L_eta(v,v';c) dlambda_y = sigma eta(c).

I checked the two separating tests. The interpolant of |v-c| at c is
nonnegative and vanishes exactly away from strictly straddling pairs.
The interpolant of (v-c)^2 is -(v-c)(v'-c). After removing straddling
pairs, its zero integral forces one endpoint to equal c. Smooth
absolute-value approximations and linear-tail quadratic truncations
are justified by the displayed label moments and a countable test
family before choosing the point-dependent c.

The transfer to Pi_ac is also accounted for. Buffered common charts
cover compact base pressure carriers because interior quantiles and
partial momentum are uniformly bounded. At a differentiability point
of H, separate convexity/concavity and uniform H_e convergence identify
every bounded limiting gradient with grad H at that point. The inverse
fiber is consequently a singleton there. The ordinary-mass pushforward
and the Lipschitz area formula discard collapsed fibers for the
absolutely continuous base component. WCP/PWM identifies the remaining
pair measure with the actual transverse-crossing pressure.

The conclusion is ONE graph endpoint on Pi_ac. Both endpoints are not
identified. Pi_s remains outside this conclusion. A diffuse conditional
velocity state on a collapsed pressure fiber is compatible with the
formal full pair entropy commutations, so those identities alone do not
close the singular-pressure obligation.

PPA13's quadratic extension requires the explicitly stronger H10 moment
scope for W1,2; H6 alone is not silently reused. The q_e lambda_e measure
has mass tending to zero by CPP and moments paid by ordinary velocity
moments, so its linear secant term vanishes in L1. The source term
G_2,e alpha_e uses the HBC source passage: q_e dt dm has uniformly
bounded time marginal on compact mass strips, while G_2,e converges in
L1(time;C(mass)) and is uniformly Lipschitz in mass. Thus its collapsed
composition has a well-defined representative for the measure tested.
The positive quadratic source has not yet yielded an entropy
renormalization or a contradiction.

## 4. GRC/GPC: the first Gamma stage is the exact remaining interface

The Gaussian-subordinator proof of the constant kinetic semigroup
estimate is valid. Two separated subordinator increments control the
smallest covariance eigenvalue; their negative moments are finite.
Changing initial velocity translates the scaled endpoint by (-h,h).
The Gaussian second-translation L1 bound therefore gives

    integral |delta_h^2 S_s phi| nu(dh) <= C ||phi||_infinity/s.

Integrating against the Gamma age density pays all j>=2, with
C M r/(j-1). The finite-past cap has the stated favorable sign; it has
not been dropped.

For GPC choose sigma<beta<min(2 sigma,2). Gamma negative moments below
order two pay the beta second-difference bound for every j>=2, and the
beta/2 first-difference bound pays the square term in log Q. At a
contact with structural Q>=b this gives an upper SIGNED log-collision
cost C r A^(sigma/beta). The exact power-convexity remainder

    z^A-1-A(z-1) >= 0

cancels the reference-row term with the correct sign. The actual
receiving residual remains nonnegative. A large fixed A therefore
excludes every winning j>=2. The stage-two shared-data input gives the
uniform denominator including the factor exp((j-2)c), and the high
input excludes j=0. The hierarchy hence forces j=1; it does not exclude
that stage. Its critical age-zero collision layer and the final
initial/lateral contact localization are genuine unpaid obligations.

These proofs retain the same original solution and actual even rows.
None of them alone supplies a scale-uniform oscillation reduction.
