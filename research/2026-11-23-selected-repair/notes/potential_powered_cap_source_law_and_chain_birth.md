# A new powered-cap source law retains its nonlinear chain birth

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **VSL37**.
Status: proved reparametrized source feasibility, fixed-stage actual
selector interface, own-cohort and baseline ledgers, and complete
current allocation. No vanishing bound for its remaining selected
rough-row covariance is asserted.

Version 2 makes the physical background large enough that every inactive
cap constraint is automatic. The exact previous version
`453827b23d1e8a72e61927bdf1b1f02a94dddf02` is preserved at
`../versions/potential_powered_cap_source_law_and_chain_birth_453827b2.md`.
The clarification was requested by `/root/proof_frontier` in its audit.

## 1. A new law, with the original native cap fields retained

Use the original native fields

    u_i=1-f_i/H in [0,1], u_0 u_1=0,

and the fixed-stage source/reference interface of DCC35, exact
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, with audit
`971f57c4998fad5e06cdca9f182b39d5b36fb543`; SLO35, exact
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, with audit
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`; and the actual
bounded-test/positive-mass passage of RFL37, exact
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, audited at
`499dd302c3f638b0bd07a35ee587777856ead0ec`.

The algebraic current sources are GBF37, exact
`5dbd13c471136738fe1439a6da5b4061959399d9`; BRH37, exact
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, audited by this
author at `8b3b55c16a2cf36b6f9eef8397162c37833677eb`; and
RCD37, exact `445f86586419687d3687c5f6a24e4fb1b6f72060`.
These current notes were read in full. This construction changes the
source constraint and therefore the selected physical law. It does
not import old-law optimizer or action estimates into the new law.

Choose a FIXED integer alpha>=2 before H and p, and put

    v_i=u_i^alpha, h_i=1-v_i, c=2alpha,
    m=2/p, k=alpha m=c/p.                               (V1)

The polynomial choice avoids a regularity issue at u_i=0. The fields
v_i and h_i have the same fixed-stage classical regularity and common
exterior plateaux as the original caps. In particular v_0 v_1=0 and
max(h_0,h_1)=1. The original f_i, their native geometric relation,
and their true receiving values are never redefined.

Let A_q=Y+L_q, with the original increment-even full stable row q.
Suppose the original reference row q_ref in [lambda,Lambda] satisfies

    A_(q_ref)u_i >=-epsilon_H+delta J_(u_i),
    J_w=int |delta_z^2 w| nu_sigma(dz)/2,
    epsilon_H=C/H                                      (V2)

at the fixed stage. A stage approximation defect may be included in
epsilon_H and then removed in the existing prescribed order. All
operators, J terms, and chain births below retain every receiving mark.

## 2. Exact chain rule, absolute curvature, and strict reference margin

For a true receiving value u' define

    D_alpha(u',u)=u'^alpha-u^alpha-alpha u^(alpha-1)(u'-u)>=0,
    B_i=int [D_alpha(u_i^+,u_i)+D_alpha(u_i^-,u_i)]
                                                    nu_sigma(dw)/2.

Here B_i is an UNWEIGHTED full stable chain birth; its receiving
values are the actual original u_i. The exact paired identity gives

    delta_w^2 v_i=alpha u_i^(alpha-1)delta_w^2 u_i
                    +D_alpha(u_i^+,u_i)+D_alpha(u_i^-,u_i),
    J_(v_i)<=alpha u_i^(alpha-1)J_(u_i)+B_i.             (V3)

The full transport/jump chain rule and V2 imply

    A_(q_ref)v_i >=-alpha epsilon_H
                   +delta alpha u_i^(alpha-1)J_(u_i)
                   +lambda B_i.                       (V4)

Set the fixed positive constants

    delta_v=min(delta,lambda)/4, rho_v=lambda/4.

Since `2delta_v<=delta` and `2delta_v+2rho_v<=lambda`, V3--V4
give the stronger reference inequality

    A_(q_ref)v_i >=-alpha epsilon_H
                          +2delta_v J_(v_i)+2rho_v B_i. (V5)

The NEW selected row is required to satisfy only

    A_q v_i >=-alpha epsilon_H-eta
                            +delta_v J_(v_i)+rho_v B_i, (V6)

or equivalently

    A_q h_i <=alpha epsilon_H+eta
                            -delta_v J_(h_i)-rho_v B_i. (V7)

Thus the original reference is feasible with strict margin
`eta+delta_v J_(v_i)+rho_v B_i`. This is a true source constraint,
linear in the chosen row. The right side B_i is a fixed function of
the original cap field, not a hidden nonlinear function of the new q.

At u_i=0, alpha>=2 gives zero sending derivative and B_i=L_1 v_i
while J_(v_i)=B_i. The same inequalities remain valid at the plateau;
inactive-color receiving births are included, not excluded by an
active-source convention.

## 3. Fixed-stage actual raw selector

Fix p in (0,1/4], a positive-age observer band, H sufficiently large
for the own-cohort bound below, and a finite symmetric controlled
annulus E. The actual physical row has an ordinary constant stable
background and a bounded increment-even excess on E, as in SLO.
Choose the background explicitly as `a_floor=3lambda/4` and the upper
row box above Lambda. Then
`a_floor>=delta_v+rho_v`, since `delta_v+rho_v<=lambda/2`.
At every inactive source u_i=0 one has J_(v_i)=B_i and
`A_q v_i>=a_floor B_i` for EVERY row in the chosen box. Thus V6 is
automatic there, including all receiving births. Only the unique active
cap has a scalar source constraint; the original one-active-constraint
SLO/knapsack interface has not silently become a two-constraint problem.
At a common plateau both constraints are automatic. This background
still leaves the strict reference row in the interior of the row box.

The original reference may first be replaced by that background outside
E. At a fixed classical stage, the bounded C_v^2 norm controls the
small-mark tail of delta^2 h_i by a constant times r^(2-sigma), while
boundedness controls the large-mark tail by a constant times R^(-sigma).
Include their actual finite-stage error in eta before taking E to all
marks. V5 then gives the same genuine finite-annulus Slater margin as
SLO. The full B_i and J terms are kept on the right of V7; exterior
curvature is not assigned an artificial optimized gain.

For a trial prior mu, the declared objective is the unweighted-base
power sum

    P=K_Gamma mu, a_i=K_Gamma(v_i^m mu),
    N_p(mu)=sum_i int P^(1-p)a_i^p.                     (V8)

Its actual old Euler source test and raw coefficient are

    phi_i=p K_Gamma^*[(a_i/P)^(p-1)],
    phi_*=(1-p)sum_i K_Gamma^*[(a_i/P)^p],
    Psi=phi_*+sum_i v_i^m phi_i,
    Abar(z,w)=E_observer delta_w^2 Psi(z).              (V9)

The observer average, if an RTO observer is used, precedes selection.
The row maximizes THIS full raw coefficient over V7 and its original
box. It does not maximize an already completed Bregman or a posterior
row. Deterministic positive Gaussians are a special case.

Here is an explicit regularization and limit interface. Replace each
slot a_i/P by a_i/P+e, subtract e^p times the base mass, and use e>0
in the current-time lagged SLO construction. All Euler tests are then
bounded at fixed p,e. V7 is independent of e and the trial prior.
The ordinary tight martingale/occupation compactness and linear source
constraints therefore give an actual source-feasible regularized law.

After both entrance cohorts are present, their own v masses have a
uniform positive lower bound by V11 below. Conditional Jensen then
gives, at fixed p,

    int v_i^m dmu_t >= mass_i [E_(cohort i)v_i(t)]^m
                      >=mass_i 2^(-m)>0               (V10)

when alpha epsilon_H T and the entrance defect are small enough.
The stage-time continuity of v_i^m gives the same positive band for
current-time fields evaluated on lagged marginals as the mesh tends
to zero. Constants may depend on fixed p,H and the classical stage.

On this tight positive-mass family, the unfloored convolutions and
their old source backprojections converge locally uniformly as e
decreases to zero. To control global source tails, the passive base
test stays bounded, while the colored source/receiving factors vanish
outside the fixed active support or its E enlargement; local bounds
and tightness handle the remaining base tail. This is the same
bounded-base/local-continuity passage as corrected RFL, not a false
claim that the base test has compact support. Passing the relaxed
occupation maximizers at fixed stage gives an actual raw N_p selector
on V7. Then remove the lag, auxiliary optimization tolerance, and
finite-annulus/stage errors in the SLO order. An equivalent direct
unfloored finite-age construction may use IPJ's positive-band interface.

The optimization interval here starts once both native entrance cohorts
are available. If one enters earlier, use the original feasible
reference before the later entrance; V5 and the own-cohort ledger hold
there as well. This declares the common law on the whole needed
history. No nonexistent pre-entrance colored mass is assumed.

## 4. Own-cohort height, gray, and baseline ledgers on this new law

Let cohort i enter at a native anchor with u_i=1, hence v_i=1 and
h_i=0. Dynkin's formula for V7, first with the actual stopping/cutoff
approximations and then their established finite-stage limit, gives

    E_i h_i(t)
      +E_i int [delta_v J_(v_i)+rho_v B_i]ds
                       <=alpha epsilon_H(t-t_i)+eta(t-t_i). (V11)

An honest nonzero entrance h defect is added to the right side.
Every jump receiver and terminal value is included. Because
`1-u_i<=1-u_i^alpha=h_i`, V11 implies the ORIGINAL height bound

    E_i f_i(t)<=H E_i h_i(t)<=C alpha(t-t_i)+H eta(t-t_i). (V12)

Thus the original native gray bound, phase tightness arguments based
on the ordinary bounded row, and the UPF bad-own-height probability
can be rebuilt on this new law with C alpha in place of C. In
particular an original height threshold theta H has bad probability
at most `C alpha/[theta H]` after the stage defects vanish. This is
a derivation from V11, not an old-law estimate imported unchanged.

The fixed baseline is exactly

    U_c(t)=int (v_0^2+v_1^2)dmu_t=int (u_0^c+u_1^c)dmu_t<=mu_t(1).

For each slot the full square chain rule gives

    A_q(v_i^2)=2v_i A_q v_i+Gamma_q(v_i),
    Gamma_q(v_i)=int q(z,w)[v_i(z+Lw)-v_i(z)]^2nu_sigma(dw).

Hence

    A_q(v_i^2)>=-2(alpha epsilon_H+eta)v_i
                 +2delta_v v_i J_(v_i)+2rho_v v_i B_i
                 +Gamma_q(v_i).                       (V13)

Since v_0+v_1<=1, and the entrance sum of squares equals the entrance
mass, integration of V13 shows that the complete nonnegative birth
on its right has total expectation O(alpha/H)+O(eta), on a fixed
time interval. The negative part of the actual baseline derivative
is bounded by the same forcing, so its total variation has that order
as well. This retains the full Gamma_q energy and all receiver tails.

V11 propagates J_v, not the unweighted original J_u. At u near zero,
the inverse map u=v^(1/alpha) has unbounded derivative. Consequently
no bound on original J_u, Y u, or its old source feasibility is claimed.
Any later use of those quantities requires a new estimate.

## 5. Complete current in the same effective variable

For one unfloored slot set

    R=a_i/P, f=R^(p/2), B=K_Gamma R^(p-1),
    F_p(v,f)=p v^m f^(2-m)+(1-p)f^2.

The exact material coefficient with respect to h_i=1-v_i is

    pi_v=m v_i^(m-1)phi_i=2v_i^(m-1)B>=0.             (V14)

The scalar source forcing remains uniform in p. Holder at the original
output gives

    K(v_i^(m-1)mu)<=P^(1/m)a_i^((m-1)/m),
    int pi_v dmu<=2int P R^(p-1/m)
                    =2int P R^(p/2)<=2mu(1).           (V15)

For the two slots this gives at most 4mu(1). Thus V6 costs at most
`4(alpha epsilon_H+eta)mu(1)` in the full material current.

At every true oriented receiver, RCD's identity applies with Z=v_i.
There is NO extra original u-to-Z map remainder in this identity:
the convex chain birth has instead been placed, once, in V6. With
`v_star=v(B/B_h)^(1/(m-1))`, the exact physical completion is

    A_raw-pi_v(v'-v)
       =S+p B_h D_m(v',v_star),
    S=(1-p)(J_h-J)+(2-p)v^m B[1-(B/B_h)^epsilon],
    J=K(R^p), epsilon=p/(2-p).                         (V16)

The second term in V16 is nonnegative and uses the ACTUAL receiving
v'=u'^alpha. The old source remains v, not a posterior-resampled cap.
The RCD rough-row reassignment is exact:

    int q S dmu=int q B j_h dnu+D_q(h),
    D_q(h)=(1-p)int P[R_h^p-R^p]
                    [qbar_base-qbar_color]dy.          (V17)

The same constant physical floor in q therefore has BRH's positive
full stable Fisher reserve. A finite-current allocation for this new
law consists of:

* its material source `int pi_v A_q v`, bounded below by V6;
* the constant joint floor, including the BRH relaxed reserve;
* the nonnegative excess analytic source `int(q-a_floor)B j_h dnu`;
* the true receiver surplus in V16, with its actual q;
* the signed RCD covariance D_q;
* the literal observer covariance derivative, counted once.

If Z_p=N_p-U_c is used only for analysis, subtract the actual baseline
derivative paid by V13. The row still optimizes N_p; no equality of
N_p and Z_p optimizers is presumed. All signed terms can first be kept
on the common finite annulus until the combined-current limit is
justified. The nonnegative BRH reserve itself has a full-mark meaning.

## 6. Precise remaining question

The new feasible family is nonempty and keeps enough of the original
native height budget for the coarse/fine framework. It also requires
the literal nonlinear birth B_i and supplies it with material weight
pi_v in the current. This is additional structure for a new law, not
an estimate established for the previous selector.

It has not yet been proved that the new source birth and true receiver
surplus pay D_q, or that the remaining selected current is
`o(p^(sigma/2))kappa^sigma` uniformly. Rewriting the source variable
alone does not remove that covariance. For example, a small increase
of both u receivers gives a first-order increase of v, while its
D_alpha birth is only second order; no pointwise first-order payment
may be inferred from convexity alone. The actual raw optimality,
source slack, receiver consistency, and full stable integration still
need to be combined.

The fields v_i and the exponent alpha are fixed in time in this note.
No time-varying p selector, derivative through a changing source
field, or new stopping-time parameter order is asserted. The original
unrestricted regularity target remains open.
