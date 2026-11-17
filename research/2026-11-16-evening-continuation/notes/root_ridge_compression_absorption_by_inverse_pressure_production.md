# Paying the covariance-ridge compression defect with actual inverse-pressure production

Date: 2026-11-17 UTC. Author: /root.
Identifier: **RIP26**, version 1, frozen for independent audit.
Status: proved scoped improvement of NME's ridge accounting.
The third-pressure flux, noise direction and target remain OPEN.

This estimates the exact NME positive-ridge compression term by the
negative production already present in its SAME physical entropy
ledger. It gives a vanishing remainder even at the critical determinant
exponent, on an explicit joint spatial-width/ridge diagonal. It does
not infer a uniform negative-determinant budget from that one payment.

## 1. Unchanged actual objects and complete inputs

Use the ordinary conservative NLA natural law and NME26 v1,
blob 75b33d8e8b1f2a0f8e560e155166d711ee565f85.
All receiving marks and the canonical drift remain. In dimension d,
assume d+2sigma>3 so that a strict moment above three makes the
full physical moment ledger legal. The initial receiver is the same eta.

Fix the Student position width epsilon>0. An additional Gaussian
convolution of covariance 2a Id, a>=0, is allowed. It does not change
the actual law. Write

    m=output density, u=E_y V, Sigma=Cov_y(V),
    C=Sigma+zeta Id, zeta>0,
    q>1, kappa=(q-1)/2, H=m^q(det C)^(-kappa),
    G_(i,l)=partial_l u_i,
    D_0=tr(C^(-1)), D=E_y tr(C^(-1)Gamma_Q(V)).

The TRUE eta reset implies

    D>=c_R D_0,    c_R=a_* lambda_min(Sigma_eta)>0.       (RIP1)

This is the positive Sigma_eta contribution of the complete physical
row. No reset is added again. NME's full directional sector gives

    partial_t E_zeta+(kappa/2)int H D
       <=2kappa C_L d E_zeta+F_zeta+R_zeta,             (RIP2)

where E_zeta=int H and

    R_zeta=-2kappa zeta int H tr(C^(-1)G).              (RIP3)

F_zeta is the unchanged third centered-moment flux NME9. All quantities
belong to the same output and the same actual law.

## 2. The inverse-pressure payment

The bounded relative Student score, inherited by its Gaussian
convolutions, gives a structural C_s such that

    S=sum_l |C^(-1/2)partial_l u|^2
                                     <=C_s epsilon^(-2). (RIP4)

Indeed for every l,
(partial_l u)(partial_l u)^T<=C epsilon^(-2)Sigma,
and tr(C^(-1)Sigma)<=d. This uses centered conditional
differentiation, not a conditional velocity upper moment.

Matrix Cauchy--Schwarz gives

    |tr(C^(-1)G)|<=sqrt(D_0 S).

Consequently, for every theta>0, scalar Young and RIP1 give POINTWISE

    BOX:
    |2kappa zeta H tr(C^(-1)G)|
       <=theta kappa H D
           +[kappa C_s/(theta c_R)]
                          zeta^2 epsilon^(-2) H.        (RIP5)

The inverse-pressure production is precisely the same H D as in
RIP2. The coefficient theta may be chosen before taking any limit.

For example theta=1/8 yields

    partial_t E_zeta+(3kappa/8)int H D
       <=2kappa C_L d E_zeta+F_zeta
                       +C kappa zeta^2 epsilon^(-2)E_zeta. (RIP6)

There is still positive inverse-pressure production available for
other justified terms. Unlike discarding production and estimating
the ridge term alone, RIP5 is useful at the critical q.

## 3. Uniform additive remainder and the joint diagonal

For a probability law,

    m<=C_K epsilon^(-d),       int m=1,
    H<=zeta^(-kappa d)m^q.

Thus, on every fixed physical strip J, uniformly for every a>=0,

    int_J zeta^2 epsilon^(-2)E_zeta dt
       <=C_J zeta^(2-kappa d)
                         epsilon^(-2-d(q-1)).            (RIP7)

For a finite mass M, the right side acquires M^q; no rare color
normalization is needed. The constants contain no derivative of q,
individual native smoothing norm, or Gaussian age a.

At the critical determinant exponent

    q_*=1+1/d,      kappa d=1/2,

the exact remainder is

    C_J zeta^(3/2) epsilon^(-3).                         (RIP8)

Choose, for any fixed beta>0,

    zeta=epsilon^(2+beta),       epsilon down to zero.   (RIP9)

Then RIP8 tends to zero as epsilon^(3beta/2), while the absorption
theta kappa H D remains with its correct sign. This diagonal is
also compatible with the positive-ridge moment-matrix condition
zeta/epsilon bounded (indeed it tends to zero) used in the full
natural PWI calculation. That compatibility does not prove its
negative-budget premise.

More generally, if kappa d<2, the remainder vanishes whenever
zeta=epsilon^L with
L(2-kappa d)>2+d(q-1). No endpoint kappa d=2 improvement is claimed.

The estimate is a uniform payment of ONE ledger term. Neither
E_zeta nor F_zeta is bounded uniformly by RIP7, and no existence
of a limit of either is asserted. Physical time endpoints and
any auxiliary heat-band endpoints must still be retained.

## 4. Relation to the inherited dimension lift

The complete inherited NML v2 was reread:
research/2026-11-13-continuation/notes/
sharper_natural_path_moments_and_fixed_dimension_lift.md,
blob 4e3c82f3e99140dcb5623cce6f500514d923e758.

It already proves the sharp natural path moment range p<d+2sigma,
count weights, and an exact lift of the target into a fixed larger
dimension. Those are inherited results, not new claims in RIP.

If a dimension-general continuation argument requires a prescribed
finite moment, one may FIRST choose a structural finite dimension D
large enough, lift the original equation with NML's exact kernel
normalization and principal-value argument, and rebuild the entire
native law in D dimensions. RIP then applies to THAT full D-dimensional
law with exponent q_*=1+1/D and its own source, field and posterior.

This does not project an existing transformed law back to the old
coordinates, preserve a previously selected cohort, or allow D to
grow along the small-defect sequence. The lift removes a finite
moment-range restriction only when the remaining proof is itself
valid in the larger fixed dimension.

## 5. Provenance and remaining mathematical step

NME supplies the full natural drift production, exact compression
defect, positive heat square and fixed-positive-parameter legality.
Its direct separate ridge bound vanishes only below q_*. RIP uses
the RETAINED inverse-pressure production instead, and proves the
critical joint-diagonal payment RIP5--9.

The required next step is still a uniform estimate of F_zeta with
legal physical and observation-noise endpoints, sufficient to bound
the negative determinant production on the desired strip. A positive
determinant budget and the payment of this ridge term alone do not
supply that estimate or a spatial density. No phase density or
Holder conclusion is claimed.

The author derived RIP5 while reviewing NME's entropy ledger and
communicated it before freezing this text. Independent written
audit is required. Fixed project deadline: 2026-11-17 05:39:07 UTC.
