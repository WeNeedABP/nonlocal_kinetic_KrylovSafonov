# Recent affine correction is coercive, but the literal parent flux survives

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **RPS26**, version 1, frozen for independent audit.
Status: exact same-population source test and quantitative recent affine
corollary. No source sign or target closure is claimed.

This uses RPO26 on the unchanged seeded recent population. The elementary
source primitive is inherited from OPJ/RMP; it is written here to test
the new every-output bound. The additional calculation is a zero-ridge
finite-feature risk which is uniformly coercive on THIS actual recent
prior, and an explicit bound showing that its source correction can
vanish while the old-parent flux remains.

## 1. The raw-X source primitive, with its signs

Fix one original birth fiber S and retain its immutable I. Use exactly
RPO's full natural ordinary mu_c, seeded recent nu_h(c), literal
B_c=Pi mu_c, and one FIXED raw spatial Student observation K_epsilon.
Write

    R_i=(mu_(c,i)^X)*K_epsilon,
    N_i=(nu_(h,c,i)^X)*K_epsilon,
    r_mu=int R_0 R_1/(R_0+R_1),
    r_nu=int N_0 N_1/(N_0+N_1),
    e_h=r_nu-r_mu.

All formulas can then be integrated in S. Let T_mu and T_nu be the
reverse physical transport currents, and let

    S_h=[r_nu-r_mu-J_h]/h,
    J_h=int(R_0+R_1)|u-v|^2,
    u=N_1/(N_0+N_1),  v=R_1/(R_0+R_1).                (RPS1)

Since physical velocity jumps leave raw X and immutable I unchanged,

    -partial_c r_mu=T_mu,
    -partial_c r_nu=T_nu+S_h.

Therefore the EXACT identity is

    BOX:
    S_h=T_mu-partial_c e_h-T_nu.                        (RPS2)

No source has been made into a self-source. RMP's actual mass comparison
gives |e_h|<=C h/epsilon on the fixed strip. RPO's stronger transport
bound, when sigma>1, is

    |T_nu|<=C[h log(1/epsilon)/epsilon^2
                             +epsilon^(b-1)] r_nu       (RPS3)

under its stated scale conditions. A cutoff depending on h instead,
used below, makes T_nu tend to zero at FIXED epsilon as h->0.

Consequently S_h converges in physical-time distributions to T_mu
at fixed epsilon. Correcting the potential by subtracting e_h simply
recovers r_mu. This is the exact OPJ/RMP parent flux, not a newly
discovered obstruction and not an example violating native fidelity.
The refinement of T_nu alone does not change it.

## 2. A small-age cutoff suited to source corrections

For the remainder fix sigma>1/2 and choose the Student tail exponent

    d<r<d+2sigma-1.                                    (RPS4)

Let beta:R^d->R^k be a fixed bounded C_b^2 feature with
eta beta=0 and C_beta=Cov_eta(beta)>0. For example use
beta(v)=v/<v>. Keep a fixed horizon and compact first spatial
birth as in RPO. Let 0<h<e^(-1) and use the actual age cutoff

    a_0=2h log(1/h)<=c_0 epsilon,
    xi=h log(1/h)/epsilon+epsilon^(-r)h^2.               (RPS5)

The direct young-leg Dynkin estimate for
K_epsilon(y-X_a) beta(V_a) uses only the moment of order r+1.
Its collision term has bounded L_Q beta; its transport term costs
epsilon^(-1)|V|. Starting from eta beta=0, its magnitude is at most
C(a/epsilon)K_epsilon(y-x) for a<=c_0 epsilon.
The same estimate for beta tensor beta-C_beta is valid.

For the old ages RPO's exact output floor pays their conditional
mass by C epsilon^(-r)e^(-a_0/h)=C epsilon^(-r)h^2.
Thus, separately for each color and every output,

    |E_i beta|+||E_i(beta tensor beta)-C_beta||<=C xi.     (RPS6)

This is a quantitative specialization of RPO16, using sigma>1/2
to replace its fractional-time estimate by direct Dynkin.

One derivative in y is also legal. Apply the SAME Dynkin formula
to partial_y K_epsilon; its transport term uses D^2 K and its
collision term uses partial_y K. The bounds
|D^jK|<=C_j epsilon^(-j)K for j=1,2, followed by quotient
differentiation, give

    |grad E_i beta|
       +||grad E_i(beta tensor beta)||<=C xi/epsilon.    (RPS7)

The derivative of an old-age numerator costs only one further
epsilon^(-1). No derivative of q, a physical flow, or a conditioned
future path is taken.

In particular, if xi is small, the total conditional covariance
Sigma_beta=Cov(beta|S,Y) is bounded above and below by positive
structural matrices, and its derivative is O(xi/epsilon).

## 3. Zero-ridge affine risk is coercive on this recent prior

Put m=N_0+N_1, l=u(1-u), A=E[beta|S,Y], and

    c=Cov(I,beta|S,Y)=l(E_1 beta-E_0 beta),
    b=Sigma_beta^(-1)c,
    F=u+b dot(beta-A).

The exact zero-ridge affine risk and its correction are

    R_beta=E_(nu_h)(I-F)^2=r_nu-H,
    H=int m c^T Sigma_beta^(-1)c.                       (RPS8)

RPS6--7 and the relative Student score yield

    |A|<=C xi,       |b|<=C xi l,
    |grad A|<=C xi/epsilon,
    |grad b|<=C xi l/epsilon,
    0<=H<=C xi^2 r_nu.                                 (RPS9)

For the gradient of c use
c=l(E_1beta-E_0beta), |grad l|<=C l/epsilon, and RPS7.
The covariance inverse derivative is bounded because its eigenvalues
stay uniformly positive. Therefore

    BOX:
    (1-C xi^2)r_nu<=R_beta<=r_nu.                       (RPS10)

This is an actual prior-dependent coercivity statement. It does not
claim that an arbitrary affine regression has a uniform raw-X risk
floor. There is no zero-ridge limiting current hidden here: the
actual matrix is already uniformly invertible at the declared scales.

For a live bounded native U on this SAME prior, let delta=E|U-I|.
The correction H is a positive quadratic form given by orthogonal
projection onto the centered beta span. Hence H(U-I)<=delta and

    H(U)<=2H(I)+2delta,
    R_beta(U)>= (1-C xi^2)r_X(U)-C delta.                (RPS11)

Here use r_X(I)<=2r_X(U)+2delta. Thus native fidelity also gives a
coercive live risk up to its genuine error. This statement alone
does not transfer every differentiated current.

## 4. The exact affine source and its comparison with the raw source

At the literal incoming B_c, beta is independent of (I,X), with mean
zero and covariance C_beta. The predictor F remains the CURRENT
recent predictor. At an output y its incoming squared error is

    v(1-v)+(v-u+b dot A)^2+b^T C_beta b.

The exact reverse source of R_beta is consequently

    S_beta=h^(-1)[R_beta-r_mu
           -int R{(v-u+b dot A)^2+b^T C_beta b}],        (RPS12)

where R=R_0+R_1. This is a genuine source refit formula, not a
replacement of the parent by nu_h.

Subtract RPS1:

    S_beta-S_h
      =-H/h
        -(1/h)int R[2(v-u)b dot A+(b dot A)^2
                                      +b^T C_beta b].  (RPS13)

The cross term has no automatic sign. For xi small, completing a
square also shows that the affine incoming loss retains a fixed
fraction of J_h and a positive b^T C_beta b term; neither erases
the difference R_beta-r_mu.

For a uniform quantitative comparison use the actual output bounds
already proved in RPO. Both the current ordinary and recent color
densities satisfy

    c M_i epsilon^(r-d)<y>^(-r)
       <=R_i,N_i<=C M_i epsilon^(-d)<y>^(-r).

Thus, colorwise and in total,

    R<=C epsilon^(-r)m.                               (RPS14)

This bound is homogeneous in the original color mass. Using
|v-u|<=1, RPS9 and l^2<=l in RPS13 yields

    BOX:
    |S_beta-S_h|
        <=C xi^2/(h epsilon^r) r_nu.                    (RPS15)

This compares the COMPLETE source currents, including the incoming
prior mismatch. It does not drop the nonnegative refit.

For example let h=epsilon^a with any fixed a>r+2. Then RPS5 is
satisfied for sufficiently small epsilon and

    xi^2/(h epsilon^r)
      <=C[epsilon^(a-r-2)log^2(1/epsilon)
                                  +epsilon^(3a-3r)] ->0. (RPS16)

The exact affine correction is uniformly coercive while its entire
source-current change tends to zero relative to the current risk.
Its negative source terms therefore do not supply a missing
nonvanishing leading damping in this very-young regime.

## 5. Other recent currents remain explicit

For immutable I the full reverse physical collision current of the
zero-ridge affine risk is

    C_beta^phys
       =2E[(I-F)b dot L_Q beta]
                              -E[b^T Gamma_Q(beta)b].   (RPS17)

The second term is favorable. Since L_Qbeta and Gamma_Qbeta are
bounded, conditional color centering and RPS9 give

    |C_beta^phys|<=C(xi+xi^2)r_nu.                     (RPS18)

In the first term, Cov(I,L_Qbeta) is bounded by C l because
L_Qbeta is bounded on each color; the additional b(beta-A)
term costs C|b|^2. No native fresh receiving energy is used.

The reverse transport current is the exact optimizer envelope

    T_beta=2E[(I-F)(V-vbar) dot grad_y F].              (RPS19)

RPS4 gives uniform conditional first velocity moments by RPO12.
Expanding grad F and using RPS9, the bounded beta and these first
moments gives

    |T_beta-T_nu|<=C xi/epsilon r_nu.                  (RPS20)

For example the main difference is
-2 int m Cov(V,beta)b dot grad u; it costs
C xi l^2/epsilon. The other terms contain grad b or b grad A,
and their centered mixed moments cost at most C l+C|b|.
No unavailable second or third conditional velocity moment is
silently used in this bounded-feature estimate.

At sigma>1, choose r+2<d+2sigma. The direct young-leg argument also
gives |E_i V|<=C xi, and hence

    |T_nu|<=C xi/epsilon r_nu.

Together with RPS18--20, all these recent correction currents have
vanishing linear clocks along the schedule RPS16. The literal
parent source is still present.

For live U the pure collision regression estimate from RGR/BCV
may be used with its actual work, and RPS11 gives the needed
coercivity up to fidelity. This note does not assert a uniform
transfer of the whole live transport by ignoring its exact
fidelity and moment costs.

## 6. Exact parent reduction after the affine correction

The immutable affine risk obeys

    -partial_c R_beta=T_beta+C_beta^phys+S_beta.

Since R_beta=r_mu+(e_h-H), the exact corrected source identity is

    BOX:
    S_beta=T_mu-partial_c(e_h-H)
                         -T_beta-C_beta^phys.           (RPS21)

Thus every paid recent term leaves the SAME old ordinary transport.
At fixed epsilon, h->0 gives e_h->0 by RMP, H->0 by RPS9,
and T_beta,C_beta^phys->0 in the sigma>1 setting above.
The source therefore converges in distributions to T_mu.

Along a shrinking epsilon schedule, derivatives of e_h-H are still
actual physical-time derivatives. Small amplitude is not permission
to delete them pointwise. Their endpoint terms or test derivatives
must be included. Likewise an epsilon-dependent risk has its own
observation derivative.

This test is positive where it is positive: the recent zero-ridge
risk is legal and coercive, its literal source comparison is
quantitative, and its full recent currents can be small. It does
not pay the unchanged ordinary-parent flux.

## 7. Provenance and precise remaining obligation

- RPO26 v2, ec9cdb5a1be2e221940719be5f2ab638778a3212:
  every-output actual recent conditioning, original fibers and
  full young/old-age treatment. RPS6--7 are direct first-moment
  and derivative refinements, with their stronger order premise.
- RMP v1, b5a7e59c1b45c1d6a4823c1963eb80493646a8b4:
  exact seeded recent law, mass TV and the same unpaid source.
- OPJ26, 36e00215160bb55da97a55693c30b985670bebc5:
  the old-parent flux/derivative primitive. RPS2 and RPS21 are
  its raw-X and affine specializations, not new source signs.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  inherited full actual product-start path moments.
- BCV/NVR/RGR: actual affine projection and complete harmonic
  collision identities. No arbitrary-prior zero-ridge coercivity
  is imported from them.

The next substantive obligation is an estimate for the actual
ordinary-parent transport T_mu using fixed-future native harmonicity,
or a different exact functional that cancels it while retaining
the true product source. Better recent conditioning alone cannot
be relabelled as such an estimate.
