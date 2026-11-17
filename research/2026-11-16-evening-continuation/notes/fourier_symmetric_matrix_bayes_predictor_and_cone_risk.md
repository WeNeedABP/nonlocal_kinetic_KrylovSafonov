# A bounded symmetric matrix Bayes predictor and a sharp cone-risk comparison

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **SMB26**, version 1.
Status: complete finite-dimensional auxiliary lemma; independent audit
required. A full native kinetic ledger is a separate obligation.

The unrestricted matrix regression predictor M1(M0+M1)^(-1) can be
nonnormal and arbitrarily large in Euclidean operator norm. Restricting
the SAME vector square loss to symmetric predictors gives a canonical
matrix between zero and the identity, without a condition-number
premise. This restriction changes the risk; it is not a formula for
the original parallel sum.

## 1. The exact symmetric minimization

Let M0,M1 be positive semidefinite real n by n matrices, M=M0+M1.
For a symmetric real matrix W put

    F_M(W)=Tr[W M0 W+(I-W)M1(I-W)]
          =Tr[M W^2]-2Tr[M1 W]+Tr[M1].

Define

    R(M0,M1)=inf_(W=W^T) F_M(W).                         (SMB1)

When M is positive definite, differentiating in the space of symmetric
matrices gives the Sylvester equation

    M W+W M=2M1.                                         (SMB2)

Its unique solution is

    W=2 int_0^infinity exp(-tM)M1 exp(-tM)dt.             (SMB3)

Indeed differentiate exp(-tM)M1 exp(-tM) and integrate. The lower
matrix bound M1>=0 gives W>=0. Since M1<=M,

    W<=2 int_0^infinity exp(-tM)M exp(-tM)dt=I.           (SMB4)

Thus the unconstrained optimum WITHIN THE SYMMETRIC MATRICES
automatically obeys 0<=W<=I. No additional clipping is performed.

For any symmetric H, expansion and SMB2 give the exact gap

    F_M(W+H)-R(M0,M1)=Tr[H M H]>=0.                      (SMB5)

Multiplying SMB2 by W and taking traces yields
Tr[M W^2]=Tr[M1 W]. Taking its trace without W yields
Tr[M W]=Tr[M1]. Therefore

    R=Tr[(I-W)M1]=Tr[W M0].                              (SMB6)

All statements extend to singular M. In an eigenbasis of M, with
eigenvalues m_j>=0, the canonical solution has entries

    W_jk=2(M1)_jk/(m_j+m_k)       if m_j+m_k>0,
    W restricted to ker M = I/2.                        (SMB7)

There are no cross terms between ker M and its orthogonal complement:
0<=M1<=M implies M1 annihilates ker M. Equivalently SMB7 is the
limit of the positive definite construction for

    M0,delta=M0+(delta/2)I,    M1,delta=M1+(delta/2)I.

This supplies a Borel choice W in all cases, still with 0<=W<=I.
The risk and SMB5--6 are independent of its irrelevant common-kernel
block. Smooth differentiation can be done before delta decreases
to zero; no derivative of an arbitrary eigenbasis is required.

## 2. Envelope and finite-source identities

For an absolutely continuous matrix curve staying positive definite,
the derivative of the risk is exactly

    dR=Tr[W^2 dM0+(I-W)^2 dM1].                          (SMB8)

The derivative of W drops out by stationarity WITHIN the symmetric
space. In singular cases the finite identity below is safer than
claiming pointwise differentiability.

For a second pair N0,N1, put N=N0+N1 and let Z be its canonical
symmetric minimizer. Then

    R(N0,N1)-R(M0,M1)
      =Tr[W^2(N0-M0)+(I-W)^2(N1-M1)]
                    -Tr[(Z-W)N(Z-W)].                  (SMB9)

This follows by applying SMB5 for the N-pair at the competitor W.
In particular R is concave and one-homogeneous in the pair of positive
matrices, since it is an infimum of linear functions. Its bounded
loss matrices, W^2 and (I-W)^2, also give a trace-norm Lipschitz
bound on positive pairs.

For a literal source pair N_i, the source loss at the CURRENT
predictor is

    L_source(W)=Tr[W^2 N0+(I-W)^2 N1]
              =R(N0,N1)+Tr[(Z-W)N(Z-W)].                (SMB10)

One must retain the nonnegative last term. Replacing a current
source loss by the source's refitted Bayes risk is not an identity.

## 3. Exact physical output-shift algebra

Let A0,A1 be any positive semidefinite matrices, A=A0+A1. For two
symmetric predictors W,W'=W+Delta, direct expansion gives

    F_A(W)-F_A(W')
      =2Tr[Delta(A1-A W)]-Tr[Delta A Delta].              (SMB11)

This fixes the sign convention: the displayed quantity is the
loss at W MINUS the loss at W'. The reverse order has the opposite
sign. All physical output shifts in a kinetic ledger must be
matched to this convention before SMB11 is applied.

If A_i=M_i, the linear term is zero:

    Sym(M1-M W)=0,

by SMB2. Hence the exact difference becomes -Tr[Delta M Delta].
For coefficient-weighted or receiving-feature matrices A_i, that
cancellation need not hold. The boundedness of W does not remove
the first term of SMB11 for those different matrices.

This is algebra only. It neither identifies A_i with M_i in an
actual kinetic law nor integrates an infinite mark measure against
a constant bound.

## 4. Rank-one features and a sharp uniform cone comparison

Suppose

    M_i=P_i E_i[psi psi^T],    P_i>=0,

where E_i is a probability expectation when P_i>0. Take the bounded
feature map

    psi(v)=(1,a beta(v)),    |beta(v)|<=1,    0<=a<1.     (SMB12)

Here beta may be any measurable map into a Euclidean unit ball;
no generator claim is needed for this section. For all two feature
vectors u,v in its image,

    u.v>=1-a^2,    |u|,|v|<=sqrt(1+a^2).

Let B=P0 P1/(P0+P1), with B=0 when the total mass is zero.
Then the risk satisfies

    [(1-a^2)^2/(1+a^2)] B <= R(M0,M1) <= (1+a^2)B.       (SMB13)

To prove the lower bound, let W be any symmetric matrix and put

    e0=E_0|W psi|^2,    e1=E_1|(I-W)psi|^2.

For independent color features u,v, symmetry gives

    u.v=(W u).v+u.(I-W)v.

Averaging, using the uniform positive inner product and Cauchy--Schwarz,
gives

    1-a^2 <=sqrt(1+a^2)(sqrt(e0)+sqrt(e1)).

The elementary weighted inequality

    (sqrt(e0)+sqrt(e1))^2
          <=(P0 e0+P1 e1)(1/P0+1/P1)

proves the lower bound for positive P_i; zero masses are immediate.
For the upper bound choose W=pI, p=P1/(P0+P1), and use |psi|^2<=1+a^2.

The lower coefficient is sharp. In n=2 take equal masses P0=P1=1/2,
with deterministic features

    psi0=(1,a),    psi1=(1,-a).

Then M=diag(1,a^2). Formula SMB2 gives diagonal entries 1/2 and
off-diagonal entry -a/(1+a^2), and SMB6 gives

    R=(1-a^2)^2/[4(1+a^2)],    B=1/4.                    (SMB14)

At a=0 the result is the ordinary scalar Brier risk. If desired,
normalize the feature by sqrt(1+a^2); its norm is then at most one,
and SMB13 becomes

    [(1-a^2)/(1+a^2)]^2 B <= R <= B.

The uniform comparison uses a common acute cone of feature vectors.
It does NOT hold with the same constant for arbitrary bounded
features, or for Gaussian-weighted (1,v) features whose norm tends
to zero at infinity.

## 5. Why this differs materially from the parallel sum

For nonorthogonal linearly independent vectors u,v, take
M0=u u^T and M1=v v^T in their two-dimensional span. There is an
oblique linear map W with W u=0 and W v=v. The unrestricted matrix
square loss is zero, so its parallel-sum trace is zero.

A symmetric W with these properties would instead satisfy

    u.v=u.Wv=(Wu).v=0,

a contradiction. Thus the symmetric risk is strictly positive.
SMB13 quantifies this distinction uniformly for cone features.

The symmetric risk therefore cannot be substituted into a prior
parallel-sum formula without redoing that formula. Its advantage
is its own exact bounded predictor, gap identity and ordinary
scalar-risk comparison.

## 6. Native scope and next obligation

BLC26 currently uses Gaussian-weighted affine features to establish
its exact copied moment lower bound. SMB does not change that
observation, law, source or feature by declaration. For those
existing features SMB1--11 apply algebraically, but SMB13's
uniform cone comparison does not.

A bounded coordinate feature of the form SMB12 is a possible
separate choice. To use it in the actual native ledger, one must
compute its full original/natural feature generator, physical
output-shift orientation, copy term and literal source loss, with
every physical receiving tail retained. Bounded W alone is not
a justification for integrating its jump increments against the
infinite stable intensity. The current source must retain SMB10.

This note was derived in response to the exact nonnormality issue
raised by `/root/native_information`. A targeted repository search
for matrix posterior and parallel-sum risks found nearby covariance
current notes, but no prior instance of SMB2--14 in the inspected
sources. That search is not an exhaustive novelty claim.

The unrestricted kinetic Holder target remains unresolved.
