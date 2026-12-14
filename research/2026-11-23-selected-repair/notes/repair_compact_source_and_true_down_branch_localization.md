# Only compact active sources and true down-curvature can carry negative selected excess

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **CSR37**.
Status: proved exact localization of the selected completed excess.
It does not estimate the surviving branch or change the original prior.

## 1. Exact actual-law prerequisites

Use VSL37 version 2,
`potential_powered_cap_source_law_and_chain_birth.md`, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`; SPS37,
`repair_selected_power_row_sign_and_material_slack.md`, exact
`c6d482634d11c24cb5a14405c3d8d46a8c757583`; and its KHG37 input
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`, with audit
`49862a489bc5e4fa561a80753da877da69617e29`. These sources were read
in full. The global joint floor is BRH37,
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, independently audited
at `8b3b55c16a2cf36b6f9eef8397162c37833677eb` and
`b86170073b4fb72033fa2e21451333051ef418ba`.

Fix the actual VSL power objective and its OWN raw selected law at a
legal finite classical/annular/positive-age stage. For definiteness
use the deterministic Gaussian observer of the present native-contact
route. Put `v_i=u_i^alpha`, `h_i=1-v_i`, `m=2/p` and

    P=K mu, A_i=K(v_i^m mu), R_i=A_i/P,
    B_i^obs=K(R_i^(p-1)), pi_i=2v_i^(m-1)B_i^obs>=0,
    Psi=(1-p)sum_i K(R_i^p)+p sum_i v_i^m B_i^obs,
    Araw(z,w)=delta_w^2 Psi(z).                         (C1)

The superscript distinguishes the observed backprojection from the
native chain birth `B_i^chain`. The FULL raw coefficient Araw includes
both passive slots and every actual receiving colored birth, including
birth of a color inactive at the sending point. No such birth is
deleted by the localization below.

Let the physical row be `q=a+r` with fixed `a=3lambda/4` and excess
`0<=r<=Q` on the original finite symmetric controlled annulus E;
outside E it equals a. Use `dm=nu_sigma/2`. All source J and chain
birth terms still contain every physical mark, including outside E.
The fixed native fields have compact active supports and satisfy
`v_0 v_1=0`.

## 2. The actual scalar source and its exact slack

At a source where `v_i>0`, only cap i can have a nonautomatic source
constraint. Set

    d_i=delta_w^2 h_i=2v_i-v_i^+-v_i^-,
    c_i=alpha C_cap/H+eta-Yh_i-a L_1 h_i
                               -delta_v J_(v_i)-rho_v B_i^chain.

The selected excess maximizes the full raw value

    V_i(c_i)=max {int_E r Araw dm:
                            0<=r<=Q, int_E r d_i dm<=c_i}. (C2)

Let its attained raw multiplier be lambda_i>=0 and define

    e_i=Araw-lambda_i d_i,
    s_i=c_i-int_E r_* d_i dm>=0.

The actual KKT rule gives `r_*=Q` on `e_i>0`, `r_*=0` on `e_i<0`,
and `lambda_i s_i=0`. It is a rule for C1's original raw coefficient.
At each such source the exact material/excess identity is

    pi_i s_i+int_E r_*(Araw+pi_i d_i)dm
         =pi_i c_i+V_i(c_i)
         =(pi_i+lambda_i)c_i+Q int_E(e_i)_+dm.        (C3)

The signed `pi_i c_i` is retained. In particular neither a small raw
multiplier nor the inequality `pi_i+lambda_i>=pi_i` discards it.
The actual material source is exactly

    pi_i A_q v_i
       =pi_i[delta_v J_(v_i)+rho_v B_i^chain
                              -alpha C_cap/H-eta]+pi_i s_i. (C4)

Thus C3 includes the favorable actual material slack once, not as an
additional fictitious action or a different feasible row.

## 3. Common plateaux and inactive sending constraints

At `u_i=0`, alpha>=2 gives zero sending derivative of v_i. The
literal full-mark relations are

    J_(v_i)=B_i^chain=L_1 v_i,
    A_q v_i>=a B_i^chain.

VSL's choice `a>=delta_v+rho_v` makes its source inequality automatic
there for EVERY row in the box. The sending price pi_i is zero. If
both v_i vanish, both source constraints are therefore automatic and
the actual excess is an unconstrained maximizer of Araw. Consequently

    r_* Araw>=0                                      (C5)

on that entire common plateau. This includes every phase outside the
two compact native active supports and their zero-feature boundary.
Receiving values can enter either active support; C5 already includes
their full contribution through C1.

## 4. True up-curvature has nonnegative selected completed excess

At the unique active cap i, if d_i>=0 and r_*>0, the raw threshold
gives e_i>=0. Hence

    r_*(Araw+pi_i d_i)
       =r_*[e_i+(pi_i+lambda_i)d_i]>=0.               (C6)

The assertion includes d_i=0 and partially selected threshold marks.
Define the TRUE receiving mean only at active senders by

    S_i(z,w)=(v_i(z+Lw)+v_i(z-Lw))/v_i(z).

Then `d_i=v_i(2-S_i)`, so all negative selected completed excess is
supported in

    {z: v_i(z)>0} intersect {w in E: S_i(z,w)>2}.     (C7)

More explicitly its pointwise negative part equals its restriction
to the union of the two sets C7. This is a statement about the true
receiving field, not an unconstrained relaxed mean such as T_++T_-.
NPP may subsequently compare those means, with its own declared
error, but no such substitution is needed for C7.

## 5. The remaining full current and the untouched global prior

Writing the physical derivative as the completed floor plus the
completed excess and C4 gives the exact current allocation

    N'=Copy_N
       +int mu(dz) int a[Araw+sum_i pi_i d_i]dm
       +sum_i int pi_i[delta_v J_(v_i)+rho_v B_i^chain
                                  -alpha C_cap/H-eta]dmu
       +sum_(active i) int pi_i s_i dmu
       +int mu(dz) int_E r_*[Araw+sum_i pi_i d_i]dm.   (C8)

On common plateaux the sum of sending prices is zero. The last line
has no negative part outside C7, by C5--C6. Every occurrence of
mu, P, A_i, R_i, B_i^obs and Psi remains the ORIGINAL global law and
its original Gaussian output posterior. No conditional restriction,
compact-prior renormalization, or independent physical pair has been
introduced. In particular the constant floor in C8 still has the
global BRH relaxed reserve over all source phases and every mark;
its true receiver surplus and the literal copy have not been spent
by this localization.

As a result, the present deterministic native-contact route does not
need a prior-tail transfer merely to locate its potentially negative
selected excess. ATT37 remains an optional analytic comparison, not
an outstanding prerequisite for C7. Global output and receiving tails
are still present and must be treated by the actual NPP/GCT/full-mark
identities; a compact sending set does not make those tails vanish.

The remaining selected problem is the same-law compact active branch
`S_i>2`, with C3's signed source capacity, C4's true source reserves,
and all current/copy resources in C8. No bound for that branch or
unrestricted regularity theorem is asserted here.
