# A squared-norm decision with constant Fisher metric

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **SNM37**.
Status: exact reparametrization, constant-row Bregman comparison, and
same-prior relaxed-current formula. Nonlinear coercivity remains open.

The root proposed isolating the actual decision/Fisher interface after
DGI37. The transform below was independently recognized in parallel by
`/root/repository_history`; the present author records its complete
physical/copy cancellation. No independent origin of that shared
observation is claimed.

## 1. Exact loss, original fields, and new variables

Use PJB37 `9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`, audited
at `8065e3180dd401802d07fc6f751b1baa73341a6e`; RFL37 v2
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, audited at
`499dd302c3f638b0bd07a35ee587777856ead0ec`; and NRV37
`7ed27f2e7e1db3c8b4315f3900cddc17acdead24`. The complete sources
were read. Every physical receiver and source is still the original
cap u_i=1-f_i/H on one common law.

Fix c>=2, 0<p<=1/4, k=c/p, alpha=(c-p)/(1-p), and e>=0.
For one active field and its old output decision put

    U=u^(c/2), f=v^(alpha/2), m=2/p.

The literal PJB loss becomes EXACTLY

    ell_e(u,v)=F_(p,e)(U,f),
    F_(p,e)(U,f)=p(U^m+e)f^(2-m)+(1-p)f^2-e^p.             (S1)

Indeed u^k=U^m, v^(1-k)=f^(2-m), and v^alpha=f^2. The
letter f in this note is the transformed OUTPUT decision, not
one of the original cap heights f_i. Those heights remain inside u.

For the actual posterior pi_y=K(y-z)mu(dz)/P(y), the optimizer is

    f(y)=[E_(pi_y)U^m+e]^(1/m)=R(y)^(p/2),
    R=a/P+e, a=K(u^k mu), P=Kmu.                          (S2)

Thus the observed value is the sum of conditional L^m norm SQUARES,
with its exact intrinsic-floor subtraction. The nonlinear core S1
depends on p but no longer on c. The original scalar source and
baseline budget still depend on the fixed c and are not rescaled away.

## 2. Joint convexity and an exact Bregman change of variables

For m>2, G(U,f)=U^m f^(2-m) is jointly convex. At U,f>0 its
Hessian has positive diagonal entries and determinant

    m(m-2)U^(2m-2)f^(2-2m)>0.

The additional p e f^(2-m) and (1-p)f^2 are convex. The
continuous extension to U=0 is also convex. Consequently F
has a nonnegative finite joint Bregman D_F.

Let b_U(u',u)=u'^(c/2)-u^(c/2)
                         -(c/2)u^(c/2-1)(u'-u),
and define b_f(v',v) similarly for the power alpha/2. Direct
chain-rule expansion gives the FINITE identity

    D_ell((u',v'),(u,v))
       =D_F((U',f'),(U,f))+F_U(U,f)b_U(u',u)
                                      +F_f(U,f)b_f(v',v). (S3)

The first extra term is nonnegative: c/2>=1 and F_U>=0.
The second need not have a sourcewise sign. It cannot be dropped
pointwise. At the old OUTPUT optimum, however,

    E_(pi_y)F_f(U,f(y))=0.                                (S4)

This follows directly from S2, or by dividing the original Euler
equation by the positive scalar derivative df/dv, which depends
only on y.

For a constant physical row, v'=v(y+Lw), so b_f(v',v) does
not depend on the hidden source z. Integrating S3 against the
SAME K(y-z)mu(dz)dy kills that last term EXACTLY. Therefore

    original joint physical floor
         >=a_0 int mu K int nu(dw)
                  D_F((U(z+Lw),f(y+Lw)),(U(z),f(y))).      (S5)

This includes all mean-changing branches and the true cap
0<=U(z+Lw)<=1. The additional positive source remainders in
S3 have not been counted again. A source-dependent residual
row does not have the cancellation S4 and is not covered by S5.

For the covariance copy the height is frozen, so b_U=0. The
NEW optimal receiving v_s(y+h) is still source-independent
given y,h. The old Euler identity S4 again cancels the last
term. Thus PJB's complete finite-copy identity is EXACTLY

    N_e(K_s)-N_e(K)=int mu K int G_s(dh)
                 D_F((U(z),f_s(y+h)),(U(z),f(y))).         (S6)

No receiving decision has been refitted to an auxiliary prior.
The actual new decision is present, and its adaptation occurs once.

## 3. Constant conditional decision Hessian and exact Fisher

Direct differentiation gives

    F_f=2(1-p)f[1-(U^m+e)/f^m],
    F_ff=2(1-p)[1+(m-1)(U^m+e)/f^m].                      (S7)

At the ORIGINAL posterior optimum, S2 therefore yields

    E_(pi_y)F_ff=2m(1-p)=4(1-p)/p.                        (S8)

The metric is genuinely constant after the required conditional
average. It is not an individual-source Hessian identity. Hence
the literal directional covariance Fisher is

    V_L=4(1-p)/p * int P |L^T grad f|^2                   (S9)

for one slot, summed over the two colors in the full objective.
For the intrinsic floor f=R^(p/2), this is exactly
p(1-p)int P R^p|L^T grad log R|^2.

The quadratic decision component in S1 also supplies globally

    D_F((U',f'),(U,f))>=(1-p)(f'-f)^2.                    (S10)

The remaining monomial and floor Bregmans are nonnegative.
S10 alone has only an order-p fraction of the conditional
decision Hessian S8. The Gaussian conditional fluctuation must
still be retained to obtain the desired fractional-scale gain.

## 4. A compact exact relaxed-current formula

For the following formula set e=0 and work first on a common
finite physical annulus. Let

    B(z)=K^*[f^(2-m)](z),
    C_w(z)=K^*[f(.+Lw)^(2-m)](z),
    I=int P f^2=N,
    I_w=int P(y)f(y+Lw)^2dy,
    Q=m/(m-1)=2/(2-p).

Minimize only the receiving U'>=0 at each physical source and
mark, leaving the output decision fixed. Its unique minimizer
is U'=U(B/C_w)^(1/(m-1)); the true cap can only improve the
lower value. The source-completed constant-row oriented mark
then obeys

    J_w/a_0 >= I+(1-p)I_w-(2-p)Ccal_w,
    Ccal_w=int U^m B^Q C_w^(-1/(m-1))dmu.                 (S11)

To check the FULL base cancellation, before integration the
colored minimum is p(m-1)U^mB[1-B^(1/(m-1))C_w^(-1/(m-1))],
and the quadratic base change is (1-p)K^*(f_w^2-f^2).
The original output Euler relation gives
int U^m B dmu=int P f^2=I. Since p(m-1)=2-p, the result is
precisely S11. No separate divergent positive frozen current
has been subtracted.

The right side of S11 is nonnegative: it is the sourcewise
infimum of the integrated joint D_F, whose old decision-linear
term cancels by S4. This sign is valid for an arbitrary positive
kernel, not just a Gaussian. Its quantitative use for Gaussian
translation is the additional issue.

There is an honest source bound, but not a product factorization:

    int U^m B^Q dmu <=int P f^Q.                          (S12)

Jensen gives B^Q<=K^*[f^((2-m)Q)], and S2 with e=0 then
gives m+(2-m)Q=Q after actual Fubini integration. The other
factor C_w^(-1/(m-1)) has homogeneous degree 2-Q in f.
It is correlated with that amplified source. Replacing their
integral in S11 by a product of masses is not justified.

## 5. The remaining nonlinear comparison

S5--S9 reduce the constant-floor problem to a uniform estimate
for the actual conditional L^m norm-squared geometry, with
m=2/p and a constant conditional Fisher metric. The desired
DGI reserve would require the whole stable integral in S5 to
control p^(sigma/2)kappa^(sigma-2)V_L. Neither S10 nor the
mere nonnegativity of S11 proves that estimate.

GFI's unweighted Gaussian-fiber theorem and HGM's exact negative
means are relevant to this formulation, but their weights and
correlated source factors must still be matched honestly. A
plain fiber variance is not automatically the gradient integral
S9. The rough residual row, original delta J allocation, actual
selector, and native parameter order remain separate obligations.
The transform changes none of those original data or permissions.
