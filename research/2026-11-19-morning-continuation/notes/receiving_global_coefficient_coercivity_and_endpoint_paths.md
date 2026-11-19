# Global coefficient coercivity and two-endpoint full-tail paths

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **GCE32**, version 1.
Status: written auxiliary inequalities; independent audit requested.
This is a coefficient-only comparison, not a global triangle inequality
for the full small-power Bregman form. Infinite same-mark complexity remains.

## 1. Provenance and the exact additional statement

The bounded Hilbert-factor adjoint entropy class was already treated in
HFA, research/legacy-root/notes/2026-10-27a/hilbert_factorization_adjoint_entropy_20261027a.md,
blob c925537ab77f4b2a0c4c42ca44f89dcf37324e93. I read that complete
source here. Its factor-norm obstruction explicitly shows why stable
comparability does not put an arbitrary row in that class.

TSA version 2, blob 8fb435cafe4fab800edaa3892540d08d269b0fa7, describes
the oblique-jump geometry and the shifted-prior problem for a one-ended
coefficient energy. CPE32 supplies a ratio-local triangle bound for the
whole small-power Bregman form. RPI32 supplies a global one-sided
coefficient Jensen gap.

The present clarification combines a stronger GLOBAL symmetric
coefficient-only lower bound with a two-ENDPOINT path weighting.
The latter observation was communicated by /root in this window.
No bound for the whole Bregman form without density moderation is asserted.
No new solution of the already established Hilbert-factor class is claimed.

## 2. A uniform global coefficient lower bound

Let H be a real Hilbert space, and let K be a convex subset such that

    lambda_B<=||B||<=Lambda_B for all B in K,
    0<lambda_B<=Lambda_B<infinity.                     (GCE1)

A positive half-space condition <B,e>>=lambda_B together with the upper
norm bound is sufficient. A bounded arbitrary feature A can be embedded
as B=(1,A), giving lambda_B=1 and a finite Lambda_B.

For 1<gamma<=3/2 set

    Phi_gamma(f,q)=||q||^2 f^(gamma-2),    q=fB,
    D_gamma(Z,Z')=<gradPhi(Z')-gradPhi(Z),Z'-Z>.         (GCE2)

Then, for all f,f'>0 and B,B' in K,

    D_gamma((f,fB),(f',f'B'))
       >=c_B (f^gamma+(f')^gamma)||B-B'||^2,
    c_B=lambda_B^2/(56 Lambda_B^2).                   (GCE3)

The constant is independent of gamma as gamma decreases to one.
There is no comparison assumption between f and f'.

### Proof

By homogeneity and symmetry take f=1, f'=r with 0<r<=1.
Along the straight segment in the (f,q) coordinates write

    f_s=1-s+s r,
    B_s=[(1-s)B+s r B']/f_s,
    partial_s B_s=r(B'-B)/f_s^2.                      (GCE4)

Every B_s lies in K. For a general variation df=f A,
dq=f(BA+C), direct differentiation gives

    D2Phi[(df,dq)]^2
      =f^gamma[gamma(gamma-1)||B||^2 A^2
                       +4(gamma-1)A<B,C>+2||C||^2].
                                                               (GCE5)

In the coordinates sqrt(gamma-1)||B|| A and the component of C
parallel to B, the matrix is
[gamma,2sqrt(gamma-1);2sqrt(gamma-1),2].
Its determinant is 2(2-gamma)>=1 and its trace is at most 7/2.
Thus its smallest eigenvalue is at least 2/7. Orthogonal components
of C have coefficient 2. Integrating along (GCE4) yields

    D_gamma >=(2/7) [
       lambda_B^2 (1-r)(1-r^(gamma-1))
       + I_(gamma,r)||B-B'||^2 ],
    I_(gamma,r)
       = r^(gamma-1)(1-r^(3-gamma))/[(1-r)(3-gamma)].
                                                               (GCE6)

At r=1 the continuous interpretation is used. Since 3-gamma lies
between 3/2 and 2,

    I_(gamma,r)>=(1/2)r^(gamma-1).                    (GCE7)

Also ||B-B'||<=2Lambda_B. Put beta=lambda_B^2/(4Lambda_B^2).
The bracket in (GCE6) is at least

    [beta(1-r)(1-r^(gamma-1))+(1/2)r^(gamma-1)]
                                                  ||B-B'||^2.
                                                               (GCE8)

If r<=1/2 this coefficient is at least beta/2. If r>=1/2 then
r^(gamma-1)>=1/sqrt(2), so the same bound holds. Consequently

    D_gamma>=lambda_B^2/(28Lambda_B^2) ||B-B'||^2.

Undoing the normalization gives this constant times
max(f,f')^gamma. Since the maximum power is at least half the sum,
(GCE3) follows.

All calculations are Hilbert-space directional calculations and use
only the norm and inner product. No component count occurs. The
coefficient lower bound at gamma=1 is even simpler:
D_1=(f+f')||B-B'||^2 exactly.

## 3. Full-tail two-endpoint directional comparison

Let P(z)>0 and B(z) in K be arbitrary measurable fields on R^(2d).
Set Z(z)=(P(z),P(z)B(z)). For a phase Levy measure mu put

    D_mu[Z]=(1/2)int dz int D_gamma(Z(z),Z(z+e))mu(de).

For a linear map D:R^d->R^(2d), put

    E_D^min(P,B)
       =int dz int min(P(z),P(z+Dw))^gamma
                            ||B(z+Dw)-B(z)||^2 nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                            (GCE9)

All these quantities are nonnegative extended integrals.

Fix two distinct real slopes u,v, and write D_s w=(s w,w).
Define

    c1=-v/(u-v),       c2=u/(u-v);
    D_0 w=D_u(c1 w)+D_v(c2 w).                        (GCE10)

Then

    E_(D_0)^min(P,B)
      <=(2/c_B)[|c1|^sigma D_((D_u)_*nu)[Z]
                       +|c2|^sigma D_((D_v)_*nu)[Z]]. (GCE11)

This is a full-tail estimate without kernel moderation or a receiving
density ratio.

Indeed, set z'=z+D_0w and y=z+D_u(c1w). Pointwise,

    min(P(z),P(z'))^gamma ||B(z')-B(z)||^2
      <=2P(z)^gamma||B(y)-B(z)||^2
                      +2P(z')^gamma||B(y)-B(z')||^2.  (GCE12)

The second term is rebased at z', the OTHER ORIGINAL ENDPOINT.
It is not rebased at the intermediate y with an imported weight.
Changing variables z->z' and marks w->-c2w leaves exactly a
source-weighted D_v energy. The first term similarly gives D_u with
the stable rate factor |c1|^sigma.

For any symmetric phase Levy measure, translation invariance gives

    int P(z)^gamma||Delta_e B(z)||^2 mu(de)dz
       =(1/2)int [P(z)^gamma+P(z+e)^gamma]
                                     ||Delta_e B(z)||^2mu(de)dz
       <=c_B^(-1)D_mu[Z].                            (GCE13)

Combining these identities proves (GCE11). Tonelli suffices; no finite
energy premise or omitted small/large mark range is needed.

For gamma=1, (GCE13) is an equality with c_B=1, without requiring the
positive-cone lower norm assumption. Thus the endpoint-minimum Shannon
coefficient energy has an especially direct full-tail comparison.

## 4. Application to the precise triangular observer

Use TAF32's observer M_h with power m>=1. Average (GCE11) over

    u in [-h/4,-h/8],       v in [-3h/4,-5h/8],

with each interval's normalized uniform measure. The coefficients in
(GCE10) have absolute values at most 2. The slope density of
(m/h)M_h is at least (am/h)4^(-m) on both intervals. Therefore

    E_(D_0)^min(P,B)
       <=[16*2^sigma*4^m/(c_B a m)] (m/h)D_(M_h)[Z].   (GCE14)

The displayed constant is deliberately loose and explicit. An analogous
bound by D_(A_h)[Z] follows because its slope density is bounded below
on those same separated intervals. At every fixed h the SAME P,B
appear in both sides. If P=mu*K_h and B=(b mu)*K_h/P for one fixed
bounded latent feature b, then

    D_(A_h)[Z]=-partial_h int Phi_gamma(P,PB).

That derivative holds with the original prior and feature fixed.
No physical derivative of an arbitrary b is asserted.

## 5. Scalar Shannon Young inequality and its distinction from power entropy

Let P>0 and b_w in [lambda0,Lambda0], lambda0>0, be the observed
residual physical row. For the scalar Shannon entropy Phi(P)=P log P,
the signed physical current is

    J=-(1/2)int Delta_w log P Delta_w(b_w P) nu(dw)dz.   (GCE15)

As in TAF23, split
Delta(bP)=b_at_larger_density Delta P+min(P,P')Delta b.
The exact scalar derivative bound is

    min(P,P')^2 (log P'-log P)/(P'-P)<=min(P,P').        (GCE16)

Young's inequality gives

    J<=-(lambda0/2)D_(nu0)^Shannon[P]
          +(1/(4lambda0))int min(P,P')|Delta_w b_w|^2nu(dw)dz.
                                                               (GCE17)

The Shannon version has NO small factor gamma-1. In the small-power
version that factor is present, as proved in TAF25; GCE3 and GCE11
show that the corresponding fixed-feature coefficient comparison
can still be global and uniform as gamma decreases to one.

## 6. Exact remaining mark and source restriction

If b_w(z)=<B(z),c(w)> with one fixed finite or Hilbert-valued feature B
and sup_w||c(w)||<=C, then the diagonal coefficient square is bounded
by C^2 E_(D_0)^min(P,B). Adding a constant coordinate to B supplies
(GCE1) if necessary. This is the already known bounded-factor setting.

For a general row, b_w is a DIFFERENT observed latent feature for every
physical mark w. Substituting B=B_w into the pointwise path and then
integrating w retains the label w on both path legs. After the mark
change, that label is B_(newmark/c1) or B_(newmark/c2), not one fixed
coefficient field whose auxiliary potential derivative can be used.
Integrating a separate full energy for every w would have infinite
Levy-label mass. No such integration is justified by GCE11.

Likewise, the physical evolution of the coefficient feature has its
own source unless a common forward equation is actually supplied.
GCE32 removes a shifted-prior obstacle for endpoint-minimum, fixed-feature
energies. It does not pay the generic same-mark diagonal, its mark-entry
faces, or the native signed covariance current.
