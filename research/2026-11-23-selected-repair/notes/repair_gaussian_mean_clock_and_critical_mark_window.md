# GMC37: the Gaussian mean clock localizes the rough remainder to critical marks

Date: 2026-11-23. Author: `/root/established_results`.

Status: **PROVED same-prior all-mark localization**. The small and very
large physical mark regions cost arbitrarily small multiples of
`p^(sigma/2)kappa^sigma`, while the original full BRH floor remains
untouched. The only possibly nonvanishing rough reassignment is an
explicit mean term on a genuine critical mark annulus. That term is
not paid in this note.

The small-mark Gaussian mean estimate was independently obtained by
the root and this author; the root also pointed out its global-r
extension. The same-prior noise moment was checked independently by
the frontier agent. This note combines those calculations with SMR's
exact large-mark mass identity into one allocation.

## 1. Exact sources and the original weighted Gaussian source

Read the full SMR37 source,
`challenge_paired_gaussian_base_reassignment_clock.md`,
blob `3e7b87fd599ed4f6ff4447963bf4e29df4ccc220`; BRH37,
blob `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`; RCD37,
blob `445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`; and the same-prior
Gaussian moment calculation in LFC37,
blob `7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`.

Let mu be the actual finite prior of mass M. Let nu=g mu, with
0<=g<=G and a nonzero colored slot; a zero slot is omitted. Fix a
positive Gaussian and write

    P=K_Gamma mu,       A=K_Gamma nu,       R=A/P,
    B=K_Gamma^*(R^(p-1)),       C(z)=g(z)B(z),
    rho_z(dy)=K_Gamma(y-z)R(y)^(p-1)dy/B(z),
    xi=Gamma^(-1/2)(y-z),       m_z=E_(rho_z)xi,
    0<p<=1/4,       epsilon=p/(2-p).                  (G1)

The physical map satisfies L^T Gamma^(-1)L=kappa^2 I. The
increment-even ORIGINAL row lies in a_0<=q(z,w)<=b_0 and Q=b_0-a_0.
All expectations in G1 keep the actual old Euler source weight;
rho_z is not an ordinary Gaussian law.

For h=Lw, r=|Gamma^(-1/2)h|=kappa|w|, put

    T_+(z)=[B(z)/B(z+h)]^epsilon,
    T_-(z)=[B(z)/B(z-h)]^epsilon,
    M_+=T_+^((2-p)/(1-p)),
    M_-=T_-^((2-p)/(1-p)).                            (G2)

These are exactly SMR's unconstrained receiver ratios and their
negative-power normalizations, not refitted feature fields.

## 2. A Gaussian exponential moment under the ACTUAL Euler source

For 0<lambda<1/2, Holder at the original output gives

    K[g exp(lambda p|xi|^2)mu]
       <=A^(1-p) [K(g exp(lambda|xi|^2)mu)]^p.

Multiplying by R^(p-1), integrating over output, and applying
Holder once more yields

    int C(z)E_(rho_z) exp(lambda p|xi|^2)dmu(z)
       <=M^(1-p)[int nu(dz)int K(y-z)
                                  exp(lambda|xi|^2)dy]^p
       <=G^p M(1-2lambda)^(-np/2).                   (G3)

Tonelli justifies these nonnegative integrals. Jensen also gives

    int C exp(lambda p|m_z|^2)dmu<=C_(n,lambda)G^p M. (G4)

No bound on the original source positions, conditional rarity, or
posterior density has been used. In particular G3 remains valid for
an intrinsic-floor slot g=u^k+e with G<=2, uniformly in e.

## 3. Exact bound for the dangerous paired receiver mean

The Gaussian translation identity and Jensen give

    B(z+h)/B(z)=E_(rho_z)exp(xi.hat_h-r^2/2)
                  >=exp(m_z.hat_h-r^2/2),
    hat_h=Gamma^(-1/2)h.

The sign of hat_h is reversed for z-h. Hence

    T_++T_-<=2exp(epsilon r^2/2)cosh(epsilon m_z.hat_h).
                                                               (G5)

Using epsilon<=p, `cosh x-1<=x^2 exp(|x|)/2`, and

    epsilon r |m_z| <= (lambda p/2)|m_z|^2+C_lambda p r^2,

one obtains from G4

    int C(T_++T_--2)_+dmu
       <=C_n G^p M p r^2 exp(C_n p r^2)              (G6)

for EVERY r>=0. The factor |m_z|^2 produced by cosh is paid by
`x exp(lambda x/2)<=C_lambda exp(lambda x)` with x=p|m_z|^2;
it costs 1/p, which is multiplied by epsilon^2<=p^2. The remaining
Gaussian prefactor contributes the same `p r^2 exp(C p r^2)`.

This is the positive part needed in SMR: its small-mark mean is
`(2-p)int C(q-a_0)(2-T_+-T_-)dmu`, so its negative part is
bounded by Q times G6. The opposite sign is favorable.

## 4. Every subcritical physical mark is paid without a new source law

SMR's small-mark reassignment formula is algebraically valid for
all r; its error is `p Q G^p M r^2`. Combining it with G6 gives

    S_pair(w)>=a_0 Bcal_pair(w)
                  -C Q G^p M p r^2 exp(C p r^2).      (G7)

Here S_pair is the original relaxed row completion, and Bcal_pair
is the SAME full BRH constant-row relaxed pair. The actual true
receiving surplus and any retained source/map birth have not been
used in G7.

Let 0<eta<=1. Integrating G7 on `r<=eta/sqrt(p)` against the
full stable measure gives the explicit error

    C_(d,sigma,n) Q G^p M p^beta kappa^sigma
                                  eta^(2-sigma)exp(C eta^2),
    beta=sigma/2.                                    (G8)

This includes the singular origin and every physical direction.
For example, r<=p^(-a), a<1/2, has normalized error
O(p^((1-beta)(1-2a))). Thus the previously problematic paired
small mean is paid on any genuinely subcritical mark scale.

## 5. The very large physical tail is small with its actual mass

SMR's exact negative-power identities give

    int C M_+ dmu<=G^p M,
    int C M_- dmu<=G^p M,
    int C dmu<=G^p M.                                (G9)

In its large-mark formula the nonnegative term is

    Pos_large=int C(q-a_0)[Phi(T_+)+Phi(T_-)]dmu,
    Phi(T)=1+(1-p)T^((2-p)/(1-p))-(2-p)T>=0,

and the signed term is

    Mean_large=(1-p)int C(M_++M_--2)(qhat_w-q)dmu,    (G10)

where qhat_w is the ACTUAL posterior base-row average, then
averaged under the old rho_z. Both qhat_w and q lie in [a_0,b_0].
The remaining fluctuation is at most pQ int C(M_++M_-)dmu.

Thus G9 gives, for every mark,

    S_pair(w)>=a_0 Bcal_pair(w)-C Q G^p M.            (G11)

For R_big>=1 the entire tail `r>=R_big/sqrt(p)` therefore costs

    C_(d,sigma)QG^pM p^beta kappa^sigma R_big^(-sigma).
                                                               (G12)

No pointwise upper bound on M_+ or M_- is assumed. Their possibly
large values are integrated with their exact original Euler weights.

## 6. One complete critical-window allocation

Use G7 on r<eta/sqrt(p), the exact large-mark formula on the
critical window

    W_crit={eta<=sqrt(p)kappa|w|<=R_big},              (G13)

and G11 beyond it. On common finite annuli, then in the justified
combined-current limit, this yields

    int S_pair dm
       >=a_0 int Bcal_pair dm
          +int_(W_crit)[Pos_large+Mean_large]dm
          -C Q G^p M kappa^sigma {
               p^beta[eta^(2-sigma)exp(C eta^2)+R_big^(-sigma)]
                         +p^(1+beta)eta^(-sigma)}.   (G14)

The last term is the literal fluctuation on the critical window,
bounded by its entire outer tail starting at eta/sqrt(p). Every
physical mark has been accounted for once. The nonnegative true
receiving and source/map resources may be added to the left and
retained unchanged on the right.

For fixed eta,R_big, the last error divided by p^beta kappa^sigma
vanishes as p tends to zero. Afterwards eta can be made small and
R_big large. Alternatively choose a slow diagonal with
eta(p)->0, R_big(p)->infinity and p eta(p)^(-sigma)->0.
All these statements are uniform in the original finite prior,
its feature rarity, and the source-dependent bounded row.

The BRH floor in G14 is the ORIGINAL full floor on all marks.
Its positive Fisher reserve can be used once; it has not been
replaced by a packet posterior or restricted to a favorable subset.
As in BRH/SMR, an individually extended nonnegative reserve is
never subtracted from an independently infinite signed expression.

## 7. The remaining obligation is genuinely critical

G14 is not a complete-current theorem: Mean_large in the critical
window still has its sign, its actual posterior row difference,
and its actual Euler amplification. Pos_large, true receiver
surplus, the full source curvature/nonlinear birth, and raw
optimality are the remaining resources for it.

This localization is consistent with SPO's subcritical logarithmic
defect and RCS's critical rare-center calibration. It neither
refutes those examples nor transfers them to a native history.
It sharpens the positive task: prove the required selected/source
payment on the compact normalized critical annulus G13, while
retaining the fixed native collar and the declared source law.

The unrestricted regularity target remains open.
