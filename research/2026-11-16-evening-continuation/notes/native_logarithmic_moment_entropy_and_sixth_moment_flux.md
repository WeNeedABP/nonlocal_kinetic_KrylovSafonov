# Logarithmic moment entropy: a sixth-moment flux payment independent of the observation width

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **LME26**, version 2.
Status: complete scoped auxiliary ledger and estimate; independent audit requested.
The vanishing-noise negative-production budget and target remain OPEN.

This is the direct logarithmic member of the inherited determinant
entropy family. Its third-pressure flux has no density-score term.
A sixth actual velocity moment pays that flux against the same heat
metric and inverse-pressure production, with NO output-density maximum
in the remainder. The complete physical and observation-noise endpoints
remain; a logarithmic initial entropy is not replaced by a uniform one.

## 1. Same full law and exact finite-parameter setting

Use the ordinary conservative NLA natural law, its unchanged true eta
product birth, and every receiving mark of

    Q=q(t,x,v,w)g(v+w)/g(v),   g=c<v>^(-d-sigma),
    lambda<=q<=Lambda,        q(v,w)=q(v,-w).

Here Q is the jump multiplier relative to nu_d(dw)=|w|^(-d-sigma)dw;
the actual complete jump measure is Q nu_d. The canonical natural drift
and the true constant reset are included once. No immutable label or replacement future field is needed here.
All moment quantities are from this SAME actual law.

Assume a uniform actual velocity p-th moment for one p>=6 on the fixed
physical strip, and a uniform second spatial moment. Compact initial X
and the actual velocity moment supply the latter. NML permits the former
in a sufficiently large FIXED dimension after an exact target lift and
a full native rebuild. In direct dimension d it suffices to take
6<=p<d+2sigma. No dimension varies along the small-defect sequence.

Choose a positive Student spatial kernel k_epsilon with finite second
moment and fixed profile, 0<epsilon<=1. Observe with

    K_a=k_epsilon*gamma_(2a),   a>=0,

where the Gaussian has covariance 2a Id. The actual law is independent
of a. On a bounded auxiliary interval the noisy position also has a
uniform second moment. Set

    m=output density, u=E_y V, A=V-u,
    Sigma=E_y[A tensor A], C=Sigma+zeta Id, 0<zeta<=1,
    D0=tr(C^(-1)), D=E_y tr(C^(-1)Gamma_Q(V)),
    T_l=m E_y[A_l A tensor A],
    B=E_y[Gamma_Q(V)+A tensor L_QV+L_QV tensor A],
    G_(i,l)=partial_l u_i.                              (LME1)

The symbol B is the moment production matrix, not a birth measure.
NME and NVR give, with structural constants,

    tr(C^(-1)B)>=D/2-2C_L d,
    D>=c_R D0,  c_R=a_*lambda_min(Sigma_eta)>0.         (LME2)

Define the finite-parameter logarithmic entropy

    J_zeta(t,a)=int m[log m-(1/2)log det C]dy.           (LME3)

Every identity below is derived directly at fixed epsilon,zeta>0.
No differentiation of an unproved q-to-one entropy limit is used.

## 2. Complete physical logarithmic ledger

NME's actual moment equations give

    D_t m=-m div u,

    D_t log det C
       =tr(C^(-1)B)-m^(-1)C^(-1):div T
                           -2div u+2zeta tr(C^(-1)G),

where D_t=partial_t+u dot grad_y. Put
Phi=log m-(1/2)log det C. The two mean-compression terms cancel:

    D_t Phi=-(1/2)tr(C^(-1)B)
            +(1/(2m))C^(-1):div T
                           -zeta tr(C^(-1)G).          (LME4)

Multiplying by the transported mass m and integrating gives EXACTLY

    partial_t J_zeta+(1/2)int m tr(C^(-1)B)
                                  =F_log+R_log,

    F_log=-(1/2)sum_l int T_l:partial_l C^(-1),
    R_log=-zeta int m tr(C^(-1)G).                     (LME5)

In particular the physical ridge term retains the negative sign of
NME's forward ledger. From LME2,

    partial_t J_zeta+(c_R/4)int m D0
                           <=C_L d+F_log+R_log.        (LME6)

This is an additive bounded clock; there is no J_zeta coefficient
on the right. The third-pressure flux has not yet been assigned a sign.

## 3. Exact heat metric in the logarithmic member

For each spatial direction l define

    ell_l=partial_l log m,
    B_l=C^(-1/2)(partial_l C)C^(-1/2),
    b_l=C^(-1/2)partial_l u.

The raw observation moments solve partial_a=Delta. Thus

    (partial_a-Delta)log m=sum_l ell_l^2,

    (partial_a-Delta)log det C
       =sum_l[2ell_l tr B_l+tr(B_l^2)+2|b_l|^2].

Applying the product rule to m Phi, rather than to Phi alone, cancels
the mixed ell_l tr B_l terms and gives

    (partial_a-Delta)(m Phi)=-m Q_log,

    Q_log=sum_l[ell_l^2+(1/2)tr(B_l^2)+|b_l|^2]>=0.

Consequently

    BOX:
    -partial_a J_zeta=K_log:=int m Q_log.              (LME7)

This exact formula is the logarithmic counterpart of MPE/NME. The
Gaussian covariance-2a convention accounts for every coefficient.
Adding the constant ridge leaves LME7 unchanged.

## 4. Third-pressure flux with no output maximum loss

Let Z=C^(-1/2)A and mathcal_T_l=E_y[A_l Z tensor Z].
Since partial_l C^(-1)=-C^(-1/2)B_l C^(-1/2), LME5 is

    F_log=(1/2)int m sum_l mathcal_T_l:B_l.             (LME8)

There is NO ell_l term in this flux. This is a direct cancellation
at the logarithmic exponent, not an omission of a density derivative.

For M_p=E_y|A|^p, the complete cutoff argument of HMP gives

    |mathcal_T|<=(d+1)(D0 M_p)^(1/(p-2)).              (LME9)

For completeness, split E_y[|A||Z|^2] at |A|=L, use
E_y|Z|^2<=d and |Z|^2<=D0|A|^2, obtaining
dL+D0 M_p L^(3-p), and choose L=(D0 M_p)^(1/(p-2)).
If M_p=0 the tensor vanishes.

Use sum_l|B_l|^2<=2Q_log and two scalar Young inequalities. With

    a_p=2/(p-2),  b_p=2/(p-4),  s_p=(p-2)/(p-4),

for arbitrary eta,chi>0 the result is

    |F_log|
      <=eta K_log+chi int m D0
        +C_(d,p) eta^(-s_p)chi^(-b_p)
                                   int m M_p^(b_p).   (LME10)

The first Young step has remainder
C eta^(-1)m D0^(a_p)M_p^(a_p).
The second uses a_p<1; its exponents are
1/(1-a_p)=s_p and a_p/(1-a_p)=b_p.

Because p>=6, b_p<=1, so conditional Jensen yields

    int m M_p^(b_p)<=1+int m M_p
                                  <=1+2^p E|V|^p.

Therefore

    BOX:
    |F_log|
      <=eta K_log+chi int mD0
         +C_(d,p)eta^(-s_p)chi^(-b_p)[1+E|V|^p].      (LME11)

This remainder is uniform in the observation widths epsilon,a and
the positive ridge zeta. It uses NO m-infinity bound. The actual law's
moment, not a fresh eta trace or a conditioned moment supremum, pays it.

At p=6 this reads particularly simply:

    |F_log|<=eta K_log+chi int mD0
                         +C_d eta^(-2)chi^(-1)E|V-u|^6,

where the last expectation includes the actual output and is bounded
by 2^6 E|V|^6. The general version with 1+E|V|^p remains convenient.

## 5. Two legal ridge payments

The exact ridge defect is still R_log from LME5. Matrix Cauchy--Schwarz
and zeta^2 tr(C^(-1))<=d zeta give

    |R_log|<=sqrt(d zeta)int m sqrt(Q_log)
                        <=eta_R K_log+d zeta/(4eta_R).           (LME12)

Alternatively the actual relative Student score gives

    sum_l |b_l|^2<=C epsilon^(-2),

hence for any chi_R>0,

    |R_log|<=chi_R int mD0
                       +C chi_R^(-1)zeta^2 epsilon^(-2).        (LME13)

This is RIP's production payment at the logarithmic member. The
additive remainder vanishes if zeta/epsilon tends to zero. It is
also compatible with NPB's bounded ridge/Student-width condition.
No other entropy or pressure term is declared small by that fact.

## 6. Fixed-parameter legality and a uniform entropy lower bound

At fixed epsilon,zeta>0, all physical third-moment and heat chains are
legal by NME's actual moment bounds and Student relative scores.
The additional logarithms require the following explicit check.

A fixed positive fraction of the actual spatial mass lies in a
fixed ball by its second moment. The positive Student kernel then
bounds m(y) below by a fixed-parameter multiple of a negative power
of <y>. Thus |log m| has at most logarithmic growth, apart from its
fixed-parameter constant. Its positive part is bounded by the kernel
maximum. The second noisy-position moment makes the negative entropy
integrable. Also log det C is bounded below by d log zeta, while its
positive part is controlled by conditional second moments.

The physical flux u m Phi is integrable: the log m part uses
Cauchy--Schwarz with E|V|^2 and a squared logarithm of the noisy
position; the positive log det C part uses
log(1+tr Sigma)<=C sqrt(tr Sigma), then the actual second moment.
The other physical terms use the third moment and fixed inverse
ridge, exactly as in NME. The relative scores similarly control the
heat boundary flux. These bounds justify spatial cutoff removal
and the weak time/heat identities at the positive parameters.

There is also a lower bound UNIFORM for epsilon,zeta in (0,1] and
a in a fixed bounded interval. Comparing m to a standard Gaussian
gives int m log m>=-C-E|Y|^2. Meanwhile

    int m log det C
       <=d log[(E|V|^2+d)/d],

by log-det arithmetic-geometric mean and Jensen. Therefore

    J_zeta(t,a)>=-C                                  (LME14)

under the stated actual moments. No conditional covariance floor
or phase density is required for this lower bound.

## 7. What the increasing-heat characteristic actually proves

Fix v_a>0 and a(t)=a_0+v_a(t-t_0). In LME11 choose
eta=v_a/4 and chi=c_R/8; in LME12 choose eta_R=v_a/4.
Since the total derivative adds -v_a K_log, LME6 becomes

    d_t J_zeta(t,a(t))
       +(c_R/8)int mD0+(v_a/2)K_log
                       <=C_(v_a,d,p)[1+E|V|^p].       (LME15)

The constant is uniform in epsilon,zeta and a within the stated
bounded ranges. This is a complete same-law inequality, with both
the physical production and heat metric used only once.

At a true product birth, Sigma=Sigma_eta independently of the
source's spatial distribution. Consequently, for fixed a_0,

    J_zeta(t_0,a_0)
       <=C+d log_+[1/(epsilon+sqrt(a_0))].             (LME16)

Here the kernel maximum is bounded by
C(epsilon+sqrt(a_0))^(-d), and Sigma_eta has a fixed positive
determinant. Combining LME14--16 gives a logarithmic, rather than
a power, initial-width bound for the integrated inverse pressure
and heat metric ALONG THIS INCREASING HEAT PATH.

If a_0=0 and epsilon tends to zero, that initial entropy need not be
uniform. If a later face is required at vanishing total smoothing,
the increasing path does not reach it from a fixed earlier line.
Neither the entropy lower bound nor LME11 reverses that direction.
No zero-noise boundary is silently discarded.

## 8. Conditional spatial-density interface at the logarithmic level

The full-natural positive determinant budget NPB supplies, on a fixed
actual spacetime strip and with zeta<=L epsilon,

    B_plus=int m^(1+1/d)(det C)^(1/d)<=C.              (LME17)

If one ALSO supplies the still-unproved UNIFORM negative budget

    B_minus,log=int m(det C)^(-1/d)<=C,               (LME18)

then the literal half-half product gives

    BOX:
    int m^(1+1/(2d))<=B_plus^(1/2)B_minus,log^(1/2).   (LME19)

The negative quantity is controlled by d^(-1)int mD0. Thus a uniform
version of that physical production at vanishing BOTH observation
widths would provide a spatial L^(1+1/(2d)) occupation density by
weak compactness and identification of the smoothing limit.

LME15--16 do NOT supply that uniform version at the unsmoothed face.
Keeping a>0 fixed is already a smoothed law. No two-population
overlap or exact target theorem follows merely from this conditional
density interface.

## 9. Provenance and remaining obligation

- MPE, 2cfd792ddee298a6fb368978e95f2f5f427ad6a4, and NME26 v1,
  75b33d8e8b1f2a0f8e560e155166d711ee565f85: inherited determinant
  moment family, full physical/heat equations and their pressure
  and endpoint warnings. The logarithmic member is derived
  directly here; the generic entropy idea is not claimed new.
- HMP26 v2, df6f9a3df5a0b690ff5b0a3df908f0d9f053a888:
  normalized third-tensor interpolation. LME's remainder avoids
  the power-family output maximum by retaining exponent one.
- RIP26 v1, 92fa48347ffe8bf2b14bc5fe441d706d0f0736f9:
  same-production ridge payment, independently audited in
  558f355cdb4537517df4622da03e58dfe78dfe54.
- NPB26 v1, 1aff6da9550216b94bb85c7d022890844f31ba98, read in full:
  actual full-natural positive determinant budget and its precise
  external compensated-integrability input. LME19 is conditional
  on that stated budget and the separately missing LME18.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758, read in full:
  actual sharp path/count moments and exact fixed-dimensional lift.
  A fixed full D>=7, chosen before native normalization, supplies
  p=6<D+2sigma after rebuilding all full-D objects.

The parent suggested testing the logarithmic member after the HMP
calculation. The concrete addition is the full direct ledger and
the width-independent actual sixth-moment flux estimate LME11.
The remaining mathematical action is to obtain the negative
production budget with a legal route to the zero-noise face, or
another signed native chronology estimate that closes communication.
Logarithmic entropy growth alone is not such a route.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1 and explicitly states the inherited stable-measure
multiplier convention for Q. All mathematics and scopes are unchanged.
