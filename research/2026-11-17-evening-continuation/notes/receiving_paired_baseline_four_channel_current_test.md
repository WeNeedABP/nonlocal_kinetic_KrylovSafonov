# Paired original-color baselines: exact faces and the full four-channel local test

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **PBF28**, version 1.
Status: auxiliary face/receiving identities and an exact LOCAL current obstruction. No full-stable, space-integrated, or whole-strip counterexample is claimed. The target remains unresolved.

## 1. The proposed native channels

Use the exact bounded shifted hinges of BSH28, or its SAC28 strengthening, on their declared common row, original prior, and true kinetic-box stop. Write

    f_i=a_i/delta,  i=0,1,
    epsilon_0=alpha/delta.

The strict range barrier actually gives 0<=f_i<=1-epsilon_0: B>=dist(W,[0,1])+alpha makes each active a_i at most delta-alpha. Assume 0<epsilon_0<1. Set

    w(f)=epsilon_0/(1-f),   epsilon_0<=w(f_i)<=1,
    w w''=2(w')^2.                                  (PBF1)

This is increasing and convex. We use only the corresponding ORIGINAL color:

    Q_i(y)=E[1_(I=i) w(f_i) g_Gamma(y-Z)],
    P_i(y)=epsilon_0 E[1_(I=i) g_Gamma(y-Z)].          (PBF2)

Thus Q_i>=P_i, and the immutable color masses pi_i are unchanged. There is no conditional live-population normalization. For 0<p<=1/2 put

    D_i=Q_i^p-P_i^p,
    F=D_0 D_1.                                      (PBF3)

For p<1/2 one can integrate against a fixed probability weight rho^(1-2p); the test below uses p=1/2, for which no weight derivatives occur.

### True receiving removal

At a true BSH box receiver f_0=f_1=0. Its receiving contribution to the two channels of its original color is therefore exactly equal. For 0<=eta<=P_i and Q_i>=P_i,

    (Q_i-eta)^p-(P_i-eta)^p >= Q_i^p-P_i^p.           (PBF4)

Indeed its derivative in eta is p[(P_i-eta)^(p-1)-(Q_i-eta)^(p-1)]>=0, with the endpoint interpreted by continuity. The other D_j is nonnegative. The literal finite deletion secant of F is consequently nonnegative, including receiving atoms. This is a favorable signed source, not a bound by its absolute mass. The assertion applies to simultaneous deletion from the original pair of measures in PBF2; it does not permit resetting their priors.

### Fine and coarse faces

If a good set has raw W-diameter less than 1-2delta, at least one a_i vanishes throughout that set. For that i the good contributions to Q_i and P_i coincide. Concavity gives

    D_i <= (Q_i-P_i)^p <= Q_(i,bad)^p.                (PBF5)

The other factor is at most Q_j^p. Weighted Holder therefore bounds the integrated fine face by the bad Gaussian mass to power p, since each Q_j has mass at most one. There is no additive epsilon_0^p baseline error at this face.

On the compact initial anchors BSH gives E[1-f_i|I=i]<=C_i epsilon_0, with constants depending on the fixed positive original pi_i. Jensen yields

    E[w(f_i)|I=i]
      >= epsilon_0/E[1-f_i|I=i] >= c_i>0.            (PBF6)

The initial weighted color masses thus stay positive. Gaussian positivity on the fixed compact anchors gives a positive coarse integrated product, whereas P_i=O(epsilon_0). These statements preserve the original prior and use the same channels at both faces.

The issue is the COMPLETE signed current. Positive first variations in Q_i alone do not suffice, since F has negative P_i first variations.

## 2. Full local diffusion algebra, with every baseline Fisher term

This is a diagnostic of a proposed pointwise quadratic comparison. Let a common constant local physical diffusion coefficient be q>0 in one physical direction. Let c>=0 denote the coefficient of the backward Gaussian covariance copy in that direction, in the convention that its contribution is minus c times the full forward heat derivative. Kinetic transport can be removed at this one-time calculation.

Let the original color density be mu_i. If the label field f_i satisfies b f_i>=0 for b=partial_t+q partial_zz, define the smoothed quantities

    J_i=(mu_i w'(f_i) partial_z f_i)*g,
    K_i=(mu_i w''(f_i)(partial_z f_i)^2)*g,
    B_i=(mu_i w'(f_i) b f_i)*g >=0.

The exact weighted-density equation is

    partial_t Q_i=q partial_yy Q_i
                    -2q partial_y J_i+q K_i+B_i,
    partial_t P_i=q partial_yy P_i.                 (PBF7)

In particular, the cross term has its indicated minus derivative sign. From PBF1 and Cauchy--Schwarz,

    K_i>=2 J_i^2/Q_i.                                (PBF8)

Write

    X_i=Q_i^p, Y_i=P_i^p, D_i=X_i-Y_i,
    g_i=partial_y log Q_i, h_i=partial_y log P_i,
    A_i=X_i g_i-Y_i h_i.

At strictly positive Q_i>P_i the full frozen heat quadratic is

    V= - (partial_y Q_0,partial_y P_0,
           partial_y Q_1,partial_y P_1)
          Hess(F)
         (partial_y Q_0,partial_y P_0,
           partial_y Q_1,partial_y P_1)^T

     = p(1-p) sum_(i=0,1) D_(1-i)
                      [X_i g_i^2-Y_i h_i^2]
          -2p^2 A_0 A_1.                            (PBF9)

The negative baseline terms -Y_i h_i^2 and the baseline-containing A_0 A_1 are essential.

Set

    H_i=partial_y log F_(Q_i)
       =(p-1)g_i+p A_(1-i)/D_(1-i),
    t_i=J_i/Q_i.

After integration by parts, the native cross and convex-birth terms in PBF7 have the pointwise lower bound

    N>=2q p sum_i X_i D_(1-i) [t_i^2+t_i H_i].       (PBF10)

The nonnegative sum F_(Q_i) B_i has only been omitted in the favorable direction. The exact minimum in the allowed local t variables is at t_i=-H_i/2:

    N_min=-(q p/2) sum_i X_i D_(1-i) H_i^2.           (PBF11)

Consequently the proposed local complete comparison, after also subtracting the backward covariance copy, has quadratic

    (q-c)V -(q p/2) sum_i X_i D_(1-i) H_i^2.         (PBF12)

PBF9--12 are identities/algebraic minima, not a nonlocal theorem. Equality in PBF8 is possible when w'(f_i)partial_z f_i/w(f_i) is constant on the source population of color i. This possibility is respected below.

## 3. Two exact local configurations exclude every scalar copy coefficient

Take q=1, p=1/2, Q_0=Q_1=4, P_0=P_1=1. Then X_i=2, Y_i=D_i=1.

Configuration A has

    (g_0,h_0,g_1,h_1)=(0,1,0,1).

It gives A_0=A_1=-1, V=-1, H_0=H_1=-1/2 and

    N_min=-1/4,
    (1-c)V+N_min=c-5/4.                              (PBF13)

Configuration B has

    (g_0,h_0,g_1,h_1)=(1,0,-1,0).

It gives A_0=2, A_1=-2, V=3, H_0=-3/2, H_1=3/2 and

    N_min=-9/4,
    (1-c)V+N_min=3/4-3c.                             (PBF14)

No c>=0 makes both nonnegative: the first requires c>=5/4, while the second requires c<=1/4. There is therefore no automatic nonnegative LOCAL quadratic based on this paired-baseline functional, log-convex birth, and a scalar Gaussian copy coefficient. The problem occurs already at constant physical coefficient q=1.

A symbolic Hessian expansion independently returns zero for PBF9 minus the direct Hessian formula, and the exact rational values in PBF13--14. The corresponding script is receiving_paired_baseline_symbolic_check.py in this notes directory. No numerical sign tolerance is involved.

## 4. Realization by one common Gaussian population and common label jets

The scores and minimizing fluxes above are not independent arbitrary arrays. They are realized at one actual Gaussian output as follows.

Use orthogonal phase coordinates z=(z_u,z_n). The physical direction is z_u. Put original color zero on the slice z_n=-eta and original color one on z_n=eta, eta>0. Both original colors have equal fixed priors. Observe with the identity Gaussian at output y=0. The two slices have identical normal Gaussian factors. Within each slice put atoms at z_u=-2 and +2. The Gaussian factors at these two atoms are equal, and the score of the Gaussian at output zero is the source coordinate z_u.

For configuration A, give each color the masses and weights

    source coordinate       -2       +2
    relative color mass     1/4      3/4
    w(f_i)                  3/4      1/4.

The unweighted observed score is 1. The two weighted masses are equal, so the Q score is zero. The weighted mean is 3/8. Taking epsilon_0=3/32 gives Q_i/P_i=4. The actual own-label values are

    f_i(-2)=7/8,   f_i(+2)=5/8,

which lie below 1-epsilon_0. The other endpoint coordinate is zero on each of these source neighborhoods. Choose the common field's directional jets so that

    partial_u w(f_i)=t_i w(f_i),  t_i=1/4

at both atoms of each color. Then J_i=t_i Q_i and K_i=2t_i^2 Q_i, so the minimum in PBF13 is attained.

For configuration B use equal relative masses 1/2 at -2,+2 and epsilon_0=1/8. On color zero take the weights 1/4,3/4; on color one reverse them. Thus Q_i/P_i=4, the P scores are zero, and the Q scores are respectively +1,-1. The own-label values are 1/2 and 5/6, in the corresponding order, again below 1-epsilon_0. Prescribe

    partial_u w(f_0)=(3/4) w(f_0),
    partial_u w(f_1)=(-3/4) w(f_1)

at the two atoms of the indicated color. This attains PBF14.

The values of the Gaussian convolutions at y=0 are actually (Q_i,P_i)=(4s,s) for a common s>0. At p=1/2 the functional is homogeneous of degree one, so every quadratic displayed above is simply multiplied by s. Its sign is unchanged.

All values and jets can be prescribed by one smooth pair of disjoint endpoint fields on the disjoint spatial slices. A smooth interpolation through the central range separates their supports. The stated values are strictly inside their bounds, so the local derivatives do not violate the caps. Prescribing directional jets of the field does not change the Gaussian output derivatives, which depend on the source values and source locations. The native local drift b f_i can be set to zero at the four atoms by a time-jet choice. The original bit remains an initial label and is not used as a future field coordinate.

This construction establishes actual common-population compatibility of the LOCAL test. It does not assert the exact global BSH barrier representation, a full stable original PDE, a bounded evolution over a fixed future strip, or a negative integral over all Gaussian outputs. Those are genuine additional restrictions. In particular, the diagnostic is not a counterexample to a time-integrated or nonlocal theorem that exploits them.

## 5. Surviving scope and next obligation

The favorable exact receiving secant PBF4, the baseline-free fine face PBF5 and the positive coarse face PBF6 survive this failed local-current route. What fails is the inference that the ratio-two log-convex birth automatically pays all native cross terms while retaining a positive Gaussian reserve. Discarding the baseline Fisher terms would conceal the first explicit obstruction.

A valid continuation must either exploit the complete output integral or full future native evolution, or produce a different functional/current with a proved combined sign. Merely changing the scalar covariance-copy coefficient cannot fix PBF13--14.

Sources: BSH28 v1 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3; SAC28 v1 0a22dbb8a01d3f61706da22733dc219b4af7ee5f. The paired-baseline channels, exact face/receiving identities, complete four-channel quadratic and common Gaussian realizations are derived here.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
