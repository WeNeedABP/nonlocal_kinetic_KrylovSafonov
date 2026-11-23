# Balanced hinge pairs match the source derivatives exactly

Date: 23 November 2026. Author: `/root`.
Identifier: **HPE37**.
Status: **proved variational, pair and endpoint interfaces; full current open**.
The jointly convex hinge candidate was proposed by `/root/established_results`
while testing FBO37's mixed feature/decision obstruction.

## 1. One actual law and a bounded monotone loss

Use the same original complementary cap fields and common future buffer:

    h_i=f_i+u, 0<=f_i<=H, max(f_0,f_1)=H,
    A_q h_i+delta_src J_i<=-eta.

Choose u_0<L and H>2L. For theta in [-1,1], define

    P_0(z,theta)=(1-h_0(z)/L-theta)_+,
    P_1(z,theta)=(1-h_1(z)/L+theta)_+,
    phi(h,theta)=P_0^2+P_1^2.                           (H1)

At any phase at most one P_i can be positive: the wrong cap has
h_i>=H>2L. Also 0<=P_i<=2 and 0<=phi<=4. The map phi is jointly
convex in (h_0,h_1,theta), continuously differentiable, and has

    partial_(h_i) phi=-(2/L)P_i,
    partial_theta phi=2(P_1-P_0).                       (H2)

It is decreasing in each height. Its source derivative is proportional
to the hinge amplitude, rather than the squared classification error.
The positive-part square is C1,1; all full receiving remainders are
legitimate at a fixed classical stage by the usual quadratic small-mark
bound, without assigning a second derivative at the scalar kink.

For a positive convolution kernel k of mass m<=1, put

    Phi_y(theta)=int k(y-z)phi(h(z),theta)mu(dz),
    theta_y=argmin_[-1,1] Phi_y,
    F(k)=int Phi_y(theta_y)dy.                           (H3)

This is a positive concave observation risk. The source populations,
fields and actual law remain independent of the revealed observer.
They are not replaced by a normalized posterior law in a source estimate.

## 2. Positive entrance masses imply a unique balanced decision

The auxiliary fields `g_i=(1-h_i/L)_+^2` satisfy A_q g_i>=0 on every
admitted law. Their positive entrance masses are therefore preserved.
In particular each set {h_i<L} has positive actual mass. At theta=-1
the derivative of Phi_y is strictly negative; at theta=1 it is strictly
positive. At every intermediate theta at least one of the two sets
{h_i<L} contributes a strictly positive second-derivative mass.

More precisely, for theta2>theta1,

    Phi_y'(theta2)-Phi_y'(theta1)
       >=2 min_i int_(h_i<L) k(y-z)mu(dz) (theta2-theta1)>0. (H4)

For theta<=0 the color-zero low-height set is active; for theta>=0
the color-one set is active, and an interval crossing zero is split
there. This proves H4. Thus theta_y is unique and interior, and its
Euler equation is the exact balance

    A(y):=int k(y-z)P_0(z,theta_y)mu(dz)
         =int k(y-z)P_1(z,theta_y)mu(dz)>0.              (H5)

The balance is not the old binary posterior-mean equation. Its actual
nonlinear decision must be used throughout. HSL37 separately constructs
its own source-feasible averaged actual optimizer; no older optimizer's
optimality is being transferred here.

## 3. Exact ordered pair representation

Write P_i(z,y)=P_i(z,theta_y). Define the positive measure

    dPi(y,z_0,z_1)
      =dy [k(y-z_0)P_0(z_0,y)mu(dz_0)]
            [k(y-z_1)P_1(z_1,y)mu(dz_1)]/A(y).          (H6)

Its first-slot marginal is EXACTLY `k P_0 mu dy`, and its second-slot
marginal is exactly `k P_1 mu dy`. Its mass at each output is A(y),
and its full mass is at most m: indeed 2A(y) is the integral of
P_0+P_1<=2 against k mu.

Whenever a pair has positive weight, both hinges are active and

    P_0(z_0,y)+P_1(z_1,y)
           =2-[h_0(z_0)+h_1(z_1)]/L>0.                (H7)

In particular the height sum is below 2L and the displayed margin is
at most two. Multiplying H7 by H6 and using the two marginals proves
the EXACT identity

    F(k)=int [P_0(z_0,y)+P_1(z_1,y)]dPi
        =int [2-(h_0(z_0)+h_1(z_1))/L]dPi.              (H8)

For example the first term on the first line integrates to
`int mu(dz)int k P_0^2dy`, because the second-slot integral is A(y).
The second term is identical. No independent-particle pair has been
substituted for H6.

There is a useful source interface. The retained height-source term is

    S=(2delta_src/L)sum_i int mu(dz)int k P_i J_i dy.

By the SAME exact marginals,

    S=(2delta_src/L)int[J_0(z_0)+J_1(z_1)]dPi.          (H9)

Thus the curvature weight matches this ambiguity pair exactly. The
filtered Brier candidate instead had an additional old-decision-square
weight. Equation H9 removes that particular mismatch. It does not by
itself price extra Gaussian-noise factors or changed-copy decisions.

## 4. Coarse entrance

Let chi be the active cap label, with either choice on the common H
plateau, and J_k its binary Brier risk. At theta in [-1,1], replacing
the own height by zero changes its hinge-square by at most
`4(D+u)/L`, where D=min(f_0,f_1). The inactive hinge is identically
zero. The zero-height loss is `(1-theta)^2` on color zero and
`(1+theta)^2` on color one; its optimized value is exactly 4J_k.
Therefore

    4J_k-(4m/L)E(D+u)<=F(k)<=4J_k.                     (H10)

The inequality holds before and after taking the respective infima;
it does not assume identical minimizing decisions. The native two-anchor
coarse gap, or its PAT corrected-kernel comparison, gives a fixed
positive averaged entrance for sufficiently large fixed L. The entrance
source budget and L are fixed structurally before the later H stages.

## 5. Uniform superalgebraic native fine face

Use the complete NCF35 native pair inequality, exact
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, with matching audit
`e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`. Every pair in H6 has the
two corresponding caps active and, by H7, their original height sum
is below 2L. Thus

    d_0(z_0,z_1)>=r_L=exp[-(2L+C_*)/b_*],
    b_*=c_phi/(2log 2).                                (H11)

For k_N<=K_(Sigma_N), the exact marginals in H6 are bounded by
`2mu(dz)K_(Sigma_N)(y-z)dy`. Hence Cauchy--Schwarz gives a uniform
exponential moment for the sum of the two squared whitened noises.
CFC supplies every positive exponential moment of the actual capped
scalar variance Q_N. The same native metric calculation used in
LCF/FBO consequently gives

    d_0(z_0,z_1)<=C tau^(1/sigma)
                          (1+Q_N+|N_0|^2+|N_1|^2).

Since the margin in H8 is at most two, exponential Markov gives

    0<Fbar(t)<=C exp[-c exp(-C_2 L)tau^(-1/sigma)],
    C_2=2/b_*.                                         (H12)

This is uniform in H and the later classical stage once L is fixed.
It has no O(H^-1) label approximation and retains the actual observer
and posterior noise tails. The argument uses the exact active-pair
height sum in H7, rather than a looser separate 2L support cutoff.

## 6. Conditional next use

The same Osgood closing criterion FOC37 applies if a COMPLETE current
estimate is established for this risk. Joint convexity supplies a
nonnegative joint height/decision Bregman remainder, and concavity in
the kernel supplies a favorable actual finite-copy adaptation defect.
Neither fact is a pure decision reserve: a height increment may cancel
a decision increment inside the joint remainder. The actual copy has
its own changed decision and must still be compared to the full physical
receiving and source terms. H9 gives the correct original-source weight
for testing that comparison with the native receiving barrier.
