# Independent audit of scalar-cutoff endpoint total variation

Date: 2026-10-30. Reviewer: /root/sharp_current.

CANDIDATE_VERSION: cutoff_scalar_weak_limit_endpoint_tv_obstruction.md,
Git blob d70df412a5bc5bc4e0d5bc7834fce32bae6dfc58.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction by a separate
agent. The reviewer read the complete candidate and recomputed its proposal
coupling, terminal Fourier identity, scaling, and total-variation lower bound.

VERDICT: NO_GAP_FOUND.

SCOPE_CHECKED_AND_NOT_CHECKED: the explicit actual-law construction and its
terminal spatial total-variation obstruction in every d>=1 and
0<sigma<2. This does not establish a spacetime occupation obstruction,
a sharp-field realization, an immutable spatial tag, or target failure.

## 1. Literal coupling and exact characteristics

The additive baseline a0-epsilon rho(w/delta) is everywhere positive and even.
Independent proposals have finite rate 2epsilon rho(w/delta)nu(dw).
Actual acceptance has threshold [1+theta cos(psi)]/2; reference acceptance
has threshold 1/2. Therefore each marginal has its stated multiplier,
and the reference law is genuinely the scalar a0-stable law.

At every proposal, the same uniform variable gives mismatch probability
theta|cos(psi)|/2 <=theta/2. This remains valid AFTER earlier mismatches:
the actual threshold is computed from the actual current state and the
reference threshold remains the constant 1/2. Integrating the proposal
intensity on the terminal burst proves

    E N_dis <=epsilon delta^(-sigma)R_rho H_delta B_theta
             =epsilon B.

The two velocities differ only through discrepant finite proposals. Thus
their difference is a finite sum of jumps of size at most delta, and their
positions differ by the time integral of that difference. This proves both
uniform path-distance estimates. No velocity or initial moment is needed,
because the common initial state and infinite-activity baseline cancel.

On {N_dis=0} the entire paths coincide. For any common bounded measurable
path functional, the expectation difference is at most
2P(N_dis>0)<=2epsilon B. This is a coupling estimate, not a claim of
delta-small path total variation. It applies to the moving Fourier tests
in ETV5 with exactly the same test on both coupled paths.

Evenness eliminates the finite-proposal first-moment correction. The baseline
and accepted rows have zero symmetric-truncation drift and no continuous
velocity covariance.

## 2. Backward phase and the no-first-moment interface

A direct reconstruction makes the localization payment especially transparent.
Set h=T-t and

    H_t=X_t+(T-t)V_t.

Pathwise semimartingale integration by parts gives

    dH_t=(T-t)dV_t,

because dX_t=V_tdt cancels the derivative -V_tdt of (T-t)V_t.
Consequently the exponential exp(i xi e1.H_t) has precisely the velocity
jump symbol with frequency xi(T-t)e1. Multiplying by D_delta(T-t)
cancels the scalar a0 symbol. This proves the displayed backward test
identity without estimating the two uncancelled terms involving |V_t|
separately. It applies also when sigma<=1 and the stable velocity has no
finite first absolute moment.

At fixed delta, the perturbation is supported on a finite annulus and
has finite integrated rate. The remaining Dynkin contribution is bounded
by that rate times the bounded test, so its expectation is legitimate.

## 3. Scaling and the exact first response

The two identities needed in the rescaling are

    xi_delta h delta = h/H_delta,
    xi_delta^sigma H_delta^(1+sigma)=1.

Both hold for H_delta=delta^sigma and xi_delta=delta^(-1-sigma).
Changing variables w=delta z gives the factor delta^(-sigma)J(u).
Changing physical time to u=h/H_delta cancels that factor exactly.

The sign is negative because the even jump symbol is
-integral(1-cos(eta.w))rho nu. The algebra

    cos(psi) exp(i psi) = [1+exp(2i psi)]/2

therefore produces the negative constant response
-(epsilon/2)A_* and the stated oscillatory remainder. This is an exact
actual-law identity; no unbounded formal perturbation series is used.

A_*>0: for every u>0 the integrand 1-cos(u z_1) is positive off a countable
union of hyperplanes. A nonzero smooth rho with mass off z_1=0 cannot be
supported on those hyperplanes. The nonzero smooth theta is positive on
a positive-length subinterval of (0,1).

## 4. Uniform remainder and terminal variation

Under the scalar reference,

    X_t+hV_t = X_0+TV_0+integral_0^t (T-s)dL_s.

The stable characteristic exponent is
a0 c_(d,sigma)(2xi_delta)^sigma
[T^(1+sigma)-h^(1+sigma)]/(1+sigma).
The initial characteristic function has absolute value at most one,
uniformly over ALL initial probability laws. For h<=H_delta<T/2 this
gives b_delta=exp(-c_T xi_delta^sigma)->0.

The path coupling adds at most 2epsilon B to the absolute value of the
actual oscillatory expectation. If epsilon<=1/(8B) and b_delta<=1/4,
the real bracket in the exact response is at least 1/2. Hence

    E_delta cos(xi_delta e1.X_T)
        -E_0 cos(xi_delta e1.X_T) <=-epsilon A_*/4.

This bounded real terminal spatial test proves the stated total-variation
lower bound. The test frequency depends on delta, which is why this is
compatible with the much stronger-looking uniform path-distance convergence.

## 5. Consequence and retained limitation

The construction genuinely excludes a terminal spatial total-variation
conclusion based only on scalar agreement above delta and small-jump
second-moment/path-metric convergence. It does not exclude a uniform
spacetime occupation estimate: the entire nontrivial terminal burst has
length delta^sigma. The candidate explicitly retains this distinction.

The inherited proper-class Hölder statements cited in ETV6 were not
re-audited here; they are not needed for ETV1--5 or its negative implication.
