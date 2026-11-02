# Independent audit of the common Legendre phase coordinate

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Source: `current_legendre_jacobian_balance.md`, frozen blob
`65780f710ebf5fac0058df8cd5d72cd5d1317bf5`.
Verdict: **NO_GAP_FOUND** in LJB1--11 under the stated smooth,
nondegenerate, globally compared or explicitly buffered hypotheses.

The auditor independently obtained the phase-coordinate identity before
reading the source, then checked the source's additional jump and energy
statements. The reconstruction below uses only the source hypotheses.

## A1. Time, spatial, and center derivatives

For Psi=v-F_v/(2B) and q=T_vF, differentiating q in v gives
q_v=T_vF_v+F_x. Hence T_vPsi=(F_x-q_v)/(2B)=A after
evaluation at v=beta. Along the full transformed field (beta,A), beta
is constant because the corresponding physical v is constant.

The inverse phase-coordinate Jacobian is
rho=det(beta_z)=(2B)^d/det(2BI-F_vv). Pulling a compactly supported
test back to (x,v) gives exactly the derivative
phi_t+beta.grad_x phi+A.grad_z phi. The divergence of (v,0) in the
original (x,v) coordinates is zero. The weak identity and both time
faces therefore prove LJB4 with the displayed signs.

In the scalar case, along that FULL field,

    D'=-(T_vF_vv)=2F_xv-q_vv=2D beta_x-q_vv,
    A_z=(F_xv-q_vv)/D=beta_x-q_vv/D.

These identities reconstruct LJB5. They do not hold with the same
cancellation if the center drift A is omitted.

## A2. Exact jump group and transformed row

The map Xi_w=Psi composed with translation by w composed with beta
is a conjugated translation. Thus Xi_w Xi_u=Xi_(w+u). Its derivative
is D_v(beta+w)D_v(beta)^(-1); taking determinants proves the exact
weighted-volume identity in LJB7. No commutation of these two symmetric
matrices is needed.

The inverse mark change is w=beta(z+zeta)-beta(z), with Jacobian
rho(z+zeta), proving LJB8. Uniform bounds on D give the required
two-sided metric and determinant estimates, hence stable comparability.
The source correctly retains the loss of Euclidean increment evenness.
For a departure-independent physical even row, translation symmetry
does transfer to symmetry in rho dz. A departure-dependent row has
the explicit uncancelled two-point factor displayed in the source.

## A3. Compensation and physical-time sign

Before transformation, the cutoff-compensated jump term subtracts
chi(w) grad_z phi.Psi_v w. The source's transformed jump integral
instead subtracts chi(w) grad_z phi.(Xi_w-z). Their exact difference
is b_chi.grad_z phi with b_chi as in LJB9. Its small-mark integrand
is O(|w|^2); the compact cutoff avoids any first-tail-moment debt.
The deterministic part changes sign with the physical clock, so the
full center drift is epsilon A+b_chi, not epsilon(A+b_chi).

Under the explicitly stated full-compensation hypothesis, b_chi=L_vPsi
=-L_vF_v/(2B), since the even linear velocity generator vanishes.
Backward physical time gives (q_v-F_x-L_vF_v)/(2B), agreeing with
LJB10. The qualification concerning sigma<=1 and the full stable
tail is necessary and is present. No derivative of a measurable row
is used to infer a bound for the remaining commutator expression.

## A4. Actual receiving residual controls squared nonlinear mismatch

Let H=B|v|^2-F(v), so H_vv=D_v>=d0I. Its exact Fenchel gap at
v+w and dual point 2B(z+w) is the source's r(z,w). Since the
minimizer is beta(z+w), strong convexity yields

    r >= (d0/2)|v+w-beta(z+w)|^2.

The d1/(2B) Lipschitz constant of Psi then gives

    |Xi_w-z-w|^2 <= d1^2 r/(2B^2 d0).

The quadratic envelope lies between inf F and sup F, so its
oscillation is at most L. Therefore
R_self=exp(g(z)-g(z+w))(exp(r)-1)>=exp(-L)r. Multiplying the
last two inequalities and integrating against the ACTUAL row proves
LJB11, including its constant.

The resulting square-integrable jump mismatch does not pay the
infinite small-mark mass. In particular it does not bound b_chi by
the invalid Cauchy--Schwarz factor [integral K]^(1/2). The source
also correctly stops short of any arbitrary-Borel-set minorization
deduced from this quadratic mismatch.

## A5. Scope after the new calibration

The identities and LJB11 are sound conditional inputs. The lower bound
d0>0 is a real additional premise. The separately written SMC/DMC
calibrations give smooth actual bounded solutions with a uniformly
paid full residual but no uniform positive lower bound for D. Thus
LJB11 must not be promoted to the unrestricted target by silently
recovering d0 from that residual alone.

The remaining source/history dependence, actual center drift, nonlinear
jump geometry, and buffering are all explicitly retained. The note
claims neither a complete Holder result nor a general additive-center
minorization, consistently with this audit.
