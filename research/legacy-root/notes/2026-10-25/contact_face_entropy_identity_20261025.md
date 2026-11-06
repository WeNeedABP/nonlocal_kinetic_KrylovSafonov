# The exact entropy atom at a normalized contact switch

Version CFI1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete auxiliary identities and diagnostic, author-checked.**
This reconstructs the missing face contribution to the smooth identity
NLC3 in `normalized_log_contact_20261025.md`. It does not assign a sign
to the rough-kernel collision integral after the reconstruction.

## CFI1 — A single smooth switch and notation

Work in dimension one. Let U>0 be a classical physical function and
write

    ell(t,x,v)=log(U(t,x,v)/epsilon),
    h(z)=-log(1-z^2/r^2), |z|<r,
    q(t,x,c)=inf_(|v-c|<r) [ell(t,x,v)+h(v-c)].

Assume locally that q has two C2 branches separated by the C1 graph
c=c0(t,x), is continuous across this graph, and has exactly the two
one-sided contact velocities considered below. Write

    p_-=q_c on the left,       p_+=q_c on the right,
    p_->p_+,
    q0(t,x)=q(t,x,c0(t,x)).

All traces in what follows are evaluated on the graph. Let

    a(p)=r^2 p/[1+sqrt(1+r^2 p^2)],
    A'(p)=a(p), B'(p)=a(p)^2, A(0)=B(0)=0,
    v_-=c0-a(p_-),       v_+=c0-a(p_+).

Then v_-<v_+, since a is strictly increasing. The velocities remain
strictly inside (c0-r,c0+r). Assume their t,x dependence is C1 for the
Leibniz calculations below. These are explicitly smooth-face
hypotheses, not regularity supplied uniformly by the target.

The smooth entropy vector in NLC3 is

    E=q+A(q_c),
    P=c[q+A(q_c)]-B(q_c)/2,
    Z=-a(q_c)q_t-[c a(q_c)-a(q_c)^2/2]q_x.

Its divergence satisfies

    partial_t E+partial_x P+partial_c Z
      =[q_t+(c-a(q_c))q_x][1-partial_c a(q_c)]

away from the switch. The question here is its distributional atom
at the switch.

## CFI2 — Exact atom formula

Use [Y]=Y_+-Y_- for right-minus-left traces. With delta(c-c0) denoting
the coordinate delta distribution (integration in dc has mass one),
the singular part of the entropy divergence is R delta(c-c0), where

    R=[Z]-c0_t[E]-c0_x[P].                         (CFI2.1)

Tangential differentiation of the continuous value q0 gives

    q_t^+-=q0_t-p_+- c0_t,
    q_x^+-=q0_x-p_+- c0_x.

Substitution in CFI2.1 yields

    R=-[a]q0_t-[c0 a-a^2/2]q0_x
       +c0_t[ap-A]
       +c0_x[p(c0 a-a^2/2)-c0 A+B/2].             (CFI2.2)

Each bracket has a useful exact integral representation. As a runs
from a(p_-) to a(p_+), the physical velocity v=c0-a runs from v_- to
v_+. Since a is the inverse of h', the center slope corresponding to
v is

    p(v)=h'(c0-v)=-h'(v-c0).

Using d(ap-A)=p da and

    d[p(c0 a-a^2/2)-c0 A+B/2]=p(c0-a) da,

formula CFI2.2 becomes

    R=integral_(v_-)^(v_+)
         [q0_t+v q0_x-p(v)(c0_t+v c0_x)] dv
     =integral_(v_-)^(v_+) T_v ell_0(t,x,v) dv,    (CFI2.3)

where

    ell_0(t,x,v)=q0(t,x)-h(v-c0(t,x)),
    T_v=partial_t+v partial_x.

This includes both motion of the switch and the spatial slope of the
switch. Neither term can be removed by using only endpoint contacts.
The formula is valid for either sign of c0_t or c0_x.

## CFI3 — Physical contact-gap storage repairs the atom exactly

The defining envelope comparison implies

    ell(t,x,v)>=ell_0(t,x,v)
                  for c0-r<v<c0+r.

At the two contact endpoints v_-,v_+ there is equality. Define

    w(t,x,v)=ell(t,x,v)-ell_0(t,x,v)>=0,
    S(t,x)=integral_(v_-)^(v_+) w(t,x,v) dv,
    Q(t,x)=integral_(v_-)^(v_+) v w(t,x,v) dv.

The endpoint terms in the Leibniz rule vanish because w=0 at both
moving endpoints. Consequently

    partial_t S+partial_x Q
       =integral_(v_-)^(v_+) T_v w(t,x,v) dv,

and CFI2.3 gives the exact identity

    R+partial_t S+partial_x Q
       =integral_(v_-)^(v_+) T_v ell(t,x,v) dv.     (CFI3.1)

This is an identity for the face contribution AFTER integration over
the center variable c. Adding a delta-weighted storage to the full
(t,x,c) distribution would introduce derivatives of delta; no such
unqualified distributional assertion is intended.

Thus a smooth contact switch need not be discarded. Its omitted
physical velocities can be restored by a nonnegative physical-gap
storage and its explicit spatial flux. Formula CFI3.1 by itself says
nothing about a sign or bound on the restored physical collision term.

## CFI4 — The original logarithmic PDE retains a signed bulk term

Suppose epsilon<=U<=L epsilon, with L>1, and the original physical
supersolution inequality is

    T U-L_K U>=-H_U.

The exact chain-rule relation gives

    T ell >= L_K ell-H_U/U+Gamma_K[U],            (CFI4.1)

where

    Gamma_K[U](t,x,v)
      =integral [U(v')/U(v)-1-log(U(v')/U(v))]
                                      K(t,x,v,v')dv' >=0.

For a=log(U(v')/U(v)), |a|<=log L. Taylor's integral formula gives

    exp(a)-1-a >= a^2/(2L).

Hence

    Gamma_K[U](t,x,v)
      >=lambda/(2L) integral
         |ell(v')-ell(v)|^2 |v'-v|^(-1-sigma)dv'.
                                                        (CFI4.2)

At a smooth physical base all these quantities are finite, by local
classical regularity, sigma<2, and the global bounds. Combining
CFI3.1 and CFI4.1 yields

    R+partial_t S+partial_x Q
      >=integral_(v_-)^(v_+) [L_K ell+Gamma_K[U]]dv
                       -(H_U/epsilon)(v_+-v_-).  (CFI4.3)

The positive term CFI4.2 has not removed the signed integral of
L_K ell. Increment symmetry at one base is not pair symmetry between
the base and receiving velocities. No cancellation of that bulk term
under unweighted dv is available from the target assumptions alone.

## CFI5 — Why the bulk collision cannot be declared nonnegative

Here is a smooth scalar diagnostic for the last warning. It does not
satisfy a uniformly bounded source equation and is not a target
counterexample. Suppose lambda<Lambda, let n be a positive integer,
and put

    U_n(v)=epsilon exp[a(1+cos(nv))],
    k_n(v)=(lambda+Lambda)/2+(Lambda-lambda)cos(nv)/2,
    K_n(v,v+w)=k_n(v)|w|^(-1-sigma).

Choose a>0 small and fixed; then epsilon<=U_n<=epsilon exp(2a).
These are smooth, and K_n has exactly the increment-even ellipticity
bounds. For L_0 with kernel |w|^(-1-sigma), direct trigonometric
integration gives

    L_0 cos(nv)=-c_sigma n^sigma cos(nv),
    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw>0.

Writing exp(a cos(nv))=1+a cos(nv)+R_n(v), the remainder satisfies
||R_n||_infinity<=C a^2 and ||R_n''||_infinity<=C a^2 n^2 for 0<a<=1.
The symmetric operator split at |w|=1/n therefore gives
||L_0 R_n||_infinity<=C_sigma a^2 n^sigma. Division by exp(a cos(nv))
shows

    L_Kn U_n/U_n
       =-c_sigma a n^sigma k_n(v)cos(nv)
                                      +O_sigma(Lambda a^2 n^sigma).

Over the fixed interval [-pi,pi],

    integral k_n(v)cos(nv)dv=(Lambda-lambda)pi/2.

For a sufficiently small depending on sigma and
(Lambda-lambda)/Lambda, it follows that

    integral_(-pi)^pi L_Kn U_n/U_n dv
                 <=-c_sigma' a(Lambda-lambda)n^sigma ->-infinity.
                                                        (CFI5.1)

But the integrand is exactly L_Kn ell_n+Gamma_Kn[U_n]. Thus even their
SUM does not have a nonnegative unweighted velocity integral for the
full kernel class. This diagnostic is not claimed to realize the
particular moving face in CFI1; it refutes a kernel-algebra sign
assertion that would discard the same bulk term without using further
face geometry or the full evolution equation.

## Remaining obligation

CFI2–3 repair one smooth contact-switch atom exactly. Extending the
bookkeeping to arbitrary contact-face topology and bounding the
retained rough-kernel bulk term remain distinct tasks. Neither a
uniform coarea entropy inequality nor the target Holder estimate is
claimed.
