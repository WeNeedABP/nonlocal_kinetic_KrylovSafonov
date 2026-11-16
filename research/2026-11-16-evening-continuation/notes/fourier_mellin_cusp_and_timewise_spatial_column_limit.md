# A Mellin cusp obstructs all-contrast L2 columns in the timewise Fourier class

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **MCL26**, version 2.
Status: complete candidate construction; independent audit required.

Version 1 is preserved at
`versions/fourier_mellin_cusp_and_timewise_spatial_column_limit_v1.md`,
blob `97df7d7767178fcf234c797b0876da45b018b0dc`. This revision specifies
FMP's even symmetric two-atom representation, names the activity ratio,
and makes the continuation beyond the focal time explicit.

This note tests the strength of the proposed spatial column norm. It
constructs one full stable-comparable, increment-even kinetic row in
FMP's GENERAL TIMEWISE Fourier-measure class, and one finite positive
initial law, for which spatial space-time occupation is not locally L2
near a focal endpoint. Every physical tail remains. The initial
velocity is an atom; the construction does not supply a genuine smooth
native receiver or a counterexample to the original Hölder problem.

The distinction from the fixed outgoing-label subclass is essential.
The focal row below has spatial labels depending on physical time.
It does NOT disprove an all-contrast column theorem for fixed outgoing
labels, nor a theorem restricted to the actual native smooth product
receiver. Its finite-law realization is proved below; an infinite
homogeneous measure alone would not establish the stated conclusion.

## MCL1. Normalization and the concrete parameter choice

Work in dimension d=2 with

    sigma=1/4,       beta=1/40,       p=1/8.

Normalize the isotropic stable measure so that

    nu(dw)=c_(2,sigma)|w|^(-2-sigma)dw,
    int (1-cos(eta dot w))nu(dw)=|eta|^sigma.

In particular 0<beta<p<sigma<1 and

    1+beta/p+2beta-d = -3/4 <0.                 (MCL1)

For a parameter c>0 define, for w!=0,

    a_c(w)=c w/|w|^2,
    R_beta(c)=int (1-cos(e dot w))
                         |e+a_c(w)|^(-beta)nu(dw),        (MCL2)

where e is any unit vector. Rotation invariance makes the value
independent of e. Replacing the last factor by the average of its
plus and minus versions gives the same value by w-reflection.

The integral is finite. Near w=0 its radial upper bound is a constant
times r^(1+beta-sigma); at infinity the stable tail is integrable.
At the single point w=-c e the singularity is locally comparable to
|w+c e|^(-beta), which is integrable because beta<d. These observations
also justify the corresponding full Fourier integral below.

Section MCL3 proves

    R_beta(c)=1+D_beta c^(2-sigma)+o(c^(2-sigma)),
    D_beta>0.                                           (MCL3)

Choose and then FIX any sufficiently small c for which R_beta(c)>1.
Set

    epsilon=1/R_beta(c),
    lambda=1-epsilon>0,       Lambda=1+epsilon<2,

and define the nonkinetic row

    q(y,w)=1-epsilon cos(a_c(w) dot y).                   (MCL4)

This is one fixed row, not a scale-dependent family in the conclusion.
It is even in the original physical increment, satisfies the displayed
strict stable bounds, and has one cosine mode at each mark. To meet
FMP1's literal evenness of the Fourier-measure representation, use
`Gamma_w=(delta_(a_c(w))+delta_(-a_c(w)))/2` and `b=-1`. This is an
even probability measure in w with two symmetric complex-frequency
atoms, not an unequally represented single atom.
It acts on every small and large mark. For each fixed w!=0 it is smooth
in y; its derivatives are not required to be uniform as w tends to zero.

## MCL2. Exact homogeneous invariant distribution

Put

    m(y)=|y|^(-d+beta),       mu(dy)=m(y)dy.

This is a positive locally finite, infinite measure. Its Fourier
transform, with convention fhat(eta)=int exp(-i eta dot y)f(y)dy, is

    muhat(eta)=C_d(beta)|eta|^(-beta),
    C_d(alpha)=2^alpha pi^(d/2)
                         Gamma(alpha/2)/Gamma((d-alpha)/2)>0

for 0<alpha<d. This is the usual Riesz-kernel transform identity.
For the row MCL4 the exact forward Fourier generator is

    (L_q^* mu)hat(eta)
      =-|eta|^sigma muhat(eta)
       +(epsilon/2)int(1-cos(eta dot w))
             [muhat(eta+a_c(w))+muhat(eta-a_c(w))]nu(dw).

The band symbol is at the OUTPUT eta; no shifted-input symbol is used.
Scaling w by |eta| and rotating eta gives, for eta!=0,

    (L_q^* mu)hat(eta)
      =C_d(beta)|eta|^(sigma-beta)
                              [-1+epsilon R_beta(c)]=0.  (MCL5)

This is also an equality of tempered distributions, not merely a
pointwise assertion away from eta=0. Each positive shifted-power
integral is a constant times |eta|^(sigma-beta), locally integrable
at zero and integrable against a Schwartz test at infinity. Thus
the Fourier/mark interchange is absolute after pairing with the
absolute value of such a test. On the physical side, even pairing
gives the second test difference, whose small-mark bound is O(|w|^2)
on a fixed enlarged compact set. The measure mu is locally finite;
far physical senders contribute a stable integrable tail. These
bounds identify the same distributional generator from physical
duality. There is no residual delta measure at eta=0.

Consequently

    L_q^* mu=0                                          (MCL6)

in distributions. The next section verifies that the strict multiplier
epsilon used here exists. Section MCL4 converts MCL6 into an actual
finite positive-law lower bound; MCL6 alone is not called a probability
stationarity theorem.

## MCL3. The Mellin coefficient has the required positive sign

Let q_(0,c)(y,w)=1-cos(a_c(w) dot y), considered here only as an
analytic nonnegative generator. Write s=2-sigma, so 0<s<2.
Its full second jump moment is finite and equals

    int w_i w_j q_(0,c)(y,w)nu(dw)
      =c^s |y|^s M_ij(y/|y|),

where

    M_ij(e)=int z_i z_j[1-cos(e dot z/|z|^2)]nu(dz).

Polar integration gives

    M_ij(e)=c_(d,sigma) kappa_s
                         int_(S^(d-1)) theta_i theta_j
                                      |e dot theta|^s dtheta,
    kappa_s=int_0^infinity (1-cos u)u^(-1-s)du>0.

The angular beta-integral shows that its radial eigenvalue is s+1
times each tangential eigenvalue. Thus, for a constant C0>0,

    (1/2)M(e)=C0[I+s e tensor e].

Taylor's formula and dominated convergence, using the finite full
second moment, prove for each compactly supported C2 test phi

    c^(-s)L_(q_(0,c))phi(y)
      -> C0 |y|^s[Delta phi(y)+s partial_(rr)phi(y)].      (MCL7)

This convergence can also be integrated against mu. On a fixed
physical compact set the uniform bound is C|y|^s, integrable against
|y|^(-d+beta) near zero. Outside twice the support of phi, the only
incoming marks have |w| comparable to |y|, and
q_(0,c)(y,w)<=C c^2. The normalized generator there is bounded by
C c^sigma |y|^(-d-sigma), which is mu-integrable uniformly for c<=1.
Thus MCL7 holds in the adjoint distributional pairing with this mu.

Direct differentiation of the limiting matrix density gives, away
from the origin,

    div div( |y|^(2-sigma)
           [I+(2-sigma)e tensor e] |y|^(-d+beta))
      =(beta-sigma)B_beta |y|^(-d+beta-sigma),

    B_beta=(3-sigma)beta+(2-sigma)^2-d.                  (MCL8)

For example, writing f(r)=r^(2-sigma-d+beta), the radial divergence
is obtained from `(3-sigma)f'+(2-sigma)(d-1)f/r`, followed by the
ordinary radial divergence. This factors exactly as MCL8.

Here d=2 and alpha=beta-sigma belongs to (-2,0). The distribution
on the right side of MCL8 is its homogeneous derivative extension.
No sign convention for analytic continuation is needed: since

    Delta |y|^alpha=alpha^2 |y|^(alpha-2)

away from zero, its distributional Fourier transform is exactly

    F[ |y|^(-2+alpha) ]
      =-C_2(alpha+2)|eta|^(-alpha)/alpha^2.               (MCL9)

This follows by differentiating the locally integrable Riesz kernel
|y|^alpha; the resulting radial homogeneous distribution has no
additional homogeneous delta term because alpha!=0.

On the other hand, MCL2's exact Fourier computation for q_(0,c) is

    (L_(q_(0,c))^*mu)hat
      =C_2(beta)[R_beta(c)-1]|eta|^(sigma-beta).

Combine this with MCL7--9, pairing once with any test on which the
nonzero homogeneous distribution has nonzero action. The scalar
coefficient therefore has the limit

    D_beta=C0 B_beta C_2(2+beta-sigma)
                         /[(sigma-beta)C_2(beta)].       (MCL10)

Every factor is positive for the displayed parameters. In particular

    B_beta=(11/4)(1/40)+(7/4)^2-2=181/160>0.

This proves MCL3 rigorously. More generally the same sign is available
in d=2 when sigma<2-sqrt(2) and beta>0 is sufficiently small, but
only the explicit fixed values in MCL1 are needed for this construction.

## MCL4. A finite positive source retains the cusp under the actual law

Choose any m_*>beta and put

    chi(y)=(1+|y|^2)^(-m_*/2),
    Z=int chi(y)m(y)dy<infinity,
    nu0(dy)=Z^(-1)chi(y)m(y)dy.

This is a genuine finite probability density. For small r,

    nu0(B_r(0))>=c r^beta.                              (MCL11)

Using MCL6, its forward generator has the locally integrable density

    L_q^*(chi mu)(y)
      =int[chi(y-w)-chi(y)]m(y-w)q(y-w,w)nu(dw).          (MCL12)

The first difference is absolutely integrable locally in y because
sigma<1, chi is smooth with bounded relative gradient, and mu is
locally finite. The complete large tail is integrable as well.
This is a distributional product identity, with the stationary
L_q^*mu term canceled; no pointwise adjoint formula at y=0 is assumed.

Whenever the integrand's bracket is negative, |y-w|>|y|, so the
decreasing radial density m satisfies m(y-w)<=m(y). Moreover

    [chi(y)-chi(y-w)]_+
                    <=C chi(y) min(|w|,1).

The small-mark integral of |w| is finite precisely in the present
sigma<1 range. Since q<=Lambda, MCL12 implies

    L_q^*nu0 >= -K nu0                                  (MCL13)

for a finite fixed K. This argument does not discard a tail or require
an unproved upper bound for the positive part of the adjoint density.

For completeness, F:=L_q^*nu0+K nu0 is a NONNEGATIVE finite measure
of mass K. Its local measure property follows from MCL12 and MCL13.
Test with nondecreasing smooth cutoffs phi_R tending to one. Uniform
stable row bounds and evenness give ||L_q phi_R||_infinity<=C R^(-sigma),
so

    int phi_R dF=int L_q phi_R dnu0+K int phi_R dnu0 ->K.

Thus the positive part is also globally finite.

Let P_t be the actual conservative nonkinetic semigroup with row q.
Existence and uniqueness are covered by FMP's full-activity construction
applied to the velocity-only Fourier-measure row with the two symmetric
atoms `+/-a_c(w)` just specified. Equivalently its bounded characteristic Duhamel
map has strict norm epsilon<1, which also gives uniqueness of finite
probability forward equations in this particular class.

The positive finite family

    u_t=e^(-Kt)nu0+int_0^t e^(-Ks)P_(t-s)^*F ds

has mass one, starts from nu0 and solves the same forward equation:
differentiate against a compact smooth test and use
F=L_q^*nu0+K nu0. The bounded-exponential formulation gives the same
Fourier uniqueness as FMP, so u_t=P_t^*nu0. Therefore the ACTUAL law
satisfies

    P_t^*nu0 >= e^(-Kt)nu0.                             (MCL14)

This is the needed finite-law statement. It does not assert that the
infinite measure mu is itself a finite stationary law. The finite
source and its actual positive-time cusp have both been identified.

## MCL5. One full kinetic focal row in the general timewise class

Fix T>0. For 0<=t<T define

    q_kin(t,x,v,w)
      =1-epsilon cos( c [x+(T-t)v] dot w
                                      /[(T-t)|w|^2] ).   (MCL15)

At t>=T set q_kin=1. This defines a Borel full stable-comparable,
increment-even row with the SAME fixed lambda and Lambda. At each
physical time and nonzero mark it has exactly one cosine mode, with
the two symmetric complex-frequency atoms at `+/- (n_t(w),m_t(w))`,

    n_t(w)=c w/[(T-t)|w|^2],
    m_t(w)=c w/|w|^2.                                  (MCL16)

Hence FMP gives one conservative full-activity actual kinetic law,
with X'=V, from the probability initial law

    Law(X_0,V_0)=nu0 tensor delta_0.

The jump law is not truncated near t=T or near w=0; unbounded Fourier
labels are expressly allowed by FMP's pointwise finite variation
hypothesis. The value assigned at the single time T is immaterial to
the compensator but makes the coefficient defined everywhere. The
actual full kinetic law continues for t>T with the additive stable
row q_kin=1. Thus (T,0) is an interior point of this extended time-space
domain; the one-sided strips ending at T already force local failure.

For t<T put Y_t=X_t+(T-t)V_t. Integration by parts gives

    dY_t=(T-t)dV_t.

After changing the physical increment to u=(T-t)w, its row is exactly
q(Y_t,u) from MCL4 and its deterministic clock rate is (T-t)^sigma.
Thus, with

    a(t)=int_0^t (T-s)^sigma ds,

the projected law is P_(a(t))^*nu0. This identification uses the
nonkinetic uniqueness just specified, not a frozen conditional row.
It retains the actual common physical path. At the endpoint,

    Y_T=X_T,
    Law(X_T)>=exp[-K T^(1+sigma)/(1+sigma)]nu0.            (MCL17)

One can pass the lower domination to T against bounded continuous
nonnegative tests. The actual V has a finite càdlàg path on the compact
time interval and X is continuous, so (T-t)V_t tends to zero.

This row belongs to the general timewise FMP class. It is not the fixed
outgoing form `n_j x+(zeta_j-t n_j)v` with fixed n_j,zeta_j. Indeed
MCL16's n_t varies. If one fixes outgoing labels instead, the Mellin
parameter of the projected row becomes c(T-t); compensating it to
keep MCL14 stationary would drive epsilon to one and lose the fixed
lower stable reserve. No such compensation is used here.

## MCL6. A genuine space-time spatial L2 obstruction

The physical kinetic velocity has stable upper activity Lambda,
increment evenness and zero symmetric-truncation drift. From V_0=0,
the standard small-/large-jump maximal estimate gives

    P(sup_(0<=s<=T)|V_s|>R)<=min(1,C T R^(-sigma)).

Integrating its tail yields

    E sup_(0<=s<=T)|V_s|^p <=C_(T,p)<infinity,
    0<p<sigma,                                         (MCL18)

uniformly in the actual state response of MCL15. No velocity density
or conditional receiver estimate is used. Since X'=V,

    P(|X_T-X_t|>r)<=C [(T-t)/r]^p.                       (MCL19)

By MCL11 and MCL17, P(|X_T|<=r)>=c r^beta for small r. Choose a
fixed sufficiently small c1>0 and set

    delta_r=c1 r^(1+beta/p).

Then MCL19 is at most half the preceding lower mass whenever
T-delta_r<=t<=T. Consequently

    P(|X_t|<=2r)>=c2 r^beta
                  throughout [T-delta_r,T].             (MCL20)

Let Pi(dt,dx)=dt Law(X_t)(dx) be the actual spatial occupation measure.
If it had an L2 density on any neighborhood `(T-h,T) times B_R(0)`,
Cauchy--Schwarz on the smaller cylinder would imply

    ||dPi/(dt dx)||_2^2
      >= Pi([T-delta_r,T] times B_(2r))^2
                                      /[delta_r |B_(2r)|]
      >=c delta_r r^(2beta-d)
      =c r^(1+beta/p+2beta-d).

The exponent is -3/4 by MCL1, so the last expression diverges as
r tends to zero. This is impossible. Thus

    Pi is not locally L2 near (T,0).                    (MCL21)

The estimate uses a positive interval of physical time whose length
is explicitly retained; a bad terminal marginal alone would not prove
MCL21. By real Fourier Plancherel, MCL21 also excludes a finite mixed
time/full-spatial-frequency L2 column bound on such a strip for this
row and this finite initial law. In the extension past T just specified,
every two-sided neighborhood of (T,0) contains these one-sided cylinders.

## MCL7. What this does and does not decide

The construction is a concrete obstruction to extending the existing
small-contrast FULL L2 spatial column theorem to EVERY strict reserve
throughout FMP's general timewise Fourier-measure class, when arbitrary
finite initial phase laws are permitted. At each mark the coefficient
has only one cosine mode. The fixed Fourier-activity to baseline ratio
epsilon is close to one (the ellipticity ratio lambda/Lambda is close
to zero); there is no contradiction with the proved structural
small-contrast column theorem or with the all-contrast single-mode
decay theorem.

It does not establish any of the following:

- failure of a column estimate for fixed outgoing Fourier labels;
- failure from the genuine bounded smooth native product receiver;
- failure of absolute continuity, of an L^(1+epsilon) occupation
  estimate for some smaller exponent, or of colored overlap;
- a bounded classical solution violating the authoritative Hölder
  conclusion, let alone a fixed-tuple all-exponent countersequence.

The initial law is finite and positive and even factorizes as
nu0 tensor delta_0, but its receiving velocity is atomic. That fact is
not relabeled as a genuine natural product birth. The later cusp is
an actual-law consequence, while the exact original PDE target remains
unresolved. This example suggests that a general all-contrast program
should allow a spatial integrability exponent depending on contrast,
rather than insist on L2 in this larger timewise class.

## Exact inherited interfaces and provenance

- FMP, `research/2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, and its root audit
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`: full-activity actual law,
  one-time characteristic uniqueness and the general timewise measure
  class. The present note uses precisely that class, not arbitrary rows.
- RFC/CFR supply the already checked small-contrast L2 column result;
  FMP14/WPI/PTF supply the broader all-contrast single-mode result.
  Their conclusions are not contradicted or re-proved here.
- Existing SRS and the current ECP/CPS/AGH investigations already warn
  that broader actual scalar rows can have singular or non-L2 spatial
  behavior. They are not used to establish MCL14 or MCL21. No claim
  of exhaustive novelty against all historical obstruction notes is
made; the specific single-cosine-per-mark Mellin mechanism is derived here.

The next proof obligation is an independent reconstruction of MCL3,
the finite subinvariant source in MCL4, and the actual mixed-time
focal argument. Until that audit, this remains a candidate theorem.
