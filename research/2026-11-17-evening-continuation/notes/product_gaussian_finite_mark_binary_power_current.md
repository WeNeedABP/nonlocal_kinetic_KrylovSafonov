# Exact Gaussian binary-power current for every original finite mark

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **GFC28**, version 1.
Status: complete proposed finite-mark and full stable lower-clock theorem;
independent audit requested. A comparison of the retained discrete reserve
with backward Gaussian heat Fisher information is still missing.
No native fine-face payment or unrestricted Holder theorem is claimed.

## 1. Same prior, same marks, and exact current

Let mu_0,mu_1 be finite nonzero positive colored measures on R^n, with
any original latent marks retained. Let Gamma>0 be the ACTUAL common
Gaussian covariance and P_i=mu_i*g_Gamma, P=P_0+P_1. For 0<p<=1/2 write

    a=1-2p, u=P_1/P,
    R=P[u(1-u)]^p=P^a P_0^p P_1^p, E=integral R,
    R_i=partial_(P_i)R=R[a/P+p/P_i].                     (GFC1)

For one original even mark with displacement h=Lw, retain its sender row
lambda<=q(w)=q(-w)<=Lambda. Put N_i=(q(w)mu_i)*g_Gamma and

    A_i=N_i/P_i, A_*= (N_0+N_1)/P=(1-u)A_0+u A_1.

The physical even-mark current is exactly

    J_h=(1/2)sum_i integral R_i(y)
               [N_i(y+h)+N_i(y-h)-2N_i(y)]dy.            (GFC2)

The latent field q is not differentiated. It is not replaced by the
constant row or by its approximation. Only its observed posterior
means A_i occur in identities for this SAME current.

Use three indices j=*,0,1, with P_*=P and weights

    alpha_* =a, alpha_0=alpha_1=p, sum_j alpha_j=1.

For an oriented shift +h define

    m(y)=R(y+h)/R(y),
    z_j(y)=log m(y)-log[P_j(y+h)/P_j(y)],
    psi(z)=exp(z)-1-z.

For the reverse shift use z_j^-(y), defined identically with -h.
In particular sum_j alpha_j z_j=sum_j alpha_j z_j^-=0. Shifting the
integrals in GFC2 gives the exact same-prior identity

    J_h=(1/2)integral R sum_j alpha_j A_j
                    [exp(z_j)+exp(z_j^-)-2].             (GFC3)

Define its nonnegative common-row discrete reserve by

    D_h=sum_j alpha_j integral R[psi(z_j)+psi(z_j^-)].     (GFC4)

If the original row is the constant lambda, GFC3 is exactly
J_h=(lambda/2)D_h. This D_h is a finite-translation entropy dissipation;
it is not silently identified with Gaussian heat Fisher information.

## 2. Scalar entropy Young inequality

For every m>0, z real, and 0<eta<=1,

    |(m-1)z| <= eta[psi(z)+m psi(-z)]
                          +(4/eta)(m-1)log m.            (GFC5)

Here both terms on the right are nonnegative. A direct proof avoids
any unstated boundedness of m or z. By the transformation
(m,z)->(1/m,-z), which multiplies all terms by 1/m, it suffices to
consider m>=1. Write l=log m.

If l<=1, then psi(z)+m psi(-z)>=z^2. Young's inequality gives an error
(m-1)^2/(4eta), bounded by [e/(4eta)](m-1)l because m-1<=e l.

If l>1 and |z|<=4l/eta, the second term in GFC5 alone pays the left.
If z>4l/eta>=4, then psi(z)>=exp(z)/2 and
eta exp(z)/2>=m z. Indeed exp(z-l)/z is increasing on z>=4l/eta;
at its left endpoint the claim follows from

    exp[(4/eta-1)l]>=8l/eta^2, l>=1, 0<eta<=1.

The ratio on the left to the right is minimized at l=eta=1, where
it is e^3/8>1. Finally, if z<-4l/eta, then
eta m psi(-z)>=eta m z^2/2>=(m-1)|z|. This proves GFC5.

## 3. Gaussian semiconvexity keeps the displacement clock

Set

    b_h=h^T Gamma^(-1)h.

The exact Gaussian posterior covariance formula gives

    Hess log P_j >= -Gamma^(-1),
    Delta_h^2 log P_j+b_h>=0,
    Delta_h^2 log R+b_h>=0,                              (GFC6)

where Delta_h^2 f=f(y+h)+f(y-h)-2f(y). The last bound uses the
nonnegative weights in GFC1, whose sum is one. Define

    K_h=integral R(m-1)log m
       =-integral R Delta_h^2 log R.

Translation preserves the mass of R, so this is the sum of the two
relative entropies between R and its translates. Therefore

    0<=K_h<=b_h E.                                      (GFC7)

For each j, a change of variables gives the exact identities

    integral R[psi(z_j)+psi(z_j^-)]
       =integral R[psi(z_j)+m psi(-z_j)]=:D_j,

    C_j:=integral R[z_j+z_j^-]
         =integral R(1-m)z_j.

Applying GFC5 and then GFC7 yields

    |C_j|<=eta D_j+(4/eta)K_h.                          (GFC8)

The receiver shift in the first identity produces the factor m.
Dropping this factor would invalidate the argument.

## 4. Exact finite-mark bound with a retained reserve

Put D_0=Lambda-lambda and Abar=sum_j alpha_j A_j. The common-prior
relation gives

    |Abar-A_*|=p|(1-2u)(A_1-A_0)|<=p D_0,
    |Abar-A_i|<=D_0, i=0,1.                             (GFC9)

Expanding exp(z)-1=psi(z)+z in GFC3, and using A_j>=lambda,

    J_h >=(lambda/2)D_h
       +(1/2)integral R sum_j alpha_j(Abar-A_j)
                                           Delta_h^2 log P_j.

The coefficients in the last sum add to zero. We may consequently add
b_h to every second difference, and then use its positivity in GFC6
and the bounds in GFC9. With W=a+2<=3 this gives

    J_h >=(lambda/2)D_h-(p D_0/2) T_h,

    T_h=integral R[a(Delta_h^2 log P+b_h)
                   +(Delta_h^2 log P_0+b_h)
                   +(Delta_h^2 log P_1+b_h)]
       =W(b_h E-K_h)-(a C_*+C_0+C_1).                   (GFC10)

Take eta=min(1,lambda/(2D_0)) when D_0>0. Since

    a D_*+D_0_color+D_1_color <= D_h/p,

where the subscript `color` distinguishes D_j from the contrast D_0,
GFC8 absorbs at most (lambda/4)D_h. Using GFC7 and discarding the
favorable +(p D_0 W/2)K_h term proves

    J_h >=(lambda/4)D_h-p C_small b_h E,
    C_small=(3D_0/2)(1+4/eta).                          (GFC11)

For D_0=0 the exact identity J_h=(lambda/2)D_h holds and C_small=0.
Thus every original finite mark has an O(p) Gaussian displacement
clock. No Taylor expansion, fourth-order remainder, coefficient
derivative, or broadened Gaussian observation was used.

## 5. Large marks and the full stable lower clock

The degree-one functional R is concave. Its tangent at any positive
receiver vector dominates R at every positive sender vector N. Hence
either oriented physical mark has the lower bound

    J_oriented >=integral [R(N_0,N_1)-sum_i R_i(P)N_i].

Let A=(1-u)A_0+u A_1. Dividing its integrand by R gives exactly

    A[(A_0 A_1/A^2)^p-1]-p(A_0+A_1-2A).

Using exp(t)>=1+t and lambda<=A_i,A<=Lambda shows

    J_h>=-p C_large E,
    C_large=2Lambda log(Lambda/lambda)+(Lambda-lambda).  (GFC12)

This all-mark inequality was pointed out independently by `/root` and
is the same bounded incoming-tilt mechanism as BPC. Its receiver gain
is kept; bounding only the sender loss would lose the p factor.

Combining GFC11 and GFC12, and discarding the positive reserve only
where necessary, gives

    J_h >=-p C min(b_h,1)E,
    C=max(C_small,C_large).                             (GFC13)

For the original full stable measure nu(dw)=|w|^(-d-sigma)dw,
0<sigma<2, and h=Lw, let kappa=||Gamma^(-1/2)L||. Then

    integral min(b_(Lw),1)nu(dw)
      = [2/(sigma(2-sigma))]
          integral_(S^(d-1)) (theta^T L^T Gamma^(-1)L theta)
                                                    ^(sigma/2)dtheta
      <=[2|S^(d-1)|/(sigma(2-sigma))] kappa^sigma.       (GFC14)

Every original finite annulus consequently satisfies the lower bound

    J_full >=-p C_(d,sigma,lambda,Lambda) kappa^sigma E. (GFC15)

For the unregularized entropy, GFC15 is understood as the extended
limit of the OBSERVATION-INTEGRATED, even-paired finite-annulus currents.
Their negative part is integrable by GFC13, so that limit exists in
(-infinity,infinity]. Separate unregularized full-mark gains and losses
need not be finite. An ordinary absolutely convergent current is
available under the fixed regularization in the next section.

## 6. Fixed positive regularization and legal full-mark testing

The same constants hold for

    R_epsilon=P[u(1-u)+epsilon]^p, epsilon>0.             (GFC16)

Indeed choose delta>0 with delta(1+delta)=epsilon and form the fixed
linear mixtures

    Ptilde_0=(1+delta)P_0+delta P_1,
    Ptilde_1=delta P_0+(1+delta)P_1.

Their product is P_0P_1+epsilon P^2, their total is (1+2delta)P, and
their source arrays are the SAME linear mixtures of N_0,N_1. The
observed coefficients remain in [lambda,Lambda], and

    R_epsilon=(1+2delta)^(2p-1)
         R_binary(Ptilde_0,Ptilde_1).

Apply the proved theorem to these fixed mixture measures and multiply
by the displayed constant. The resulting physical current is exactly
the current of R_epsilon with respect to the original two colors.
The reserve is the correspondingly scaled nonnegative mixed-prior
reserve, not a newly asserted original-prior identity.

For fixed p and epsilon, the two original first variations of
R_epsilon are bounded. Their Gaussian backprojections therefore have
bounded second derivatives, so the actual original even stable row
can be tested with an absolute min(kappa^2|w|^2,1) majorant. The full
current is then an ordinary convergent pairing, and GFC15 holds in
that ordinary sense. The constant in GFC15 is independent of epsilon.
This does not remove the genuine fine-face baseline epsilon^p.

For the unregularized finite-shift formulas, all quantities are finite
at fixed h and p. For example R<=P^(1-p)P_i^p; Holder and posterior
Jensen pay any fixed Gaussian exponential noise moment by an ordinary
Gaussian exponential moment of order 1/p. This controls the shifted
gain integrals and the logarithmic terms. It needs no latent moment.
Gaussian semiconvexity and mass preservation also give finiteness of
the two relative entropies in GFC7 directly. These facts justify all
finite-shift changes of variables above.

## 7. Exact remaining interface

GFC15 bounds the adverse PHYSICAL current, and GFC11 retains its exact
discrete reserve. A backward Gaussian covariance derivative contributes
a local heat Fisher term. It is not legitimate to identify that term
with D_h or to discard it. A sufficient additional statement would be
a defective comparison of the actual stable discrete reserve with the
Gaussian heat Fisher, retaining an O(p) leverage error and the exact
kinetic covariance derivative. Pure domination cannot be assumed from
ellipticity alone, particularly for tiny high-frequency color signals.

Separately, any control or native almost-bit argument must retain its
own live-label drift, full jump source, true receiver debit, and exact
fine-face functional. In particular the small-p clock in this note
does not by itself pay a rare posterior or a regularization baseline.

The scalar inequality, same-prior three-logarithm calculation, and
finite Gaussian current were derived in this window. GPC28 supplies
the separate local quadratic calibration; BPC supplies the earlier
bounded-relative-score stable-copy analogue. No existing full-phase
density assertion or native trace hypothesis is used here.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
