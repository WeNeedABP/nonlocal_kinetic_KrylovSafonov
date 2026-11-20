# CGM35 — Covariance constraints with uniformly bounded native multipliers

20 November 2026. Author: `/root`.
**Version 2. Auxiliary finite-mark regularisation; independent audit requested.**
The unrestricted target remains open. This construction forces a full-phase
covariance floor and localizes EVERY active atom without a growing family of
large physical-feature multipliers. It does not establish a complete physical
current or conditional velocity covariance at each spatial point.

Exact inputs: HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`;
SCR35 v2 `0c6c2769d3110a56bbf0b83ef4a869b6320e3755`;
RTM35 v4 `5969621aa0537aa79c0c861e09593b4d25d8e413`;
PCM35 `d3cee0810869715bb79909b7dcfa985fc45a591b`.
The current source index, available notes and complete-tree covariance /
constraint filenames were checked for this particular LMI construction.
This is a limited duplicate check, not a claim of external novelty.

## C1. The transported matrix constraint and native witnesses

Write n=2d, B(x,v)=(v,0), and A_t=A_0 exp(-tB), with A_0 invertible.
For a source point a and center z put

    u=A_t(a-z),     e(u)=(1,u),     J(u)=e(u)e(u)^T,
    T(C)=diag(0,C),                          C>=0.       (C1)

For a probability mu, Q=E_mu J and m=E_mu u. The Schur complement gives

    Q-T(C)>=0  iff  Cov_mu(u)>=C.                       (C2)

Thus this is a LINEAR matrix inequality in the probability, although
covariance itself contains its mean. Its upper left entry is one.

Fix a compact positive-age time band and buffered center compact on which
HNU's BOTH pure endpoint phase-mean witnesses are available. For every
center in a sufficiently enlarged compact, they have mean that center,
label exactly j in {0,1}, and uniformly bounded original F and support.
Here F>=0 and 0<=ell<=1 are the literal harmonic-union height and its
plateau label, on the required legal classical source region.

Let C range over a fixed bounded positive-semidefinite set. These HNU
witnesses imply the following stronger finite witness family. For each
j, each center z, and every mean r in a fixed small ball in transported
coordinates, there is a probability nu_(j,r) with

    E_nu u=r,       ell=j nu-almost everywhere,
    E_nu J-T(C)>=delta I_(n+1),
    E_nu(F+q)<=C_W,                                     (C3)

where delta>0 and C_W are uniform in the native failure parameter, the
classical index after its required source radius, and all penalty parameters.
The cost is the transported quartic

    q(t,a-z)=a_0[(1+|u|^2)^2-1],          a_0>0.          (C4)

To verify C3, mix equally the endpoint mean witnesses centered at the
physical points corresponding to transported means r+L e_k and r-L e_k,
1<=k<=n. Their mean is r. Total covariance is at least the covariance
of these means, namely L^2 I/n. Choose L so this exceeds C by a fixed
margin. The block matrix in C2 then has a fixed positive lower eigenvalue
for r in its bounded ball. HNU bounds all witness atoms on this enlarged
center compact, hence their quartic cost. Nothing about arbitrary nonlinear
feature covariances is inferred from this argument.

All finite-stage fields are taken globally bounded continuous after a
nonnegative receiving cutoff, classical on the declared source region.
Original Borel receivers are restored with the genuine HNU tail error.
The uniform all-atom estimate below determines one source radius BEFORE
any large penalty is sent to infinity.

## C2. Soft matrix and mean constraints, with a small separating term

Choose a fixed bounded smooth separating Hilbert feature map Psi, with
uniformly summable first/second velocity and material derivative tails as
in SCR. Its norm is at most P, and its full finite-mark generators are
bounded. It is used only as a SMALL uniqueness term, not as a growing
moment constraint. Fix 0<theta<=1, rho>=1, kappa>=1 and h in [0,1].
Define

    V(t,z,C,h)=inf_mu { E_mu(F+q)
          +(rho/2)|m|^2
          +(rho/2)||(T(C)-Q)_+||_F^2
          +(kappa/2)(b-h)^2
          +(theta/2)||b_Psi||^2 },
    b=E_mu ell,             b_Psi=E_mu Psi.              (C5)

The positive part is the spectral positive part of a symmetric matrix;
its squared Frobenius norm divided by two is a convex C1 function.
All terms in C5 are nonnegative. Quartic coercivity gives attainment,
second-moment uniform integrability, and compactness of minimizing
sequences. The objective is convex in mu. Strict convexity of the last
term makes b_Psi the same for all minimizers, and separation by Psi then
makes the entire probability UNIQUE. Denote it by mu_(t,z,C,h).

Set

    p=rho m,
    M=rho(T(C)-Q)_+ >=0,
    eta=kappa(b-h),        xi=theta b_Psi.               (C6)

The first variation is the genuine global effective obstacle

    F(a)+q(a-z)+p.u+eta ell(a)+<xi,Psi(a)>-M:J(u)>=c,    (C7)

with equality mu-almost everywhere. The matrix identity

    M:(Q-T(C))=-||M||_F^2/rho                           (C8)

is exact; it replaces hard-constraint complementarity. All receiving
values in C7 are original declared values, not envelope values.

The mixture (1-h)nu_(0,0)+h nu_(1,0) has m=0, satisfies the hard LMI,
and has b=h. Hence

    0<=V<=C_W+theta P^2/2.                             (C9)

No height stopping threshold is needed for this pointwise bound while
the center and covariance target stay in the declared compact range.

## C3. Slater bounds every large multiplier

Choose j=0 when eta>=0 and j=1 when eta<0. Since 0<=b<=1,
eta(b-j)>=0. Compare C7 with nu_(j,r). Using C8 gives

    E_mu(F+q)+p.m+eta(b-j)
       +M:(Q_nu-T(C))+||M||_F^2/rho
       +<xi,b_Psi-b_(Psi,nu)>
                          <=C_W+p.r.                  (C10)

The xi term has absolute value at most 2theta P^2. Taking r=0 yields

    delta tr M +rho|m|^2+||M||_F^2/rho
                    <=C_W+2theta P^2.                (C11)

Taking r=-r_* p/|p| from the witness ball when p!=0 yields

    r_*|p|+delta tr M<=C_W+2theta P^2.                  (C12)

Thus p and M are bounded independently of rho, kappa, theta<=1 and
the sufficiently small native failure parameter. Unlike a general
physical-feature multiplier bound, this uses only the mean witnesses
and a positive matrix multiplier. No degree-doubling premise occurs.

The effective contact equality and the r=0 comparison also give

    F+q+eta(ell-j)
       <=C_W+C[1+|u|+|u|^2]+C theta P^2               (C13)

at EVERY positive-mass contact. Here the right side uses the already
bounded p and M. The left side is nonnegative. The quartic q dominates
the entire quadratic/linear multiplier block, so C13 gives

    |u|<=R_*,                F(a)<=M_*                 (C14)

for every support point, with constants independent of all large penalties.
Coercivity of q alone would not suffice if another multiplier could cancel
its highest growth; C4 and C12 expressly prevent that error.

The native transition region 0<ell<1 has F>=c_*/alpha. Choose alpha
small enough AFTER the constants in C14. Then every active label is
EXACTLY zero or one. If eta>0, h>=0 implies b>0, so a label-one contact
exists. Apply C13 at it. If eta<0, h<=1 implies b<1, so use a label-zero
contact. This proves

    |eta|<=C_*,       |b-h|<=C_*/kappa,     |m|<=C_*/rho. (C15)

This applies to every genuine support point, not merely to a weighted
average or to atoms above an arbitrary weight threshold. The support
radius is now fixed before the classical source box is chosen. The
native cutoff is literal throughout that entire box; a synthetic exterior
label is not used to infer the binary conclusion.

## C4. The forced covariance and its physical kinetic scale

C6 and C12 imply Q-T(C)>=-C_*/rho I. Since m and all second moments
are bounded, the block Schur complement gives

    Cov_mu(u)>=C-C_1/rho I.                            (C16)

Indeed add d I to the block matrix, d=C_*/rho, and use its upper-left
entry 1+d. The resulting correction is at most d(1+|m|^2)I.

Fix a mark radius R>0 and put

    Q_R=integral_(|w|<R) (0,w)(0,w)^T nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

Let lambda_0=lambda/2, and choose 0<beta<lambda-lambda_0. Prescribe the
transported target

    C_t'=beta A_t Q_R A_t^T,          C_0=0.            (C17)

In physical coordinates the target covariance is

    A_t^(-1) C_t A_t^(-T)
       =beta integral_0^t exp((t-s)B) Q_R exp((t-s)B^T)ds,

which is a positive multiple of R^(2-sigma) times the full kinetic
Gramian with blocks t^3 I/3, t^2 I/2 and t I. It is positive definite
for t>0. C16 therefore forces the same covariance floor up to O(1/rho).
Also C15 identifies the phase mean with z up to O(1/rho).

This is a constrained contact probability, not yet an actual kinetic
particle law. A positive full-phase covariance is not a conditional
velocity covariance at each x and does not imply a spatial density.

## C5. The exact finite-mark source algebra

Assume an admissible even original or explicitly compatible row k at each
selected atom satisfies, on the legal source box,

    (D+L_k)F<=A-B_0,       B_0>=0,
    lambda<=k<=Lambda.                                 (C18)

For a construction B_0 is a continuous/lsc nonnegative finite-stage
certificate. The full original far receiver term is

    T_R F(a)=integral_(|w|>=R) F(a+(0,w))k(a,w)nu(dw)>=0.

Consequently

    (D+L_(k,<R))F<=A-B_0-T_R F+C_R F.                  (C19)

Here C_R=Lambda nu(|w|>=R). The tail is retained, not set to zero.
Only the quartic and matrix auxiliary operators are truncated at R.

Use the fixed common center with velocity jump measure
lambda_0 1_(|w|<R)nu, and the kinetic spatial integral. Its small velocity
marks are compensated; symmetry also permits full compensation at this
finite upper cutoff. Let the label target have unreflected drift

    a_ell=E_mu(D+L_(k,<R))ell

and shared jump d_ell(w)=E_mu Delta_w ell, compensating all these marks.
Reflect the target into [0,1], including projection after a jump. The
same actual mu is used in the drift, at the shared mark and in every cost.

At a shared mark translate the WHOLE candidate probability and center
by (0,w). Then u, m, Q, q and the covariance penalty are unchanged.
The candidate label mean changes by d_ell, exactly as the unprojected
label target. Projection of the target into [0,1] can only reduce this
candidate label penalty because its new mean belongs to [0,1]. Put

    d_Psi(w)=E_mu Delta_w Psi.

The change in the small separating penalty is exactly

    <xi,d_Psi(w)>+(theta/2)||d_Psi(w)||^2.

If G_syn is the unprojected candidate cost minus the true post-jump
optimum with the projected target, then

    Delta V=E_mu Delta_w F+<xi,d_Psi>
                +(theta/2)||d_Psi||^2-G_syn,
    G_syn>=0,
    G_syn>=(kappa/2)|b_post-(b+d_ell)|^2.               (C20)

The last inequality follows by strong convexity in the label mean.
Projection's additional benefit is retained in G_syn.

Let S(a,w)>=0 be the receiver gap of C7. Define

    D_res=E_mu integral_(|w|<R) S(a,w)(k(a,w)-lambda_0)nu(dw).

Transported u and J are invariant under simultaneous free transport of
atom and center. The prescribed C drift contributes
beta M:A_t Q_R A_t^T, with M interpreted on its lower n by n block.
The quadratic matrix term in the original receiver gap contributes
minus M:E_mu integral_(|w|<R) A_t(0,w)(A_t(0,w))^T
(k-lambda_0)nu. The mean multiplier has zero paired jump operator.
Thus, at genuine material differentiability states, the exact source of
the UNREFLECTED continuous part together with the ACTUAL projected jumps is

    G_ext V=E_mu(D+L_(k,<R))F+P_q-D_res
                 -lambda_0 integral_(|w|<R)G_syn nu
                 -M:(Q_res-bar -beta A_t Q_R A_t^T)+E_theta, (C21)
    P_q=E_mu L_(k-lambda_0,<R)q,
    Q_res-bar=E_mu integral_(|w|<R)
                   A_t(0,w)(A_t(0,w))^T(k-lambda_0)nu,
    E_theta=<xi,E_mu(D+L_(k,<R))Psi>
                +(theta lambda_0/2)integral||d_Psi||^2nu.

The source for the static separating feature has NOT been canceled by
an invented dynamic target. Its two displayed terms are bounded by
C_R theta using the fixed feature derivative bounds. The matrix reserve
is nonnegative because

    Q_res-bar>= (lambda-lambda_0)A_t Q_R A_t^T.

The actual reflected finite-variation formula additionally contains
`-eta dL_h`, where L_h is the continuous signed inward regulator. Thus
C21 becomes an upper inequality after this favorable term is dropped.
At a continuous reflection event h=0 the label multiplier eta=kappa b
is nonnegative, and grad_h V=-eta makes the inward regulator favorable.
At h=1 the signs reverse with the same favorable conclusion.

The quartic paired increment bound gives
P_q<=C_R(a_0+E_mu q)<=C_R(a_0+V). Combining C19--C21 yields

    G_ext V<=A+C_R(a_0+theta)+C_R V-Cost,
    Cost=E_mu(B_0+T_R F)+D_res
           +lambda_0 integral G_syn nu
           +(lambda-lambda_0-beta)M:A_t Q_R A_t^T.      (C22)

All terms of Cost are nonnegative. In particular, forcing the covariance
strictly below the original residual floor leaves a real matrix reserve.
There is no rho, kappa, or theta^(-1) source price in C22.

## C6. Actual finite-stage realization and legal passage

The small theta term gives one unique active probability on the finite
state space (t,z,C,h); no evolving Hilbert target is needed. On the
buffered legal state set its supports are in the common compact C14.
The fixed-competitor and compactness argument gives continuity of this
optimizer. Spectral positive-part squared penalties are C1 with Lipschitz
gradients; the other finite-stage fields are classical. The two competitor
inequalities therefore give actual continuous first derivatives of V,
including time, and local upper semiconcavity for each fixed rho,kappa,
theta. No joint lower Hessian bound is asserted.

Use SCR's phase-smooth approximately compatible row, retaining its delta
source/label error. The drift and shared label jump coefficient are
continuous. At this native stage all active atoms lie uniformly inside
the two label plateaux: C14 and sufficiently small alpha put their ratio
a fixed distance from the transition thresholds. Compactness and finite-
stage continuity therefore give one positive mark radius r_stage for
which d_ell(w)=0 whenever |w|<r_stage, on the localized state set. Its
value need not be uniform in the native index. Thus label reflection
creates no divergent small-jump projection drift at sigma>=1.

Approximate ONLY the common baseline by annuli A_N contained in |w|<R,
leaving the full truncated-original drift E(D+L_(k,<R))ell unchanged.
Continuous bounded feedback and ordinary interval reflection give an
actual weak solution on each finite annulus, by the Euler compactness
argument of SCR in finite-dimensional state space. Between common marks
V has the ordinary C1 chain rule; at a mark use C20 exactly.

The finite-annulus source is C21 with residual row
k-lambda_0 1_(A_N) on ALL marks |w|<R. It is at least k-lambda_0,
so both the positive receiving gap and the covariance reserve dominate
those in C22. The q bound and the small-feature bound are uniform.
No original inner receiving term is omitted.

The fixed centers converge to their truncated stable law. The bounded
label drifts and quadratic jump bounds give tightness; after the finite
stage's r_stage is reached the label equation has no further small-mark
jump change. Continuous feedback and the same marked Poisson annuli
identify the limiting actual law. Retain the nonnegative costs first on
compact mark/receiver channels and then exhaust them. Use regular buffered
stops, continuous/lsc B_0, and true terminal values, as in RTM v4. Fatou
passes C22. This avoids assuming an exact nonsmooth infinite-activity
chain rule.

The resulting stopped budget is, for a fixed legal time interval,

    E V_tau+E integral_0^tau Cost dt
       <=exp(C_R T)[E V_0+(A+C_R(a_0+theta))T].          (C23)

One may also use the pointwise witness bound C9 on the live region.
True center exits are retained. At fixed upper mark radius R, choose the
witness/source buffers to contain their actual velocity overshoots.
All source atoms fit in ONE penalty-independent classical source box.
The original Borel tail correction has its actual size; the uniformly
bounded eta and small xi prevent a hidden kappa/rho amplification when
it is restored.

This constructs an explicitly compatible row experiment. It does not
realize an arbitrary prescribed discontinuous original row. Its row
selection derivatives need not be uniform in the native index.

## C7. Native label fidelity and the exact remaining limitation

Suppose the full original native certificates are

    |(D+L_k)ell|<=a_nat+eps_nat B_0,
    Gamma_k(ell)<=eps_nat B_0+e_nat.                    (C24)

The omitted label tail obeys

    |L_(k,>=R)ell|<=C_R sqrt(eps_nat B_0+e_nat)

by Cauchy--Schwarz on its finite mark measure. Hence the expected total
variation of the unreflected target drift is at most

    a_nat T+eps_nat Q+C_R sqrt[T(eps_nat Q+e_nat T)],

where Q is C23. The shared martingale has expected supremum squared at
most C(eps_nat Q+e_nat T). Starting from endpoint i, interval reflection
preserves convergence to i as these quantities vanish: on the event
where the unreflected increment stays within a sufficiently small uniform
ball, the opposite boundary is never reached and the one-sided reflection
formula bounds the deviation by twice that increment's oscillation.
Together with C15 this proves b->i uniformly in probability as
kappa->infinity and the native source/energy errors vanish.

At the same time rho->infinity enforces mean=z and Cov_mu>=C_t, with
EVERY atom still in the same compact and carrying the literal endpoint
label. The order is concrete: fix the time/center/mark/covariance parameters
and witness compact; obtain C_W,R_*,M_*; take alpha small enough for the
binary conclusion; choose the classical stage after that SINGLE source
radius; then increase rho,kappa and decrease the compatible-row error.
The small separating theta can remain fixed during this construction;
its genuine source price is C theta, and can be sent to zero subsequently
with any needed relaxed selection retained.

The limiting physical distribution may still reselect. C20 controls its
label mismatch but only a theta-weighted separating-feature gap. It does
NOT identify the full physical current. Nor does whole-phase covariance
rule out a monokinetic graph over a singular spatial base. Thus C23 and
the uniform localization remove a real finite-stage obstruction but do
not by themselves prove common spatial occupation or the target theorem.
