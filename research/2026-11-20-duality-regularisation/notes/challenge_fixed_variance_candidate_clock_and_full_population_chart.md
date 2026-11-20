# A fixed-variance candidate clock with its complete accepted/rejected population

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FVA34**.
Status: exact finite-stage marked-law representation and two-parameter
population identities; a uniform observed ellipticity lemma is proved
only on early fractions for passive colours. The rejected branch is
never called a uniformly elliptic bridge. No target closure is claimed.

The construction responds to the source-dependent theta/Q profile in
FPC34, exact **d05b22bd34f2d9a132ad34081ee10e68aa004e40**, and the
physical-variance entrance mismatch in FPK34, exact
**f871b3e9fd1011d03dd496fe453e90452a2ca0a8**. PMG34 is the bridge
input, exact **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**. SFC34,
exact **b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**, supplies the
one-time strict-future interpretation, not a multitime conditional law.

This is ordinary Gaussian-mixture thinning with explicitly retained
null events; thinning itself is not claimed as a new construction.
The catalog was searched for fixed-variance/candidate-clock/rejection
entries before writing. The new formulas below concern the complete
auxiliary population and its actual optimal tests.

## A1. Exact original endpoint law, augmented by null events

Write a=sigma/2 in (0,1), and normalize gamma_theta to have covariance
theta I. At each actual incoming history j, fix its entire even row
`k_j(w) in [lambda_0,Lambda_0]`. Choose L>=Lambda_0, and use candidate
variance marks with deterministic intensity

    L nu_a(dtheta)=L c_a theta^(-1-a)dtheta.         (A1)

At a candidate, sample w with density gamma_theta(w) and accept it
with probability k_j(w)/L. A rejection has physical increment zero.
The endpoint channel, INCLUDING rejection, is exactly

    P_(j,theta)(dw)=L^(-1)k_j(w)gamma_theta(w)dw
                  +[1-m_j(theta)/L]delta_0(dw),
    m_j(theta)=P_theta k_j(0).                      (A2)

Thus its physical generator with rate A1 is precisely the original
row k_j(w)|w|^(-d-sigma), with the original even compensation. Rejected
candidates contribute zero to every physical generator and to every
physical height Bregman jump.

The representation can be attached to an existing original endpoint
law: mark each nonzero jump with its Gaussian-mixture conditional
theta, then add predictable null candidates of intensity
`[L-m_j(theta)]nu_a(dtheta)`. The combined theta compensator is the
deterministic one A1. At finite bands the Poisson characterization
gives an exogenous candidate clock relative to the complete past;
the same statement passes through the usual locally finite annuli.
It does not make the accepted endpoints independent of the past.

Alternatively split the original row first as k=lambda_*+k_res,
where 0<lambda_*<lambda_0. The first branch has an independent
common-Gaussian theta clock of rate lambda_* nu_a. The residual has
its own candidate clock of rate (L-lambda_*)nu_a and channel A2 with
k_res and upper candidate constant L-lambda_*. This retains a common
physical Gaussian action and an exact residual candidate observer.
The joint deterministic labelled compensators give independent clocks;
the state-dependent endpoints and acceptance labels are not independent.

## A2. The actual bridge on both branches

Conditioned on acceptance, use the genuine PMG bridge for the endpoint
law k_j gamma_theta/m_j(theta). Set q=theta(1-s), ell=theta s and

    h_(j,q)(xi)=P_q k_j(xi),
    U_(i,j,q)(xi)=P_q(k_j u_(i,j))(xi)/h_(j,q)(xi),
    V_(j,q)(xi)=xi+q grad log h_(j,q)(xi),
    J_(j,q)=D_xi V_(j,q).                           (A3)

Here u_(i,j)(w) is the literal capped receiving height, while
u_(i,j)(0) is its physical pre-value. On rejection the bridge is
constant, its height is u_(i,j)(0), and its quadratic variation is
zero. On acceptance its mean phase is V_(j,q)(xi), the raw density
is gamma_ell h_(j,q)/m_j(theta), and its physical bracket is
J_(j,q)^2 dell. The activation label may be retained in the latent
filtration, but it is NOT separately revealed in the Gaussian output.

All original height accounting remains exact. Conditional arithmetic
entrance and bridge curvature on the accepted branch disintegrate
the original accepted Bregman jump; rejection contributes none.
There is no fictitious source for a zero physical increment.

Fix an actual incoming parent measure mu, base covariance C>0 and
velocity embedding D. The common observer is

    K_q=K_(C+bqDD^T),                               (A4)

where K_C has actual covariance 2C. Its entrance covariance is
C+b theta DD^T, exactly the insertion made by the exogenous candidate
theta clock. This is the clock/mirror match which the transported-Q
physical-variance chart did not have.

## A3. Complete two-parameter populations

Write z_j for the actual forecast base phase of parent j. For
F(u)=u^(-p), p>0, define the COMPLETE populations

    n_i(q,ell,y)=L^(-1)int mu(dj) {
       int gamma_ell(xi) h_(j,q)(xi) F(U_(i,j,q)(xi))
                  K_q(y-z_j-D V_(j,q)(xi))dxi
       +[L-m_j(q+ell)] F(u_(i,j)(0)) K_q(y-z_j) }.
                                                               (A5)

No row-dependent clock is hidden in A5. The same q,ell,theta=q+ell
applies to every parent. With positive cap/floor let

    E(q,ell)=int sqrt(n_0 n_1)dy,
    T_i(q,ell,y)=sqrt(n_0 n_1)/(2n_i).               (A6)

At q=0, A5 is the actual physical candidate postpopulation at base C.
At ell=0, its accepted feature is F(P_q(k_j u_i)(0)/m_j(q)); its
rejected feature is the physical-pre feature, both at the common
centre z_j and mirror C+bqDD^T. This is a real arithmetic entrance,
not the physical-pre feature by definition.

For PASSIVE features c_i(j), constant on the bridge and the physical
candidate, the accepted and rejected features in A5 both equal c_i.
Then the entrance simplifies exactly to

    n_i(q,0)=K_(C+bqDD^T)[c_i mu],                 (A7)

because m_j(q)+L-m_j(q)=L for each parent. This includes immutable
floored colours and requires no acceptance-independent incoming row.

## A4. Envelope cancellation and the retained rejection profile

For any differentiable parameter r=q or ell,

    partial_r E=sum_i int T_i partial_r n_i dy,
    sum_i n_i partial_r T_i=0                     (A8)

pointwise in y. Consequently the derivatives of the CURRENT optimal
tests disappear only after using both accepted and rejected populations
and summing the actual common output. They do not disappear separately
in an accepted-only population or at source-dependent theta_j(Q).

To display every remaining profile, hold these current tests fixed for
the first variation and put

    phi_(i,q)(v)=int T_i(y)K_q(y-z_j-Dv)dy,
    c_(i,q)=F(u_(i,j)(0))phi_(i,q)(0).

At each parent, the contributions to the two derivatives are

    L partial_ell E:
       (1/2)int gamma_ell Delta_xi
          [h_q F(U_i)phi_q(V_q)]dxi
                  -m'_j(theta)c_(i,q),

    L partial_q E:
       int gamma_ell partial_q
          [h_q F(U_i)phi_q(V_q)]dxi
                  -m'_j(theta)c_(i,q)
                  +[L-m_j(theta)]F(u_i(0))b Delta_v phi_q(0).
                                                               (A9)

The displayed expressions are summed over i and integrated against mu.
The q derivative in the accepted term includes the mirror derivative
partial_q phi=b Delta_v phi, but excludes derivatives of T by A8.
The rejection profile derivative -m'_j(theta)c appears in BOTH lines.
It cancels in the actual fixed-theta bridge direction

    d/ds E(theta(1-s),theta s)
                       =theta(partial_ell-partial_q)E. (A10)

The accepted integrand in that difference is exactly

    h_q { F(U_i)[(1/2)J_q^2:D_v^2phi_q-b Delta_v phi_q]
          +F'(U_i)(J_q grad U_i).grad_v phi_q
          +(1/2)F''(U_i)|grad U_i|^2 phi_q },        (A11)

and the rejection contribution is the literal antiheat
`-b[L-m_j(theta)]F(u_i(0))Delta_v phi_q(0)`.
Thus the full matrix tag is activation times J_q^2, the mirror acts on
the entire population, and the exact height current/source is retained.

Multiplying A10 by L nu_a(dtheta), then using theta ds=dell and the
(theta,s)->(q,ell) Jacobian, gives the universal weight
c_a L(q+ell)^(-1-a)dq dell on the directional derivative. That weight
is constant along partial_ell-partial_q. Integrating it by parts gives
the two true endpoint faces, not an additional coercive bulk. In
particular the profile cancellation alone is NOT an entropy estimate.

## A5. Early observed ellipticity for passive colours

Let c_i(j)>=0 be passive bounded features, and write n_i=n_i^acc+n_i^rej
for A5. The accepted PMG current has the uniform Gaussian lower
marginal from PMG10. Its activation probability is at least
lambda_0/L. Thus, for structural c_1,c_2>0, at each incoming parent
its accepted observed kernel dominates

    c_1 K_(C+bqDD^T+(c_2 theta s/2)DD^T)(y-z_j).    (A12)

The rejected kernel is at most K_(C+bqDD^T)(y-z_j). Gaussian covariance
comparison and the determinant lemma give

    K_(C+bqDD^T+(c_2 theta s/2)DD^T)
      >=[1+c_2 theta s/(2bq)]^(-d/2)K_(C+bqDD^T).  (A13)

Fix eta>0 and restrict s<=1-eta. The factor in A13 is bounded below
by `[1+c_2/(2b eta)]^(-d/2)`. Multiplication by the SAME passive c_i(j)
and integration over parents therefore imply

    n_i^acc>=c_(b,eta)n_i^rej,
    n_i^acc/n_i>=c_(b,eta)/(1+c_(b,eta)).           (A14)

Since J_q^2 lies between l^2 I and L_J^2 I, the actual OUTPUT
conditional matrix satisfies

    lambda_obs I <= E[activation J_q^2 | i,y]
                                        <=Lambda_obs I       (A15)

with structural positive constants for fixed b,eta. This is uniform
in a passive label floor; it does not require the passive colours to
have comparable masses. The underlying rejected path still has zero
bracket, so A15 is only a statement after this particular observation.

For arbitrary arithmetic-height features lying in [kappa,1], the same
proof loses a factor kappa in A14. One must retain that loss or first
use a separately paid same-phase transfer such as BVT34. A bounded
common latent multiplier can also be included with its explicit ratio
of upper and lower bounds. No uniform terminal-fraction ellipticity
is inferred as eta decreases to zero.

## A6. Exact gain, and the unresolved signed inequality

This candidate clock removes the source-dependent transported-variance
label and matches the physical-q mirror to its own exogenous entrance.
Its complete-population envelope also removes the spurious optimal-test
profile derivatives in the canonical q,ell chart. It retains the full
physical generator and can retain a genuine common Gaussian branch.

The remaining matrix is activation times J_q^2. Even in a constant-
in-increment row, its observed activation posterior can depend on colour
and output. A15 is not equality of the two posterior matrices and does
not sign their Hellinger matrix cross term. The rejected antiheat, the
terminal fractions, and every source and exit must still be paid in
one exact rectangle. The known unequal-row Gaussian diagnostics remain
relevant; this representation does not disprove them or refute the target.

There is a further established scope constraint. The complete AVS and
TIP sources were read after this chart was written:
`research/2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md`,
exact **5f78f1e140f75db3cb166590e10f0c04935012a6**, and
`row_time_independent_pure_phase_singularity.md`, exact
**b7abc78b0803bb0f6ae612749905890055a0ba1b**. Subject to their explicit
HPS/SSP dependencies, AVS constructs purely singular velocity and full
phase occupation for every order and every strict contrast, while its
spatial marginal is smooth. TIP gives a different autonomous kinetic
phase singularity for sigma>=1. Thus the present exact representation
cannot yield a generic uncoloured phase Lq estimate as the observer
floor is removed. A successful application must use a projected
spatial conclusion or the additional native two-colour/source structure;
neither singular adjoint law refutes the classical TARGET itself.

The pre-addendum version, exact
**1062dbbb264a23a2a075a0ec8653a7b840f31ded**, is preserved in versions.
