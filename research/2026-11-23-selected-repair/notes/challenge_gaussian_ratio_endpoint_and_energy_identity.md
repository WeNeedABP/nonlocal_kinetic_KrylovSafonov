# The relaxed Gaussian current as an exact ratio endpoint plus energy

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **GTE37**.
Status: proved fixed-parameter identity. No nonlinear coercivity or
complete-current conclusion is asserted.

## 1. Exact inherited objects

Use GBF37, exact `5dbd13c471136738fe1439a6da5b4061959399d9`,
with root audit `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`.
Its sources, actual same-prior meaning, and constant-floor restrictions
remain unchanged. Put M=m-2, with m=2/p>2, and for a physical
shift h=Lw use

    a=f^(-M), b=a(.+h),
    a_s=K_(s Gamma)a, b_s=K_(s Gamma)b,
    A_s=K_((1-s)Gamma)nu, rho_s=A_s a_s,
    R_s=(a_s/b_s)^(1/M), 0<=s<=1.                       (E1)

The parameter s is analytic Gaussian interpolation time, not physical
calendar time. At s=0, R_0=f(.+h)/f. At s=1,
R_1=(B/C_w)^(1/M), with B=Ka and C_w=Kb.
The bridge mass int rho_s=I is independent of s.

The calculations below use the original bounded positive intrinsic
floor, so all powers are finite at fixed p,e. No lower bound such
as exp(-C L_0) is introduced into a coercivity constant.

## 2. Two convex perspectives along the same heat bridge

Define

    J_2(s)=int rho_s R_s^2
           =int A_s a_s^(m/M)b_s^(-2/M),
    C(s)=int rho_s R_s^gamma
           =int A_s a_s^q b_s^(1-q),
    q=m/(m-1), gamma=M/(m-1).                            (E2)

Their endpoint values are

    J_2(0)=I_w=int P f(.+h)^2,
    C(1)=Ccal_w=int nu B^q C_w^(1-q).

The same heat perspective identity used in GBF gives

    J_2'(s)=-m int rho_s
                        |Gamma^(1/2)grad R_s|^2,         (E3)
    C'(s)=-q(q-1)/2 int rho_s R_s^gamma
              |Gamma^(1/2)grad log(a_s/b_s)|^2.          (E4)

For E3, the exponent is q_*=m/M=1+2/M. Its coefficient is
q_*(q_*-1)/2=m/M^2. The identity

    R_s^2|grad log(a_s/b_s)|^2=M^2|grad R_s|^2

absorbs the entire perspective weight into the derivative and leaves
the exact coefficient m. The backward derivative of A_s cancels
the outer heat operator, as in GBF. No source-density gradient remains.

The endpoint justifications are those of GBF: bounded positive a,b,
Gaussian smoothing on compact interpolation intervals, integrable
derivatives of A_s, and positive monotone dissipation. Thus E3--E4
integrate over the complete interval even when nu is only a finite
measure.

## 3. A positive exact decomposition at every intermediate age

Put

    Y(s)=I+(1-p)J_2(s)-(2-p)C(s)
        =int rho_s[1+(1-p)R_s^2-(2-p)R_s^gamma].          (E5)

Weighted arithmetic-geometric mean gives pointwise

    1+(1-p)R^2-(2-p)R^gamma >=(1-p)(1-R)^2.              (E6)

For example this is exactly GBF's output Young inequality with
the two positive variables 1 and R. Consequently Y(s)>=0 for
every s. The relaxed physical current has the identity

    Bcal_w=Y(s)+(1-p)[J_2(0)-J_2(s)]
                         +(2-p)[C(s)-C(1)].              (E7)

Every term on the right is nonnegative. At s=0 this is GBF's
original output Young plus perspective-Jensen decomposition. At
s=1 it becomes the particularly simple EXACT formula

    Bcal_w=Y(1)+M int_0^1 int rho_s
                             |Gamma^(1/2)grad R_s|^2,    (E8)

and therefore

    Bcal_w >=(1-p)int rho_1(1-R_1)^2
                +M int_0^1 int rho_s
                             |Gamma^(1/2)grad R_s|^2.    (E9)

There is no global bounded-ratio comparison in E8--E9. Large
ratios have not been discarded; they remain inside the exact endpoint
and the literal ratio gradient. The endpoint source weight is
rho_1=B nu, not an unweighted Gaussian or an independent cohort.

## 4. Relation to copy Fisher and the limit of this formulation

At zero physical shift,

    partial_w R_s|_(w=0)=-M^(-1)L^T grad log a_s.

Thus GBF's bridge Fisher is M^2 times the weighted squared
zero-shift derivative of R_s. Its initial value satisfies
V_L=2 Fcal_L(0)/M. This identifies the precise derivative one
would need to control from the endpoint and energy in E9.

It does not supply such a trace estimate. GRD37, exact
`ab8c9c389379817e742eb178ebe9ea26b749ebf0`, proves that the
undefective prior-uniform relaxed comparison fails at high observed
frequencies, even with an actual finite Gaussian prior and bounded
true cap. That family fits within the permitted Cp clock, so a
defect-aware estimate may still hold. Alternatively the true receiving
height has the additional exact surplus p C_w B_m(Z',Z_*), which
was removed before E7 and remains available in the complete floor.

E8 is a useful exact reformulation of that RELAXED part. It neither
restores the discarded actual receiver automatically nor pays the
selected rough row, original material price, or native source terms.
The full two-slot version is obtained by summing the identities.
