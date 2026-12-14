# A native posterior price for the Gaussian negative-kernel loss

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GNP37**.
Status: proved weighted extension of NSC and an exact binary-loss
connection; independent audit requested. The remaining corrected-kernel
mixed term is not bounded by this statement.

## 1. Exact sources and the current component being priced

Read NSC37, `challenge_native_spatial_compression_curvature.md`, exact
blob `3c25002c75675c48ebf4cf181153d97e07787417`, in full. Also read
CPC37, `8ca4704a3cc448a36695251a4299af281a84eb4e`, with independent
audit `1845b1ebd49f7dde488a9f4fa95615109420a042`; GSC37,
`ce1767a307c609feac6bdcec4697eb7304b337fa`; ACP37,
`b05326efae305434232da62cc60ed8a8ceca355e`; and the literal CFC/RTO
sources recorded there. The actual prior and its source-feasible row
are selected before revealing the independent observer.

Set h=T-t in (0,1], beta_s=sigma/2 and kappa_t^sigma=h^(-1)g_t^beta_s.
All observer parameters remain fixed and positive as in CPC. Let
0<k_N<=K_(Gamma_N) be a convolution kernel of mass at most one, including
the original Gaussian or the unnormalized USP kernel K exp(-gamma P).
The labels below are the current active caps, not an independently
resampled pair history.

NSC gives a native log-spatial barrier at every common receiving velocity.
Its averaged compression scale is

    Lambda_h=min{H,[a_* log(1/h)-C_x]_+},
    a_*=c_phi/(2sigma log 2).                             (G1)

The extension here permits the actual inverse-covariance multiplier
g_t^beta_s and an arbitrary bounded posterior packet weight. These
factors must be justified before the native packet inequality is
applied to a current component.

## 2. Inverse-covariance-weighted posterior packets

Use NSC's actual posterior measure

    Pi_N=p_N(y)dy pi_(N,y)(dz,di)pi_(N,y)(dz',di'),

and let a_N(y,z,z') be ANY measurable weight in [0,1], supported on
the ordered opposite-label set I=0,I'=1. The weight may depend on
the actual posterior, the covariance, the sources and their fixed
selected row. Define

    A_g=E_N[g_t^beta_s int a_N dPi_N],
    M_g=E_N[g_t^beta_s int a_N(f_0(z)+f_1(z'))dPi_N],
    J_own=int J_I(z)dmu_tilde(z,I).                       (G2)

Choose C_* sufficiently large in terms of the fixed observer moments,
and put ell_g(a)=log(1+log(C_*/a)) for 0<a<=E g_t^beta_s/4. Then

    Lambda_h A_g
       <=2 M_g+C h J_own+C A_g ell_g(A_g).               (G3)

As usual a ell_g(a) is defined as zero at a=0. In particular the
exact posterior marginal gives

    M_g<=E g_t^beta_s int f_I dmu_tilde.                 (G4)

For current active labels, f_I=D and J_own<=int(J_0+J_1)dmu.

### Proof of the new weighted steps

Apply NSC's observed-velocity Student receiver with width
`r_v(N)=||pi_v Gamma_N^(1/2)||`. Its curvature multiplier concerns
only the SAME sender's whitened Gaussian noise. Since a_N<=1 and
k_N<=K_N, exact one-slot marginals still bound that noise factor by
a standard Gaussian moment. The remaining observer factor is

    E[g_t^beta_s r_v(N)^sigma]
       =h E[g_t^beta_s Q_N^beta_s]<infinity times h,      (G5)

where Q_N=h^(-2/sigma)r_v(N)^2. The actual fields and J_own are
independent of N. CFC's positive covariance moments and fixed inverse
covariance moments, followed by Holder, prove G5. No posterior
physical-action estimate is inserted.

For the spatial logarithmic loss, use the finite measure
`g_t^beta_s dP(N)dPi_N`. Its total mass is at most E g_t^beta_s. Under
this measure there is a finite exponential moment of

    Q_N+|N_0|^2+|N_1|^2,
    N_0=Gamma_N^(-1/2)(y-z), N_1=Gamma_N^(-1/2)(y-z').

Conditionally on N, the posterior Gaussian-noise exponential bound
in NSC is uniform. The remaining expectation
`E g_t^beta_s exp(c Q_N)` is finite by Holder, since Q_N has every
fixed positive exponential moment and g_t has every fixed positive
moment. This does NOT assume an exponential moment of a product
such as g_t Q_N.

The same two Jensen steps as NSC, now on the normalized weighted
packet of mass A_g, bound its logarithmic loss by C A_g ell_g(A_g).
Together with G5 and the unchanged common-velocity receiving barrier,
this proves G3. General weights a_N in [0,1] cause no change: either
use the weighted finite measure directly or its layer-cake subsets.

## 3. The score-weighted binary loss is exactly such a packet

Let chi=1 on the cap-zero active set and chi=0 on the cap-one active
set. Thus I=1-chi labels the own active cap and f_I=D. At an output y
write r_i=pi_y(I=i); the posterior mean of chi is r_0.
For ANY measurable source/output multiplier 0<=omega_N(z,y)<=1,

    int mu(dz)int k_N(y-z)omega_N(z,y)[chi(z)-r_0(y)]^2dy
       =int_(I=0,I'=1)
            [r_1(y)omega_N(z,y)+r_0(y)omega_N(z',y)]dPi_N. (G6)

This follows by expanding the two label cases: their squared losses
are r_1^2 and r_0^2. The bracket in G6 lies in [0,1], since r_0+r_1=1.
Thus the left side, after multiplication by g_t^beta_s and averaging,
is EXACTLY A_g for a legal packet weight in G2. Its current multiplier
has not been detached from the posterior or replaced by an independent
pair law.

For the affine cap contrast xi=(H+f_1-f_0)/(2H), ACP gives
`|xi-chi|=D/(2H)`. Let r_xi be its actual posterior mean for this SAME
kernel. Since both scalar fields and both decisions lie in [0,1],

    |(xi-r_xi)^2-(chi-r_0)^2|
       <=2|xi-chi|+2 E_(pi_y)|xi-chi|.

Integrating against k_N omega_N and using omega_N<=1 and m_N<=1
therefore proves

    |int mu k_N omega_N[(xi-r_xi)^2-(chi-r_0)^2]|
                                    <=2 int Ddmu/H.     (G7)

After the inverse-covariance averaging this costs at most
C int Ddmu/(Hh). There is no logarithmic loss in this particular
bounded-score kernel comparison. It is different from the unbounded
decision-Hessian comparison treated in PGR.

## 4. Apply the identity to the literal Gaussian floor/copy density

CPC provides, for the declared q0 and observer intensity,

    [-(L_(q0,z)K_N-C_t K_N)(y-z)]_+
       <=C_0 kappa_t^sigma K_N(y-z)<score_N(y-z)>^(-r)
       <=C_0 kappa_t^sigma K_N(y-z).                    (G8)

Take omega_N to be the left side divided by
`C_0 kappa_t^sigma K_N`, so it is in [0,1]. If k_N=K_N w_N, the
negative-density contribution to the old-decision risk term is exactly

    D_G= C_0 h^(-1) E_N[g_t^beta_s
               int mu k_N omega_N(xi-r_xi)^2].          (G9)

Equations G6--G7 yield

    D_G <=C_0 A_g/h+C int Ddmu/(Hh),                    (G10)

and G3 prices the SAME A_g by its weighted own-height term and the
original full own-curvature source. Thus the inverse covariance,
selected source dependence and score restriction in this particular
Gaussian kernel component are now legitimate inputs to the native
posterior estimate.

## 5. The critical threshold and the remaining gate

From G3 one has the explicit source lower bound

    J_own >=(c/h)
          [Lambda_h A_g-2M_g-C A_g ell_g(A_g)]_+.        (G11)

If the packet is additionally restricted to own-height sum at most
m_*, then M_g<=m_* A_g. A retained source coefficient of order R/H
can pay an A_g/h current when the resulting positive compression
bracket is a sufficiently large multiple of H/R. This is the same
critical quantitative requirement exposed by NSC; it is not supplied
by G3 alone at an arbitrary possible first zero.

The complete corrected current contains, in addition to G9, the
potential-time and full mixed receiving terms
`K B_q(w)+Gamma_q(K,w)`. They are not equal to G9 and need not have
a bounded density omega_N in [0,1] relative to the Gaussian negative
kernel part. G3--G10 do NOT pay them or the entire selected repair.

The established gain is the exact connection of one concrete complete
Gaussian floor/copy component to native posterior curvature, including
its actual inverse-covariance multiplier and old affine decision.
The native-history threshold and the remaining corrected-kernel cross
still have to be resolved for a closing theorem.
