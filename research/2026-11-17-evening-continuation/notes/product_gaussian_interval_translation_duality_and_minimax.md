# General Gaussian interval duality, pivot Schur control, and the free-row current

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **GTD28**, version 1.
Status: exact general-population identities and a precise remaining minimax gate. No full fractional-current inequality is asserted.

## 1. One old optimizer and one actual population

Let mu be a finite phase measure, and let u(z)=(u0(z),u1(z)) be
bounded disjoint coordinates in [0,delta]. Fix delta<ell<2delta,
a positive Gaussian covariance Gamma, and the actual old optimizer

    c(Y) in argmin_{c0+c1=ell, ell-delta<=c_i<=delta}
        int g_Gamma(Y-z) L(u(z),c)mu(dz),

    L(a,c)=sum_i(a_i-c_i)_+.

Choose the genuine KKT subgradients gamma_i(Y,z) as in IKT28:

    gamma_i in partial_(a_i)L,
    int gamma_0 g_Gamma mu=int gamma_1 g_Gamma mu=m(Y).

Define the source backprojection and its actual label tangent by

    C_z(a)=int g_Gamma(Y-z)L(a,c(Y))dY,
    b_z=int g_Gamma(Y-z)gamma(Y,z)dY,
    E=int C_z(u(z))mu(dz).                             (GTD1)

Then b_z is a subgradient of the convex function C_z at u(z).
The optimizer c, the KKT selection and the population are all held
fixed during the receiver comparisons below.

## 2. Exact common-translation identity

For a common phase translation h and arbitrary bounded sourcewise
receiving labels v(z), define the joint convex remainder

    D_h(Y,z)=L(v(z),c(Y+h))-L(u(z),c(Y))
       -gamma(Y,z).(v(z)-u(z))
       +gamma(Y,z).(c(Y+h)-c(Y)) >=0.                  (GTD2)

After changing variables in the Gaussian receiver integral,

    C_(z+h)(v(z))
       =int g_Gamma(Y-z)L(v(z),c(Y+h))dY.

The KKT equality and c0+c1=ell make the summed decision term vanish
EXACTLY. Hence

    int [C_(z+h)(v(z))-C_z(u(z))
                       -b_z.(v(z)-u(z))]mu(dz)
        =int int g_Gamma(Y-z)D_h(Y,z)mu(dz)dY >=0.     (GTD3)

This is valid for every common translation h, without a small-mark
expansion. The receivers may have arbitrary source-dependent label
values. Convexity is used on the independent-coordinate extension
of the loss, so the fact that actual labels lie on two axes poses
no problem.

The identity explains the favorable complete current for a constant
translation-invariant physical row and native coordinate submartingales.
It does not say that the same sourcewise remainder is nonnegative
before integration over the actual population.

## 3. Convex-conjugate form and a genuine pivot second-moment inequality

Since b_z belongs to partial C_z(u(z)), Fenchel equality gives

    C_z^*(b_z)=b_z.u(z)-C_z(u(z)).

Taking the independent infimum over receiving labels in GTD3 yields

    int C_(z+h)^*(b_z)mu(dz)
                   <=int C_z^*(b_z)mu(dz).            (GTD4)

The conjugate can be taken on all of R^2. For the original hinge loss,
b_z lies in [0,1]^2 and the conjugate is finite because the decision
thresholds are bounded. Equivalently one may first use finite
populations and then the bounded integral formulation.

Thus the aggregate dual backprojection has a global maximum at the
zero common translation. This is an exact population-level statement,
not a property of each source separately.

For a legitimate smooth, strongly convex regularization in the live
labels, with the regularization included inside the same particle
loss, differentiate GTD4 twice at h=0. Write all derivatives of C
at (z,u(z)). The implicit minimizer defining the conjugate gives

    partial_(zz) C_z^*(b_z)
       =-C_zz+C_za(C_aa)^(-1)C_az.

Consequently, as quadratic forms on phase translations,

    int C_zz mu >=int C_za(C_aa)^(-1)C_az mu.          (GTD5)

For example adding a fixed positive multiple of |a|^2 inside the
particle loss makes C_aa positive definite, and a smooth convex
hinge approximation makes the derivatives ordinary. A decision
regularization, if used, must also be included inside that same
loss and its KKT term kept. At a constrained optimizer the common
decision directional derivative is nonnegative; GTD4 and GTD5
still follow even if GTD3 then has an extra favorable KKT term.

No unsmoothed inverse Hessian is asserted where the hinge has atoms
or a zero curvature direction. The finite convex identity GTD3 is
the authoritative statement in that case.

Equation GTD5 is a rigorous aggregate Gaussian control of the mixed
label/phase derivative by the frozen phase second derivative. It
records the pivot second-moment mechanism. It is not a strict
retained Fisher fraction, a weighted-q inequality, or a fractional
stable comparison by itself.

## 4. The exact coefficient-weighted KKT remainder

Let q(z,w) be an actual source/mark row independent of the Gaussian
output. In GTD3 insert the factor q before integrating in z.
The same change of variables gives

    int q[C_(z+h)(v)-C_z(u)-b_z.(v-u)]mu
       =int int q g D_h mu dY
           -int [c0(Y+h)-c0(Y)] H_q(Y,w)dY,

    H_q(Y,w)=int q(z,w)g_Gamma(Y-z)
                          [gamma_0-gamma_1]mu(dz).   (GTD6)

The unweighted KKT condition says H_1=0, not H_q=0.
For a row constant across the sources at a fixed mark, the remainder
vanishes. For a general measurable base-dependent row it is real.

The paired full-stable formula averages GTD6 at h=L_phys w and
h=-L_phys w and integrates the ORIGINAL even mark measure. No
Gaussian-output-dependent physical row is substituted to cancel H_q.
No actual covariance or time derivative of c has been omitted:
GTD6 is a finite current identity with the old optimizer.

## 5. Free-row optimization and the original material term

For a pair of actual receivers set

    A(z,w)=C_(z+h)(u_plus)+C_(z-h)(u_minus)-2C_z(u),
    d(z,w)=b_z.(u_plus+u_minus-2u).

The unweighted identity gives

    int A(z,w)mu(dz)>=int d(z,w)mu(dz).                (GTD7)

Suppose the source material derivative is supplied by an original
comparison row k(z,w) in [lambda,Lambda], with all original hinge
remainders and the original-paid barrier source retained favorably.
The complete current has the lower expression

    (1/2)int int [q(z,w)A(z,w)-k(z,w)d(z,w)]
                                            mu(dz)nu(dw). (GTD8)

This is the correct place for the ORIGINAL k. Replacing it by q
would erase the actual material term.

If the auxiliary row may be selected freely in [qlo,qhi], its
instantaneous maximizing choice is qhi when A>=0 and qlo when A<0.
Thus its formal optimized expression is

    (1/2)int int [qhi A_+-qlo A_--k d]mu nu.           (GTD9)

A is even in w, so this optimization respects the mark symmetry.
A smooth selector and an actual self-consistent law still have to be
constructed before using GTD9 along an evolution. This note asserts
the algebraic optimum, not that law construction.

Using GTD7, the optimized expression is at least

    (1/2)int [
       (qhi-qlo) int A_+ mu
       -(Lambda-qlo) int d_+ mu
       +(lambda-qlo) int d_- mu]nu,                  (GTD10)

provided qlo<=lambda. This is a useful precise reduction. An
unweighted nonnegative sum of A-d does not control the positive and
negative d parts separately at arbitrary original contrast.

A complete Gaussian fractional propagation theorem would need to
bound the genuine optimized quantity in GTD9 below by a positive
full source fractional-score moment minus a structural width clock,
or supply an exact time-integrated native correction. GTD3--5 alone
do not establish either statement.

## 6. Convex coordinate transforms must keep their original birth

If one uses a fixed increasing convex coordinate transform v=Phi(u),
the original raw comparison equation does NOT become T v+L_k v<=0.
Its exact formula is

    (T+L_k)Phi(u)
       =Phi'(u)(T+L_k)u
          +int k(z,w)[Phi(u_receiver)-Phi(u)
                         -Phi'(u)(u_receiver-u)]nu(dw), (GTD11)

with the ordinary unpaired generator convention, or its identical
paired version. The displayed Bregman birth is nonnegative and must
be retained in GTD8.

Accordingly a snapshot obstruction constructed by assigning an
arbitrary transformed-coordinate material jet does not automatically
apply to transformed native coordinates. Conversely, GTD11 does not
by itself prove a full interval current: the actual old optimizer
and coefficient-weighted remainder remain.

## Scope

GTD3 and GTD4 are finite, general-population identities. GTD5 is
their legitimate smooth consequence. GTD6 identifies the exact
weighted obstruction, and GTD9--10 formulate the free-row minimax
problem without hidden label or law changes.

Sources read: IKT28 v1 0a198ac6b3e9c6d9287ebe4e779022cd0bef0828;
OIC28 v1 fc03d505f744b2256b97706c4003babb44bb4435. The common-translation
and conjugate argument is reconstructed here. The exact target and
the general native current remain unresolved.

Fixed authorized deadline: 2026-11-18 04:39:15 UTC.
