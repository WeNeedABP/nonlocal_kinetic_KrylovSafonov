# PCM35 — Plateau covariance controls the genuine moment multipliers

20 November 2026. Author: `/root/original_law`.
**Finite-feature variational lemma and a reflected-target source refinement;
independent audit requested.** The unrestricted target remains open.

Exact inputs: DMT35 v2,
`envelope_dynamic_moment_targets_and_synchronous_residual_current.md`,
`79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`; HNU35,
`envelope_harmonic_native_union_and_uniform_label_contacts.md`,
`c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`; and HCV35 v2,
`root_dynamic_contact_current_hypoelliptic_covariance.md`,
`11c8913cf564cec53292e92808da4afb71811d2d`.
The current index and base-tree paths were checked for a corresponding
finite-feature plateau multiplier argument; none was found in that
limited check. The elementary covariance and convex-dual calculations
are proved below rather than attributed to a new general theorem.

## P1. Exact finite-stage setting

Fix a time, a phase center z in a compact U, and a positive definite
matrix Q=A^T A. Let

    q(a)=(a_0/2)|A a|^2,       a_0>0,
    q^r(z)=a_0|A z|^2/[2(1+a_0 r)],       r>0.

The scalar a_0 is the curvature; a denotes a phase point. Let F>=0,
`0<=ell<=1`, and let `Psi:phase -> R^m` be a FIXED bounded physical
feature vector, `|Psi|<=P`. The native label is a separate component.
For a target `(H,h)` with `H in R^m` and `h in [0,1]`, consider

    V=inf_mu { E_mu(q+F)+|A(y-z)|^2/(2r)
             +(kappa/2)|b-H|^2+(kappa/2)(b_ell-h)^2 },
    y=E_mu a,  b=E_mu Psi,  b_ell=E_mu ell,
    K=V-q^r(z),       kappa>=1.                       (P1)

Assume attainment and the genuine support optimality of DMT. Set

    p=Q(z-y)/r,
    eta=kappa(b-H),       eta_ell=kappa(b_ell-h).

Then at mu-almost every genuine contact,

    q(a)+F(a)+eta.Psi(a)+eta_ell ell(a)-p.a=c,          (P2)

and the left side is at least c at every competitor. This is the
literal original-obstacle equality, not an envelope value at a receiver.

Work on a K-height stop `K<=M`. Put `V_* = M+sup_U q^r`.
Nonnegativity of every term in P1 gives

    E_mu(q+F)<=V_*,
    E_mu|a|^2<=2V_*/[a_0 lambda_min(Q)],
    |p|<=sqrt[2 lambda_max(Q) V_*/r].                  (P3)

These bounds use the same actual optimizing probability. In the native
application every atom must already be inside the finite-stage legal
source box; DMT's finite-kappa radius and the prescribed stage-after-
radius order supply that initial premise. The conclusion below can then
improve that radius uniformly in kappa. It does not retroactively declare
an originally illegal atom legal.

## P2. Exact reweighting inside one plateau

Fix `i in {0,1}` and let `G={ell=i}`. Assume `mu(G)>0`. Define

    b_G=E_mu[Psi | G],
    C_G=integral_G (Psi-b_G) tensor (Psi-b_G) dmu.      (P4)

C_G is UNNORMALIZED by mu(G). Suppose

    C_G>=gamma I_m,       gamma>0.                    (P5)

Multiply the support equality P2 by the vector
`1_G(Psi-b_G)` and integrate. Its mass, constant-level, and label terms
are zero, because ell equals the same endpoint throughout G. The result
is the exact matrix identity

    C_G eta
      =-integral_G (Psi-b_G)[q+F-p.a] dmu.             (P6)

Equivalently this is a first variation under bounded reweightings
`dmu -> [1+1_G t.(Psi-b_G)]dmu` for sufficiently small t. Such
reweightings preserve both total mass and the label moment. No new
physical support point or source row is introduced.

Since `|Psi-b_G|<=2P`, P3 gives

    |eta|<= (2P/gamma)[V_*+|p| sqrt(2V_*/[a_0 lambda_min Q])]
       <= (2P V_*/gamma)
               [1+2 sqrt(lambda_max Q/[a_0 r lambda_min Q])]. (P7)

This is a kappa-independent bound for the PHYSICAL feature multipliers.
Only a first moment of q+F is needed; a pointwise F bound at the active
atoms has not been assumed in P6 or P7.

## P3. The exact native plateau loss in the covariance

In HNU's original legal source region,

    F=S r_0(1-r_0),       S>=s_*/alpha,
    ell=g_0(r_0),

where g_0 equals zero on `[0,1/4]` and one on `[3/4,1]`.
Thus `0<ell<1` requires

    F>=3s_*/(16alpha).                                (P8)

The original source mean satisfies `E_mu F<=K<=M`, so

    mu(ell != i)<=|b_ell-i|+C alpha M.                (P9)

The first term pays the opposite endpoint plateau, and P8 pays the
transition region. P9 is not asserted in an exterior cutoff region
where a synthetic label may equal one half while a cutoff F vanishes.
The active sources are the literal original legal sources of P1.

Let `C_all=Cov_mu(Psi)` and `epsilon=mu(G^c)`. The conditional
variance decomposition gives

    0<=C_all-C_G<=8P^2 epsilon I_m.                   (P10)

Indeed the complement's within-class covariance is at most
`4P^2 epsilon I`, and the between-class covariance is also at most
`4P^2 epsilon I`. Consequently a same-probability covariance lower
bound `C_all>=2gamma I`, together with
`8P^2[|b_ell-i|+C alpha M]<=gamma`, supplies P5.

Neither a covariance bound under another carrier nor the covariance
of the phase MEAN can replace C_all. HCV's actual full-phase covariance
can be used for a specified bounded approximation to phase-linear
features after paying its fourth-moment cutoff error. It does not
automatically bound the covariance of every nonlinear feature family.
For a general fixed family P5 remains an explicit covariance stop or
a separately proved full-support/moment premise.

## P4. Pure endpoint witnesses turn the multiplier bound into all-atom localization

Assume in addition that for each endpoint `j=0,1` there is a probability
nu_j of genuine original points with

    E_(nu_j) a=z,       ell=j nu_j-almost everywhere,
    E_(nu_j)(q+F)<=C_W.                               (P11)

These are exactly the type of bounded-height phase-mean witnesses
supplied by HNU on its declared positive-age center compact. No assertion
about all general feature moments of nu_j is required.

Choose `j=0` if `eta_ell>=0` and `j=1` if `eta_ell<0`. Then
`eta_ell(ell-j)>=0` at every point. Comparing the support minimum
with nu_j gives, for `c_j=c-eta_ell j`,

    c_j<=C_W+P|eta|+|p||z|.                            (P12)

At every support point, therefore,

    q+F+eta_ell(ell-j)
       <=C_W+2P|eta|+|p||z|+|p||a|.                  (P13)

All terms on the left are nonnegative. Completing the quadratic in a,
and using P3 and P7, confines EVERY positive-mass genuine support point
to one fixed ball and gives a fixed upper bound

    |a|<=R_*,       F(a)<=M_*.                        (P14)

The constants depend on `(U,M,r,a_0,Q,P,gamma,C_W)` but not on kappa,
alpha, or the classical stage. The support statement holds up to the
usual mu-null set; for a finite genuine atomic optimizer it applies to
every positive-weight atom. Smoothness/closed support equality permits
the corresponding topological-support formulation where needed.

For sufficiently small alpha, P8 and P14 imply that every active label
is EXACTLY zero or one. The remaining label multiplier is then bounded
as well. If `eta_ell>0`, the target constraint `h>=0` implies
`b_ell>0`, so an active label-one point exists. In P13 with j=0 its
label term is eta_ell, and the right side is uniformly bounded by P14.
If `eta_ell<0`, `h<=1` implies `b_ell<1`, so an active label-zero point
exists; now j=1 and the label term is `|eta_ell|`. Thus

    |eta_ell|<=C_*,                                   (P15)

again independently of kappa. In particular both moment mismatches are
`O(1/kappa)` on this SAME covariance-and-height stop.

This does not contradict DMT's warning about a full growing feature
family: P7 deteriorates with P/gamma, and P5 need not remain uniform as
more tests are added. A fixed finite family has been localized, not an
arbitrary separating Hilbert family at one common physical radius.

## P5. Keeping the dynamic native target inside its endpoint interval

DMT's unreflected native target coordinate has the form

    dH^ell=A_ell dt+integral d_ell(w)[N-lambda_0 nu dt],
    d_ell(w)=E_mu Delta_w ell,       lambda_0=lambda/2. (P16)

Conditionally on existence of the corresponding controlled law and
the same legal chain-rule scope as DMT, reflect this ONE coordinate
on `[0,1]` by its ordinary one-dimensional Skorokhod regulator. Keep
all physical target coordinates and the actual source rows unchanged.

The reflection is favorable for the K source inequality. Its continuous
regulator acts at H^ell=0 or 1. There
`partial_(H^ell)K=-eta_ell`, so an inward regulator increment makes
a nonpositive contribution. At a shared jump, first form the unreflected
target `H^ell+d_ell(w)` and then project it onto `[0,1]`. For EVERY
candidate label mean b in `[0,1]`, Euclidean projection can only reduce
`|b-H^ell|^2`. Therefore

    K(z+(0,w),H_phys+d_phys, projection(H^ell+d_ell))
       <=K(z+(0,w),H_phys+d_phys,H^ell+d_ell).         (P17)

The exact difference is an additional nonnegative receiving debit.
The compensated formula is obtained by keeping the regulator's jump
term together with the jump remainder; it is not legitimate to drop
one while retaining the other. At a positive inner cutoff P17 is an
ordinary finite-jump calculation. The joint Moreau bound and the same
small-mark approximation as DMT give its stated conditional limit.
Thus DMT's upper source/height/birth ledger remains valid, with extra
favorable reflection work. No new kappa-times-label-source cost appears.

The reflected coordinate equation does contain the real regulator;
it must not be silently called the original label moment equation.
For the native limit that regulator disappears in probability. To see
this, write its realized unreflected driver as

    X_t=i+integral_0^t A_ell ds+M_t^ell.

DMT's unchanged drift and quadratic-variation bounds give
`sup_t|X_t-i| ->0` in probability as
`a_label,epsilon,e ->0` with its declared fixed source constants.
On `sup|X-i|<1/4`, the two-sided Skorokhod problem reduces to reflection
at the entrance endpoint alone: the other endpoint cannot be reached.
The regulator's TOTAL VARIATION is then at most `sup|X-i|`.
Consequently its total variation tends to zero in probability. This
argument claims no unproved uniform integrability of the regulator on
the complementary rare event.

The native target therefore stays inside `[0,1]` at every finite stage,
converges to its entrance endpoint in probability, and has no surviving
label-coordinate regulator in the stated native limit. A full physical
current still requires DMT's separate complete-moment passage.

## P6. Precise use and remaining obligation

PCM supplies a concrete way to replace DMT's generic `kappa^(1/4)`
support radius by a kappa-independent radius for a fixed family, on an
honest same-carrier covariance-and-height stop. It pays the physical
dual multipliers by an exact support identity, then uses true native
plateaus and endpoint witnesses to pay the label multiplier and every
actual contact height. The favorable reflected target makes the needed
endpoint interval a legal finite-stage constraint.

What remains is to prove a usable covariance lower bound for the chosen
feature family on the actual prelimit law, or to show that its covariance
stop has negligible loss in a declared complete-current limit. Even then,
the bounds need not survive a growing separating family. This note gives
neither a density of the contact image nor common spatial communication
of the two native colours, and it does not resolve the target theorem.
