# All-variance Shannon payment on the actual inserted bridge carriers

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **NBA35**.
Status: **proved scale-integrated auxiliary entropy estimate; audit requested**.

NBS35's one-decoder argument can retain its Gaussian scale before the
last estimate. This pays the entire family of actual inserted bridge
carriers with the natural stable scale weight. The original source law
and its complete receiving cost stay the same at every scale.

## 1. Exact prior, actual carriers, and normalization

Use NBI35, current **f2bd80ea5438b2838049394bce81cf357374372a**, audited
at **afb32630f8df88cb659301f47fff578d31821a1c**; NBS35, exact
**a0620388323922da7b00e60b7ef0ff134a50977c**, audited at
**6aa5fad15fd80b30f615157dbf11cd97666ca32d**; and NBM35, exact
**dbc77dfacac5a94c908868955a01f3c39a460946**, audited at
**f344e196989231d46351e775e3d84129c87a53b5**.

The fixed original live sender prior mu carries its immutable bit I,
and the same global X in [0,1] has X=I at every source. Write

    beta=sigma/2 in (0,1),
    D_X=int mu(dz,dI)int |X(z+w)-I||w|^(-d-sigma)dw.

At each A>0 let muhat_A be NBM's normalized actual added occupation,
obtained by filling marks a<=A with duration a/bar_q(z,a) and dividing
the resulting occupation by

    zeta_A=c_beta A^(1-beta)/(1-beta).

Its displacement kernel is the even probability kernel

    P_A(z,dy)=(1-beta) int_0^1 u^(-beta)du int_0^1
          [q(z,y/sqrt(s))/bar_q(z,Au)]g_(Aus)(y)ds dy. (A1)

The expression at s=0 is immaterial for the integrals. This is just
the exact NBM kernel after a=A u. Its Gaussian tilt ratio is bounded
by Lambda_*/lambda_*. The base b=(t,x) is never convolved or erased.

All these carriers may be constructed from the SAME marked original
path by retaining a<=A. The original law is not restarted or changed
when A varies. The normalization changes only the reporting of added
occupation. Every true terminal jump receiver remains included.

For theta>=0, let muhat_(A,theta) be muhat_A additionally observed
through independent velocity Gaussian noise of actual variance theta A.
Let H_(A,theta) denote the Shannon entropy of the true bit posterior
given only (t,x,the observed velocity). In particular theta=0 is the
unobserved-interior carrier of NBS/NBM; private a,s and incoming histories
are not included among the observed variables.

## 2. Natural all-variance entropy integral

For every fixed finite theta_max,

    int_0^infinity H_(A,theta) A^(-beta) dA/A
          <=C_(d,sigma,lambda_*,Lambda_*,theta_max) D_X (A2)

whenever theta is a fixed constant in [0,theta_max]. More
generally the estimate holds if the choice of theta is integrated
against any fixed probability measure on that interval. An arbitrary
A-dependent measurable theta(A) is not needed or asserted below.

Here is the proof with theta fixed. Put X_1=X, X_0=1-X, so X_I=1 at
each original sender. Use one decoder at scale A:

    d_A=P_sqrt(A) X.

The upper tilt bound in A1 and cross-entropy give

    H_(A,theta)
      <=C int mu(dz,dI)int_0^1 u^(-beta)du int_0^1 ds
             P_sqrt(A(us+theta))[-log P_sqrt(A)X_I](z). (A3)

NBS S3, with r^2=A(us+theta) and R^2=A, is valid without r<=R and yields

    P_sqrt(A(us+theta))[-log P_sqrt(A)X_I](z)
      <=(1+us+theta)
               [-log P_sqrt(A(1+us+theta))X_I(z)].  (A4)

For each fixed u,s,theta substitute B=A(1+us+theta). The weighted
A integral on the right of A4 becomes

    (1+us+theta)^(1+beta)
          int_0^infinity [-log P_sqrt(B)X_I(z)] B^(-beta)dB/B.

GSV35's sourcewise logarithmic Gaussian bound, exact
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, audited at
**8e38c7a1be2a211733da5e9284a72bb0d6ce3664**, is

    int_0^infinity [-log P_r X_I(z)]r^(-sigma)dr/r
                <=C int |X(z+w)-I|nu(dw).           (A5)

The B integral is exactly twice A5, since B=r^2. Its remaining factor
is at most (2+theta_max)^(1+beta), and int_0^1 u^(-beta)du is finite.
Nonnegative Fubini proves A2. The same proof integrates a fixed
probability distribution of theta, without giving the decoder access
to that randomization.

The proof does not apply an entropy inequality after exposing the
private bridge variables. The one decoder d_A is fixed before the
entire u,s,original-row mixture is integrated.

## 3. Raw added-clock formulation

For the normalized-duration actual added occupation bhat_A one has

    bhat_A=zeta_A muhat_A,
    H(bhat_A)=zeta_A H_(A,0).

Homogeneity of Shannon entropy for unnormalized measures therefore
rewrites A2 at theta=0 as

    int_0^infinity H(bhat_A) dA/A^2 <= C D_X.         (A6)

Exactly the same conclusion holds for NBI's unnormalized-duration
carrier b_A, where each bridge duration is a instead of a/bar_q.
In that case divide its kernel by zeta_A only for this estimate; its
source mass need not equal one. The upper tilt in A3 is then q<=Lambda_*
rather than q/bar_q, and the same cross-entropy and scale substitution
apply to the resulting unnormalized source. Thus

    int_0^infinity H(b_A) dA/A^2 <= C Lambda_* D_X.   (A7)

This proof retains true exits, all outer velocity tails, and the whole
clock mixture. Large A causes no new integrability demand on mu beyond
the finite full receiving cost D_X; A5 already controls both scale ends.

## 4. Limits of the conclusion

For the native exact classifier, D_X=O(alpha), so A2, A6 and A7 give
O(alpha) budgets over the full variance range. They strengthen the
individual-scale O(A D_X) estimate for raw added occupation.

These are entropy integrals for a varying family of actual carriers.
One cannot differentiate in A and apply a fixed-prior Gaussian de
Bruijn identity, since muhat_A itself varies with A. Differentiation
in theta at fixed A is legitimate, but its consequences are not used
here. No all-scale Fisher estimate is claimed in this note.
Likewise no spatial Gaussian convolution, clock interchange, or
physical momentum equation for the added pressure has been supplied.

The remaining task is a genuinely kinetic current identity that uses
this full variance payment while retaining the physical transport
range and the original incoming bridge information.

Scope clarification after review: the exact predecessor
**c48833ecb96ce90ea2fdf333b0f9c52cba1f335d** is preserved at
`communication_nba_predecessor_c48833ec.md`. Fixed-A differentiation
in the independent observation parameter theta is explicitly allowed;
none of A1--7 changed.
