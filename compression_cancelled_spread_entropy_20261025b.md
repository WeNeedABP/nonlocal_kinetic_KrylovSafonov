# A sublinear mass degree cancels mean compression in homogeneous spread entropy

Date: 2026-10-25. Author: `/root/rank_spread`.
Status: auxiliary candidate, author checked; independent review requested.
Scalar kinetic dimension. The residual centered-posterior circulation is
unpaid. No projected occupation or Holder estimate is asserted.

## CSE1. Functional and bounded actual-law endpoints

Choose

    0<kappa<min(sigma/3,1/2),  a_0=1-kappa,
    R(V)^2=sum_(i=1)^N |V_i-Vbar|^2,
    P_epsilon(V)=(epsilon^2+R(V)^2)^(kappa/2)-epsilon^kappa.

For a positive velocity measure f with mass m and posterior pi=f/m put

    Psi_epsilon(f)=m^a_0 E_(pi^N)P_epsilon(V),
    Psi_0(f)=m^a_0 E_(pi^N)R(V)^kappa.

All are zero at m=0. Since 0<kappa<1,
0<=P_epsilon<=R^kappa, so Psi_epsilon<=Psi_0. Let S be the posterior
variance and e_2=int v^2 df(v). Jensen and E R^2=(N-1)S give

    Psi_0(f)<=C_N m^(1-kappa)S^(kappa/2)
             <=C_N m^(1-3kappa/2)e_2^(kappa/2).    (CSE1.1)

This is integrable with a uniform endpoint bound for the BCK killed
reference laws, also after Gaussian spatial convolution of variance <=1.
Indeed retained clock sizes q<=1 give uniformly bounded velocity second
and fourth moments: their even jump generator satisfies

    L(v^2)<=C,  L(v^4)<=C(1+v^2),

because E|T^(a,q)(sqrt(q)G)|^2<=L^2q and its fourth moment is at most
3L^4q^2. Constant killing only subtracts nonnegative moments. From bounded
initial positions and velocities, X_t=X_0+integral_0^t V_rdr consequently
has bounded fourth moment, and E X_t^2 V_t^2 is bounded by Cauchy--Schwarz.

Here is the explicit endpoint interpolation. Set w(x)=1+x^2,
p=1-3kappa/2, r=kappa/2, so p,r>0 and p+r=a_0<1. Generalized Holder gives

    integral m^p e_2^r dx
       <=(integral wm dx)^p (integral we_2 dx)^r
          [integral w^(-a_0/(1-a_0))dx]^(1-a_0).   (CSE1.2)

The last integral is finite because kappa<2/3. All other factors are
bounded by the stated moments. The same interpolation bounds integral
m^a_0 dx. Thus both entropy endpoints and the mass-power error below are
uniformly finite. This is a moment-paid integral bound, not a pointwise
bound of Psi by m. At deterministic initial velocity, Psi_epsilon is zero.

## CSE2. Positive collision source from heat interpolation and concavity

At fixed Gaussian clock size q, the TTC heat interpolation gives

    drift R_epsilon^kappa
       >=(kappa/2)q[l^2(N-1)-(2-kappa)L^2]
                                      R_epsilon^(kappa-2).

Take N with l^2(N-1)>=2(2-kappa)L^2. Since kappa<2, Jensen for the
negative power, followed by the same q-annulus integration as TTC, proves

    L_joint R_epsilon^kappa
       >=c_kappa N^(sigma/2)R_epsilon^(kappa-sigma). (CSE2.1)

The full q-integral is finite at infinity because kappa<sigma; at zero
epsilon>0 controls the Hessian. For 0<kappa<1 the global increment bound
|R_epsilon(V+J)^kappa-R_epsilon(V)^kappa|<=|PJ|^kappa also gives the
needed tail integrability directly. Constants depend on the structural
parameters and kappa, not the pre-jump state.

The positive source transfers to the original infinitesimal collision law
by the reverse of CTT's tangent argument. At FIXED MASS, f -> Psi_epsilon(f)
is concave. To check this, use the Bernstein representation

    (epsilon^2+R^2)^(kappa/2)-epsilon^kappa
       =c_kappa' integral_0^infinity e^(-t epsilon^2)
                        (1-e^(-tR^2))t^(-1-kappa/2)dt,

with c_kappa'>0. The Gaussian N-copy product average is convex on a fixed
mass hyperplane, so its negative, and hence this deficit mixture, is
concave there. Full joint concavity in variable mass is NOT claimed.

For each mass-preserving common-q Markov update P_q, concavity gives

    D Psi_epsilon(f)[P_q f-f]
                      >=Psi_epsilon(P_q f)-Psi_epsilon(f).

Integration and CSE2.1 therefore yield the ORIGINAL collision derivative

    (partial_t Psi_epsilon)_full collision
       >=c_kappa N^(sigma/2)m^a_0
                                  E R_epsilon^(kappa-sigma). (CSE2.2)

At a positive spatial convolution, sample the latent original position for
each posterior particle as in CCS4. Every frozen map has the same l,L, so
the common-q heat calculation and the tangent inequality survive this
positive source mixture without differentiating coefficients.

For the actual scalar BCK marginal, delete q>1 and retain its constant
killing rate Q_*. The absolute tail increment is bounded by
C m^a_0 integral_1^infinity q^((kappa-sigma)/2-1)dq<=C m^a_0.
Since Psi has mass degree a_0, constant killing contributes -a_0 Q_*Psi.
Consequently

    (partial_t Psi_epsilon)_(retained collision+killing)
       >=c_kappa N^(sigma/2)m^a_0 E R_epsilon^(kappa-sigma)
                          -C m^a_0-a_0 Q_*Psi_epsilon. (CSE2.3)

This paragraph concerns the unconditional single-coordinate marginal and
its ordinary collision derivative. For a conditional law killed all at
once by the common clock, the death coefficient would be Q_* instead;
that separate convention is not silently substituted here.

## CSE3. The resulting density exponent remains greater than one

Let p_0=(sigma-kappa)/2>0 and

    q_0=(a_0+2p_0)/(1+p_0)
        =(1+sigma-2kappa)/(1+sigma/2-kappa/2)>1.    (CSE3.1)

The last inequality is exactly kappa<sigma/3. Since the negative power of
R^2 is convex, Jensen gives

    m^a_0 E R^(kappa-sigma)>=C_N m^a_0 S^(-p_0).

For m>=1, minimizing m^a_0 S^(-p_0)+m^2 S in S>0 gives a structural
multiple of m^q_0: write S=m^((a_0-2)/(p_0+1))y, after which both terms
have that common mass power and y^(-p_0)+y has a positive minimum. The
cases S=0 and m=0 have their extended-value interpretation. For m<1 use m.
Thus

    m^q_0<=C[m^a_0 E R^(kappa-sigma)+m^2 S+m].     (CSE3.2)

Here m,S belong to the unconditional BCK marginal. Its pressure bound uses
two independent copies with independent clocks: the bounded spatial-primitive
test has zero retained linear collision mean, bounded second moments, and
pair killing rate 2Q_*. It gives integral m^2S<=C exactly as in APC. This is
not an identification with BCK's separately averaged conditional pressure.
CSE1 pays endpoints,
integral m^a_0, and integral Psi. Therefore a uniform LOWER bound on the
signed physical transport integral of Psi_epsilon, jointly in epsilon,
spatial smoothing, and actual approximation parameters, would yield a
uniform projected L^q_0 estimate after epsilon->0. Such a bound is not
proved here. Its orientation is opposite the upper transport premise for
the bounded inverse-spread entropy, because this collision source is positive.

## CSE4. Exact cancellation of mean compression

For this identity assume a smooth positive spatial mass and smooth velocity
densities with sufficient decay and moments for the indicated derivatives
and integrations by parts. Use the homogeneous unregularized kernel
P(V)=R(V)^kappa. Put

    b=E_pi V, z=v-b, J=E_(pi^N)P,
    eta_x=partial_x pi+b_x partial_v pi.

The signed density eta_x is the x derivative of the centered posterior
at fixed centered velocity z. Under physical free transport, the material
derivative D=partial_t+b partial_x satisfies

    Dm=-m b_x,
    Dpi=b_x pi-(v-b)(m_x/m)pi-(v-b)partial_x pi.

Differentiate J in its N slots and substitute
partial_x pi=eta_x-b_x partial_v pi. Integration by parts in v, together
with Galilean invariance and Euler homogeneity, uses exactly

    sum_i (V_i-b)partial_(V_i)P=kappa P.

One obtains

    DJ=-kappa b_x J-N(m_x/m)E[(V_1-b)P]
              -N E_(pi^(N-1)) integral (v-b)P eta_x(dv). (CSE4.1)

Since a_0=1-kappa, integration in x cancels the complete b_x term:

    T Psi_0
      =-N integral m^(1-kappa)
         {(m_x/m)E[(V_1-b)P]
           +E_(pi^(N-1))integral(v-b)P eta_x(dv)}dx. (CSE4.2)

The cancellation is exact, not a small-variance expansion. For comparison,
an arbitrary mass degree a would leave
(1-a-kappa) integral m^a b_x J in this formula.

If every centered posterior is even, and this symmetry holds smoothly in
x, both terms in braces vanish by simultaneous reflection of all centered
velocities. Thus T Psi_0=0 for such posterior families, despite arbitrary
spatial variation of their density, mean, width, and symmetric shape.
Increment evenness of the kernel DOES NOT imply this posterior symmetry.

At positive epsilon the Euler identity has a regularization defect. It
must be retained if the regularized formula is used before taking a limit.
No uniform passage from CSE4.2 to a rough actual law has been proved here.
The collision and endpoint estimates were separately stated at epsilon>0
so they do not rely on discarding this defect.

## CSE5. Exact remaining issue

The new functional removes mean compression and supplies a density power
with moment-paid endpoints. What remains in CSE4.2 is centered-posterior
skewness/shape circulation, including its spatial derivative; neither the
pressure budget nor the cancellation itself bounds it. A mixed-posterior
spatial primitive could now be tested using centered velocity laws and the
Gaussian-product Young comparison, whose same-base spread moments are
unchanged by translations. No such primitive or uniform signed lower bound
has been established in this note. This is auxiliary progress, not a target
resolution or a claimed symmetric-posterior hypothesis for the full problem.
