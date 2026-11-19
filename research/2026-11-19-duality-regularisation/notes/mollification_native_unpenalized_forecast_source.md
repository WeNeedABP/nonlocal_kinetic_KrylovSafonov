# A native pure-forecast source with no velocity-penalty debit

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary actual-source construction, conditional only on the
fixed-exponent compactness theorem just proved and the cited audited
fixed-stage source/law interfaces. Independent audit requested.

Dependencies:

- `mollification_fixed_exponent_native_contact_compactness.md`, frozen
  blob `a7891e9874695bb812581a646451052eaea9d408`;
- `mollification_actual_velocity_centered_own_envelopes.md`, blob
  `e3d6739e9df49ca7627dc86da13137b719e9e7fb`, audited at
  `3716c0fcca8d8326c92957cdad03bfb568a040ca`;
- `mollification_own_envelope_conditional_jensen.md`, blob
  `f854aa0eebc368dde0f984bf17810268d84a264a`, audited at
  `4aafa607191daaeaae9f1ee2bff4151e841e3ae4`;
- exact original ZBU32 fields, blob
  `13364903477669cc33c67f721b252a011b191c57`.

## 1. Fixed order of parameters and the low source strip

Fix Q>0, T>0 with a strict original future buffer, a bounded forecast
source region, and levels 0<H<L. Then fix a sufficiently small native
alpha to which the fixed-exponent compactness theorem applies. At this
alpha the unpenalized low original contact sets are compact, uniformly
for t in [0,T] and bounded forecast output. Their radius may depend on
alpha. Only now choose the classical index j sufficiently large that
every such contact and its local source buffer lie inside the original
equation region. This order does not assume an alpha-uniform radius.

Let eta_L be a smooth increasing concave function on [0,infinity),
with derivative in [0,1], equal to its argument up to L, bounded by
2L, and at least min(r,L). Put

    g_(i,j)=eta_L(h_(i,j)).

The exact nonlocal concave-chain inequality gives on original sources

    (T+L_(k_j))g_(i,j)<=A_j,
    A_j=C0+[residual_j+C_cut M_j R_j^(-sigma)]/alpha.   (U1)

No receiver is dropped: the complete g_(i,j) is the cap of ZBU's
complete original field. At a contact of height below H, the cap is
inactive and the original h_(i,j) value is identical to g_(i,j).

For c(t)=T_*-t define the SEPARATE pure-forecast envelopes

    U_(i,j)(t,Y)=inf_(a,v)
       [g_(i,j)(t,a-c(t)v,v)+Q|Y-a|^2].                (U2)

On the strict low strip U_(i,j)<H these infima are attained at the
source-valid compact just specified. The cap may have high plateau
contacts elsewhere; no equation is claimed there. The complete output
field lies in [0,2L] and is semiconcave with quadratic coefficient Q.

## 2. Zero positive receiving defect

At a true low contact `(a,v)`, put `x*=a-cv`,

    a_w=delta_(cw)^2 U_(i,j)(t,Y),
    d_w=delta_w^2 g_(i,j)(t,x*,v),
    G_w=g_(i,j)(t,x*,v+w)+Q|Y-a|^2-U_(i,j)(t,Y+cw).

The shifted input `(a+cw,v+w)` is an admissible competitor at Y+cw,
so G_w>=0 and

    d_w-a_w=G_w+G_-w>=0.                               (U3)

The material identity is `partial_t U_(i,j)=T g_(i,j)` at valid
differentiability points. For the widened minimizing row
`q*=m-(Lambda/2)sign(a_w)`, `m=(Lambda+lambda)/2`, the exact scalar
comparison yields

    q*a_w-k_j d_w
      <=-(lambda/4)(|a_w|+|d_w|)
                           -(3lambda/4)(G_w+G_-w).        (U4)

There is no b^({sigma/p}), bR^(-sigma), or other velocity-penalty
source: no such penalty is present. The paired factor one half is
retained when (U4) is integrated into the generator. In particular
the reserves are lambda/8 times each absolute curvature and
3lambda/8 times the paired receiving gap.

At Alexandrov points the small-mark source is legitimate; locally
integrable negative fractional parts follow from semiconcavity/BV
as in SCM and the preceding audited notes. For each fixed j all
original receiving fields are classical on the required finite
source compact. The bounded full tail is integrable. Thus the
distributional convolution argument is the one already reconstructed
for the earlier envelopes, now with a zero positive defect.

## 3. Guarded output smoothing

Use one fixed smooth Y probability mollifier supported in
`sqrt(Q)|xi|<=eta`, and denote the smoothed fields V_(i,j). One has

    delta_(cw)^2 V_(i,j)<=2Q c(t)^2 |w|^2.              (U5)

The square-root estimate gives for every sampled shift

    sqrt(U_(i,j)(t,Y-xi))<=sqrt(V_(i,j)(t,Y))+2eta.

For example, stopping each own field when V_(i,j) reaches H/16 and
choosing eta<=sqrt(H)/8 keeps every sampled active contact strictly
below H. The output source-region exit is also an honest stop.
The literal postjump height remains in the stopped budget.

After convolution the spatial Jensen debit is exactly

    J_eta=(Lambda/4) integral
                    [average|a_w|-|average a_w|]nu(dw),   (U6)

with the usual SCM upper bound involving `(Q c^2)^(sigma/2)`, a
positive power of eta, and the smoothed height. All convolved original
curvature and paired-gap reserves in (U4) are retained.

## 4. One actual common forecast row

Retain each immutable own label and honest alive record. Relative to
the COMPLETE conservative Y marginal rho_t, form

    A(t,Y,w)=E[alive delta_(cw)^2 V_(I,j)(t,Y)|Y],
    C(t,Y,w)=E[alive |delta_(cw)^2 V_(I,j)(t,Y)||Y],
    H_M(t,Y)=E[alive V_(I,j)(t,Y)|Y].                 (U7)

The coefficient is a function only of (t,Y,w), shared by both labels
and all living or dead records. At a fixed symmetric annulus use the
same smooth sign selector of A as in the audited own-envelope note;
on the entire omitted core and outer tail use its upper row. The
finite-proposal construction gives a self-consistent actual flow and
one conservative consistent Y Markov family, with its canonical exact
kinetic lift. This remains a fixed-stage construction; no uniqueness
claim is made for arbitrary unregularized Borel martingale problems.

The conditional-label excess is

    J_tag=(Lambda/4) integral(C-|A|)nu(dw)
       <=C_(d,sigma) Lambda [Q c(t)^2]^(sigma/2)
                                      H_M^(1-sigma/2).  (U8)

The proof uses the exact simultaneous bounds
`C-|A|<=4Qc^2|w|^2` and `C-|A|<=4H_M`. Thus it is independent of
the contact velocity radius, alpha, j, and any modulus of the
original coefficients. Core/tail errors are at most

    C Lambda [Qc(t)^2 r^(2-sigma)+L R^(-sigma)],       (U9)

and the sign error is the stated finite integral from the earlier
law construction. All these are charged on the newly selected law.

## 5. The quantitative same-history budget

Let y_j(t) be the expectation of the true stopped own smoothed height,
and let Res_j retain all original receiving curvatures and gaps from
(U4), after the declared contact convolution. Then

    y_j(t)+E integral_0^(t wedge tau) Res_j ds
       <=birth_j+A_j t+E_sign/core/tail/eta
          +C Q^(sigma/2)
             integral_0^t |c(s)|^sigma y_j(s)^(1-sigma/2)ds. (U10)

At the exact native own anchors, birth_j tends to zero with the
classical approximation and then the separately chosen mollifier.
No fixed entrance charge is inserted.

For c=T-t or c=-t, Bihari comparison gives

    sup_(t<=T)y_j(t)+total paid reserves
       <=C [birth_j+A_j T+all declared errors
                                      +Q T^(2+2/sigma)]. (U11)

After the prescribed fixed-alpha classical limit, A_j tends to C0.
All sign/core/tail/mollifier errors may then be made arbitrarily
small in the fixed-parameter construction. Equivalently they can
be included in a diagonal fixed before the outer native limit.
The original C0 T remains; only the velocity-penalty source has
been removed.

## 6. The remaining receiving comparison

Low contacts here are actual original contacts and their capped
fields equal the uncapped native h_(i,j). At the same receiver u,
the cap also preserves every lower bound up to L:

    g_0(x0,u)+g_1(x1,u)
       >=min(h_0(x0,u)+h_1(x1,u),L).                 (U12)

Thus the full shared-receiver calculation remains available whenever
the contact populations meet its spatial and velocity premises.

The fixed-exponent compactness theorem does not give an alpha-uniform
bound for those velocities. Nor does (U11) remove the normalized
original source C0 or automatically make its bad-height mass small
relative to a rare common cohort. These are the exact limitations of
the present gain. The positive conclusion is a legal native pure-Y
regularization and actual source law with no explicit velocity penalty
and no corresponding penalty source at any stable order.
