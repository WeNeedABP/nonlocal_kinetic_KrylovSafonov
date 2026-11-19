# Concave capping preserves low true contacts and original strict source reserves

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **CCB31**, version 1.
Status: exact local cap bridge and finite-grid stopping statement.
It asserts no continuity of exit times under weak convergence and
no new same-time overlap.

Inputs are the compatible metric in PJL31, the full original-phase
margin calculation in FGP31 v2,
`alternative_finite_grid_proximal_source_policy.md`, blob
`dbfa2a39fdfbb987562901f7715cd005983aa33a`, and PRM31 v2,
`ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f`. The required source
inequalities are reproduced below; no local RAP theorem is silently
imported into this cap argument.

## 1. A bounded cap preserves the exact low sublevel and its minimizers

Let h>=0 be the original classical field, with its complete receiving
values. Fix M>0. Choose a smooth concave nondecreasing chi_M such that

    chi_M(z)=z for 0<=z<=M,
    0<=chi_M'<=1,
    M<=chi_M(z)<=2M for z>=M,
    chi_M(z)<=z,

and chi_M is constant above 2M. Such a function is obtained by
integrating a smooth nonincreasing derivative which is one below M
and zero above 2M. Write h_cap=chi_M(h).

For the SAME compatible quadratic penalty Q_t, let

    U=inf_(y,v)[h(t,y,v)+Q_t(x,c;y,v)],
    U_cap=inf_(y,v)[h_cap(t,y,v)+Q_t(x,c;y,v)].          (CCB1)

Continuity, nonnegativity and the coercive quadratic penalty ensure
attainment. Then exactly

    U_cap<M iff U<M,
    U_cap=U on that sublevel,
    Argmin(h_cap+Q_t)=Argmin(h+Q_t) there.              (CCB2)

Indeed any capped competitor of total value below M has h<M,
because chi_M(h)>=M when h>=M. The cap is the identity there.
Conversely an original minimizer below M remains unchanged by
capping, and h_cap<=h everywhere. These two observations prove
both value equality and equality of the COMPLETE minimizer sets.
Uniqueness is not required. An eta-minimizing capped candidate
whose total height is below M is likewise an original candidate
of exactly the same height.

## 2. Full receiver concavity preserves a pre-existing strict source

Suppose at an original valid sender phase

    (T+L_k)h<=A-R,    R>=0,
    lambda<=k(t,y,v,w)=k(t,y,v,-w)<=Lambda.             (CCB3)

The tangent inequality for concave chi_M gives for EVERY receiving
increment, without a tail omission,

    chi_M(h')-chi_M(h)<=chi_M'(h)(h'-h).

After pairing and integration,

    (T+L_k)h_cap
           <=chi_M'(h)(T+L_k)h.                        (CCB4)

At a low sender h<M this becomes

                     (T+L_k)h_cap<=A-R.                (CCB5)

Thus the ORIGINAL nonnegative reserve R is preserved unchanged
at the low true contacts in (CCB2). This statement does not replace
R by a curvature integral of the cap.

There is a useful concrete corollary. Before capping, construct the
original FGP smooth margin row q_h from the full increments of h.
Its stated bounds and full source inequality are

    lambda/2<=q_h<=Lambda+lambda/2,
    (T+L_qh)h<=A_epsilon-R-(lambda/4)A_h,
    A_h=int |delta_w^2 h|nu(dw).                        (CCB6)

Apply (CCB4) with THIS row. At h<M,

    (T+L_qh)h_cap<=A_epsilon-R-(lambda/4)A_h.           (CCB7)

The A_h on the right is the FULL UNCAPPED original curvature. It
survives because it was first derived as a strict pointwise source
reserve; decreasing far receiver values only improves that source
upper bound at a sender where the cap is the identity. A subsequent
bounded-envelope theorem may import (CCB7) using the enlarged tuple
`(lambda/2,Lambda+lambda/2)`, with all constants and live source
conditions updated. This is not a claim that A_(h_cap)=A_h.

If no strict original reserve is supplied or first derived, capping
alone only provides its capped generator/source inequality. Equality
of its own curvature with original curvature on a prescribed finite
receiving region requires an ACTUAL bound h<=M at every receiver in
that region. No full uncapped tail identity follows from a cap.

## 3. An explicit all-contact-valid center region

Let the original source be valid on a time strip and a product
Omega_x times Omega_v. At each source x the original h has all
velocity receiving values as required by the operator. Choose a
compact center spatial set K_x and velocity set K_c with positive
margins rho_x,rho_v to those respective source boundaries.
Let S=sup|t-T_*| on the fixed strip. If

    sqrt(M/b)<rho_v,
    sqrt(2delta M)+S sqrt(M/b)<rho_x,                  (CCB8)

then every candidate of height below M at a center in K_x times K_c
has its original phase (Y,V) inside the valid source box. This follows
directly from Q_t<M and the two exact metric bounds. In particular
EVERY minimizer in (CCB2), not just one favorable branch, is valid.

Using open center sets inside the chosen compact margins and
U_cap<M defines an open all-contact-valid center region, since the
bounded compatible envelope is continuous. This elementary geometry
does not prove an exit-time convergence statement for any sequence
of laws.

If h initially is specified only on the spatial source domain, a
smooth nonnegative bounded spatial extension of h_cap can be chosen
to agree with it on a smaller spatial neighborhood containing all
these candidate senders, and to be constant outside the original
spatial domain. At those senders the cutoff is identically one for
ALL velocity receivers, so (CCB4)--(CCB7) are unchanged. A velocity
extension which increases originally prescribed far receiving values
would not have this property and is not authorized by this argument.

## 4. Honest finite-grid localization requires no passage of exit times

For the finite-grid FGP route, first construct its full continuous-row
original-phase family for the capped smooth field and paste the
finitely many actual segments. Then stop THIS ALREADY CONSTRUCTED
full law at its actual center-box exit, at its actual auxiliary
source exit, or at the height gate H>=M. The inequalities and the
source reserve apply while it is live. The real receiving height
at the stop remains on the left of its stopped source ledger.

At a grid time, a previously triggered exit stops before reselection.
If the newly chosen eta-minimizing image triggers an exit, perform
that single reset and stop with its literal new height, including
its eta tolerance and nonnegative reset drop. Under (CCB8), a
candidate with H<M and a center still in the chosen box cannot
trigger an additional auxiliary source exit.

All of this is finite pasting followed by stopping an existing full
process. It does not require the exit times of finite-annulus
approximations to converge. A separate nonsmooth-envelope RAP
construction may use a stopped local martingale problem or an
explicit time change; its own proof is still required and is not
replaced by the present finite-grid statement.

Finally, a height-triggered exit has probability at most its actual
height budget divided by M, retaining the nonnegative overshoot.
Other center exits need their actual stable maximal or source-box
payment. They are not automatically small just because a height
cap or an all-contact-valid region has been written down.
