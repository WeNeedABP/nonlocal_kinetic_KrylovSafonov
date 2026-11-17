# Covariance-normalized velocity regression and the exact pressure transport gate

Date: 2026-11-17 UTC. Author: /root.
Identifier: **NVR26**, version 2.
Status: complete auxiliary calculation; version 2 corrects the clock using NRC26.
The full target and the remaining pressure transport bound are OPEN.

This refines BCV's affine-velocity calculation by penalizing the actual
conditional covariance as well as adding a positive scalar ridge. It
restores uniform comparison with raw-position risk without assuming
a conditional pressure lower bound. All derivatives of that covariance
penalty are retained. The resulting physical collision has a bounded
clock uniformly as the covariance penalty decreases to zero, whereas the exact
transport retains a corresponding part of the raw spatial current.

## 1. Same actual law and the moment regime

Keep the SAME ordinary natural law, true eta reset, and harmonic field
U in [0,1] from RGR26/BCV26. Write

    Q=q g(v+w)/g(v),       g(v)=c<v>^(-d-sigma),
    eta=Z^(-1)g^2,         lambda<=q<=Lambda,
    q(v,w)=q(v,-w),        0<sigma<2.

Use every physical mark with the canonical natural drift. The same
actual constant-rate reset has generator a_*(Pi-Id), with symmetric
eta and positive finite covariance whenever its second moment exists.

For the complete transport theorem assume

    d+2sigma>3.                                           (NVR1)

BCV23--24 then supplies one actual moment of order p_0>3, uniformly
on the native fixed strip. This includes d=1,sigma>1, d=2,sigma>1/2,
and every d>=3 with sigma>0. The construction starts from the SAME
full eta product receiver and compact spatial birth; it has no
velocity cutoff. The physical collision calculation alone needs
the weaker second-moment regime d+2sigma>2.

Let

    W_U=E Gamma_Q U

be the ordinary actual work of the same fixed future harmonic field.
No independent fresh receiving trace is used.

## 2. A pointwise linear-velocity sector, with full receiving tails

For every vector b in R^d and actual sender, there is a structural C_L
such that

    |b dot L_Q V|^2 <= C_L b^T Gamma_Q(V)b.                 (NVR2)

Here Gamma_Q(V)=int Q w tensor w nu(dw). This assertion is in the
finite-second-moment regime. It is a directional matrix estimate,
stronger than comparing |L_Q V| only with tr Gamma_Q(V).

To prove it, put g_+=g(v+w), g_-=g(v-w). Increment evenness gives

    b dot L_Q V
       =(1/(2g(v))) int q(v,w) (b dot w)(g_+-g_-) nu(dw),

    b^T Gamma_Q(V)b
       =(1/(2g(v))) int q(v,w) (b dot w)^2
                                      (g_++g_-) nu(dw).    (NVR3)

Both identities retain the complete tails. The first converges
absolutely after its small-mark pairing; its large receiving first
moment is finite. Cauchy--Schwarz therefore gives

    |b dot L_Q V|^2
       <=(1/2) b^T Gamma_Q(V)b times J_g(v),

    J_g(v)=int q(v,w) (g_+-g_-)^2
                          /[g(v)(g_++g_-)] nu(dw).         (NVR4)

The scalar J_g is uniformly bounded. For |v|>=2, put R=<v>.
On |w|<=|v|/2, the two ground values are comparable to g(v)
and their relative difference is at most C|w|/R. This part is
bounded by C R^(-2) int_0^(|v|/2) r^(1-sigma)dr<=C.
On the complement, use (a-b)^2/(a+b)<=a+b. The resulting complete
ground-ratio activity outside |v|/2 is uniformly bounded, by the
same Student convolution estimate used in NLA/BCV; here |v|/2>=1.
For bounded v, split at |w|=1: relative ground derivatives pay the
small part and the complete natural large activity pays the rest.
Thus sup_v J_g(v)<=C, proving NVR2.

The full-tail estimates also give

    |L_Q V|<=C<V>,       tr Gamma_Q(V)<=C<V>^2,
    Gamma_Q(V)>=a_*[Sigma_eta+v tensor v].                 (NVR5)

The upper bounds follow from BCV's receiving split at |w|=|v|/2
with moments one and two. The lower bound is the actual eta reset,
whose mean is zero. No conditional velocity covariance is involved.

## 3. The normalized ridge and uniform risk comparison

Fix a raw noisy position observation Y=X+epsilon Z with the SAME
positive Student kernel as in BCV, holding epsilon>0 fixed. Write
m(y) for its output density and E_y for its current conditional law.

Put

    u=E_y U,       vbar=E_y V,
    Sigma=E_y[(V-vbar) tensor (V-vbar)],
    c=E_y[(U-u)(V-vbar)],
    r=E U^2-int m u^2.

Choose rho>0, A=1+rho, and zeta>0. All are held fixed during
physical differentiation. Minimize the following ACTUAL-law value:

    P_(rho,zeta)
       =inf_(a,b) E[(U-a(Y)-b(Y) dot V)^2
             +rho b(Y)^T Sigma(Y)b(Y)+zeta |b(Y)|^2].       (NVR6)

The penalty is integrated against the actual m(y)dy. Its covariance
Sigma is part of the evolving actual law; it is not frozen when
physical currents are computed. The optimizer is

    D=A Sigma+zeta Id,
    b=D^(-1)c,       a=u-b dot vbar,
    F=a+b dot V,     e=U-F,
    tilde_e=U-u-A b dot (V-vbar).                          (NVR7)

At fixed positive zeta, D is invertible even when Sigma is singular.
The conditional normal equations and optimized value are

    E_y e=0,
    E_y[e(V-vbar)]=(rho Sigma+zeta Id)b,

    P_(rho,zeta)=r-int m c^T D^(-1)c.                     (NVR8)

The covariance Schur inequality gives c=Sigma^(1/2)z with
|z|^2<=Var_y U. Since D>=A Sigma on its range,

    BOX:
    [rho/(1+rho)]r <=P_(rho,zeta)<=r.                     (NVR9)

The constants in this comparison are independent of zeta, epsilon
and the actual conditional pressure. This is the improvement over
a fixed Euclidean ridge for an unbounded feature.

A second exact identity is

    E_y tilde_e^2
      =Var_y U-A^2 b^T Sigma b-2A zeta |b|^2
      <=p_y<=Var_y U,                                     (NVR10)

where p_y=Var_y U-c^T D^(-1)c. Indeed the exact stronger identity is

    p_y-E_y tilde_e^2
       =A(A-1)b^T Sigma b+(2A-1)zeta|b|^2>=0.

It follows by substituting c=(A Sigma+zeta Id)b. It remains valid
for every positive zeta; tilde_e is not silently declared the
unregularized regression residual.

## 4. Exact physical collision, including the covariance penalty

On a physical velocity jump Y is unchanged. The harmonic moment
equations at this fixed output give

    (partial_t c)_collision
        =Cov_y(U,L_Q V)+E_y Gamma_Q(U,V),

    (partial_t Sigma)_collision
        =E_y[(V-vbar) tensor L_Q V
                  +L_Q V tensor (V-vbar)+Gamma_Q(V)].      (NVR11)

The raw-position risk has forward collision derivative W_U.
Differentiating c^T D^(-1)c gives 2b dot dc-A b^T(dSigma)b.
Therefore the COMPLETE reverse physical collision current is

    BOX:
    C_(rho,zeta)
      =2 E[tilde_e b(Y) dot L_Q V]
        -W_U+2 E[b(Y) dot Gamma_Q(U,V)]
        -A E[b(Y)^T Gamma_Q(V)b(Y)].                      (NVR12)

This includes the derivative of Sigma in the penalty. Omitting it
would replace tilde_e by e and lose the factor A in the last term.

NVR2 and Young give

    2|tilde_e b dot L_Q V|
      <=(A/4) b^T Gamma_Q(V)b+(4C_L/A)tilde_e^2,

    2 b dot Gamma_Q(U,V)
      <=(A/2)b^T Gamma_Q(V)b+(2/A)Gamma_Q U.

Using the exact residual comparison in NVR10 yields the sharper upper bound

    BOX:
    C_(rho,zeta)
      <=(4C_L/A) P_(rho,zeta)
          +(2/A-1)W_U
          -(A/4) E[b^T Gamma_Q(V)b].                     (NVR13)

It is uniform in epsilon and zeta. For A>=4, this implies

    C_(rho,zeta)
      <=(4C_L/A)P_(rho,zeta)-W_U/2
          -(A/4)E[b^T Gamma_Q(V)b].                      (NVR14)

For any rho>0, the possibly positive W_U coefficient in NVR13 is
at most one, and the ordinary native work remains paid. Taking rho
small does not worsen this collision clock. The scalar-risk comparison
NVR9 still degenerates with rho. No conditional pressure floor is
required for this positive-zeta estimate.

The TRUE reset has an exact stronger identity. Since L_R V=-a_*V
and E_y[tilde_e(V-vbar)]=zeta b,

    C_(rho,zeta)^reset
      =-2a_*zeta int m|b|^2
        -E Gamma_R(U-b dot V)
        -rho E[b^T Gamma_R(V)b] <=0.                     (NVR15)

The full collision in NVR13 already includes this reset once.
The decomposition is of the complete harmonic moment ledger;
U is not separately declared harmonic for the residual generator.

## 5. Exact pressure transport in every covered dimension

Let deltaV=V-vbar and define the centered third tensor and the
tilted residual pressure

    M_(j,i,k)=E_y[deltaV_j deltaV_i deltaV_k],
    Htilde_(j,i)=E_y[tilde_e deltaV_j deltaV_i].

For transport alone, the actual conditional covariance obeys

    partial_t(m Sigma_(i,k))
       +sum_j partial_j[m vbar_j Sigma_(i,k)+m M_(j,i,k)]
      =-m sum_j[ Sigma_(j,k) partial_j vbar_i
                          +Sigma_(j,i) partial_j vbar_k]. (NVR16)

This is the exact continuity-moment identity, not a closure
assumption about the pressure or third moment.

Apply the optimizer envelope to the loss and to BOTH penalties
in NVR6. The terms transporting b against vbar cancel. The
derivative of rho Sigma cancels the rho Sigma portion of the
velocity-mean gradient term. The result is

    -dP_(rho,zeta)/dt = T_(rho,zeta)+C_(rho,zeta),

    BOX:
    T_(rho,zeta)
      =2 int m sum_j [((rho Sigma+zeta Id)b)_j partial_j u]
         -2zeta int m sum_(j,i) b_j b_i partial_j vbar_i
         +2 int m sum_(j,i) Htilde_(j,i) partial_j b_i.     (NVR17)

Here all optimizer and conditional moments are CURRENT and belong
to the same actual ordinary law. No fresh receiver mean is inserted.

One direct verification starts with
E_y(e V)=(rho Sigma+zeta Id)b and
E_y(e V_j V_i)=E_y(e deltaV_j deltaV_i)
  +vbar_j E_y(e deltaV_i)+vbar_i E_y(e deltaV_j).
The covariance penalty contributes the exact flux in NVR16.
Its third tensor subtracts rho times M contracted with b,
leaving E_y[tilde_e deltaV tensor deltaV], as in NVR17.
This verifies all three terms and the sign of the zeta term.

In dimension one this is precisely

    T=2 int m[(rho s+zeta)b u_y
          -zeta b^2 vbar_y
          +E_y(tilde_e(V-vbar)^2)b_y].                    (NVR18)

Even formally at zeta=0, the first term does not disappear:
it equals 2rho/(1+rho) int m c dot grad_y u. In that formal
nondegenerate case the value is the convex combination

    P_(rho,0)
      =[rho/(1+rho)]r+[1/(1+rho)]R_affine,

where R_affine is unpenalized affine-velocity regression risk.
This explains the tradeoff: uniform scalar-risk comparison leaves
a definite fraction of the raw-position transport. It is not a
claim that the zeta-down-to-zero limit of every current is legal.

## 6. Legality at positive parameters and native faces

At positive zeta, Schur and the spectral maximum give
|b|<=C zeta^(-1/2), uniformly in the conditional pressure.
The Student score has magnitude at most p/epsilon. Centered
differentiation gives, as quadratic forms,

    -C epsilon^(-1)Sigma <=partial_j Sigma
                                   <=C epsilon^(-1)Sigma,

    |h dot partial_j c|
       <=C epsilon^(-1) sqrt(h^T Sigma h).

Combining these with D>=A Sigma and D>=zeta Id gives
|partial_j b|<=C_(rho)epsilon^(-1)zeta^(-1/2).
Also |grad vbar| is bounded by
C epsilon^(-1)sqrt(tr Sigma), in the corresponding component norm.

The intercept can be unbounded in y. Nevertheless every displayed
transport product is integrable at fixed epsilon,zeta: its latent
growth is bounded by a constant times 1+|V|^3 after conditional
Jensen. The actual p_0>3 moment in NVR1 therefore pays the boundary
fluxes. The moment equations for time differentiation use NVR5
and the full cross square, bounded by actual W_U and the second
velocity moment. Localization and the positive-ridge envelope
justify NVR11--17 without a derivative of q or fresh harmonic work.
No bound uniform in zeta on those transport terms is asserted.

At a genuine eta product birth, the immutable bit has c=0, so
P_(rho,zeta)(I)=r_X(I) exactly. For any SAME-prior fields U,G,
the minimized quadratic form is a positive contraction:

    |sqrt(P(U))-sqrt(P(G))|
                     <=(E|U-G|^2)^(1/2).                 (NVR19)

The covariance penalty depends on the base law, not the target
field. Thus the ordinary quadratic minimization/projection proof
applies, despite the unbounded affine predictor. This gives native
birth and fine-value transfer uniformly in positive zeta. The
upper bound P<=r_X keeps the existing fine-risk budget. A positive
coarse face is preserved only when established for this same
raw-position observation and timing.

Changing epsilon, rho or zeta in physical time creates their
separate derivatives. They are not part of NVR17. In particular,
a small rho improves the explicit leading transport fraction and the
collision clock in NVR13 remains bounded. The residual-pressure current
and the scalar-risk coercivity are separate obligations. The complete
native propagation gate is still open.

## 7. Exact scope and provenance

- BCV26 v2, 8be4e3e3899e49b9e9d41c6d86144feef922d328:
  full natural moments below d+2sigma, actual live covariance
  identities, and the restricted fixed-ridge affine-V calculation.
- RGR26 v1, 46e047b40da47b982f42af832f53b7aa57bff0ad:
  current actual-law penalized regression, full physical square,
  exact penalty transport, and native same-prior face conventions.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  unchanged ordinary natural law, true reset, future harmonic
  field, original birth fiber, fidelity and actual work.
- The pointwise directional sector NVR2--4 and the covariance-
  normalized penalty NVR6--18 are derived here. The author's
  initial scalar formulas were separately reconstructed by
  challenge_geometry before this multidimensional version was
  frozen. That worker also noted the useful arbitrary-rho form
  of NVR13. Independent written audit is still required.

The result pays full physical collision for a uniformly comparable
unbounded-velocity regression potential in the explicit moment regime.
It leaves a precise conditional-pressure transport expression.
It neither closes the target nor removes the fixed future spatial
reward, source, or current-predictor requirements.


## Version 2 correction and provenance

Version 1 is preserved at
`../versions/root_covariance_normalized_velocity_regression_and_exact_pressure_gate_v1.md`.
NRC26, `fourier_sharp_normalized_regression_clock_and_literal_source.md`,
blob `985fd15e9f4a02040eba2fe1c1e194ef4d24a899`, found the exact
residual comparison above. Root independently checked it in
`../audits/root_audit_sharp_normalized_clock_literal_source_and_birth_edge.md`.
The old 4C_L/rho estimate remains a valid weaker estimate for rho>0;
the earlier wording that a small rho necessarily worsens the collision
clock is corrected here. No collision or transport identity changed.
NRC also gives the complete literal source and fixed-positive-noise
birth-edge inverse legality; ZAF supplies the actual coarse-face bound.

The sharp full actual path moments and exact fixed-dimensional lift
were already established by NML v2,
`../../2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md`,
blob `4e3c82f3e99140dcb5623cce6f500514d923e758`.
BCV's later provenance correction credits this antecedent. A dimension
lift requires rebuilding the full native law; no transformed-law
projection is used. The unrestricted target remains unresolved.
