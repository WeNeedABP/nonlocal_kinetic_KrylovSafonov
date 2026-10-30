# Higher-power temperature payment on the coherent Gaussian family

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: exact Gaussian-family refinement of the positive-heat rectangle.
The ordered zero-base-heat trace is still open.

Use the actual torus/Gaussian family, source B, weight b, mass m,
and raw-to-normalized congruence A_(a,r) from
`geometry_coherent_gaussian_rank_rectangle.md` (CGR). Let D=d+1 and

    0<alpha<=beta<=1/(2D).

This note retains the same law and the same observed matrices at both
powers. It does not substitute a scale-dependent matrix label into a
fixed-label telescope.

## GHT1. A fourth Gaussian moment recovers the higher-power factor

At a fixed base/center point write N for the normalized matrix,
`P=N/m`, `P_00=1`, and `S_P=tr(P^(-1))`. Its normalized physical
current is `J_i=integral z_i Q(z) against the heated law`. Gaussian
decay gives the additional moment bound

    integral |z|^4 Q(z) against that law<=C b I_D.        (GHT1)

For a vector c, Hölder applied to the positive scalar measure
`c^TQ(z)c` gives

    |c^T J_i c|
       <=(c^T N c)^(3/4)(C b |c|^2)^(1/4).

Therefore

    ||N^(-1/2)J_iN^(-1/2)||_op^2
                          <=C(b/lambda_min(N))^(1/2).

The mass-normalizing scalar `(J_i)_00/m` is a Rayleigh quotient of
the same normalized current, so subtracting its multiple of N costs
only another structural constant. The exact Hessian formula for
`f_alpha(N)=m^(1-D alpha)det(N)^alpha` consequently yields

    sum_i B_alpha(N)[J_i,J_i]
       <=C alpha f_alpha(N)[(b/m)S_P]^(1/2),             (GHT2)

where B_alpha is the positive Hessian of `m-f_alpha`.

The actual source production density is

    P_alpha_density=alpha(b/m) f_alpha(N) S_P.

Since b/m is bounded below, pointwise Hessian Cauchy--Schwarz and
Young pay a chosen fraction of `r^(-sigma)P_alpha_density`, leaving
a heat debit at most

    C r^(sigma+2)S_P^(-1/2)K_alpha_density.              (GHT3)

To compare powers, the exact common normalized Hessian direction K0
gives

    B_alpha[H,H]<=alpha f_alpha tr(K0^2),
    B_beta[H,H]>=(beta/2)f_beta tr(K0^2).

If det P<=1, CGR gives `S_P>=d(det P)^(-1/d)`; if det P>=1,
one has `S_P>=1` and `f_alpha/f_beta<=1`. Since
`beta-alpha<1/(2d)`, both cases give

    S_P^(-1/2)B_alpha[H,H]
                            <=C_D(alpha/beta)B_beta[H,H].
                                                               (GHT4)

Thus the source-paid current debit is
`C(alpha/beta)r^(sigma+2)K_beta`. The fourth Gaussian moment, not
a nonexistent bounded relative Gaussian current, supplies this gain.

## GHT2. Velocity-only temperature preserves the raw mass and current

Let `I_v=diag(0,I_d)` and define

    N_eta=N+eta m I_v,
    M_eta=M+eta r^2 m I_v,
    0<=eta<=1.

The raw mass entry stays m. The normalized posterior covariance
changes from Sigma to `Sigma+eta I_d`, and the raw congruence still
relates the two displayed matrices. Their current and source are
obtained by the same positive linear map:

    J_(eta,i)=J_i+eta(J_i)_00 I_v,
    B_eta=B+eta B_00 I_v.

The two-sided comparison `c bI<=B_eta<=C bI` is uniform on this
temperature interval. The fourth-moment argument GHT1 remains true,
because the temperature map sends each positive Q to a positive
matrix and sends the upper bound CbI to at most 2CbI.

In RAW features the exact identities are

    F_(eta,i)=a_iM_eta+r^2 partial_(a_i)M_eta,
    partial_epsilon M_eta=Delta_y M_eta,
    partial_r M_eta=r Delta_a M_eta+2eta r m I_v.         (GHT5)

The last additional term is retained. Temperature does not commute
with r differentiation because its raw covariance addition is eta r^2.

Define the center-integrated entropy

    H_alpha(r,epsilon,t,eta)
       =1-r^(-2d alpha)integral f_alpha(M_eta)dy da.

It may be negative at positive eta. Its fine-temperature value is
CGR's nonnegative R_alpha. For every eta>=0,

    partial_eta H_alpha<=0,
    H_alpha(eta=1)<=0.                                  (GHT6)

Indeed the posterior expression is
`m[1-det(Sigma+eta I)^alpha]`, whose eta derivative is nonpositive;
at eta=1 the determinant is at least one.

## GHT3. Uniformly paid coarse and physical faces

Although H_alpha is signed for eta>0, its temperature-averaged
absolute value is O(alpha), independently of the raw condition
number. The positive part has the pointwise bound

    [m(1-det(Sigma+eta I)^alpha)]_+
                         <=d alpha |log eta|m,
    0<eta<=1.

For the negative part put u=det(Sigma+eta I)>=1. Uniformly for
alpha<=1/(2D),

    u^alpha-1<=C_D alpha u^(1/D).

The posterior Gaussian variance estimate from CGR, with exponent
1/D, gives

    integral m det(Sigma+eta I)^(1/D)dy da
                                     <=(1+eta)^(d/D).

Consequently

    integral_0^1 integral |m-f_alpha(N_eta)|dy da deta
                                             <=C_D alpha. (GHT7)

This pays BOTH physical endpoint faces after temperature integration.
The coarse eta=1 face has the favorable sign in GHT6; it is not
replaced by a raw inverse covariance bound.

## GHT4. Actual source supplies the temperature drift

For `Phi_alpha(N_eta)=m-f_alpha(N_eta)`,

    D Phi_alpha(N_eta)[I_v]
                 =-alpha f_alpha(N_eta)tr(N_eta^(-1)I_v)<=0,
    partial_eta Phi_alpha(N_eta)=m D Phi_alpha(N_eta)[I_v].

Split a fixed small multiple of b I_v from the lower positive gain
B_eta. The remaining gain is still two-sided elliptic with weight b.
Since b>=c m and the displayed derivative is nonpositive, the split
part supplies a structural positive multiple of
`partial_eta Phi_alpha`. Apply CGR's source estimate to the remaining
gain and retain enough of its production for GHT3--4's current payment.
The resulting integrated inequality has the exact form

    partial_t H_alpha-c_eta r^(-sigma)partial_eta H_alpha
       +C_0 r^(-sigma)H_alpha+c_P r^(-sigma)P_alpha
       <=C alpha r^(-sigma)
                    +C(alpha/beta)r^(sigma+2)K_beta.      (GHT8)

Here `K_beta=-partial_epsilon H_beta>=0` at fixed eta, and the source
P_alpha is nonnegative. The scalar loss term can have either sign
after center integration at positive eta; its adverse part is paid
by GHT7 when the temperature rectangle is integrated.

## GHT5. The complete fixed-r temperature rectangle

For a finite physical interval I define

    U_alpha(r,epsilon)=integral_I H_alpha(r,epsilon,t,0)dt,
    V_beta(r,epsilon)=integral_I integral_0^1
                              H_beta(r,epsilon,t,eta)deta dt.

Integrate GHT8 in physical time and temperature. The temperature
drift contributes `c_eta[H_alpha(0)-H_alpha(1)]`, which is at least
`c_eta H_alpha(0)` by GHT6. GHT7 pays both physical endpoint faces
and any adverse scalar-loss contribution. The retained source is
nonnegative. Thus

    U_alpha(r,epsilon)
       <=C alpha(1+r^sigma+|I|)
           +C(alpha/beta)r^(2sigma+2)
                                      [-partial_epsilon V_beta].
                                                               (GHT9)

The potential is signed but uniformly bounded:

    |V_beta(r,epsilon)|<=C beta |I|,
    -partial_epsilon V_beta>=0.                         (GHT10)

The derivative sign follows from convexity of the homogeneous
entropy under common base heat, not from a sign assumption on V.
The actual-law regularizations and center-tail payments are those in
CGR; GHT7 supplies their uniform temperature endpoint bound.

## GHT6. Exact scale compatibility of the bounded heat potential

At each temperature define E_beta=1-H_beta and the nonnegative
velocity heat dissipation A_(beta,eta) as in CGR. The additional term
in GHT5 gives the exact scale identity

    A_(beta,eta)
       =2d beta E_beta-r partial_r H_beta
                                      +2eta partial_eta H_beta. (GHT11)

After time and temperature integration,

    integral_I integral_0^1 A_(beta,eta)deta dt
       =2d beta |I|-(2+2d beta)V_beta-r partial_r V_beta
                         +2 integral_I H_beta(eta=1)dt.  (GHT12)

Both the dissipation on the left and the negative sign of the final
coarse-temperature entropy on the right must be retained. In
particular,

    r partial_r V_beta+(2+2d beta)V_beta<=2d beta |I|.

This is real scale compatibility of the SAME Gaussian potential in
GHT9. It is stronger information than a generic bounded auxiliary
potential, but it does not reverse the base-heat characteristic.

## GHT7. The remaining boundary

GHT9 is a source-paid, favorable-temperature-face estimate on the
coherent Gaussian family. GHT12 supplies an additional exact r
identity, and the positive source can also pay a backward velocity
scale by CGR15. These ingredients are available together on one law.

They still do not bound `-partial_epsilon V_beta` at epsilon=0.
The raw rank defect is recovered only after the ordered base-heat
limit. Replacing that limit by a kinetic cone, discarding the
additional `2eta partial_eta H_beta` scale term, or assigning the
opposite sign to the heat derivative would change the problem.
No complete raw-base trace or unrestricted regularity theorem is
claimed in this note.
