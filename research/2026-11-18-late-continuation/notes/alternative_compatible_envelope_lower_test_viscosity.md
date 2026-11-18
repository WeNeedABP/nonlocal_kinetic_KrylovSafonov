# Compatible proximal envelopes: the exact lower-test source inequality

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **VPJ31**, version 1.
Status: complete classical-input / nonsmooth-envelope calculation;
independent audit requested. No actual-law source passage is asserted.

## 1. Scope and notation

The input is PJL31 v2,
`alternative_compatible_proximal_stable_center_lift.md`, blob
`f1617115dd5b8abf30d52d03d140a15eb4926d56`, with GPM31's fixed-focus
compatible metric. This note removes the global-uniqueness premise
from its LOWER-TEST source inequality, not from its actual-law
Dynkin theorem. GPU31's distinction between true contacts and
completed noncontact points remains in force.

Let h>=0 be continuous, C^1 in time and position and C^2 in velocity
at the fixed classical stage. Assume the full receiving integrals
exist; a locally uniform receiving growth bound of degree beta<sigma
suffices. Suppose, at the original phases being used,

    (partial_t+v dot grad_y+L_k)h(t,y,v)
                         <= A-R(t,y,v),       R>=0,     (VPJ1)

where `lambda<=k(t,y,v,w)=k(t,y,v,-w)<=Lambda`. Let

    U(t,x,c)=inf_(y,v) [h(t,y,v)
                +|x-y-(t-T_*)(c-v)|^2/(2delta)+b|c-v|^2],

with fixed delta,b>0 and fixed T_*. The quadratic penalty and h>=0
give attainment and compact minimizing sets at each finite center.
They also give locally bounded minimizing sets and continuity of U.
The latter follows directly by evaluating a fixed near-minimizer
for the upper limit, and taking convergent actual minimizers for
the lower limit. No unique minimizer is assumed.

Write `T_c=partial_t+c dot grad_x`. For the paired operator use

    L_q f=(1/2) integral delta_w^2 f q(w)nu(dw),
    M^- f=(1/2) integral [lambda(delta_w^2 f)_+
                                  -Lambda(delta_w^2 f)_-]nu(dw).

The sign convention matters: `T_c U+M^- U<=A` is tested FROM BELOW.
Equivalently U is a viscosity supersolution of
`-T_c U-M^- U>=-A`.

## 2. A fixed free offset transfers every lower test to a true contact

Reparameterize the infimum by fixed free offsets a,d:

    H_(a,d)(t,x,c)
      =h(t,x-a-(t-T_*)d,c-d)+|a|^2/(2delta)+b|d|^2,
    U=inf_(a,d) H_(a,d).                                (VPJ2)

Each H is a literal Galilean translate of the original h, with a
constant nonnegative penalty. Thus

    T_c H_(a,d)=Th(t,x-a-(t-T_*)d,c-d),
    delta_w^2 H_(a,d)=delta_w^2 h(t,x-a-(t-T_*)d,c-d).    (VPJ3)

Fix a center z0=(t0,x0,c0) and ANY true minimizing phase (Y,V)
whose original source (VPJ1) is valid. Its corresponding a,d are
fixed in all derivatives below. If a smooth phi touches U from
below in a spacetime neighborhood of z0, then

    phi<=U<=H_(a,d),       phi(z0)=U(z0)=H_(a,d)(z0).

Consequently every first derivative of phi agrees with that of H
at z0, and in particular

    T_c phi(z0)=Th(t0,Y,V).                              (VPJ4)

This is the reason for the LOWER-test direction. An upper test
does not give the displayed contact chain or derivative transfer.
No derivative of a minimizing selector is taken.

## 3. Full nonlocal receiver convention and retained gap

Choose rho>0 so that phi<=U for all receivers `(t0,x0,c0+w)` with
|w|<rho. At this fixed time and position let u_rho equal phi for
those receivers and U for |w|>=rho, with center value U(z0).
This is the usual local-test / full-tail nonlocal patch. Its paired
generator is finite: near zero the test is C^2, and outside the
ball U is nonnegative and bounded above by the receiving h at the
zero-penalty competitor.

Put `k_*(w)=k(t0,Y,V,w)` and define the TRUE-contact candidate gap

    G_w=H_(a,d)(t0,x0,c0+w)-U(t0,x0,c0+w)>=0.

Let E_rho(w)=H_(a,d)(t0,x0,c0+w)-u_rho(c0+w). It is nonnegative;
on |w|>=rho it equals G_w. Near zero it is O(|w|^2), since H-phi
has a smooth minimum at the center. Evenness gives the exact identity

    T_c phi(z0)+L_k* u_rho
      = (T+L_k)h(t0,Y,V)-integral k_*(w)E_rho(w)nu(dw)
      <= A-R(t0,Y,V)-integral_(|w|>=rho) k_*(w)G_w nu(dw).
                                                               (VPJ5)

Since M^- is the infimum over the same admissible rows,

    T_c phi(z0)+M^- u_rho
      <= A-R(t0,Y,V)-integral_(|w|>=rho) k_*(w)G_w nu(dw).
                                                               (VPJ6)

This assertion holds for EACH actual minimizing phase at which
the original source holds. It never evaluates the source between
two distinct minimizers.

There is also a legitimate full-U limit at a lower-test point.
The sandwich phi<=U<=H and equality at the center bound
`delta_w^2 U` both above and below by O(|w|^2). Moreover
`0<=G_w<=H-phi=O(|w|^2)` near zero. Hence all full operators and
the full gap integral are finite at this point, and dominated
convergence in VPJ5--6 as rho decreases to zero yields

    T_c phi(z0)+M^- U(z0)
             <=A-R(t0,Y,V)-integral k_*(w)G_w nu(dw).    (VPJ7)

The limit is not being asserted at points with no smooth lower test.

## 4. The CPB margin reserve at lower-test points

Use PJL11's enlarged-interval smooth margin row, defined directly
from the finite values `delta_w^2 U(z)` for every w!=0. At the
lower-test point just considered, both full curvature integrals
are finite and the same scalar calculation as PJL12 gives

    T_c phi+L_qU U
      <=A-R(t0,Y,V)-(lambda/4)A_U
                       -integral k_*G_w nu+C Lambda epsilon.
                                                               (VPJ8)

The original receiving identity still gives

    A_h(t0,Y,V)<=A_U+2 integral G_w nu.

Thus the full true-contact curvature can be retained in this
LOWER-TEST inequality exactly as in PJL15. This is a statement
about the same fixed nonsmooth envelope and its genuine contacts;
it is not a smoothing of h that changes the native fields.

## 5. What has and has not been removed

No global uniqueness or smooth minimizing map is required in
VPJ5--8. Downward Maxwell corners are permitted. At many such
corners there is no smooth lower test, and the viscosity assertion
then imposes no separate pointwise formula there. In particular
the pointwise A_U may be infinite when sigma>=1. An almost-everywhere
classical formula is not an actual-law Dynkin argument for paths
that might visit the singular set.

The smooth-row / true-contact martingale budgets of PJL therefore
do not follow merely by declaring this viscosity result. A legal
superoptimal-control construction, an exact nonsmooth Ito passage,
or a separate source-preserving approximation would still be
needed. Any resulting law would remain a new controlled kinetic
center law, whose overlap with the other color is unproved.

The exact gain is the nonsmooth-envelope LOWER-test source and
full-tail-gap inheritance, with the sign and original receiving
phases fixed. It does not resolve the kinetic Hölder target or
the PES/CRV integrated history inequality.
