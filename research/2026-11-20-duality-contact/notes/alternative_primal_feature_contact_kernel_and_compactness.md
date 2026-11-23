# PFK35 — Full-primal feature contact kernels and strong moment compactness

20 November 2026. Author: /root/duality_alternative.
Written auxiliary theorem; independent review requested.
The unrestricted target remains open.

Inputs: PND35 ebbf244de082db52f75b9aa725eef4035eb4cd9f,
FNC35 640b3bba2df20341e969bb3a0020dda7ae754bcf,
and their scoped audits 807de855ce5d42420544a536c091c5ca1796c69f
and 38d919692f1d0d8a68affcaa141d7edf9b434c7f.
The construction retains the FULL mean phase, rather than FNC's mean
velocity and spatial normal. This gives spatial as well as velocity
regularity of genuine-contact moments. A source-paid compactness statement
also follows. None of these assertions identifies a kinetic path law or
gives absolute continuity of the contact image.

## PFK1. Scope and common features

Work on a fixed finite time strip, at fixed curvature c>0, and on nested
compact phase sets in the legal classical-source region. Write

    Y=partial_t+v dot grad_x,       q=c qbar,       Yq=0.

Use the literal signed raw field R of SRD/PND, with its full original
receivers and original increment-even row k in [lambda,Lambda]. At every
contact used below the source is the original classical inequality

    |YR-L_k R|<=epsilon.                                  (1)

As in PND, an essential source inequality requires its already-paid
contact-safe classical passage before (1) is used on a singular selection.
We assume the lower log-power tail, the common exterior minorant Rhat<=R,
and the local upper bounds for Gamma_0=conv(q+Rhat) established in PND1.
The constants below may depend on the fixed curvature, compact sets,
time strip and structural parameters, but not on a native stage.

Choose smooth compact phase functions psi_m separating probability
measures on every compact phase set, and positive a_m such that

    sum_m a_m[
      ||psi_m||infty+||grad psi_m||infty
      +||D_v² psi_m||infty+||v dot grad_x psi_m||infty
    ]<=1.                                                (2)

For eta in [-2,2]^N_infinity and fixed 0<delta<=1 set

    F_eta=sum_m a_m eta_m psi_m,       R_eta=R+delta F_eta,
    g_eta=q+Rhat+delta F_eta,          Gamma_eta=conv(g_eta),
    K_eta=Gamma_eta-q.                                    (3)

The minorant Rhat is chosen ONCE for all these eta, equal to R near the
union of their legal contacts. Bounded perturbations first give a uniform
contact compact, after which the cutoff defining Rhat is chosen, exactly
as in FNC1. In particular

    |Gamma_eta-Gamma_0|<=2delta,
    |(Y-L_k)R_eta|<=epsilon+Cdelta.                       (4)

All rows in (4) are the original rows at the original source. The complete
receiving field is R_eta at the actual receiver. No derivative of k occurs.
The full stable correction from delta F_eta is bounded by Cdelta.

On any fixed center compact K0, local convex slope bounds give a uniform
compact set of supporting full phase normals for Gamma_eta. Coercivity
of g_eta against those normals localizes EVERY positive-weight original
contact, independently of its weight, in a single compact K1. Thus the
same legal classical source region works for all eta and all the centers
under consideration.

## PFK2. A full-primal variational formula and generic uniqueness

Put m0=2d. On the declared compact scope, the exact attained representation is

    Gamma_eta(t,z)
      =min_{mu in P(K1), integral a dmu(a)=z}
                      integral g_eta(t,a)dmu(a).          (5)

All optimal measures are supported on genuine contacts of g_eta to a
supporting affine function of Gamma_eta at z. Formula (5) is convex in
the FULL center z and concave jointly in all feature parameters eta.

At any point where the eta_m derivative exists, every optimal measure
satisfies

    partial_eta_m Gamma_eta
                  =delta a_m M_m(t,z,eta),
    M_m(t,z,eta)=integral psi_m(a)dmu(a).                  (6)

This follows by keeping the optimal measure fixed and comparing both
signs of the parameter increment. It uses no differentiation of atoms
or barycentric weights.

Let pi be the product of normalized Lebesgue measures on [-1,1].
Coordinatewise concavity and the bound
|partial_eta_m Gamma_eta|<=delta a_m||psi_m||infty imply coordinate
differentiability almost everywhere. Fubini and a countable intersection
show that, for dt dz dpi-almost every (t,z,eta), every identity (6) holds.
All optimal measures then have identical values on the separating family,
so there is a UNIQUE optimal probability measure mu_(t,z,eta).

Its moment vector is measurable, and the continuous injective moment
embedding of P(K1) has a measurable inverse on its compact image.
Thus the unique measure is a measurable probability kernel on the
full center-feature carrier. Arbitrary values on the null exceptional
set do not enter any subsequent integral.

The measure has at most 2d+1 atoms. Indeed, if its support contained
2d+2 disjoint positive-mass sets, the corresponding vectors
(mu(A_l), integral_(A_l) a dmu) in R^(2d+1) would be linearly dependent.
A small signed perturbation constant on each set would preserve mass
and the entire mean phase. Both signs remain feasible. Linearity and
optimality force both to be optimal, contradicting uniqueness.
The positive-weight phase atoms are affinely independent.

This support count differs deliberately from FNC's d+1: (5) retains
the full mean phase, while FNC imposes only the mean velocity.

## PFK3. Exact original source and full-tail budget on ordinary centers

At each fixed classical stage Gamma_eta is locally Lipschitz in time;
this follows from the compact active representation and the local
classical bounds for R. At a point of time differentiability, hold ANY
active measure in (5) and all its phase points fixed. The feasible
mean-phase constraint is independent of time. The two comparison
directions give

    partial_t Gamma_eta
                   =integral partial_t(q+R_eta)(t,a)dmu(a). (7)

At points of phase differentiability, the common full supporting normal
is p=grad_z Gamma_eta. At every genuine contact a,

    grad_z(q+R_eta)(t,a)=p.                               (8)

Since the average velocity of a is v, (7), (8), and Yq=0 give

    Y Gamma_eta=Y K_eta
              =integral YR_eta(t,a)dmu(a)
              =:S_eta(t,z).                              (9)

Equation (9) is on ordinary dt dz dpi. It is an exact barycentric source
identity. Original PDE values are evaluated at the actual atoms a,
never at the mean z unless that mean is itself a genuine contact.

At each genuine contact a, let

    P_eta(a)=(1/2)integral(delta_w² K_eta(a))_+ k_a(w)nu(dw),
    N_eta(a)=(1/2)integral(delta_w² K_eta(a))_- k_a(w)nu(dw),
    D_eta(a)=integral[R_eta-K_eta](a+(0,w))k_a(w)nu(dw).

Here nu(dw)=|w|^(-d-sigma)dw and all marks are included. Then

    YR_eta(a)=P_eta(a)-N_eta(a)+D_eta(a)+s_eta(a),
    |s_eta(a)|<=epsilon+Cdelta.                           (10)

The SRD lower tail and the uniform contact height/normal bounds give
N_eta(a)<=C_N, including the whole exterior. Consequently

    YK_eta >= integral(P_eta+D_eta)dmu-C_N-epsilon-Cdelta. (11)

For a nonnegative compact smooth center-time test chi,

    integral chi integral(P_eta+D_eta)dmu dt dz
       <=(C_N+epsilon+Cdelta)integral chi
                                      -integral K_eta Ychi
       <=C_chi.                                         (12)

The estimate holds for each eta; it may be integrated against pi.
Local bounds for K_eta supply the last constant. In particular

    integral_suppchi |S_eta| dt dz <=C_chi                (13)

after enlarging the cutoff. No full stable generator has been applied
to Gamma_eta or q. Their quadratic tails would in general diverge.
Only the original full-tail quantities in (10) are used.

For comparison with the unperturbed original receivers, define

    K_corrected=K_eta-delta F_eta.

Then R-K_corrected=R_eta-K_eta>=0 exactly. Replacing K_eta by this
corrected envelope in its stable curvature costs at most Cdelta.
Thus neither the source nor the original receiving correction is omitted.

## PFK4. H1 regularity of every genuine-contact moment in both x and v

Apply the PND saddle lemma with one convex center coordinate z_j and one
concave feature coordinate eta_m. For fixed other coordinates, Gamma_eta
is convex in z_j and concave in eta_m. Its local slopes are uniformly
bounded. Therefore

    partial_z_j partial_eta_m Gamma belongs to L2_loc,
    partial_z_j M_m belongs to L2_loc(dt dz dpi).         (14)

To include the entire [-1,1] range of eta_m, use a compact cutoff supported
inside the allowed [-2,2] range in that one coordinate, keeping all other
coordinates distributed according to pi. This requires no comparison
between two different infinite product measures.

For completeness, for a smooth saddle function u(r,s), u_rr>=0 and
u_ss<=0, a compact cutoff xi satisfies

    integral xi²(u_rs²-u_rr u_ss)
       =-integral(xi²)_s u_r u_rs
        -integral(xi²)_r u_s u_rs
        -integral(xi²)_rs u_r u_s.

The favorable sign of -u_rr u_ss and Young's inequality bound u_rs in
L2 using only the slope bounds. Compact convolution preserves both
convexities, so weak L2 compactness gives the distributional statement.
This is PND's argument, now applied to z_j and eta_m.

Thus (14) holds for ALL 2d center coordinates, including the spatial
coordinates. The estimate concerns moments of the GENUINE contact kernel,
not merely its center or a chosen ordering of atoms. Constants may
depend on m, delta, c and the local margins.

## PFK5. Strong joint compactness across classical/native stages

Consider a sequence R_n with the preceding uniform local hypotheses,
epsilon_n bounded, the same fixed c,delta and features, and uniformly
localized genuine contacts in K1. The minorant may depend on n but must
be common to all eta at that stage. The following compactness is on the
joint center-feature carrier; no parameter is preselected.

First, Gamma_(n,eta) is uniformly bounded and locally Lipschitz in z,
and

    |Gamma_(n,eta)-Gamma_(n,eta')|
       <=delta sum_m a_m||psi_m||infty |eta_m-eta'_m|.     (15)

Moreover (11) gives YGamma_n>=-C. The phase slope bound and bounded
velocity on a center compact imply partial_t Gamma_n>=-C there.
At each finite stage time is locally Lipschitz. Bounded endpoint levels
therefore give a uniform local BV-in-time bound for Gamma_n, integrated
over z and eta. This conclusion also follows from (9), (13).

For fixed N replace all coordinates eta_j, j>N, by zero. The error is
uniformly at most

    delta sum_(j>N) a_j||psi_j||infty ->0.                (16)

The resulting functions of finitely many feature coordinates have
uniform time BV and uniform center/feature Lipschitz bounds. Standard
translation compactness on finite product boxes gives an L1-convergent
subsequence. Diagonalize in N and use (16). On every compact center-time
patch one obtains

    Gamma_n -> Gamma strongly in L1(dt dz dpi).           (17)

The limit remains convex in z and coordinatewise concave in eta.
The same argument applies on nested compacts; no global phase estimate
is needed for (17).

Coordinate derivatives in (6) also converge strongly in L1. Here is a
direct one-dimensional justification avoiding any assertion about
derivatives of an L1 limit in general. For concave L-Lipschitz functions
u_n(s), u(s) on [-1,1], on an interior subinterval finite differences
squeeze u_n' and u'. The integrated gap between the upper and lower
difference quotients is at most C L h, because the derivative is
monotone and has variation at most 2L. It follows, after integration in
all other variables, that

    integral |u_n'-u'|
       <=C h^(-1) integral|u_n-u|+C L h                 (18)

on a smaller interval (or with a fixed cutoff). First use (17), then
h->0. The discarded endpoint intervals have contribution bounded by
their length times 2L. Apply this to eta_m with
L=delta a_m||psi_m||infty. Hence, simultaneously for every m after a
diagonal subsequence,

    M_(m,n) -> M_m strongly in L1_loc(dt dz dpi),
                  and in every finite Lq by boundedness. (19)

Weak L2 compactness in (14) identifies spatial and velocity derivatives
of the limit moment. Select a further subsequence for which every
moment converges almost everywhere on the joint carrier. Compactness
of P(K1) and the separating family identify a unique weak limit kernel

    mu_n(t,z,eta) -> mu(t,z,eta) weakly
                         at dt dz dpi-almost every point. (20)

The full mean constraint integral a dmu=z passes to the limit.
Measures with at most 2d+1 atoms form a closed subset of P(K1), so the
limit retains that support bound. This is a kernel compactness theorem,
not a theorem that its image measure has a density.

One may choose an additional fast subsequence so that, for pi-almost
every eta, each moment converges strongly in local L1(dt dz).
This follows from summable joint L1 errors and Fubini. It does NOT say
that every prelimit H1 or source bound is uniformly bounded at one
parameter chosen before the sequence. FNC's parameter-order caveat
remains in force.

## PFK6. Exact feature-response current and its limitation

Differentiating (9) distributionally in eta_m gives the exact response

    Y M_m=(delta a_m)^(-1) partial_eta_m S_eta.            (21)

The right side is a feature derivative of the original barycentric
source. Equation (13) bounds S_eta, not this derivative in total
variation. The identity is nonetheless useful against smooth tests in
eta, and permits time regularization by convolving in that one parameter.

For example, concavity gives a uniform one-coordinate BV bound for
M_m in eta_m. Convolution at width h has L1 error O_m(h), while (21)
and (13) give an L1 time-derivative bound O_m(1+h^(-1)) after also
using the spatial H1 estimate. On compact patches this gives the
time-translation modulus O_m(sqrt(tau)) by choosing h=sqrt(tau),
with the usual slightly larger parameter and time margins.
This alternative proof is not needed for (17)--(20).

Equation (21) is NOT the physical kinetic continuity equation of mu.
Its derivative is in an external feature parameter. Neither a
conditional spatial variance nor a physical phase Jacobian is
controlled by (21).

## PFK7. Atomic-image diagnostic and remaining obligation

Let a_0,...,a_(2d) be the vertices of a nondegenerate phase simplex,
and let lambda_i(z) be its barycentric coordinates. On its interior,

    mu_z=sum_i lambda_i(z) delta_(a_i)

has the full mean phase z, is the unique feasible measure supported on
these affinely independent vertices, and has smooth moments for every
smooth phase feature. Yet the image measure obtained by integrating
mu_z over an open center set is supported on finitely many phase points.
This is the finite-element interpolation / martingale-coupling diagnostic.

Such a kernel can also be the unique active representation of a convex
envelope with a flat simplex face and obstacle contacts only at its
vertices. It shows why generic uniqueness, full mean phase, H1 center
moments and strong kernel compactness alone do not imply image absolute
continuity. It is a geometric diagnostic, not a native classical
solution or a counterexample to the target.

The new supported result is a compact, canonically selected family of
genuine-contact probability kernels with spatial AND velocity H1
moments, an ordinary-center full original source/receiver budget, and
the exact feature-response identity. To obtain native communication,
one still needs a quantitative use of the full source and the positive
curvature/receiving loss that excludes atomic concentration or enforces
overlap of two complementary genuine-contact kernels. Those obligations
are not discharged here.
