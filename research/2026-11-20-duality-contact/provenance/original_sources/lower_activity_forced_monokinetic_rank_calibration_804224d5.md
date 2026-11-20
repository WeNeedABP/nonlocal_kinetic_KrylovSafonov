# A forced monokinetic rank equation with positive collision density

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved synthetic calibration; independent audit requested.
It satisfies the formal rank kinetic equation with an actual stable
lower source, but has NO actual continuous-rank realization. It is
not a counterexample to the research target or to the full PRC path
construction.

## FMR1. A genuine velocity law supplies the data

Fix 0<sigma<1 and the constant symmetric bounded-jump row

    K(w)=kappa_0 |w|^(-1-sigma)1_(|w|<=1).

Let Z_t be its Levy martingale, started independently of a standard
Gaussian V_0, and set V_t=V_0+Z_t. This velocity process has the
retained small stable floor, no continuous martingale part, finite
moments of every order, and nontrivial jumps. Let p_t be its density.
Convolution with the Gaussian makes p_t strictly positive and smooth,
with bounded derivatives on finite time strips. Its forward equation
is partial_t p=L_K^*p. Define its CDF and increasing quantile by

    F(t,v)=integral_(-infinity)^v p_t(w)dw,
    u(t,m)=F(t,.)^(-1)(m), 0<m<1.

Both are smooth on interior mass/velocity compact sets and p_t>0.
Gaussian convolution also gives a uniform bound on p_t itself.

Write the one-sided jump tail

    A(z)=integral_z^1 K(w)dw
        =(kappa_0/sigma)(z^(-sigma)-1), 0<z<1,
    A(z)=0, z>=1.

For u!=v set

    J(u,v)=sgn(v-u) A(|v-u|).                       (FMR1)

The value at equality is immaterial. The assumption sigma<1 makes
integral_0^1 A(z)dz finite. Thus J is locally integrable across its
singularity and globally integrable in v, uniformly in u. It is the
generator applied to the upper-tail indicator at the source velocity:
J(u,v)=L_K 1_(v,infinity)(u), in its distributional interpretation.
Consequently

    partial_t F(t,v)=-integral_0^1 J(u(t,r),v)dr.    (FMR2)

This identity follows from the actual velocity forward equation; all
its integrated quantities are absolutely integrable at sigma<1.

## FMR2. An explicit nonnegative rank flux

Set the monokinetic ordinary occupation

    Gamma(dt,dm,dv)=dt dm delta_(u(t,m))(dv),
    chi(t,m,v)=1_(u(t,m)>v)=1_(m>F(t,v)).

Define a nonnegative density C(t,m,v) by

    C=integral_0^m J(u(t,r),v)dr,    m<F(t,v),
    C=-integral_m^1 J(u(t,r),v)dr,   m>F(t,v).       (FMR3)

For m<F the integrand is positive; for m>F the second integrand is
negative. Thus C>=0. Its value on m=F may be chosen arbitrarily.
For fixed (t,v), its distributional derivative in m is

    partial_m C=J(u(t,m),v)
                      +partial_t F(t,v)delta_(m=F(t,v)).

Indeed the jump of C there is -integral_0^1 J dr, which equals
partial_t F by FMR2. Since
partial_t chi=-partial_t F delta_(m=F), these terms cancel exactly:

    partial_t chi+partial_m C=J(u(t,m),v).          (FMR4)

Put M=C dt dm dv. Using Gamma=-partial_v chi and
-partial_v J(u,.)=L_K^*delta_u, differentiate FMR4 to obtain

    partial_t Gamma-partial_m partial_v M
                                       =L_K^* Gamma. (FMR5)

This is exactly the formal monokinetic PRC rank kinetic equation.
The source has the genuine lower stable floor and the correct inward
sign on the binary indicator states; it has not been set to zero.

## FMR3. The positive flux has the same velocity-section structure

For fixed (t,m), C as a function of v is nondecreasing below u(t,m)
and nonincreasing above it, with a possible jump at that velocity.
It vanishes outside [u(t,m)-1,u(t,m)+1]. Its one-sided peaks are
bounded by

    ||p_t||_infinity integral_0^1 A(z)dz.

Hence C is bounded and BV in velocity, with a uniform total-variation
bound on finite time strips. In particular M is a positive finite
measure and is absolutely continuous in all three variables. The
finite signed measure Xi=-partial_v M has zero (t,m) projection and
is nonnegative on tests increasing in velocity, just as in PRC.
It generally has nonzero velocity densities AWAY from v=u(t,m).

Integrating FMR5 against v gives

    partial_t u+partial_m Pi=0,
    Pi(t,m)=integral C(t,m,v)dv>=0.                 (FMR6)

The velocity first moment is conserved. Pi vanishes as m approaches
0 or 1. For example, with B(z)=integral_z^1 A(a)da and B=0 for z>=1,

    Pi(t,m)=integral_0^m B(u(t,m)-u(t,r))dr
               +integral_m^1 B(u(t,r)-u(t,m))dr.

B is bounded, and the quantile endpoints tend to opposite infinities,
so dominated convergence proves both boundary limits. Thus, with
H(t,m)=integral_0^m u(t,r)dr,

    Pi=-partial_t H.

The positive pressure and its ordinary rank momentum identity therefore
also match the formal PRC/MAP identities. This calculation does not
construct an actual physical quantile coupling.

## FMR4. The missing actual-path compatibility is decisive

Suppose an actual continuous rank process R could realize this smooth
u with V_t=u(t,R_t) in ordinary dt dP occupation. Localize to compact
time and mass intervals. Then u(t,R_t) is continuous, while V is cadlag.
Equality in ordinary time implies equality at every interior time by
right continuity. This would make V continuous, contradicting the
nontrivial purely discontinuous velocity law used in FMR1.

One can also form the formal increasing quantile path

    Q(t,m)=m+integral_0^t u(a,m)da,

which has partial_t Q=u and Q_m>=1 on interior compact sets. If a
continuous BV rank satisfied X=Q(t,R) and X'=V=u(t,R), the classical
chain rule would force Q_m dR=0, hence dR=0. It again cannot realize
the nontrivial velocity martingale. Thus even the existence of an
increasing formal Q with Q_t=u does not supply the actual rank/kinetic
compatibility proved in RLV7.

This calibration rules out a no-go argument based ONLY on the binary
indicator equation, positive velocity-density M, rank boundary fluxes,
and a strict lower jump source. It does not satisfy the full actual
continuous-rank construction or provide any actual meeting-count law.
Exponential actual crossing counts and the quantile commutator remain
additional information; a successful closure must use their interaction
with the lower source rather than discard that path compatibility.
