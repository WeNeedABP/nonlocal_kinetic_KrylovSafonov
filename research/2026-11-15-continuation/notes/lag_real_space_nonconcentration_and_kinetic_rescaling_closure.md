# Real-space nonconcentration and kinetic rescaling closure

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **QFR**, version 1.
Status: real-space extension of the FIO/QFO upper argument;
independent audit requested. No arbitrary-set or target conclusion.

## 1. The unwrapped finite-row class

Work on R_x^d times R_v^d with the literal global transport X'=V and
the full isotropic stable symbol |eta|^sigma, 0<sigma<2. Consider

    q(t,x,v,w)=a_0+epsilon sum_j 1_(B_j)(w)
       cos[xi_j.x+(zeta_j-t xi_j).v+theta_j],
    a_0>0, |epsilon|<a_0.                         (QFR1)

The finite even B_j are pairwise disjoint with finite union intensity;
xi_j,zeta_j are arbitrary REAL vectors and theta_j arbitrary constant
phases. All other marks retain the full baseline. There is no
frequency/mark matching assumption. The fixed-row actual law is the
same full stable law with finite interlacing used in WFC/DBI; no
velocity or spatial periodization is imposed here.

For any initial finite phase measure of TV at most M, let Phi(t;k)
be the spatial Fourier transform of its actual law, k in R^d. For
every h>0 there are uniform structural constants C,c>0 such that

    int_h^(2h)|Phi(t;k)|^2dt<=C M^2 exp[-c Psi(|k|)], |k|>=1,
    Psi(R)=log(e+R)/log(e+log(e+R)).               (QFR2)

If the initial measure is positive, its spatial marginal satisfies

    int_h^(2h) sup_(x in R^d)nu_t(B_r(x))^2dt
                  <=C M^2 exp[-c Psi(1/r)]       (QFR3)

for sufficiently small r. Constants depend only on d,sigma,a_0,h and
the fixed contrast reserve 1-|epsilon|/a_0. In particular they do not
depend on the initial velocity distribution or its moments.

## 2. Why no lattice input is needed for a single Fourier mode

FIO's exact common prefix envelopes, including the large-spatial-shift
case, hold simultaneously for REAL observed k in N<=|k|<2N. They use
only vector norms, affine age slabs and disjoint physical mark budgets.
Their proof never uses integrality of k or of the accumulated shifts S.

After extracting a long free interval, the fixed-frequency factor is

    exp[-c_K|k+S|^sigma-c_K|Z-tS|^sigma].

Its time integral alone is at most C_K/N: if |S|>=N/2, project on S;
otherwise |k+S|>=N/2 and the exponential absorbs N. Thus the lattice
sum in QFO is unnecessary for its SINGLE-frequency coefficient bound.
All remaining common-budget and quantitative-operator steps apply
unchanged, with the same exponential/polynomial dependence on order.

The constant phases theta_j multiply individual signed interactions
by complex numbers of modulus one. Their absolute weights are exactly
the positive FIO/DWG weights. Hence the coefficient estimates and the
uniform geometric pointwise amplitude remainder are unchanged.
The QFO truncation therefore proves QFR2 for every real k.

## 3. Positive sinc kernel and the continuous-frequency average

For positive nu_t, use the nonnegative integrable tensor kernel

    K_N(x)=N^d prod_(j=1)^d [sin(Nx_j/2)/(Nx_j/2)]^2,

with its harmless normalization absorbed in constants. It is at least
c_d N^d on B_(c_d/N)(0); its Fourier transform is bounded structurally
and supported in a box of side C_d N. Fourier inversion for K_N*nu_t
and Cauchy--Schwarz in that box give

    sup_x nu_t(B_(c_d/N)(x))^2
       <=C_d N^(-d) int_(|k_i|<=C_dN)|Phi(t;k)|^2 dk. (QFR4)

The convolution is well-defined for every finite positive measure;
the compactly supported Fourier transform is integrable after
multiplication by the bounded characteristic function. No density
of nu_t is used.

Integrate in time. The ball |k|<=sqrt(N) has volume O(N^(d/2)), and
|Phi|<=M, so its normalized contribution is O(M^2 N^(-d/2)). On the
remaining box use QFR2 and |k|>=sqrt(N); its volume is O(N^d) and is
canceled by N^(-d). This proves QFR3 by monotonicity in r. This
argument integrates low frequencies by volume, not by a lattice count.

## 4. Exact closure under kinetic changes of scale and base point

Take t_0,x_0,v_0 and a scale r>0, and set

    t=t_0+r^sigma s,
    x=x_0+r^(1+sigma)y+r^sigma s v_0,
    v=v_0+r u,                   w=r z.

The full transport and stable measure have their usual common factor
r^(-sigma). The transformed row has EXACTLY the form QFR1, with

    B'_j=r^(-1)B_j,
    xi'_j=r^(1+sigma)xi_j,
    zeta'_j=r(zeta_j-t_0 xi_j),
    theta'_j=theta_j+xi_j.x_0+(zeta_j-t_0 xi_j).v_0.

The numbers a_0,epsilon and the contrast reserve are unchanged.
Evenness, disjointness, finite union intensity and complete tails are
preserved. This is why arbitrary real frequencies and constant phases
were included in the statement.

For example, restarting at any deterministic phase and rescaling a
time interval of size tau gives the corresponding conditional bound

    int_tau^(2tau) sup_x P(X_t in B_r(x))^2dt
       <=C tau exp[-c Psi(tau^(1+1/sigma)/r)]       (QFR5)

when r is small compared with tau^(1+1/sigma), with the time origin
shifted to the restart. A finite positive initial mixture has the
same statement with its mass squared. This uses the actual restarted
row and its exact phase transformation, not an independent residual
continuation.

## 5. Scope of the new conclusion

QFR is a uniform time-integrated spatial nonconcentration theorem for
the finite multifocal row class on full space. It is stable under the
kinetic scaling relevant to the target. It still does not control
arbitrary small-volume spatial sets, the overlap of two colored laws,
a spatial density, total-variation translation, or a bounded-data
Holder norm. In particular the row form QFR1 is a genuine restriction
on a general measurable stable-comparable coefficient.

Supporting exact versions: FIO
`6331c39242d9ddd3b143cc7366762bc13d6bc410`, QFO
`4803815e5e442ad691e9ffce1324793d1bf28d3e`, and DWG
`b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
