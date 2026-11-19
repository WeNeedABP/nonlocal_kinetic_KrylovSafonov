# Selector source-cost duality and the zero-birth metric comparison

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **SSD32**, version 1.
Status: exact scalar optimization and constraints on the currently
available certificates. These are NOT lower bounds on the actual cost
of every native complementary-field selector.

## 1. One chosen selector and its actual source ledger

UGL32 and FSR32 apply the same scalar margin calculation to a strictly
positive even regularizer s(w) whenever

    int s(w)nu(dw)<infinity,
    q_s=m-(Lambda/2) a_w/sqrt(a_w^2+s(w)^2),
    a_w=delta_w^2 U.

For every such chosen profile, its OWN actual source law pays the
additional deterministic source

    C_s=(Lambda/4)int s(w)nu(dw).                       (SSD1)

All original contacts, receiving gaps and curvature reserves remain in
that same law. No source estimate is transferred from a different row.
Strict positivity at every nonzero mark keeps the sender continuity
used in UGL's construction. The outer receiving marks are retained; one
may fix any positive integrable regularizer there.

For the power profile of FSR32,

    s(w)=epsilon min(|w|^kappa,1),  sigma<kappa<2,
    C_s=(Lambda |S^(d-1)|/4)epsilon
                         [1/(kappa-sigma)+1/sigma].    (SSD2)

The factor `1/(kappa-sigma)` must therefore accompany any limit in
kappa or epsilon. In ZBU32 the zero limiting birth height leaves the
budget certificate

    B(T)=(C_0+C_s)T,

after the classical limit, where the fixed positive barrier source C_0
is retained. Taking epsilon to zero does not remove C_0 T.

Inputs read in full: UGL32 `5c721217102b734b832735f360707121a55f0c78`,
FSR32 `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`, ZBU32
`13364903477669cc33c67f721b252a011b191c57`, and GDC32
`5e8c18538b2565a7d02e6f1447126a5ebef8e320`, with their matching reviews.
The generic sharpness calibration LSC32 is
`8d851f5713b2dc7271bb23568cb0eed809e72a0d`; it is a one-field
source-envelope example, not a native complementary pair.

## 2. Exact optimization over every radial profile, for sigma<1

Let `0<sigma<1`, `omega=1-sigma`, and fix A>0. Suppose the scalar
curvature estimate being used is `|a_r|<=A r` for 0<r<1. The familiar
critical Dini certificate, after dropping its fixed ellipticity factor,
is

    F_A(s)=int_0^1 min(1,(A r/s(r))^2)dr/r,
    S(s)=int_0^1 s(r)r^(-1-sigma)dr.                  (SSD3)

This F_A is an UPPER-BOUND FUNCTIONAL for the actual coefficient cost.
Optimizing F_A cannot prove a lower bound on that actual cost when the
curvature estimate is not saturated. That distinction is essential.

Nevertheless the best possible value of this whole family of
certificates is explicit. Put

    B=S/A,      c_*=2/(3sqrt(3)),
    B_*=1/(omega c_*)=3sqrt(3)/(2omega).

Allow nonnegative profiles, with the integrand interpreted as one when
s=0. Among all profiles with `S(s)<=S`,

    inf F_A(s)
       ={ [log(A/(omega c_* S))+1/2]/omega,  0<B<=B_*,
          27/[8 omega^3 B^2],                 B>=B_* . }  (SSD4)

The same infimum is approached by positive smooth profiles. In
particular, when A/S is large,

    F_A(s)>=(1/omega)log(A/S)-C_sigma.                (SSD5)

Thus changing the radial shape, allowing a cutoff scale, or making the
power exponent depend on the parameters does not eliminate the
logarithm within this Lipschitz-curvature certificate.

### Proof by a scalar dual inequality

Set `u=-log r` and `x(u)=s(r)/(A r)`. Then

    F_A=int_0^infinity f(x(u))du,
    S/A=int_0^infinity x(u)e^(-omega u)du,
    f(x)=min(1,x^(-2)),  f(0)=1.

For every y>=0, direct minimization over x>=0 gives

    inf_x [f(x)+y x]
              =min(1,3 y^(2/3)/2^(2/3)).             (SSD6)

Indeed the positive minimizer in the x>=1 branch is
`x=(2/y)^(1/3)`. Its objective crosses the x=0 value one precisely
at y=c_*, where x=sqrt(3). For larger y, x=0 wins; for smaller y,
the displayed positive minimizer wins.

Apply (SSD6) with `y=eta e^(-omega u)` and integrate. If eta>=c_*,
the crossing time is `u_0=omega^(-1)log(eta/c_*)` and

    F_A+eta B
       >=u_0+3/(2omega).

Choosing `eta=1/(omega B)` gives the first line of (SSD4). Equality
in the relaxed problem is realized by

    R=(omega c_* S/A)^(1/omega),
    s(r)=0,                                      R<r<1,
    s(r)=sqrt(3) A R^(omega/3) r^((2+sigma)/3),    0<r<R.
                                                               (SSD7)

Its source is `S=(3sqrt(3)/(2omega))A R^omega`; its Dini value is
`log(1/R)+1/(2omega)`. These directly verify the first branch.

If eta<=c_*, the positive minimizer applies on the whole half-line.
The optimizing profile is

    s(r)=A (2omega B/3) r^((2+sigma)/3),

whose source is AB and whose Dini value is the second branch in
(SSD4). The two values match at B=B_*. This also proves optimality
there. For positive smooth approximations of (SSD7), replace its zero
part by an arbitrarily small positive profile, smooth near R, and make
a correspondingly small adjustment below R to preserve the source
constraint. The bounded integrand on the compact transition interval
and the integrable power tail give convergence of both functionals.

The exponent `(2+sigma)/3` in (SSD7) lies strictly between sigma and
one. Its source denominator is exactly
`1/[(2+sigma)/3-sigma]=3/[2(1-sigma)]`; it is not free.

## 3. Applying the certificate constraint to native low-height retention

For U<=H, FSR's metric square-root estimate gives

    |a_r|<=A_H r,   A_H=4sqrt(H A_Q)+2A_Q,
    A_Q=b+S_focus^2/(2delta).                          (SSD8)

Use a radial regularizer on the inner marks and write S_tot for its
full radial source integral, including the positive outer profile.
Its additional actual source is `c_s S_tot`, where
`c_s=Lambda |S^(d-1)|/4`. The inner S in (SSD3) is at most S_tot.

ZBU's fixed-metric color gap requires

    D_H=2sqrt(H/b)
       +[2sqrt(2delta H)+2S_focus sqrt(H/b)]^(1/(1+sigma))
       <=e^(-L).

Already its FIRST term forces

    b>=4H e^(2L),
    A_H>=4sqrt(H A_Q)>=8H e^L.                        (SSD9)

This lower constraint does not depend on the choice of focus time or
on using a long observation strip. Improving that choice cannot remove
(SSD9).

Let m(T)>0 be a putative common component at the actual same horizon.
For a pair of unit separated spatial free flights and small T, the
upper-row maximal estimate gives the already checked upper bound

    m(T)<=C_m T^(1+sigma).                            (SSD10)

This upper bound is used only for this spatial-gap geometry. It is not
asserted for a pure velocity contact, intersecting ballistic anchors,
or a different normalization of occupation.

For the existing retention CERTIFICATE to be smaller than m(T), its
regularizer contribution `c_s S_tot T/H` must in particular be smaller
than m(T). Therefore

    H/S_tot >=c_s T/m(T),
    A_H/S >=A_H/S_tot
            >=8c_s e^L T/m(T)
            >=c e^L T^(-sigma).                      (SSD11)

For sufficiently large L this ratio belongs to the first branch of
(SSD4), and every radial profile obeys the certificate constraint

    F_(A_H)(s)
       >=[L+sigma log(1/T)-C]/(1-sigma).              (SSD12)

All inequalities in this paragraph compare advertised upper-bound
certificates and the maximum possible common mass. They do NOT say
that the actual retention error is at least its certificate, or that
the actual Dini cost is at least F_(A_H). A source-sensitive estimate
using the actual complementary fields could improve either certificate.

The baseline source also matters. If `B(T)/H<m(T)` and
`B(T)>=(C_0)T`, then (SSD10) forces `H>=c T^(-sigma)`. Since a positive
color gap requires `L>2H+2c_0+C_B e^(-L)`, any parameter sequence
closing these particular certificates must have

    L>=c T^(-sigma).                                 (SSD13)

Thus one cannot simultaneously take T exponentially small in L to
pay an exponentially large metric constant. This is a constraint on
that certificate strategy, not an impossibility theorem for the native
problem. It also explains why the possibly vanishing UNNORMALIZED
quantity `T L` for sigma<1 does not supply a small normalized kinetic
entropy budget: normalizing a physical interval of length T restores
the factor 1/T, as GDC32 section 4 proves.

## 4. The power regularizer and its limiting parameters

For `s(r)=epsilon r^kappa`, `sigma<kappa<1`, its inner source is
`S=epsilon/(kappa-sigma)`. Using A_Q rather than A_H in the cruder
GDC certificate, (SSD9) and the necessary source-height comparison give

    A_Q/epsilon
       >=c e^(2L) T^(-sigma)/(kappa-sigma).            (SSD14)

Consequently the logarithm appearing in that certificate cannot be
made small by increasing epsilon while preserving the same source
comparison. Decreasing epsilon makes it larger. Taking kappa down to
sigma keeps the source factor in (SSD2) and adds
`log(1/(kappa-sigma))` to (SSD14). Taking kappa up to one makes GDC's
factor `1/(1-kappa)` larger. Allowing kappa to vary with L can optimize
subleading terms but cannot remove the linear-in-L obstruction of
this certificate family.

No lower bound on the actual two-field coefficient cost follows from
(SSD14). In particular a truly position-independent selector has zero
spatial-freezing cost even if this midpoint comparison is expensive,
as SFL32 makes explicit. LSC32 shows that a generic one-field source
bound alone cannot erase logarithmic midpoint costs, but it is not a
calibration of the full complementary native pair.

## 5. A same-law source reserve for a posterior-dependent selector

There is a separate algebraic option which does not require radial
regularization. Let

    q_*=m-(Lambda/2)sign(a_w)

be the pure minimizing row, with any value at a_w=0. For a row q in the
same ellipticity interval, its pointwise excess generator on U is

    E_z(q)=(1/2)int (q-q_*)a_w nu(dw)>=0.             (SSD15)

If the scalar margin proof retains `(lambda/8)A_U`, then imposing

    E_z(q)<=(lambda/16)A_U(z)                         (SSD16)

spends only half this reserve; the original-contact curvature reserve
is unchanged. For example, if q_post is any bounded even row in that
same interval, the blend

    q=(1-theta)q_*+theta q_post,
    0<=theta<=lambda/(8Lambda),

obeys (SSD16), because the full interval width is Lambda and
`E_z(q)<=theta (Lambda/2)A_U`. For a regularized baseline, its already
paid error (SSD1) must be added separately. This is a pointwise
same-law algebraic class, not a transfer of an averaged cost under a
different occupation.

The actual-law construction for a posterior-dependent row still needs
its own measurability, continuity/approximation and feedback-law
existence argument. The signed posterior Brier gain is not controlled
by (SSD16). An averaged version of its constraint must hold under the
actual q-law that is ultimately constructed.

In raw-fold units, adding a deterministic source C alpha becomes a
constant source after division by alpha. Zero birth then gives endpoint
cost O(alpha T) raw and O(T) normalized. The native color gap is only
alpha times `L-2H-...` at fixed metric, so this does not make its
retention probability vanish as alpha tends to zero. An o(alpha)
extra source becomes o(1) normalized, but the existing MAP barrier's
baseline C_0 alpha still remains. Any posterior-selector closure must
use more than this scaling observation.
