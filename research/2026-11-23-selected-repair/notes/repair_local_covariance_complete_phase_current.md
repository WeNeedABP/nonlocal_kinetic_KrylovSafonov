# Complete phase current for an ambiguity-local cap covariance

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **LPC37**.
Status: **exact finite-band phase/current/copy identities and paid phase
approximation terms; independent audit requested**. The localized cap
receiving cross and the signed bilinear copy remain unresolved.

## 1. The proposed new functional and its actual field ledgers

The root proposed this functional to charge gray height only where the
observer has color ambiguity. This note tests its complete current. It
is a NEW functional and is not identified with QRC, QKO or PQP.

Use the same source-feasible actual cap law and fixed terminal as ACP37
(`b05326efae305434232da62cc60ed8a8ceca355e`), the same literal weighted
kernel and positive-age convention as USP37
(`066544f4eded3babe505acc900ebde741d4d5edb`), and PMI37's full physical
kernel increments (`68cb258ad218967e85a6f72472db5ad08a960540`, audit
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`). QRC37's complete product
and actual-copy calculation (`6087ed009d4a9b09f7e37628c709143ababd3f6b`)
was read and used as a template, with all changes below derived anew.

Let h_i=f_i+u, where u is the genuine common future buffer. Thus

    A_q h_i+delta J_i<=-eta,
    0<=f_i<=H, max(f_0,f_1)=H, D=min(f_0,f_1).

Fix a new level L satisfying 2L<H and L>u_0. Define

    a_i=(1-h_i/L)_+, g_i=a_i^2, G=g_0+g_1,
    c=(H+f_0-f_1)/(2H)=1-xi,
    U=(1-c)(1-g_0)+c g_1=1-g_0+c(G-1).                 (L1)

All fields c,U,a_i,g_i lie in [0,1]. At most one a_i is positive, so
G<=1. At a point with G>0,

    omega(c):=c(1-c)<=L/(2H).                            (L2)

Indeed g_0>0 implies f_1=H and c=f_0/(2H)<L/(2H), and g_1>0 is
the symmetric case. The function g(h)=(1-h/L)_+^2 is C^{1,1}; its
bounded second differences justify the full sigma<2 generator by
smooth convex approximation. The kink of a itself need not have a
finite pointwise generator. We use a only in receiving squares.

The convex chain rule gives the EXACT useful lower bound

    A_q g_i >=(2a_i/L)(eta+delta J_i)+Gamma_q(a_i)>=0.    (L3)

To check the square remainder without differentiating the kink of a,
convexity of a gives
g(h')-g(h)-g'(h)(h'-h)>=(a(h')-a(h))^2. At a=0 this is equality.

Put epsilon_L=E[1-G(0,Z_0)]. Since 1-(1-x)_+^2<=2x for x>=0,

    epsilon_L<=2[d_0+u_0]/L<=C M/L,

    E int sum_i A_q g_i dt<=epsilon_L,
    E int sum_i Gamma_q(a_i)dt<=epsilon_L.               (L4)

These bounds follow from G<=1 and L3 on the SAME actual law. The
source buffer frontloads the finite forcing budget. There is no
H/L^2 loss from the wrong cap. ACP additionally supplies

    E int |A_q c|dt<=C M/H,
    E int Gamma_q(c)dt<=C M/H.                          (L5)

## 2. Exact posterior covariance and finite actual copy

At one realized positive kernel k=K exp(-gamma P), write

    p=k*mu, r=k*(c mu)/p, s=k*(U mu)/p,
    m=int k, ell(z,y)=[c(z)-r(y)][U(z)-s(y)].

The proposed phase observable is

    F_loc=m int c U dmu-int [k*(c mu)][k*(U mu)]/p dy
          =int mu(dz)int k(y-z)ell(z,y)dy.               (L6)

It is a conditional COVARIANCE, so ell and F_loc may have either sign.
The two Euler identities are

    int k(c-r)dmu=0,  int k(U-s)dmu=0                   (L7)

at each output. They give D_k F[dk]=int mu int dk ell, while the
two field derivatives are k(U-s) for c and k(c-r) for U.

For any positive receiving kernel k_b, let p_b,r_b,s_b denote its
ACTUAL arrays on the same fields/prior. Completing the bilinear
expression, not a square, gives the finite identity

    F(k_b)-F(k)
       =int mu(dz)int [k_b-k](y-z)ell(z,y)dy
                    -int p_b(y)[r_b-r][s_b-s]dy.        (L8)

USP's actual boundary addition has k_b=w(K*G_b), with w fixed at
the receiving displacement. Hence its complete removed-copy term is

    -Copy F=-int mu(dz)int w C_tK ell dy+D_bilin,

    D_bilin=int variance_intensity(db)
                          int p_b(r_b-r)(s_b-s)dy.       (L9)

D_bilin is SIGNED. It cannot be declared the favorable QRC adaptation
square. For example s=r gives that square, whereas s=1-r reverses its
sign. The original source fields determine s; neither relation may be
imposed in the calculation.

The full finite-copy integral is legitimate. Along any positive kernel
interpolation, |D_k F[dk]|<=||dk||_1 because |ell|<=1. Therefore
|F(k_b)-F(k)|<=||k_b-k||_1. Applying QRC's separate Brier-square
identity to c and to U gives int p_b(r_b-r)^2 and int p_b(s_b-s)^2
each at most 2||k_b-k||_1. Cauchy--Schwarz therefore bounds even
int p_b|(r_b-r)(s_b-s)| by twice that norm. For the actual copy it is bounded by
C min(b kappa^2,1), as in QRC, and its stable variance integral is
finite and bounded by C kappa^sigma. No covariance convolution of
the already weighted k was substituted.

## 3. Complete physical field/kernel product

With the output decisions frozen by L7, the exact field identities are

    A_q ell=(U-s)A_q c+(c-r)A_q U+Gamma_q(c,U),
    Delta ell=(c-r)Delta U+(U-s)Delta c+Delta c Delta U.

Combining the receiving product with the field cross gives

    d/dt E_N F_loc
       =E_N int mu(dz)int dy ell G_(q,N)
          +E_N int mu(dz)int dy k[(U-s)A_q c+(c-r)A_q U]
          +E_N int mu(dz)int q(w)nu(dw)int dy
                                             k' Delta c Delta U
          +E_N int mu(dz)int dy
                       [(c-r)Gamma_q(k,U)+(U-s)Gamma_q(k,c)]
          +E_N D_bilin,                                  (L10)

where k'=k(y-z-L_t w), and the literal kernel current is

    G_(q,N)=K partial_t w+L_q(Kw)-w C_tK.                 (L11)

All current and receiving fields are those of this actual common law.
Neither c nor U is declared passive. L10 keeps every full stable mark.

## 4. Source-sign errors include inactive-source births and are small

The exact material identity from L1 is

    A_q U=-(1-c)A_q g_0+c A_q g_1
                              +(G-1)A_q c+Gamma_q(c,G). (L12)

Define nonnegative local coefficients

    theta_0=r(1-c), theta_1=(1-r)c.

Then the g-source coefficients in (c-r)A_q U are theta_i-omega(c).
The source-sign error is therefore omega(c)(A_q g_0+A_q g_1).
It is NOT enough to observe L2 at active sources, since A_q g_i can
be positive at an inactive source through incoming receivers.

Here is an all-receiver bound for that error. At a source with G>0,
L2 gives omega(c) A_qG<=L A_qG/(2H). At a source with G=0, both
g_i and their first source derivatives vanish, so

    A_qG=int q(w)G(z+L_t w)nu(dw).

Whenever its receiving G is positive, the receiver satisfies L2 and
the Lipschitz bound for omega gives

    omega(c(z))<=L/(2H)+|Delta c|.

At that inactive source G'=sum_i(Delta a_i)^2. Hence, using L4--L5,

    E int omega(c)A_qG dt
       <=(L/(2H))epsilon_L
          +E int q |Delta c|sum_i(Delta a_i)^2 nu(dw)dt
       <=C M/H+C M/sqrt(HL).                            (L13)

The last step uses |Delta a_i|<=1 and actual Cauchy--Schwarz. It
does not bound paired curvature by a first-increment square. Thus the
inactive births have a paid error even without a sharper height-entropy
ledger.

The remaining source terms in L12 are also paid:

    E int |Gamma_q(c,G)|dt<=C M/sqrt(HL),
    E int |A_q c|dt<=C M/H.                              (L14)

Here |Delta g_i|<=2|Delta a_i|. Likewise
|Delta U|<=|Delta c|+|Delta g_0|+|Delta g_1| gives

    |E_N int mu int q int k' Delta c Delta U|
             integrated in t <=C M/H+C M/sqrt(HL),       (L15)

because int k' dy=m_N<=1. There is no posterior weight in this step.

## 5. Exact mixed-field separation and its paid phase errors

Use the exact receiving identity

    Delta U=-(1-c)Delta g_0+c Delta g_1+(G'-1)Delta c.

It yields

    (c-r)Gamma_q(k,U)
      =sum_i theta_i Gamma_q(k,g_i)
           -omega(c)Gamma_q(k,G)
           +(c-r)int q Delta k (G'-1)Delta c nu(dw).     (L16)

The last term and (U-s)Gamma_q(k,c) are actual Delta c products.
PMI's full L1 kernel increment, L5 and Cauchy--Schwarz bound their
time integral down to age epsilon by

    C sqrt[(M/H)log(T/epsilon)].                         (L17)

For the middle term, whenever Delta G is nonzero, either the source
or the receiver has G>0. Consequently

    omega(c)|Delta G|
                 <=[L/(2H)+|Delta c|]|Delta G|.          (L18)

The part with L/(2H), again by PMI and L4, costs

    C (L/H)sqrt[(M/L)log(T/epsilon)].                    (L19)

For the other part use int|Delta k|dy<=2 and the actual energies L4--L5;
it costs C M/sqrt(HL). This controls the complete receiving product,
not a frozen source weight.

Combining L10--L19 gives the precise reduction

    F_loc'(t)
       =E_N int mu(dz)int dy ell G_(q,N)
          +sum_i E_N int mu(dz)int dy theta_i
                                   [k A_q g_i+Gamma_q(k,g_i)]
          +E_N D_bilin+error,                            (L20)

where the error is a signed integrable measure whose total variation
on [0,T-epsilon] is at most

    C M/H+C M/sqrt(HL)
      +C sqrt[(M/H)log(T/epsilon)]
      +C (L/H)sqrt[(M/L)log(T/epsilon)].                 (L21)

At L proportional to log H and a polynomial terminal age, these are
R-independent H-to-a-fixed-positive-power errors. L20 is an exact
decomposition with a proved error bound; it is not a positive-current
estimate for its first three terms.

## 6. The genuine retained source squares and the unresolved cross

Using L3 in the second line of L20, the local source/receiving terms
are bounded below by

    J_loc +sum_i E_N int mu(dz)int dy theta_i
        int q(w)[k'(Delta a_i)^2+2a_i Delta k Delta a_i]nu(dw),

    J_loc=(2/L)sum_i E_N int mu(dz)int dy
                             k theta_i a_i(eta+delta J_i)>=0. (L22)

The receiving square k'(Delta a_i)^2 is nonnegative and all marks
are retained. The other term contains Delta a_i, not Delta c. Its
unweighted energy is O(1/L), so applying L17 to it without the
localized source information would give
sqrt(log(T/epsilon)/L), which is order one at the native scale
log(T/epsilon) comparable to L. That shortcut is not sufficient.

Nor does a naive Young inequality against the receiving square solve
the full-tail problem: its remaining kernel weight is
(Delta k)^2/k'. Already for a Gaussian, its output integral grows
exponentially in kappa^2|w|^2, and its large stable-mark integral
diverges. A legitimate comparison must keep the favorable incoming
term or use the actual decision/source structure before estimating.

The bilinear copy in L9 is a second real obligation. It is not a
positive square, and no near-full decision reserve is asserted merely
from L22. The complete constant-floor calculation must retain this
bilinear decision adaptation and the localized field variation.

Finally ell in L20 is signed. A pointwise lower bound for G_(q,N)
from CPC/GSC cannot be multiplied by ell to produce a lower bound
for its first term. The old positive-loss argument from QRC does
not transfer unchanged to this covariance functional.

## 7. Height-gradient and actual-law interfaces

There is a useful new gradient fact, despite the signed covariance.
At fixed N and decisions, let v=G-1 and

    B_z=int k[(U-s)+(c-r)v]dy,       |B_z|<=2m_N.

The complete height derivatives of the new first variation are

    b_0=B_z/(2H)-(2a_0/L)int k(r-c)(1-c)dy,
    b_1=-B_z/(2H)-(2a_1/L)int k(c-r)c dy.                (L23)

If a_i>0, L2 applies. Decomposing each last coefficient into theta_i
minus omega(c) proves

    (b_i)_+<=2m_N/H<=2/H.                               (L24)

If a_i=0 its last term vanishes and the same bound is immediate.
Thus the loss of height monotonicity is at most O(1/H), even though
the favorable own-feature derivative is of size 1/L. Any use of
this fact in a source completion must still charge the positive
gradient against the actual |A_q h_i| ledger.

For completeness, an ACTUAL tag-blind optimizer can be constructed
for this phase functional at the same fixed finite band. Its marginal
Euler test is simply

    Psi_N(t,z;mu)=int k_N(y-z)[c(z)-r_N(y)][U(z)-s_N(y)]dy.

It is bounded in absolute value by one. Both field functions are
bounded continuous, and the positive weighted kernel obeys exactly
the weak-marginal/local-continuity argument verified in QKO37
(`111ac9a40127c5d79e377ffae7a4770a8d177a1e`). Thus the averaged RAW
annular objective E_N delta_w^2 Psi_N satisfies SLO's stated generic
premises. Its regularization, lagged marginal, full-floor thinning and
value-gap limit provide a NEW actual common phase row optimizing
THIS objective under the original cap constraints. No conditional
tag density is inserted into the selector; c and U are phase fields.
The previous QKO or immutable-tag optimizer is not reused.

All estimates in L3--L24 hold on that genuine source-feasible law.
They also hold on any other admitted actual common law without an
optimality assertion. Coarse/fine values of the new functional and a
closing estimate for the first three terms of L20 are separate
obligations. This note supplies neither an overlap theorem nor a
resolution of the unrestricted target.
