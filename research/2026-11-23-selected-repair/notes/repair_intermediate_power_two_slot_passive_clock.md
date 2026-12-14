# The intermediate-power leading current also has an absolute small-p clock

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IPG37**.
Status: proved two-slot finite-mark and full stable leading-current
estimate; independent audit requested. Live field reactions are not
declared passive by this calculation.

## 1. Exact inputs and the current being estimated

Read the full GFC28 source
`2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd` and independent audit
`144bbd75bcbd0bdc388fdfd593f704d264a906b4`. Its entropy Young
inequality, Gaussian translation identities and full-mark argument
extend to the two slots below. The extension is written explicitly
because IPF's actual weighted base is not GFC's sum of two colors.

Let nu_0,nu_1 be two finite positive source measures, with the same
positive phase Gaussian and their actual source rows in [lambda,Lambda],
lambda>0. They may be dependent weighted versions of one prior; no
independence between the two measures is assumed. Write

    P_j=K*nu_j,       R=P_0^(1-p)P_1^p,       E=int R,
    alpha_0=1-p,      alpha_1=p,               0<p<=1/2.

For one actual even mark h=Lw let N_j=K*(q_j(w)nu_j) and
A_j=N_j/P_j in [lambda,Lambda]. The physical PASSIVE mark current is

    J_h=(1/2)sum_j int alpha_j R/P_j
                            [N_j(y+h)+N_j(y-h)-2N_j(y)]dy.   (G1)

For IPF's frozen-height leading part, take nu_0=(u_0^r+u_1^r)mu
and nu_1=u_i^k mu, once for each color i. Both rows are then the
actual same source row q. This is an identity for that leading
part only. It does not make the live weighted measures passive laws.

## 2. Finite small-mark estimate

Put m(y)=R(y+h)/R(y), z_j=log m-log(P_j(y+h)/P_j(y)), and use
the analogous minus shift. Let psi(z)=exp(z)-1-z and

    D_j=int R[psi(z_j)+psi(z_j^-)],
    D_h=(1-p)D_0+pD_1,         b_h=h^T Gamma^(-1)h.

The exact shifted current is

    J_h=(1/2)int R sum_j alpha_j A_j
                                  [exp(z_j)+exp(z_j^-)-2].  (G2)

Let Abar=(1-p)A_0+pA_1 and D=Lambda-lambda. Exactly,

    |Abar-A_0|<=pD,       |Abar-A_1|<=(1-p)D<=D.

The weighted log R is Gaussian-semiconvex with the same matrix
lower bound as its two component log densities. The GFC entropy
Young inequality and translation identities give

    0<=K_h=-int R delta_h^2 log R<=b_h E,
    |C_j|<=eta D_j+4K_h/eta,
    C_j=int R[z_j+z_j^-].

Expanding G2 and adding b_h to both logarithmic second differences
therefore gives

    J_h>=(lambda/2)D_h-(pD/2)T_h,
    T_h=int R[(1-p)(delta_h^2 log P_0+b_h)
                              +(delta_h^2 log P_1+b_h)].

With W=2-p<=2, the exact expression for the latter is

    T_h=W(b_hE-K_h)-[(1-p)C_0+C_1].

Since (1-p)D_0+D_1<=D_h/p, choose
eta=min(1,lambda/(2D)) when D>0. The Young cost absorbs at most
lambda D_h/4. Thus

    J_h>=(lambda/4)D_h-p C_small b_h E,                       (G3)

with C_small depending only on lambda,Lambda. If D=0, the exact
identity J_h=lambda D_h/2 holds and there is no adverse term.

## 3. Large marks and complete stable integration

The two-slot function is concave and one-homogeneous. Keeping the
literal incoming gain, its oriented tangent comparison gives

    J_oriented>=int R[A_0^(1-p)A_1^p
                                      -(1-p)A_0-pA_1].

The integrand divided by R equals

    A_0[(A_1/A_0)^p-1]-p(A_1-A_0).

Using exp(x)>=1+x and both positive row bounds proves

    J_h>=-p C_large E.                                       (G4)

Combining G3 and G4, then integrating the full stable measure,

    J_full>=-p C_(d,sigma,lambda,Lambda) kappa^sigma E,
    kappa=||Gamma^(-1/2)L||.                                 (G5)

As in GFC, G5 controls the negative part of the OBSERVATION-INTEGRATED
paired mark current. It is not a sourcewise negative-part bound.
Finite annuli, positive slot regularization, and the same fixed-p
Gaussian shifted integrability justify the ordinary or extended
full-mark limit. No first moment of an underlying source position
is required. An unrecorded separate gain/loss integral is not used.

## 4. Exact application to IPF and the remaining allocation

Summing G5 for the two actual IPF slots gives

    J_frozen>=-p C kappa^sigma N.                            (G6)

IPJ37 `dbab1a19e0c740898338632ca84c38be0a37c33e` independently
gives for this SAME complete frozen-height leading current

    J_frozen>=-C Lambda kappa^sigma Z,       Z=N-U_c>=0.

Both bounds are valid, so one may take their larger lower bound.
This does not give a pZ estimate and does not turn G6 into a
sourcewise bound for selected negative marks.

The positive lower row in G5 matters. If a constant part is first
allocated to another reserve, the remaining leading row must still
have a fixed positive lower bound before G5 is applied. It is not
valid to apply G5 with a uniform constant to a residual row allowed
to vanish. Likewise a discrete reserve already spent in G3 is not
available for a second copy payment.

After averaging an independent RTO covariance, N is increasing in
that covariance and kappa^sigma is decreasing. The same association
as IPJ gives

    E J_frozen>=-C p/(c_obs tau) E N,

for 0<c_obs<=c_max, with the cap amplitude fixed. The actual
row is chosen only after averaging its raw tests. N<=2M.

The open task is to connect the COMPLETE IPF shared receiving
expression, including its original paired delta J reserve and every
birth, to the frozen current and a literal covariance-copy payment.
G6 alone neither performs that comparison nor proves a regularity
result. It supplies a second honest clock for that comparison, with
the p factor and its actual positive-row requirement explicit.
