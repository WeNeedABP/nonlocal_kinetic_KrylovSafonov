# A same-prior entropy floor makes the adverse physical power current sublinear

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **EFS35**. Status: proved same-Gaussian integration of GNP35;
independent audit requested. The covariance-copy term remains separate.

This note does not assert the unrestricted target. It identifies a genuine
sublinear-in-power bound for the FULL adverse physical current on an explicit
entropy floor. The remaining quadratic copy estimate is linear in the power,
so this is not NCF35's complete current criterion.

## 1. The actual current and one relative floor

Use FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`,
exact `344dcc32223b4817dd9fc03417fe81426c4461f4`, JEM35,
`challenge_same_prior_joint_headroom_gaussian_exponential_moment.md`,
exact `c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1`, and GNP35,
`root_global_saturated_power_negative_part_and_mixed_height_cost.md`,
exact `36e1b38c4c07c122aae7b820390862c1c18649ce`. Their complete
statements and proofs were read. The scalar GNP estimate is the root's
derivation; the new step here is its actual Euler-weighted Gaussian
integration and the precise copy comparison.

Let mu be a finite common phase prior of mass M>0, K=K_Gamma a full
Gaussian with positive covariance, and 0<=u_i<=1. Fix 0<p<=1/4,
k>=max(4,1/p), and put

    w_i=u_i^k,  P=K mu,  a_i=K(w_i mu),
    R=P^(1-2p)a_0^p a_1^p,  E=int R,
    T_*=(1-2p)R/P,  T_i=pR/a_i,  phi_j=K^*T_j.       (E1)

Both color masses are initially assumed positive. If either vanishes,
E=0 and the positive-entropy assertion below is vacuous. All conclusions
are homogeneous in M. The source positions, the fields, and the same
Gaussian observation are kept fixed in every formula.

For a physical mark w use its phase image Lw and write

    kappa=||Gamma^(-1/2)L||,
    h_i=-log w_i=k log(1/u_i),
    xi=Gamma^(-1/2)(y-z).

At an active source the conditional Gaussian receiver is

    rho_(i,z)(dy)=K(y-z)T_i(y)dy/phi_i(z),
    m_i(z)=int L^T Gamma^(-1)(y-z)rho_(i,z)(dy).

Fix L_0<infinity. Our explicit extra premise is the entropy floor

                         E>=M exp(-L_0 k).                    (E2)

The constants below may depend on p,L_0 and the phase dimension, but
are independent of k, Gamma, mu and the fixed classical stage. An
estimate uniform in p down to zero is not claimed.

## 2. The tilted headroom/noise estimate

Let Pi_i(dy,dz)=R(y)dy Q_i(y,dz), where
Q_i=K(y-z)w_i(z)mu(dz)/a_i(y). It has mass E. JEM5, dropping the
other nonnegative exponent terms, gives for any fixed 0<c<1/2

    int exp[p h_i+c p|xi|^2]dPi_i <= C_(p,c,n) M.              (E3)

In particular this is the ACTUAL colored slot, whose source marginal
is w_i phi_i mu/p. Choose a fixed D>2/p and suppose first k>=D.
With theta=D/k<=1, Holder and E2 give

    int exp[theta(p h_i+c p|xi|^2)]dPi_i
       <=E^(1-theta)(C M)^theta
       <=C_(p,c,n,D,L_0) E.                                   (E4)

Because theta p>=2/k, E4 pays exp(h_i/k)=u_i^(-1). Its unused
headroom exponent is nonnegative, and its noise exponent is cDp/k.
The elementary inequality x<=exp(a x)/(a e), x>=0, gives

    int exp(h_i/k)dPi_i <=C E,
    int exp(h_i/k)|xi|^2dPi_i <=C k E.                         (E5)

For the bounded range max(4,1/p)<=k<D use E3 directly. The exponent
p h_i pays h_i/k, while the independent term cp|xi|^2 still pays
the noise square. Moreover M/E<=exp(L_0D). The same E5 therefore
holds throughout the declared range k>=max(4,1/p), with constants
depending on p,L_0. Equivalently use theta=min(1,D/k) in E4.

Disintegrating E5 at the original sending source proves

    sum_i int u_i^(k-1)phi_i dmu <=C E,
    sum_i int u_i^(k-1)phi_i
                    int|xi|^2 rho_(i,z)(dy)dmu <=C k E.        (E6)

The constants absorb the literal factor p from the Euler marginal.
This argument never replaces a source-weighted measure by a new
posterior or assumes a uniform noise tail under Pi_i/E. The floor
E2 is exactly what pays that normalized rare-output effect.

Jensen and ||L^T Gamma^(-1/2)||=kappa then give

    S:=sum_i int u_i^(k-1)phi_i |m_i|^2dmu
                                             <=C kappa^2 k E. (E7)

## 3. Full physical current, without a small-mark truncation

The full constrained colored FPC current, including true receivers,
is denoted C_i. Its extra paired-curvature term is nonnegative.
GNP8, with the actual row upper bound b, gives

    sum_i C_i >=-C b sum_i int u_i^(k-1)phi_i {
          k^(1-sigma)(1-u_i)^(2-sigma)|m_i|^sigma
          +[u_i+k(1-u_i)]^(1-sigma/2)kappa^sigma}dmu.           (E8)

Inactive sources have nonnegative births and have not been charged.
For the first term, Holder with sigma/2 in (0,1), E6 and E7 yield

    sum_i int u_i^(k-1)phi_i |m_i|^sigma dmu
       <=(C E)^(1-sigma/2)(C kappa^2 k E)^(sigma/2)
       <=C kappa^sigma k^(sigma/2)E.                         (E9)

The omitted factor (1-u_i)^(2-sigma) is at most one. Also
u_i+k(1-u_i)<=k. Therefore, with gamma_0=1-sigma/2>0,

                         sum_i C_i
                   >=-C_(d,sigma,a,b,p,L_0) kappa^sigma
                                                   k^gamma_0 E. (E10)

Every mark was already included in GNP8: E10 does not use a Taylor
formula beyond its valid radius, or discard the outer receiving term.

The actual base contribution is better. Gaussian pairing gives

    [phi_*(z+Lw)+phi_*(z-Lw)]/2
                        >=exp(-|Gamma^(-1/2)Lw|^2/2)phi_*(z).

Since int phi_*dmu=(1-2p)E, stable integration yields

                int L_q phi_*dmu >=-C b kappa^sigma E.       (E11)

Combining E10--11 proves, on E2 and k>=max(4,1/p),

    (FULL physical completed current)
                     >=-C kappa^sigma k^(1-sigma/2) E.        (E12)

The phrase "completed current" means exactly the base current plus
the paired colored currents in FPC14--15 after the native scalar
source was separated. It includes the source completion, the
receiving field product, and all true jump marks. It does not
include a moving Gaussian covariance.

At a fixed native level H, the scalar source can additionally be
kept in its exact interpolation form

    adverse scalar source <=(2kp C/H) M^(1/(kp))
                                             E^(1-1/(kp)).    (E13)

This is VPC/NCF's same-prior interpolation; E12 does not alter it.
After applying the power 1/(kp), E13 costs exactly 2C/H times the
appropriate homogeneous mass factor.

## 4. A stronger form retaining the genuine height derivative

At an HHD level define

    A=2pE,
    B=partial_(log H)E
       =sum_i int k(1/u_i-1)u_i^k phi_i dmu.

GNP12 and E7 give the same-law mixed bound

    sum_i C_i >=-C kappa^sigma {
       E^(sigma/2)B^(1-sigma/2)
       +(A+B/k)^(sigma/2)(A+B)^(1-sigma/2)}.                   (E14)

There is no replacement of B by an unweighted gray mass. In fact
E6 implies only B=k[sum_i int u_i^(k-1)phi_i dmu-A]<=C k E;
substituting that bound into E14 reproduces E10. Retaining B may
instead permit a genuine cap-level derivative argument, but every
height integration boundary or moving-cap derivative must then be
included. E14 alone supplies no telescoping conclusion.

## 5. Why the Gaussian copy is still a different obligation

Write g_j=grad log P_j for P_*=P,P_i=a_i and
g_R=(1-2p)g_*+p g_0+p g_1. In a direction L the ordinary geometric
entropy Fisher is

    V_L=int R[(1-2p)|L^T(g_*-g_R)|^2
                         +p sum_i|L^T(g_i-g_R)|^2].           (E15)

The actual backward Gaussian copy contributes a negative multiple
of this quantity. Under the SAME three-slot law, each g_j is the
conditional mean of -Gamma^(-1/2)xi_j. Jensen followed by JEM10
gives, with constants depending on fixed p,

    V_L<=C kappa^2 E[1+log(M/E)]
                                  <=C kappa^2 k E on E2.     (E16)

The first bound keeps the full joint conditional variance. No
claim of its contraction under an extra spatial blur is used.
For a kinetic covariance clock, kappa^sigma is proportional to
1/(T-t), while the copy coefficient times kappa^2 has that same
time order. E12 therefore has a sublinear power k^(1-sigma/2),
but E16 still has the LINEAR power k. Using E16 to pay the copy
does not satisfy NCF35's condition gamma(p,k)=o(k).

Nor can the entropy floor be silently continued past its first
failure. A legitimate differential use of E12 must stop when
E/M falls below exp(-L_0 k), retain that boundary value, and still
deal with the actual covariance-copy term. In particular this
note proves a physical-current refinement, not a solution of the
authoritative problem.
