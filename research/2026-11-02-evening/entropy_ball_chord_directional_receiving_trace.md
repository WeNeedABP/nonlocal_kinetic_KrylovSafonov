# Ball chords pay a marked directional receiver trace in every dimension

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: auxiliary actual-source extension; independent audit requested.
The conditional-chord construction extends BVW's receiver estimate.
The distinction between a projected directional source boundary and
a true full-phase prevalue was emphasized by `/root` and is retained
explicitly below. No all-dimensional entropy chart is asserted.

## DCR1. Condition the actual ball mark on its perpendicular part

Let d>=1, fix a unit direction e, and let the actual finite source
mark be uniform on the d-ball of radius B:

    Gamma_B(dw)=1_(|w|<B)dw/(omega_d B^d).

The deterministic channel below the full lower floor is the one in
SOT1. Its actual PREsource probability is beta_i(dt,dx,du), and
its POSTsource law is beta_i *_v Gamma_B. The original continuous
profile has the paid receiving error

    epsilon_i=int |U(t,x,v)-i| d beta_i^post.                    (DCR1)

Decompose u=u_perp+u_e e and w=z+q e, with z in e-perp. Put

    b(z)=sqrt(B^2-|z|^2),
    f_B(z)=2b(z)/(omega_d B^d),              |z|<B.              (DCR2)

For d>=2, f_B is the density of the perpendicular source mark.
Conditional on z, q is uniform on (-b(z),b(z)). At d=1 use the
single perpendicular mark z=0 of mass one and b=B. Boundary chords
with b=0 have zero source probability and require no definition.

Retain the POST perpendicular velocity

    y_perp=u_perp+z

as a source mark. The remaining scalar coordinate r is a threshold
in the e direction. Define the conditional chord kernel

    E_(r,z)(u_e)=(b(z)-|r-u_e|)_+^2/[4b(z)].                   (DCR3)

This is the physical one-dimensional hinge generator on that chord.
Its first derivative is the conditional receiving CDF minus
`1_(u_e<r)`. It is nonnegative before differentiation.

## DCR2. Positive measure and FULL original-U receiving domination

Define positive V_i and signed D_i on `(t,x,y_perp,r)` by

    V_i(H)=int beta_i(dt,dx,du) int f_B(z)dz
          int H(t,x,u_perp+z,r) E_(r,z)(u_e)dr,
    D_i=partial_r V_i.                                       (DCR4)

The first derivative has no atom, exactly as in BVW. At each chord
the conditional uniform density is gamma_b(q)=1_(|q|<b)/(2b), and

    E_(r,z)(u_e)<=[b(z)^2/2]gamma_b(r-u_e),
    |partial_r E_(r,z)(u_e)|<=b(z)gamma_b(r-u_e).               (DCR5)

Since b(z)<=B and `f_B(z)gamma_b(q)` is precisely the ORIGINAL
d-ball density Gamma_B(z+q e), these imply measure inequalities
against the FULL actual postphase law:

    V_i <= (B^2/2) beta_i^post,
    |D_i| <= B beta_i^post,                                  (DCR6)

where `(y_perp,r)` is identified with velocity `y_perp+r e` on
the right. In particular

    int |U(t,x,y_perp+r e)-i| dV_i <=(B^2/2)epsilon_i,
    int |U(t,x,y_perp+r e)-i| d|D_i| <=B epsilon_i.             (DCR7)

This uses the ORIGINAL full velocity profile, not an average or a
chosen representative of a projected profile. The postperpendicular
mark is exactly what makes DCR6--7 a valid receiving domination.

## DCR3. Exact mass, normality and the correct projected boundary

For each chord, `integral E dr=b^2/6` and
`integral |partial_r E|dr=b/2`. Rotational symmetry of the ball
gives `E_Gamma (w dot e)^2=B^2/(d+2)`. Since the conditional second
moment is b(z)^2/3, a unit premeasure satisfies

    V_i(all)=B^2/[2(d+2)],
    |D_i|(all)<=E[b(z)]/2<=B/2.                              (DCR8)

The current V_i e_r is therefore finite and NORMAL, with divergence
D_i, using only differentiation in r. There is no derivative of
the source law in t, x, or the perpendicular mark.

The precise marked derivative is

    D_i= int beta_i(dt,dx,du) f_B(z)dz
       [Gamma_(b(z)){u_e+q<r}-1_(u_e<r)]dr,
       with y_perp=u_perp+z.                                 (DCR9)

Its second term carries the MIXED phase `(u_e,u_perp+z)`. This
is not the true full prephase u. It would be wrong to identify
the marked boundary with a full-phase post-minus-pre source, or
to use the original prevalue U(t,x,u) in its place.

AFTER forgetting the perpendicular mark, however, DCR9 becomes
exactly

    projection_(t,x,r) D_i
      =int beta_i(dt,dx,du)
          [Gamma_B{u_e+w dot e<r}-1_(u_e<r)]dr.                (DCR10)

Thus the projected positive vertical current has the correct
DIRECTIONAL threshold source boundary used by RHF7. This is a
projected cumulative source identity. It is not the full phase
source equation with all velocity components retained.

## DCR4. Variable original-profile work and base maps

On this marked directional current put

    U_e(t,x,y_perp,r)=U(t,x,y_perp+r e),
    W_i=partial_r(U_e V_i)-U_e D_i.

The same vertical integration-by-parts proof as BVW, now separately
for each chord, gives for bounded compact tests

    |W_i(phi)|<=epsilon_i[(B^2/2)||partial_r phi||
                                             +B||phi||].       (DCR11)

For continuous U this is an order-at-most-one distribution, not
an asserted small Radon variation. No spatial or perpendicular
derivative of U is used. Any specified measurable transformation
of the marked base `(t,x,y_perp)` that does not depend on r
preserves the norm by pulling back tests and retaining their
physical marks. A scalar or all-dimensional kinetic chart is not
a premise of this operation.

For a threshold cutoff retain the exact face `chi' V_i`; for a
bounded predictable departure weight retain its correspondingly
weighted actual receiving law. Forgetting y_perp does not in
general make U_e a single-valued function of the projected base
and threshold. That additional identification is not claimed.

## DCR5. Uniform growing-ball normalization

Let q_B scale the full marked velocity by B, keeping t,x fixed:

    q_B(t,x,y_perp,r)=(t,x,y_perp/B,r/B).

Normalize the geometric vertical current by

    Jbar_i=(1/B)(q_B)_#(V_i e_r).

Its coefficient measure is `B^-2 q_B# V_i`, its divergence is
`B^-1 q_B# D_i`, and therefore

    mass(Jbar_i)=1/[2(d+2)],
    |div Jbar_i|(all)<=1/2.                                  (DCR12)

Writing the full original profile at physical velocity Bv in
these scaled variables, its normalized directional work obeys

    |Wbar_i(phi)|<=epsilon_i[(1/2)||partial_(r/B) phi||
                                                    +||phi||]. (DCR13)

This follows from DCR11 with one inverse-B factor in the pulled-
back threshold derivative and one in the current normalization.
It is the same geometric scaling as BVW5. In the SOT growing-ball
choice, epsilon_0+epsilon_1=O(sqrt(Delta)); hence these directional
work norms vanish while their positive normalized masses remain.

This normalization does not assemble the d directional currents
into a full-phase source connector. Their mixed prethreshold marks
in DCR9 still differ from the true prephase. It also provides no
horizontal original-U work bound, no spatial-overlap lower bound,
and no all-dimensional entropy-chain conclusion.

Provenance: BVT/BVW is the audited one-dimensional physical-hinge
receiver calculation; RHF7 supplies the directional threshold
interpretation; SOT supplies the actual all-dimensional ball channel
and its rare-source normalization. The conditional chord mark and
the explicit distinction in DCR9--10 are the additional interface.
