# Zero-ridge affine risk after the actual conditional-spread theorem

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **ZAF26**, version 2.
Status: complete scoped candidate; independent audit requested.
The exact residual-pressure transport remains OPEN.

MAL's every-output covariance floor permits an actual zero-ridge
affine regression ledger at positive raw-position observation scale.
For original immutable bits it also supplies a quantitative nonlinear
coarse-face lower bound. The complete physical collision has a bounded
clock; the sole ordinary transport term is the third residual-pressure
current displayed below. No source sign is added.

## 1. Same-law scope

Use the actual constructed smooth full natural law of KCS/MAL,
including X'=V, every jump, the canonical drift, and the unchanged
raw-position Student observation Y=X+epsilon Z. Keep epsilon>0 fixed
during physical differentiation and retain a fixed elapsed-time buffer.

Assume the full actual p_0>3 velocity moment required by NVR/BCV for
transport legality. NML can supply it in its direct dimension range
or after a fixed-dimensional complete native rebuild. No projection
of a transformed law is used.

Write m(y) for the output density, E_y for its conditional law, and

    vbar=E_y V,  A=V-vbar,
    Sigma=E_y[A tensor A],
    u=E_y U,     c=E_y[(U-u)A].

Here 0<=U<=1 is the SAME actual future harmonic field, before its
reward strip. Let W_U=E Gamma_Q U be its actual ordinary work.
MAL26 v2 gives the uniform-in-y lower bound

    Sigma(y)>=kappa_epsilon Id,
    kappa_epsilon=c Phi_sigma(epsilon)>0,             (ZAF1)

where Phi_sigma is epsilon, epsilon log(1/epsilon), or
epsilon^(2/(1+sigma)) according as sigma<1, sigma=1, or sigma>1.
All constants below retain this positive floor explicitly.

## 2. Exact zero-ridge value and fixed-scale legality

The unpenalized affine predictor and its risk are

    b=Sigma^(-1)c,
    a=u-b dot vbar,
    F=a(Y)+b(Y) dot V,
    e=U-F,
    R_U=E e^2
       =E U^2-int m[u^2+c^T Sigma^(-1)c].             (ZAF2)

The conditional normal equations are

    E_y e=0,             E_y[e A]=0.                  (ZAF3)

Although a can be unbounded in y, F is the actual L2 orthogonal
projection onto the conditional affine-velocity subspace. In
particular E F^2<=E U^2, and the value and normal equations are
well defined.

Schur's inequality gives b^T Sigma b<=Var_y U<=1/4. The Student
relative spatial score is bounded by C/epsilon. Differentiating
centered moments gives, in quadratic-form norms,

    ||Sigma^(-1/2)(partial_j Sigma)Sigma^(-1/2)||
                                        <=C/epsilon,
    |Sigma^(-1/2)partial_j c|<=C/epsilon.

The cancellations of derivatives of the conditional means use
E_y A=E_y(U-u)=0. Thus

    |b|<=C kappa_epsilon^(-1/2),
    |grad_y b|<=C epsilon^(-1)kappa_epsilon^(-1/2).    (ZAF4)

Also |partial_j vbar|<=C epsilon^(-1)sqrt(tr Sigma).
These bounds follow directly from the actual output kernel and its
current moments; no coefficient derivative or frozen conditional
law appears.

At fixed epsilon, the transport terms below are bounded by a
constant times 1+E|V|^3, using conditional Jensen and ZAF4.
The full jump terms are bounded by actual W_U and the second
moment, using NVR's full-tail estimates

    |L_Q V|<=C<V>,       tr Gamma_Q(V)<=C<V>^2.

A localization followed by the p_0>3 bound therefore justifies the
complete ledger and removes spatial/velocity boundary cutoffs.
Equivalently one may use NVR and send BOTH its covariance penalty
and its Euclidean ridge to zero at FIXED epsilon, with ZAF1--4
giving domination.
No uniform zero-noise current limit is asserted.

## 3. Complete physical collision with a bounded clock

The full reverse physical collision is exactly

    C_U=2E[e b(Y) dot L_Q V]
           -W_U+2E[b(Y) dot Gamma_Q(U,V)]
           -E[b(Y)^T Gamma_Q(V)b(Y)].                (ZAF5)

This can be checked without taking any ridge limit. For frozen
current a,b the harmonic generator formula gives
2E[e L_Q F]-E Gamma_Q(U-F); since F is affine in V, expansion
gives ZAF5. Optimizer time derivatives vanish by ZAF3.

NVR's directional full-natural sector inequality is

    |b dot L_Q V|^2<=C_L b^T Gamma_Q(V)b.

Apply Young with coefficient 1/4 to the first term, and coefficient
1/2 to the mixed work. Since E e^2=R_U EXACTLY, one obtains

    BOX:
    C_U<=4 C_L R_U+W_U
                  -(1/4)E[b^T Gamma_Q(V)b].          (ZAF6)

The clock is independent of epsilon and of any ridge. It uses
ordinary actual work, not a fresh product receiving energy trace.

For an immutable original bit I, the corresponding physical work
and cross work vanish, and the stronger estimate is

    C_I<=2 C_L R_I
                  -(1/2)E[b_I^T Gamma_Q(V)b_I].      (ZAF7)

Fourier independently observed the stronger general normalized-ridge
identity E tilde_e^2<=P in NVR, which recovers a bounded clock as its
covariance penalty tends to zero. ZAF5--7 are the direct zero-penalty
case, derived here without importing a singular coefficient limit.
NVR's earlier 1/rho bound resulted from comparison with raw scalar
risk; it is not an intrinsic divergence of this physical current.

## 4. The entire ordinary transport is still a third-pressure term

For the SAME current optimizer define

    H_(j,i)(y)=E_y[e A_j A_i].

The complete ordinary identity is

    -dR_U/dt = T_U+C_U,

    BOX:
    T_U=2 int m(y) sum_(j,i)
                       H_(j,i)(y) partial_j b_i(y)dy. (ZAF8)

There is no leading scalar-current or velocity-mean-gradient term
at exactly zero covariance penalty and zero Euclidean ridge.

A direct derivation is useful. The reverse transport envelope gives
2E[e V dot grad_y(a+b dot V)]. ZAF3 implies E_y(eV)=0,
so the intercept-gradient term vanishes. Expanding
V=A+vbar in E_y(e V_j V_i) removes both mean terms by ZAF3 and
leaves exactly H. Thus ZAF8 retains every term; it does not
omit the nonzero mean-gradient term at POSITIVE ridge.

This current has no sign. ZAF1 supplies coefficient bounds but does
not pay T_U uniformly as epsilon tends to zero. In particular, a
finite covariance floor at each noise scale is not a replacement
for an estimate on this signed residual-pressure transport.

## 5. Quantitative original-bit coarse coercivity

Let I be an ORIGINAL birth-measurable immutable bit. Its two color
sublaws follow the same actual full row with the same positive
elapsed-time buffer. MAL's homogeneous color statement gives

    Sigma_i(y)>=kappa_epsilon Id,   i=0,1,

whenever that color has positive conditional mass.

Put p=P(I=1|Y=y), r=p(1-p), D=vbar_1-vbar_0 and

    W=(1-p)Sigma_0+p Sigma_1.

For 0<p<1,

    Sigma=W+r D tensor D,       c=r D,
    W>=kappa_epsilon Id.

Sherman--Morrison, or direct rank-one inversion, gives the EXACT
conditional affine risk

    R_I(y)=r/[1+r D^T W^(-1)D]
           >=kappa_epsilon r/
                          [kappa_epsilon+r|D|^2].    (ZAF9)

At p=0 or 1 both risks vanish, so no normalization is needed there.

Let

    B_I=int m r,      M_2=E|V|^2.

Since r|D|^2<=tr Sigma and r<=1/4, Cauchy--Schwarz with weight m r
yields

    R_I>=kappa_epsilon B_I^2/
       [kappa_epsilon B_I+int m r^2|D|^2]

and hence

    BOX:
    R_I>=kappa_epsilon B_I^2/
                         [kappa_epsilon B_I+M_2/4]. (ZAF10)

Thus a positive raw-position scalar coarse face at a FIXED positive
epsilon and a uniform actual M_2 imply a positive affine coarse
face without a penalty. This is nonlinear coercivity, not a uniform
pointwise comparison R_I>=c B_I as epsilon goes to zero.

For two SAME-prior square-integrable target fields U,G, orthogonal
projection gives

    |sqrt(R_U)-sqrt(R_G)|<=sqrt(E|U-G|^2).            (ZAF11)

Consequently the native near-bit fidelity transfers the coarse
value from I to U whenever the same observation and timing have
that verified coarse face. The upper bound R_U<=Var(U|Y), integrated,
preserves any fine budget already established for THIS raw-position
observation. No TBC/joint-copy fine face is silently relabeled.

## 6. Literal source and birth identities

For a genuine eta-product birth with immutable spatial bit I,
fresh V is independent of (I,X,Y). Thus c_B=0 exactly and

    R_B(I)=B_B(I),        F_B(Y,V)=E_B[I|Y].          (ZAF12)

This is the ordinary product prior; no old parent is inserted in
the predictor. For a source family the exact original birth record
and actual parent remain part of its law.

More generally, suppose a law evolves with an additional renewal
term h^(-1)(B-nu), and its current affine optimizer F_nu is legal.
At a fixed target field, the complete reverse source contribution is

    S=h^(-1)[R_nu-R_B-E_B(F_nu-F_B)^2].              (ZAF13)

This follows from the optimizer envelope and the exact source
orthogonality of F_B. It retains both current and incoming priors.
The last term is nonpositive, but the first difference is unsigned.

ZAF13 is an algebraic identity at laws where the displayed values
and optimizers exist; it does not assert that an arbitrary recent
mixture automatically has MAL's fixed-age lower floor. Nor does it
replace the renewal law by the ordinary cohort used in ZAF1.

At a literal product birth the incoming risk in ZAF13 is the raw
source Brier value by ZAF12. Therefore the new zero-ridge access and
coarse coercivity do not remove the previously identified old-parent
source/transport obligation.

## 7. Provenance and exact remaining gate

Dependencies inspected in full:

- MAL26 v2, 339fb2fb8f461747a991a78c011f0af2b1660066:
  actual every-output covariance and original-color floor.
- NVR26 v1, 9076534d2c74641282dcd294fae3d4d1a6f0c625:
  directional full-natural drift sector, complete positive-ridge
  covariance/transport identities and actual moment legality.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  actual moments and fixed-dimensional full-rebuild restrictions.

The zero-ridge physical calculation was independently noticed by the
author and Fourier while testing MAL. Fourier owns the sharper
all-covariance-penalty comparison. The distinct addition here is
MAL's exact coarse-face bound ZAF9--10 and fixed-positive-noise
legality of the resulting ordinary zero-ridge ledger. The inherited
URM/BCV affine regression constructions are not claimed new.

What is now explicit is one unsigned term, ZAF8, for the ordinary
cohort. A native propagation proof still needs to control that
current together with the SAME observation's faces, or to retain
and pay the literal source ZAF13 if a recent population is used.
No full Holder theorem, source sign, or unsmoothed overlap follows
from the present calculation.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1. It makes the inherited normalization 0<=U<=1
explicit and clarifies that the optional NVR limit sends both penalty
parameters to zero. The direct envelope proof and all results are
unchanged.
