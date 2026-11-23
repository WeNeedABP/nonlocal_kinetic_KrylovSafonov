# Gaussian moment-matrix variance powers and their exact live-label source

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **GMC28**, version 1.
Status: complete proposed frozen-label matrix current and exact live-source
identity; independent audit requested. No native source absorption or
time-integrated Holder conclusion is asserted.

## 1. Moment matrix and positive first variation

Let mu be a finite positive measure on phase z in R^n and a frozen label
f in [0,1]. Retain all other original latent marks. At a common Gaussian
observation with actual covariance Gamma>0 define

    M(y)=integral g_Gamma(y-z) v(f)v(f)^T mu(dz,df),
    v(f)=(1,f)^T,
    P=M_00, u=M_01/P, V=M_11/P-u^2.

For 0<p<=1/2 set a=1-2p and

    R=P^a det(M)^p=P V^p, E=integral R.                  (GMC1)

Assume initially that M is positive definite. If the label is not
constant mu-almost everywhere, this holds at every y because the
Gaussian is strictly positive. The constant-label case is obtained
through the regularization below. The functional is concave and
homogeneous of degree one: det(M)^(1/2) is concave on the positive
2-by-2 cone, and the weighted geometric mean of P and det(M)^(1/2)
has weights a and 2p. Its derivative is the positive matrix

    DR(M)=R[a E_00/P+p M^(-1)].                         (GMC2)

Equivalently the first variation at one original label f is

    ell_y(f)=V^p+pV^(p-1)[(f-u)^2-V].                   (GMC3)

This is the conditional-variance power of VPC, not the Jensen gap of a
binary entropy applied to the mean label.

## 2. Exact original-mark matrices

For one original even physical mark w with displacement h=Lw retain
the actual sender coefficient lambda<=q(w)=q(-w)<=Lambda. Put

    N(y)=integral q(w)g_Gamma(y-z)v(f)v(f)^T mu(dz,df),
    B=M^(-1/2)N M^(-1/2),
    A=N_00/P=e^T B e,
    e=M^(1/2)(1,0)^T/sqrt(P).

Then |e|=1 and lambda Id<=B<=Lambda Id. The full finite-mark current
is

    J_h=(1/2)integral DR(M):[N(y+h)+N(y-h)-2N(y)].       (GMC4)

For the +h shift write

    S=M^(-1/2)M(y+h)M^(-1/2),
    m=R(y+h)/R(y), t=P(y+h)/P(y),
    z_*=log m-log t, Z=(log m)Id-log S.

The reverse-shift versions are denoted z_*^- and Z^-. The exact
weighted trace relation is

    a z_*+p tr Z=0.                                    (GMC5)

Shifting the receiving integrals in GMC4 yields

    J_h=(1/2)integral R{a A[exp(z_*)+exp(z_*^-)-2]
                    +p tr B[exp Z+exp Z^--2Id]}.        (GMC6)

Define psi(x)=exp(x)-1-x, by spectral calculus for matrices, and

    D_*=integral R[psi(z_*)+psi(z_*^-)],
    D_M=integral R tr[psi(Z)+psi(Z^-)],
    D_h=a D_*+p D_M>=0.                                (GMC7)

For a constant original row lambda, GMC6 is exactly lambda D_h/2.
The common original row and every original label remain in GMC6.

## 3. Matrix Gaussian semiconvexity

Set b_h=h^T Gamma^(-1)h. Normalize the original Gaussian matrix measure
at y by M(y)^(-1/2); its total is Id. It defines a unital positive map
Phi from scalar functions of the original Gaussian score to matrices.
If xi=h^T Gamma^(-1)(y-z), the two relative shift matrices are

    S_+=exp(-b_h/2)Phi(exp(-xi)),
    S_-=exp(-b_h/2)Phi(exp(xi)).

Operator Jensen for the logarithm gives

    log S_++log S_-+b_h Id>=0.                          (GMC8)

For completeness, the required Jensen fact follows from the matrix
inverse inequality (Phi r)^(-1)<=Phi(r^(-1)) for positive scalar r.
The latter is the Schur complement of the positive block integral
with blocks Phi(r), Id, Id, Phi(r^(-1)). Integrating that inverse
inequality in the representation
log X=integral_0^infinity[(1/(1+t))Id-(X+tId)^(-1)]dt
proves log(Phi r)>=Phi(log r). All Gaussian moments used here are
finite at a fixed observation point.

The scalar total-density analogue is
Delta_h^2 log P+b_h>=0. Taking the weighted scalar/trace sum in
GMC8 gives Delta_h^2 log R+b_h>=0, since a+2p=1. Thus

    K_h:=integral R(m-1)log m
         =-integral R Delta_h^2 log R,
    0<=K_h<=b_h E.                                     (GMC9)

## 4. Same entropy Young bound after reverse congruence

At the receiving point, the reverse relative matrix
M(y+h)^(-1/2)M(y)M(y+h)^(-1/2) is orthogonally similar to S^(-1).
Consequently the reverse Z is orthogonally similar to -Z. Changing
variables in the reverse terms therefore gives exactly

    D_M=integral R tr[psi(Z)+m psi(-Z)],
    C_M:=integral R tr(Z+Z^-)
          =integral R(1-m)tr Z.

Apply GFC28's scalar inequality
|(m-1)z|<=eta[psi(z)+m psi(-z)]+(4/eta)(m-1)log m
to the two eigenvalues. For 0<eta<=1,

    |C_M|<=eta D_M+(8/eta)K_h,
    |C_*|<=eta D_*+(4/eta)K_h.                          (GMC10)

No claim that the relative matrices commute is made or needed.

## 5. Finite-mark and full stable physical clocks

Put d_0=Lambda-lambda and Abar=a A+p tr B. Since A=e^TBe,

    |Abar-A|=p|tr B-2e^TBe|<=p d_0,
    ||Abar Id-B||<=d_0.                                (GMC11)

Expand both exponentials in GMC6 into their linear parts and psi.
The latter parts contribute at least lambda D_h/2. By GMC5 the
remaining linear term is

    (1/2)integral R{a(Abar-A)Delta_h^2 log P
                       +p tr[(Abar Id-B)(log S_++log S_-)]}.

Adding b_h to the scalar difference and b_h Id to the matrix sum
does not change this expression, because its coefficients add to zero.
GMC8 and GMC11 bound it from below by

    -(p d_0/2){(a+2)(b_h E-K_h)-(a C_*+C_M)}.

Using GMC10 with eta=min(1,lambda/(2d_0)), and the bound
a D_*+D_M<=D_h/p, gives exactly the GFC constants:

    J_h>=(lambda/4)D_h-p C_small b_h E,
    C_small=(3d_0/2)(1+4/eta).                          (GMC12)

For d_0=0 the exact constant-row identity holds and C_small=0.

The all-mark incoming tangent argument also extends without change.
Concavity gives DR(M_receiver):N_sender>=R(N_sender). Its normalized
sender difference is

    A[(det B/A^2)^p-1]-p(tr B-2A).

Because det B lies in [lambda^2,Lambda^2] and
|tr B-2A|<=d_0, it is at least -p C_large, where
C_large=2Lambda log(Lambda/lambda)+d_0. Therefore

    J_h>=-p C min(b_h,1)E,
    C=max(C_small,C_large).                             (GMC13)

For the full original stable measure |w|^(-d-sigma)dw, 0<sigma<2,
GFC28's exact polar integral proves

    J_full>=-p C_(d,sigma,lambda,Lambda)
                       ||Gamma^(-1/2)L||^sigma E.      (GMC14)

As for GFC, the unregularized statement is an extended limit of
observation-integrated paired finite-annulus currents. Fixed positive
variance regularization gives an ordinary full-mark pairing.

## 6. Defective finite-shift comparison with the actual heat current

For the same direction h define the symmetric score matrix

    B_h=M^(-1/2)(partial_h M)M^(-1/2),
    g_*=partial_h log P=e^T B_h e,
    g=partial_h log R=a g_*+p tr B_h.

The exact current of E under the common directional heat generator
partial_h^2 is

    V_h=integral R[a g_*^2+p tr(B_h^2)-g^2]>=0.          (GMC15)

It is the weighted variance of the scalar g_* and the two eigenvalues
of B_h, with weights a,p,p. Using g_* as a trial center, then using
that it lies between those eigenvalues, gives

    V_h<=p integral R tr[(B_h-g_*Id)^2]
          <=2p integral R tr(B_h^2).                    (GMC16)

Let Q_M=integral R tr[M^(-1)J_h^shift M], where J_h^shift is the
average of the two shifts minus identity, with no physical row.
Reverse change of variables and GMC10 at eta=1 give

    Q_M=(D_M+C_M)/2<=D_M+4K_h,
    p Q_M<=D_h+4p b_h E.                               (GMC17)

The same Gaussian matrix map Phi used in GMC8 satisfies
Phi(xi^2)>=Phi(xi)^2 by the positive block-matrix argument. The scalar
cosh inequality, followed by this matrix inequality, yields

    Q_M>=(exp(-b_h/2)/2)integral R tr(B_h^2)
                            -2[1-exp(-b_h/2)]E.

Together with GMC16 and GMC17 this proves

    D_h >=(exp(-b_h/2)/4)V_h
                  -p[4b_h+2(1-exp(-b_h/2))]E.

In particular, when b_h<=1,

    D_h>=(exp(-1/2)/4)V_h-5p b_h E.                    (GMC18)

This is the matrix counterpart of root's DFG28 finite Fisher bridge.
It is not pure domination: the O(p) defect is retained. Integration
over the actual kinetic ellipsoid and the exact covariance derivative
must follow DFG28's clock accounting.

## 7. Regularization and finite-current justification

Replace V by V+epsilon, epsilon>0. This is an ACTUAL fixed frozen-label
construction: add an independent immutable sign xi=+1 or -1 with
equal probabilities to each original label, setting
f_tilde=f+sqrt(epsilon)xi. Its moment matrix is

    M_epsilon=M+epsilon P E_11,
    det M_epsilon=P^2(V+epsilon).

The physical coefficient is unchanged and independent of the new
sign. All source matrices use the same fixed mixture, so the Loewner
row bounds persist. Thus every theorem above applies with the same
constants to R_epsilon=P(V+epsilon)^p. Its tangent loss on original
labels is

    ell_(y,epsilon)(f)
      =(V+epsilon)^p
         +p(V+epsilon)^(p-1)[(f-u)^2-V].                (GMC19)

For fixed p,epsilon and f in [0,1], this loss and its label derivatives
are bounded. Gaussian backprojection gives legitimate bounded C^2
tests of every original full stable row. The regularized identity
face is epsilon^p times the total mass; it is not zero.

For a nonconstant unregularized label the fixed-shift integrability
can also be justified directly. The determinant is the positive pair
integral with weight (f-f')^2/2. If E_pair denotes its normalized
Gaussian pair posterior and X is a nonnegative function of one
original Gaussian score, Holder and Jensen give

    integral P V^p E_pair X
       <=mu(1)^(1-p)
          [integral P V E_pair X^(1/p)]^p.

Since |f-f'|<=1, the last integral is bounded by one half of the
ordinary original Gaussian integral of X^(1/p). This pays every
fixed Gaussian polynomial or exponential score moment needed for
the finite-shift identities. No latent phase moment is required.

## 8. Exact forward live-label sources

Now let F_s be an actual bounded classical field, evaluated on the SAME
physical law. Write D_w=F_s(z+h)-F_s(z),
b_F=TF+L_qF, and Gamma_q(F,H)=integral q D_wF D_wH nu(dw).
At a fixed positive Gaussian floor and epsilon set

    h_y=(V_y+epsilon)^(p-1),
    C a(z)=integral g_Gamma(y-z)a(y)dy.

The moment identities add to the FORWARD frozen-label current the
exact signed term

    N_live=2p integral P h E[(F-u)b_F | y]dy
            +p integral P h E[Gamma_q(F,F)|y]dy
            +p mu Gamma_q(F^2,C h)
            -2p mu Gamma_q(F,C(hu)).                    (GMC20)

This is minus VPC13, which uses backward physical time. The sign
convention here agrees with the forward physical current GMC4.
Expanding the two commutators gives an equivalent full-mark formula

    N_live=integral mu(dz) b_F(z) C[partial_f ell_y(F(z))](z)
       +integral mu(dz) q(z,w)nu(dw) {
          D_w [ C(partial_f ell_y(F(z)))(z+h)
                    -C(partial_f ell_y(F(z)))(z)]
          +p D_w^2 C h(z+h)},                          (GMC21)

where partial_f ell_y(f)=2p h_y(f-u_y). In each backprojection the
argument f=F(z) is the SENDER value held fixed while y is integrated.
The final D_w^2 term is nonnegative in this forward convention and
must not be charged as an absolute negative error. The mixed term
is signed and involves the actual shifted test.

Formula GMC21 is equivalently the exact per-mark expression

    ell_receiver(F+D_w)-ell_sender(F)
                              -D_w partial_f ell_sender(F)

after adding the frozen current and Gaussian backprojecting. The
quadratic Taylor expansion in the LABEL f is exact, not an expansion
in the physical mark. This identifies the precise possible square
completion with the native positive bracket.

For CPB's stopped semimartingale, the finite-variation drift is an
actual signed source measure and every true exit remains an additional
receiving term. GMC20--21 do not erase that term or normalize a live
mass. A generic bound on the drift uses Cp epsilon^(p-1) times its
total variation; an improved half-power is not automatic against an
arbitrarily concentrated source. An absorption of the mixed term
requires its exact Bregman orientation and has not been assumed here.

## 9. What the theorem does and does not resolve

The frozen continuous-label conditional-variance entropy now has an
exact full Gaussian O(p) physical clock and the correct finite-mark
Fisher reserve. This was not supplied by VPC's bounded-relative-score
stable-copy estimate. The live source has been retained in full.

If F is phase-readable, its unregularized conditional variance tends
to zero under identity Gaussian observation even for a singular phase
law. That qualitative endpoint does not provide a uniform rate over
native classical approximations. Positive regularization introduces
epsilon^p mass at that endpoint; allowing epsilon to vary adds its
actual derivative. Neither issue is resolved by a frozen current.
The next task is to analyze GMC21's signed square completion together
with the native time-integrated transport and jump constraints.

Sources: GFC28 v1, blob 2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd;
DFG28 v1, blob 6c45f5ef67f64b5b5614a29d4c998a536cff4dde;
VPC, blob 47870297bb9c6b4cdad701c096a51fc21c54a9dc.
The matrix extension and its reverse-congruence calculation were
derived here. No unrestricted target conclusion is claimed.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
