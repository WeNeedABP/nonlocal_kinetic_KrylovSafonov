# A weighted coefficient energy comparison with only a small-leg density cost

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete elementary lemma; independent check requested.

Provenance: /root/viscosity_approximation asked whether a velocity
coefficient energy can be compared with two oblique directions while
putting the density mismatch only on the small corrective leg. The
identity below answers that question. It is an algebraic spatial
energy comparison; no actual-time entropy balance or target theorem
is asserted here.

## WSC1. Definitions and exact inequality

Let 0<sigma<2, p be a nonnegative measurable integrable density on R^m,
and B a bounded measurable scalar function. Write osc(B) for its
essential range length (or use any bound on all pointwise differences
after fixing representatives). For a direction d in R^m put

    Q_d(p,B)=integral_R^m integral_R
        [p(z)+p(z+j d)] [B(z+j d)-B(z)]^2
                                      |j|^(-1-sigma)dj dz,
    H_d(p)=integral_R^m integral_R
        |sqrt(p(z+j d))-sqrt(p(z))|^2
                                      |j|^(-1-sigma)dj dz.

A fixed positive normalization of the one-dimensional stable measure
can be inserted in both definitions. Suppose

    d_0=a d_1+b d_2,

where a,b are real. Then for every delta>0,

    Q_(d_0)(p,B)
      <=(1+delta)^2 |a|^sigma Q_(d_1)(p,B)
         +(1+1/delta)|b|^sigma Q_(d_2)(p,B)
         +2(1+delta)(1+1/delta) osc(B)^2
                                         |b|^sigma H_(d_2)(p).       (WSC1.1)

In particular there is NO density cost in direction d_0 or d_1.
The assertion remains valid as an inequality of nonnegative extended
integrals. No smoothness or positive lower bound on p is required,
and no derivative of B is used.

## WSC2. Proof: use the symmetric energy, then take the small leg first

Evenness in j and the base-point change z -> z+j d give

    Q_d(p,B)=2 integral p(z)[B(z+j d)-B(z)]^2 nu(dj)dz.   (WSC2.1)

This equality, not a pointwise replacement of one endpoint weight by
the other, is the useful first step. Let y=z+b j d_2. Along the two-leg
path z -> y -> y+a j d_1=z+j d_0, write

    D_s=B(y)-B(z),      D_m=B(y+a j d_1)-B(y).

Young's inequality gives

    (D_m+D_s)^2<=(1+delta)D_m^2+(1+1/delta)D_s^2.

For the main-leg weight use

    p(z)<=(1+delta)p(y)
                  +(1+1/delta)|sqrt(p(z))-sqrt(p(y))|^2.

Multiply these inequalities in the indicated order, and use
|D_m|<=osc(B) only on the mismatch term. Equation (WSC2.1) now yields

    Q_(d_0)
     <=2(1+delta)^2 integral p(y)D_m^2 nu(dj)dz
       +2(1+1/delta) integral p(z)D_s^2 nu(dj)dz
       +2(1+delta)(1+1/delta)osc(B)^2
                   integral |sqrt(p(z))-sqrt(p(y))|^2 nu(dj)dz.

For each j the translation z -> y preserves Lebesgue measure. Stable
scaling of j gives respectively

    |a|^sigma Q_(d_1),
    |b|^sigma Q_(d_2),
    |b|^sigma H_(d_2)

for the three integrals including the factors of two in the first two.
This proves (WSC1.1). If a or b is zero, its corresponding increment is
zero and the convention |0|^sigma Q=0 means that zero increment term,
without multiplying an undefined infinity by zero.

All identities can first be performed with a truncated jump measure.
The corresponding rescaled ranges are bounded by the full nonnegative
energies, and monotone convergence proves the displayed full-kernel
inequality. Null sets in B and p remain null under the base translations
for almost every j by Fubini, so bounded representatives can be chosen
without changing these integrals.

## WSC3. Two kinetic oblique directions

Let h>0, 0<b_1<b_2, and define in one spatial/one velocity plane

    d_0=(0,1),
    d_1=(-b_1 h,1),
    d_2=(-b_2 h,1).

Set r=b_1/b_2 and epsilon=r/(1-r). Then

    d_0=(1+epsilon)d_1-epsilon d_2.

For 0<epsilon<=1/2 choose delta=epsilon^(sigma/2) in (WSC1.1).
Since 0<sigma/2<1, the main coefficient differs from one by at most
C_sigma epsilon^(sigma/2), and both corrective coefficients are at
most C_sigma epsilon^(sigma/2). Hence

    Q_(d_0)(p,B)
      <=[1+C_sigma epsilon^(sigma/2)]Q_(d_1)(p,B)
       +C_sigma epsilon^(sigma/2)
                       [Q_(d_2)(p,B)+osc(B)^2 H_(d_2)(p)].             (WSC3.1)

The reverse relation d_1=(1+epsilon)^(-1)d_0
+epsilon(1+epsilon)^(-1)d_2 gives the analogous bound for Q_(d_1)
by Q_(d_0) and the same small correction. If B lies in [lambda,Lambda],
its density cost uses (Lambda-lambda)^2.

A crude triangle inequality for sqrt(p)B pays density energies on the
main directions. The present proof avoids that loss because the
symmetric definition first allows all weight to be placed at the
starting point, and the correction leg is taken BEFORE the main leg.
Thus the only shifted density comparison is across the short step.
Any use in a dynamical proof must still pay its own Q and H terms under
the exact observation law and copied-clock measure.
