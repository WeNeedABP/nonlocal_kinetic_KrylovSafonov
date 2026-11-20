# OLS35 — Original plateau work does not include barycentric label reselection

20 November 2026. Author: `/root/envelope`.
**Exact auxiliary construction; independent audit requested.**
This is not a native complementary sharp-failure pair and is not a
counterexample to the repository target.

Dependency: OAC35, `envelope_one_atom_barycentric_stable_center_law.md`,
exact blob `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`.

OAC constructs an actual uniformly stable center law and pays the original
label increment at its marked one-atom receiver. This note isolates the
extra term when the post-jump center is assigned its NEW optimal contact
representation. The extra term can have strictly positive quadratic jump
work even when all original plateau label jump work is exactly zero.

## S1. A smooth global obstacle with one triangular exposed face

Work in one position and one velocity dimension, with arbitrary fixed
`0<sigma<2`. Let `D=partial_t+v partial_x` and choose a small fixed
interval `0<=t<=T<1/8`. Write

    A_t(x,v)=(x-tv,v),
    q(t,z)=q_0(A_tz),
    q_0(z)=c[s(z)-log(1+s(z))],   s(z)=sqrt(1+|z|^2).

Choose three points

    a_0=(-1,0),       a_1=(1,0),       a_2=(0,1),

and put

    H(z)=product_(i=0)^2 |z-a_i|^2.

This smooth nonnegative function vanishes exactly at the three points.
Its Hessian at each zero is a strictly positive multiple of the identity.
Choose a smooth cutoff chi equal to one on `B_2` and zero outside `B_3`.
Choose constants

    L>1+max_(B_3)q_0,       M>L+1,

and define

    g_0=chi(L+H)+(1-chi)(q_0+M),
    F_0=g_0-q_0,
    F(t,z)=F_0(A_tz).                                    (S1)

The field F is smooth, nonnegative, bounded, and constant M outside a
transported compact. Its phase derivatives and velocity Hessian are
bounded on the finite time strip. Also `DF=0`. With the constant even
original row `k=1`, its full velocity generator is bounded, so for the
finite constant `A=max(0,sup LF)` it satisfies

    DF+LF<=A,             R=0.                          (S2)

Thus the explicit global assumptions of OAC hold. There is no rough
coefficient or martingale-existence issue in this construction.

The obstacle satisfies `g_0>=L`, with equality at exactly the three
displayed points. Its convex envelope is equal to L on their triangle
`Delta_0`. Conversely, if its convex envelope is L at a point, its
attained active representation must use only the three zeros; hence the
point belongs to `Delta_0`. The attainment is guaranteed by OAC's
open-conjugate-domain argument, which applies to this bounded F.

At time t, the entire exposed contact set for the supporting plane L is

    a_0(t)=(-1,0),   a_1(t)=(1,0),   a_2(t)=(t,1),

and the convex envelope is L on `Delta_t=A_t^(-1)Delta_0`.
Every interior point of the triangle has the UNIQUE active probability
measure on these three affinely independent points. Its weights are

    theta_2=v,
    theta_0=[1-v-(x-tv)]/2,
    theta_1=[1-v+(x-tv)]/2.                              (S3)

The uniqueness here concerns the actual contact probability measure;
permutations and zero-weight padding do not change it.

## S2. A literal plateau label with zero original receiving work

Choose a smooth function `ell_0(x)` with values in `[0,1]`, equal to one
on `|x|<=1/4`, and equal to zero on neighborhoods of `x=-1` and `x=1`
of radius `1/4`. It is independent of velocity and time. Every contact
has an exact binary label:

    ell_0(a_0(t))=ell_0(a_1(t))=0,
    ell_0(a_2(t))=1.                                    (S4)

All its physical derivatives vanish at those contact points. More
strongly, EVERY velocity receiver has the same label as its source,
because its position is unchanged:

    Delta_w ell_0(a_i(t))=0  for every w,
    D ell_0(a_i(t))=0.                                  (S5)

The full original label variation and carré-du-champ are therefore zero.
OAC's original-label hypothesis (O36) holds with `R=0` and with ANY
positive `epsilon_label`, including `epsilon_label=alpha` tending to
zero. This is a literal full-tail statement, not a small-mark estimate.

Nevertheless the selected genuine-contact mean label inside the triangle
is

    b(t,x,v)=sum_i theta_i ell_0(a_i(t))=v.              (S6)

## S3. Every small center velocity jump is pure reselection

Fix a sending center in a smaller compact interior triangle region,
so every weight is bounded below by a positive constant. If a center
velocity jump u is small enough to leave the post-jump center inside
`Delta_t`, then

    b(t,x,v+u)-b(t,x,v)=u.                              (S7)

In OAC's actual marked lift, the chosen original atom receives
`w=u/theta_i`. Its position does not change, so by (S5) the literal
candidate label increment is

    d_i=theta_i Delta_w ell_0(a_i)=0.

The exact reselection term in OAC (O38) is consequently

    S_i=u                                              (S8)

for EVERY chosen index. No original label transition generated it.
It arises because the new optimal barycentric weights represent a
different center while the one-atom candidate still has the old labels.

The gap has the expected quadratic size. As long as the post-jump center
stays in the triangle, its envelope value is still L and

    G_i=theta_i[g(t,a_i(t)+(0,w))-L].                   (S9)

The positive Hessian of H at the original vertex, evaluated in the
transported vertical direction `(-t,1)`, gives on the smaller region

    G_i=theta_i[h_i(t)w^2/2+O(|w|^3)],
    h_i(t)>0,
    G_i=(h_i(t)/(2theta_i))u^2+O(|u|^3/theta_i^2).      (S10)

Thus the source-paid receiving gap can pay a nonzero selection energy.
It supplies a finite resource, not an additional small factor alpha.

## S4. Positive work on the actual full stable center law

Take the continuous compatible row `k_K` of OAC. It has the strict
lower bound `lambda_*/2` independent of its smoothing margin. Start at
an interior point, for example `(x,v)=(0,1/3)` at time zero, and let tau
be the first exit from a smaller moving open region whose closure is
inside `Delta_t`, capped by T. This is an honest stopping time.
Right-continuity at the strictly interior starting point implies
`tau>0` almost surely; in particular `E tau>0`.

Choose a fixed `r>0` so that every vertical center jump of size less
than r from the closure of this smaller region still lands in
`Delta_t`. Positive jump compensation and (S7) then give

    E sum_(s<=tau, |Delta V_s|<r) |Delta b_s|^2
      =E integral_0^tau integral_(|u|<r)
                              u^2 k_K(s,Z_(s-),u)nu(du)ds
      >=[lambda_*/(2-sigma)] r^(2-sigma) E tau >0.      (S11)

The corresponding sum of literal candidate label work is zero by (S5).
The same fixed construction may be indexed by an arbitrary sequence
`alpha_n` tending to zero, without changing (S11). Therefore no general
inequality bounding selected center-label quadratic work by only the
original plateau label work, or by alpha times the OAC height/source
budget, follows from the stated OAC hypotheses.

For orders at least one, the selected mean can in fact have infinite
small-jump absolute variation on this interval, since its local
increments are u. This stronger observation is not needed for the
quadratic-work diagnostic.

## S5. What this rules out, and the remaining native information

The diagnostic validates the decomposition in OAC rather than invalidating
its law. That law correctly pays the finite original source A, original
contact costs, and genuine receiving gaps. It correctly gives zero
literal plateau candidate work. The additional center-label work is a
change of optimal representation, explicitly measured by (S8).

The field F is an auxiliary smooth bounded source with a finite positive
source allowance. It has not been constructed from a native complementary
sharp-Hölder failure pair, and its label is not an original zero-source
solution. It therefore does not defeat the target or every possible use
of the full native original source. It shows that such additional native
information must enter an estimate for the reselection term; the exact
one-atom law and original plateau receiving work alone do not supply it.
