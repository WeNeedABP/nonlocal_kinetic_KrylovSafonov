# A direct heavy-copy barrier and a moment-free scalar covariance consequence

Date: 3 November 2026. Author: /root.
Status: complete auxiliary argument; independent audit requested.

PSD proves a pointwise positive-noise decoder floor using genuine
sources and weighted count identities. This note gives a second proof
of that floor through a direct original-row barrier, with no source
count. In scalar velocity it then transfers robust dispersion to a
finite weighted covariance and an L2 observed-density bound.
Neither argument supplies an unblurred graph exclusion or the target
Holder estimate.

## HBC1. Original law and the exact positive observation

Use PSD's original full-row law in dimension d>=1, order 0<sigma<2,
with X'=V, no continuous velocity martingale, zero symmetric-truncation
drift, and predictable increment-even stable upper bound. The lower
bound lambda nu is required only for |w|<=1. Keep its heavy spatial
copy g_ell, with kernel assumptions PSD1 and 0<beta<=sigma.

The physical law is unchanged. The independent observation is
Q=X_t+ell G, with positive density p_t(y). For a fixed terminal t,
write

    Y_s=X_s+(t-s)V_s,
    f_s(y)=g_ell(y-Y_s),        u=t-s.

PSD6--10 were read and independently reconstructed by root. They give

    |L_s f_s| <= C u^sigma ell^(-sigma) f_s,         (HBC1)

and the corresponding relative conditional focal estimate. They
also give the logarithmic gradient bound |grad log g_ell|<=C/ell.
All uses below are weighted ORIGINAL-law identities, not dynamics
conditioned on Q=y.

## HBC2. A uniformly forced smooth velocity-excursion barrier

Fix a small structural a>0, for example a<1/16. Choose an even smooth
function phi on R with 0<=phi<=1, phi=0 on [-a,a], phi=1 outside
[-2a,2a], and phi strictly positive whenever |z|>a. For a unit vector
e, center b and radius 0<r<=1, put

    A_r(v)=phi((e.v-b)/r).

There are constants c_0,C_0>0 depending only on the structural bounds
and the fixed phi such that, for EVERY admitted row at every receiver,

    L_K A_r(v) >= c_0 r^(-sigma)
                           -C_0 r^(-sigma) A_r(v).   (HBC2)

Here is the full uniform argument. When |e.v-b|<=a r, A_r(v)=0.
The generator has no negative integrand, and a fixed portion of
marks in B_r moves the scalar projection outside [-2ar,2ar]. The
lower stable floor on that portion gives L_K A_r(v)>=c lambda r^(-sigma).
For a nearby scalar coordinate, compare to the nearest zero-set
coordinate while HOLDING THE ROW fixed. Smoothness of phi gives

 integral |delta_w^2 A_r(v)-delta_w^2 A_r(v_0)|nu(dw)
       <=C |e.(v-v_0)| r^(-1-sigma).

For |w|<=r this uses the bounded third derivative times |w|^2;
outside r it uses the bounded first derivative and finite tail rate.
The upper row bound therefore keeps the generator above half its
positive floor on a fixed relative neighborhood of the zero set.
On the complement A_r has a fixed positive lower bound. There the
global estimate |L_K A_r|<=C r^(-sigma), obtained from the second
difference split at r, is absorbed by -C_0 r^(-sigma)A_r after
enlarging C_0. This proves HBC2 even if the row varies discontinuously
with the physical base. No derivative of that row was taken.

## HBC3. The weighted product error is small on a short recent window

For a fixed y regard e,b as fixed parameters, and form f_s(y)A_r(V_s).
Its free kinetic derivative vanishes, since the focal variable Y_s
has differential (t-s)dV_s. The full jump product identity is

    L(f A_r)=A_r Lf+f L A_r
                  +integral Delta_w f Delta_w A_r K_s(dw). (HBC3)

Suppose epsilon_u=u r/ell<=epsilon<1/2. The cross term satisfies

 |integral Delta_w f Delta_w A_r K_s(dw)|
        <=C f r^(-sigma) Omega_sigma(epsilon_u),    (HBC4)

where

    Omega_sigma(epsilon)=epsilon^sigma,             sigma<1,
                            epsilon(1+log(1/epsilon)), sigma=1,
                            epsilon,                   sigma>1.

At epsilon=0 the expression is zero. To prove HBC4, split the marks
into |w|<=r, r<|w|<=ell/u, and |w|>ell/u.

On the first set, relative kernel translation and the first derivative
of phi give |Delta f|<=C f u|w|/ell and
|Delta A_r|<=C|w|/r. Its integral is at most
C f r^(-sigma)epsilon_u. On the middle set use
|Delta A_r|<=1 and the same relative kernel estimate; the radial
integral is

    C f (u/ell) integral_r^(ell/u) q^(-sigma)dq.

It gives the three displayed powers/logarithm. On the last set,
remove the coefficient by its stable upper bound and symmetrize the
remaining radial measure. PSD7 then gives

 integral_(|w|>ell/u) [g_ell(z-u w)+g_ell(z)]nu(dw)
                     <=C (u/ell)^sigma g_ell(z).

Indeed the sum of the two shifted kernels equals their second
difference plus twice the original kernel, and the finite tail
intensity pays the latter. This proves the far-mark part without
an unjustified global first-difference bound at sigma>=1.

Combining HBC1--4 and choosing structural epsilon so small that
C Omega_sigma(epsilon)<=c_0/2 gives

    L(f A_r) >= c r^(-sigma) f
                              -C r^(-sigma) f A_r    (HBC5)

throughout u<=epsilon ell/r. The term A_r Lf is absorbed because
u^sigma ell^(-sigma)<=epsilon^sigma r^(-sigma).

## HBC4. Direct pointwise posterior tail, without counting sources

Assume ell is small and

    ell^(1/(1+sigma))<=r<=1,
    h=epsilon ell/r<=t.

For s in [t-h,t], put P(s)=E f_s(y) and D(s)=E[f_s(y)A_r(V_s)].
The bounded smooth focal tests justify their absolutely continuous
expectation identities. They require no initial velocity moment:
the direct joint test of (Y_s,V_s) has the bounded generator just
estimated, and its free transport has already canceled.

HBC5 implies

    D'(s) >= c r^(-sigma) P(s)-C r^(-sigma) D(s).    (HBC6)

HBC1 implies P(s)>=exp(-C h^(1+sigma)/ell^sigma)P(t).
Solve HBC6 forward, retain D(t-h)>=0, and obtain

 D(t)>=c h r^(-sigma)
          exp[-C h r^(-sigma)-C h^(1+sigma)/ell^sigma] p_t(y).

The two quantities in the exponent are bounded by C epsilon and
C epsilon^(1+sigma), because ell/r^(1+sigma)<=1. Since
A_r(v)<=1_(|e.v-b|>a r),

 E[1_(|e.V_t-b|>a r)g_ell(y-X_t)]
                   >=c ell r^(-1-sigma) p_t(y).     (HBC7)

This is the same tail mechanism as PSD2, obtained directly from
the full even generator. In particular it includes every actual
future jump and does not condition away a later source. For Borel
e(y),b(y), use these fixed-parameter inequalities in the canonical
observed conditional measure. Countable dense approximate minimizers
also suffice for the robust infimum below.

Layer cake in r gives, with L(z)=min(1,z^2),

    inf_(|e|=1,b) E[L(e.V_t-b)|Q=y] >=c Psi_sigma(ell), (HBC8)

where Psi_sigma(ell) is ell for sigma<1, ell log(1/ell) for sigma=1,
and ell^(2/(1+sigma)) for sigma>1. This uses the same available-time
condition t>=ell^(sigma/(1+sigma)) as PSD. A common exceptional
output set can be chosen by the countable minimizer construction.

## HBC5. A scalar robust-dispersion-to-covariance lemma

The following lemma is purely algebraic and needs NO velocity moment.
Let pi be any probability on R, and let

    D_pi=inf_c integral min(1,|v-c|^2)pi(dv),
    w(v)=1/(1+v^2),       A=integral w(v)pi(dv)>0.

The probability pi_w=w pi/A has finite first and second moments.
Let c=integral v pi_w(dv). Then

                     Var_(pi_w)(V)>=D_pi/4.         (HBC9)

Indeed, writing z=v-c,

    1+v^2 <=2(1+c^2)(1+z^2),

so

 integral w(v)(v-c)^2pi(dv)
    >=[4(1+c^2)]^(-1) integral min(1,|v-c|^2)pi(dv)
    >=D_pi/[4(1+c^2)].

On the other hand Cauchy--Schwarz in the weighted probability gives

    c^2<=integral w v^2 pi/A=(1-A)/A,
    1+c^2<=1/A.

Divide the preceding lower bound by A to prove HBC9. The special
identity w(1+v^2)=1 is what makes this possible.

This scalar lemma must NOT be extended unchanged to a vector velocity.
Large transverse velocity can make the weight small without increasing
the tested scalar error. No all-dimensional weighted covariance floor
is claimed here.

## HBC6. Pointwise finite weighted covariance for the actual scalar law

Now specialize the original law to d=1 and use its canonical posterior
pi_y of V_t given Q=y. Define

    rho_w,ell(t,y)=E[w(V_t)g_ell(y-X_t)],
    m_w,ell(t,y)=E[V_t w(V_t)g_ell(y-X_t)],
    S_w,ell(t,y)=E[V_t^2 w(V_t)g_ell(y-X_t)].

All three are finite without a physical velocity moment. Their
weighted posterior covariance is

    Sigma_w,ell=S_w,ell/rho_w,ell
                                 -(m_w,ell/rho_w,ell)^2.

HBC8--9 imply the uniform POINTWISE floor

                     Sigma_w,ell(t,y)>=c Psi_sigma(ell)  (HBC10)

for the stated positive times and observation scales. No density-ratio
factor between two velocity caps occurs. This is a new property of
this specific positive scalar weight, not of arbitrary terminal
selection or arbitrary bounded weights.

## HBC7. A scalar L2 observed-density consequence with all divergence faces

Fix a positive buffer 0<t_*<T and ell small enough that the available
time condition holds on this interval. Form the symmetric positive
spacetime tensor

    A_ell = [[rho_w,ell, m_w,ell],
             [m_w,ell,   S_w,ell]].

Extend it by zero outside [t_*,T] in time. Its trace is exactly p_t(y),
because w+v^2w=1. Thus A_ell is integrable on the whole time-position
plane, with total trace integral T-t_*. In the interior its rowwise
divergence consists of

    E[(L_K w)(V_t)g_ell(y-X_t)],
    E[(L_K(vw))(V_t)g_ell(y-X_t)].                  (HBC11)

Both velocity tests are bounded C2 functions with bounded derivatives.
The even stable upper bound gives uniformly bounded absolute generators.
Consequently the full variation of the interior divergence is at most
C(T-t_*). The two time faces are the ACTUAL first tensor columns at
t_* and T; their total variation is bounded by C because
0<=w<=1 and |v w|<=1/2. They have not been discarded.

These distribution identities are first tested with compact physical
time-position cutoffs. The fluxes v w and v^2 w are bounded, so their
whole-space passage needs no global first or second velocity moment.
Spatial cutoffs in the tensor contribute at most C/R times its
integrable trace; this tends to zero. Thus A_ell is an integrable
positive tensor with uniformly bounded ABSOLUTE divergence measure.

Apply the two-dimensional compensated-integrability theorem used and
primary-source-checked in PWC (Serre, arXiv:1803.02641v3, Theorem 2.2):

    integral_(R^2) det(A_ell) <= C ||Div A_ell||_M^2 <=C.

For smooth compact approximations positivity is preserved. The theorem's
measure-divergence form and the preceding cutoffs give the displayed
whole-space statement. HBC10 yields

    det(A_ell)=rho_w,ell^2 Sigma_w,ell
                               >=c Psi_sigma(ell)rho_w,ell^2.

Therefore

    integral_(t_* to T) integral_R rho_w,ell(t,y)^2 dy dt
                                  <=C/Psi_sigma(ell). (HBC12)

The constants depend on the structural row and copy parameters and
the retained time interval, but not on an initial velocity moment.
This is a scalar, specific-weight L2 estimate. It strengthens the
earlier inverse-moment route in this scope; it remains scale-dependent.

## HBC8. Exact limitation

At sigma<1 the bound has the same inverse-ell power as a generic
one-dimensional observed measure. At sigma=1 it gains a logarithm;
at sigma>1 its power is 2/(1+sigma)<1. None is uniform as ell tends
to zero. The moment tensor uses the physical velocity and a fixed
spatial observation, not EWR's copy-regression velocity. There is
no unproved identification with a binary information current.

The direct barrier and scalar covariance consequences therefore
leave the original signed current, common-time communication and
arbitrary Borel graph time-occupation questions unresolved.

Exact sources read and used:

- PSD, `alternative_pointwise_source_decoder_and_relative_copy.md`,
  `04fdc67572e5be662960468a7ecfe35b4db82a0d`; root reconstructed its
  relative kernel and weighted-count proof before writing this
  independent barrier.
- MSD, `alternative_multiscale_source_noisy_decoder_floor.md`,
  `9ba5e94d20e64697489b1058f03ea1f9798b6150`, for the all-radius
  layer-cake and ordinary posterior convention.
- PWC, `pairing_weighted_observation_integrability.md`,
  `9208fdbdd2c10f43943f8b669967caa2e50cf725`, for the checked exact
  compensated-integrability theorem and its absolute-divergence scope.
- Primary theorem: https://arxiv.org/abs/1803.02641 (version 3,
  Theorem 2.2), independently opened and checked earlier in this run.
