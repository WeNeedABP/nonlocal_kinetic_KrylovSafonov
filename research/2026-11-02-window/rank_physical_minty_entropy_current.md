# The actual finite Minty entropy current and its exact tangency defect

Date: 2026-11-02. Author: /root/rank_source.
Status: consequences of PPA in its explicit auxiliary moment scope.
They identify the remaining finite-boundary obstruction rather than
asserting a whole-graph contradiction.

## MEC1. The two Minty charts are the same chart

Use PPA's notation y=(a,b), z=(t,m), Q=b-m, A=t-a, and

    Dz=[[alpha,beta],[-beta,delta]],
    J=alpha delta+beta^2,
    sigma=delta-J,
    beta=u(z)J,
    (alpha-J)sigma=0.

The physical convex potential is U(t,x)=E(x-X_t)_+. At a quantile,
U_x=m and U_t=-A. Consequently the rank-saddle chart

    y=(t-A,Q+m)

is precisely the physical convex Minty parameter
(t,x)+grad U(t,x). Its two Lipschitz maps are

    G(y)=(t,b-m),       P(y)=(a-t,m),

with G+P=Id and

    DG=[[alpha,beta],[beta,1-delta]],
    DP=[[1-alpha,-beta],[-beta,delta]].              (MEC1)

Both matrices are positive semidefinite and at most I. Thus the
Hamiltonian in HHE/MTL is Htilde=P_1=a-t; in Galilean frame c it is

    Htilde_c=P_1+cP_2=a-t+c m.

This identifies the inherited physical Minty variables exactly. No
extra change of chart or unproved inverse regularity is being used.

## MEC2. A finite entropy-current lift with its actual source

For a smooth Lipschitz eta with bounded second derivative, let

    c_eta=C_eta circ z,
    g_eta=G_eta circ z,
    ell_eta=integral s_eta(v,v') dlambda_y,
    I_eta=integral L_eta(v,v';0) dlambda_y,

where the cumulative source G_eta and pressure-pair lambda are PPA's.
Define the ordinary chart vector field

    K_eta=(eta(u)J+I_eta, eta(u)uJ+ell_eta).          (MEC2)

The J terms are set to zero on J=0. The first label moment and the
ordinary second moment make K_eta locally integrable. PPA's derivative
identities give the equivalent formula

    K_eta=((c_eta)_b-g_eta beta,
                     -(c_eta)_a+g_eta alpha).       (MEC3)

For the a derivative, in addition to PPA18 use the first formula of
PPA14. Its extra q_e ell_eta,e term is bounded by
Lip(eta) pi_e q_e/D_e, whose chart integral tends to zero by CPP.
The source-times-alpha passage is PPA26. Thus MEC3 is an identity
of integrable densities, including the collapsed region.

Let a_eta(t,m)=E[L eta(V_t)|R_t=m] be the actual conditional source.
Then, distributionally on the chart,

    div K_eta = J a_eta(z).                         (MEC4)

Here the source cofactor calculation is legitimate despite measurable
time dependence. First approximate G_eta in time and mass. For a
smooth approximation, cancellation of mixed derivatives of t gives

    -partial_a(G_eta(z) beta)+partial_b(G_eta(z) alpha)
       =Jac(t,G_eta(z))=J (partial_m G_eta)(z).

The cofactor products converge by PPA26 and the ordinary beta-weighted
source passage. The mass derivatives converge in ordinary rank L1,
and J dy is its pushforward. This proves MEC4 without evaluating a
time derivative of the original measurable source on a collapsed
fiber.

In particular the new Sobolev entropy primitives provide a genuine
locally finite normal current, with the actual source as its boundary.

## MEC3. Physical pushforward and exact Hamiltonian work

Direct algebra using PPA19 gives

    DG K_eta = J eta(u)(1,u),

    K_eta dot grad m = ell_eta,

    K_eta dot grad Htilde = I_eta.                  (MEC5)

For completeness, the identity

    1-alpha=u^2 J+sigma

follows from the determinant identity in MCC/PPA. On J>0 the
regression relation is I_eta+u ell_eta=sigma eta(u). Substitution
in the last left side of MEC5 gives
I_eta[J(1+u^2)+sigma]. If sigma>0 then alpha=J, so the bracket is
one; if sigma=0 then I_eta=ell_eta=0. On J=0 the two possible inverse
matrices are diag(0,1) and diag(1,0), and the same formulas follow
directly. These checks also prove the other two identities in MEC5.

Testing the first identity against a smooth physical gradient shows
that G pushes the vector current K_eta to the actual entropy current

    eta(u(t,m))(1,u(t,m)) dt dm

under (t,m)->(t,Q(t,m)). This is a measure statement and does not
presume that the physical spatial law has a density.

For every fixed Galilean center c, the last two identities combine to

    K_eta dot grad Htilde_c
          =I_eta+c ell_eta
          =integral L_eta(v,v';c) dlambda_y.         (MEC6)

Thus finite boundary has been paid, but tangency is an additional,
explicit condition on the pressure pairs.

## MEC4. All hinge centers give compatible nonnegative defects

For the sharp hinge eta_c(v)=(c-v)_+, the interpolant in MEC6 is

    L_(eta_c)(v,v';c)
      = (c-v)(v'-c)/(v'-v)   if v<c<v',
      = (c-v')(v-c)/(v-v')   if v'<c<v,
      = 0                    otherwise.             (MEC7)

The diagonal value is zero. Hence its integral D_c against lambda is
nonnegative and vanishes exactly when the pair law gives no mass to
velocities strictly straddling c. All centers are compatible with a
nontrivial pair law: a single pair v<v' gives a positive defect for
every c in (v,v') and zero outside that interval. Positivity for all
centers therefore does not force tangency.

The current and work identity for a sharp hinge follow by smooth
convex approximation. For an actual finite-bracket source one has

    integral_R L eta_c(v) dc
             =(1/2) integral w^2 k(v,w)dw.          (MEC8)

Indeed each individual jump contributes a nonnegative triangular
remainder of c-integral w^2/2. Tonelli implies finite integrated hinge
source for almost every center on compact spacetime strips. For
those centers the source approximations converge in L1 after taking
a suitable subsequence, and their cumulative sources in
L1(time; Cmass). The PPA26 source payment then gives MEC4 for the
sharp hinge as well, at W1,1 rather than an asserted uniform W1,2
source bound. The current itself passes by its label-moment bounds.

The integrated hidden work has the exact formula

    integral_R D_c(y) dc
               =(1/6) integral |v-v'|^2 dlambda_y. (MEC9)

This follows by integrating a b/(a+b) over an interval of length
|v-v'|. PPA's second pressure-label moment pays the right side.
It is a pressure-pair moment, not the actual quadratic source in
MEC8; no identity equating or annihilating the two is claimed.

## MEC5. Exact comparison with the inherited tangential-lift gate

Under HHE's additional whole spatial-occupation absolute continuity,
the ordinary rank derivative q is positive at almost every ordinary
rank point. WCP/FDC and PPA then put the pressure lift on the collapsed
set with Dz=diag(0,1); on that set DG=0, DP=I and J=0.

On the ordinary physical region the hinge current is exactly the
canonical binary tangential current of MTL. On the collapsed pressure
region, however, MEC2 gives

    K_(eta_c)=(I_(eta_c),ell_(eta_c)),
    K_(eta_c) dot grad Htilde_c=D_c.

It is a finite extension invisible to the physical pushforward but
generally transverse to the Hamiltonian level. MTL permits nonbinary
real multiplicity on the exceptional set, yet it still requires
tangency there. MEC4 alone therefore does not fulfill MTL's premise.
The obstruction is now the explicit nonnegative quantity MEC7,
rather than an unpaid finite-boundary or arbitrary singular entropy
variation term.

The inherited free smooth/Cantor calibration has zero jump source
and can have straddling pressure pairs. It already prevents discarding
MEC7 solely from the ordinary graph or the chart geometry. The
deterministic-time Cantor split prevents discarding it from actual
martingale compatibility alone. A successful next step must use the
absolutely continuous, diffuse velocity source, or prove a
source-sensitive cancellation of this particular work.

## MEC6. A conditional positive phase-current transformation

There is a further algebraic observation, recorded with its scope.
If the additional unweighted crossing integrability

    integral |v-v'|^(-1) dlambda < infinity          (MEC10)

holds locally, the entropy family defines a finite signed phase
current with zero velocity component. Its pressure contribution per
pair v!=v' is

    ((v' delta_v-v delta_v')/(v'-v),
                         (-delta_v+delta_v')/(v'-v)). (MEC11)

The ordinary contribution is J delta_u(1,u). This finite measure
assertion is available only where an appropriate unweighted crossing
bound is supplied; WCP/PWM alone do not supply MEC10.

For each velocity label r make the Galilean chart change

    F_r(y)=y+r(m,-t).

Its y derivative is

    DF_r=[[1-r beta,r delta],[-r alpha,1-r beta]].

Pushing the vector current at fixed r through this map transforms its
first component to the pushforward of the positive measure

    J delta_u + integral (delta_v+delta_v') dlambda, (MEC12)

and its second component to the pressure secant measure in MEC11.
To check MEC12, use the two identities
K dot grad m=ell and DG K's first component=J delta_u, in their
measure-valued versions. The first transformed component is I+r ell
plus J delta_u; at each endpoint r=v or v' its pair coefficient is
one. The ordinary second component cancels because r=u there.

This positivity might be useful for a source-sensitive current
argument. It is not a proof of a finite phase boundary: the full
infinite-activity velocity generator is generally a distribution in
r, and the source changes the chart coordinates when r jumps.
Nor is it a bounded phase-speed estimate, since the remaining
secant coefficient has size 1/|v-v'|. Both restrictions must be kept
if this observation is used later.

## Supporting arguments

- This window: PPA, CPP, MCC, WCP, PWM, HBC and WSC.
- `../2026-10-28-continuation/minty_boundary_nonbinary_tangential_lift.md`
  (MTL), blob `3387f1a9a961dd7a7c760ee45ebc1677348a8b9c`.
- `../2026-10-28-continuation/source_hinge_hamiltonian_entropy_gap.md`
  (HHE), blob `1de4c8f8647a7b8537e221f062b397c4116d004d`.
- The full-Airy weak-Sard countertest is
  `../2026-10-28-continuation/entropy_compatibility_dual_weak_sard_countertest.md`,
  blob `e810b741b1c82de684fdd9c3f306c914c06f399e`.
