# Rounded Mellin modes defeat a uniform L2 column bound from a fixed smooth product source

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **RPF26**, version 1.
Status: complete candidate; independent audit required.

MCL26 gives one actual mixed-time L2 obstruction with atomic initial
velocity. Here a periodic positive frequency chain removes that initial
velocity restriction for the UNIFORM column question. The result is a
family of rows, all with one fixed strict stable interval and the same
fixed smooth product initial law, whose global spatial occupation L2
norms are unbounded on a fixed buffered time interval.

The rows belong to FMP's GENERAL TIMEWISE Fourier-measure class, with
one cosine per physical mark. They do not have fixed outgoing labels.
No failure of absolute continuity, no one-row smooth-source singularity,
and no counterexample to the original Hölder problem is claimed.

## RPF1. Fixed parameters and three Mellin powers

Use MCL26's normalized stable measure in dimension d=2 and fix

    sigma=1/4,  p=1/8,
    beta_-=1/80,  beta_*=1/40,  beta_+=1/32.

Let c>0 be the fixed sufficiently small value in MCL3, so
`R_(beta_*)(c)>1`, and set

    epsilon=1/R_(beta_*)(c) in (0,1),
    lambda=1-epsilon,  Lambda=1+epsilon.

These parameters remain fixed throughout the family below. In
particular no ellipticity endpoint is allowed to vary with N.

For a fixed unit vector e, the measure

    (1-cos(e dot w))nu(dw)

has total mass one. Therefore

    R_b(c)=int |e+c w/|w|^2|^(-b)
                              (1-cos(e dot w))nu(dw)

is log-convex in b on 0<=b<d and R_0(c)=1. Hölder gives

    epsilon R_(beta_-)(c)<1,
    epsilon R_(beta_+)(c)>1.                             (RPF1)

More explicitly the first factor is at most
`R_(beta_*)^(-1/2)`, and the second is at least
`R_(beta_*)^(1/4)`. These strict inequalities require no unproved
monotonicity of the Mellin coefficient.

## RPF2. One periodic full row and its positive frequency chain

For z in R^d, let round(z) be componentwise nearest-integer rounding,
with the tie convention `round(-z)=-round(z)`. Thus its error has
norm at most sqrt(d)/2. Define

    j(w)=round(c w/|w|^2),     w!=0,
    q_per(y,w)=1-epsilon cos(j(w) dot y).                 (RPF2)

This is a full stable row, periodic in y with period 2pi in each
coordinate. It is increment-even. Its complex Fourier-measure
representation is the even probability measure
`(delta_(j(w))+delta_(-j(w)))/2`, with b=-1. In particular it meets
FMP's literal representation hypotheses, including at marks for which
j(w)=0. Such marks simply have coefficient 1-epsilon; no tail is removed.

Start the actual nonkinetic law modulo 2pi from Haar probability.
It is the velocity marginal of FMP's full-activity velocity-only row,
projected onto the torus. Its integer characteristic coefficients
Phi_t(n), n in Z^d, satisfy

    Phi_0(n)=1_(n=0),  Phi_t(0)=1,

    partial_t Phi_t(n)
      =-|n|^sigma Phi_t(n)
       +(epsilon/2)int(1-cos(n dot w))
                    [Phi_t(n+j(w))+Phi_t(n-j(w))]nu(dw). (RPF3)

This is the actual forward-law orientation. The multiplier is at
the OUTPUT n. Its positive Duhamel series identifies Phi_t with
the following auxiliary killed frequency chain.

At a nonzero n, wait an exponential time of rate |n|^sigma. Draw w
with probability measure `(1-cos(n dot w))nu(dw)/|n|^sigma` and a
fair sign. With probability epsilon move to n+/-j(w); otherwise
go to the cemetery. Zero is absorbing and has no killing. The
number of nonzero-state transitions before killing is bounded by a
geometric tail. Consequently the chain cannot undergo infinitely
many accepted transitions before its killing; this construction
does not assume uniformly bounded holding rates.

If H is the first hitting time of zero and D is the cemetery time,
the exact representation is

    Phi_t(n)=P_n(H<=t, H<D).                             (RPF4)

It can equivalently be checked term by term in FMP's absolutely
convergent bounded-characteristic series. Thus these coefficients
are real, nonnegative, and nondecreasing in t. This auxiliary
frequency chain is not identified with a physical native trajectory.

Define

    F(n)=P_n(H<D)=lim_(t->infinity)Phi_t(n),
    G(n)=E_n[exp(-H)1_(H<D)]
        =int_0^infinity exp(-t)Phi_t(n)dt.                (RPF5)

Both are bounded by one and equal one at zero. For n!=0 they solve

    F=T_0 F,     G=T_1 G,

    (T_s f)(n)=epsilon/[2(|n|^sigma+s)]
        int(1-cos(n dot w))[f(n+j(w))+f(n-j(w))]nu(dw).   (RPF6)

Each row mass is at most epsilon<1. For every fixed n!=0, a set of
positive mark measure has j(w)=+/-n and 1-cos(n dot w)>0. Hence
G(n)>0: a single accepted jump can hit zero before the extra
exponential clock. This positivity also holds on every finite set
of lattice frequencies.

## RPF3. Uniform rounded-label asymptotics

Put f_b(n)=(1+|n|)^(-b), where 0<b<d. Then for every fixed s>=0,

    (T_s f_b)(n)/f_b(n) -> epsilon R_b(c)
                as |n|->infinity, uniformly in direction. (RPF7)

Here are the singularity details needed for that assertion. Write
N=|n|, e=n/N and change w=z/N. The rounding error gives

    j(z/N)/N = c z/|z|^2+E_N(z)/N,
    |E_N(z)|<=sqrt(d)/2.

Away from z=0, infinity, and the two cancellation points +/-c e,
the rescaled integrand converges uniformly. Near z=0, the ratio
f_b(n+/-j(z/N))/f_b(n) is bounded by C|z|^b, while the cosine
factor is at most |z|^2. The stable radial integral is therefore
uniformly integrable. At infinity that ratio is bounded uniformly,
and the stable tail is integrable.

Near a cancellation point, the inversion map z -> c z/|z|^2 is
a smooth diffeomorphism with uniformly bounded local Jacobians as
e ranges over the unit sphere. In its local coordinate u, the
remaining ratio is bounded by

    C |u|^(-b),                 |u|>C1/N,
    C N^b,                     |u|<=C1/N.

Its integral over |u|<delta is at most C delta^(d-b), uniformly
in N (the very small N delta case satisfies the same bound directly).
The other factors are smooth and bounded on that neighborhood.
This proves uniform integrability across the rounding cells and
the cancellation singularity. Removing these small neighborhoods,
then passing to the limit, proves RPF7. The harmless denominator
factor |n|^sigma/(|n|^sigma+s) tends to one.

No matching between a prescribed lattice frequency and a mark band
is assumed. The rounded-label geometry itself supplies this limit.

## RPF4. Power barriers for the stationary and exponentially timed columns

By RPF1 and RPF7, outside one fixed finite frequency ball,

    T_0 f_(beta_-) <= f_(beta_-),
    T_1 f_(beta_+) >= f_(beta_+).

Choose C sufficiently large and c0>0 sufficiently small to cover
the finite ball, using F<=1 and the strict positivity of G there.
The bounded maximum principle for RPF6 gives

    F(n)<=C(1+|n|)^(-beta_-),
    G(n)>=c0(1+|n|)^(-beta_+),    n in Z^d.               (RPF8)

For clarity, if the first inequality failed, the positive supremum
of F-C f_(beta_-) would be attained or approximated outside the
finite ball, where it is at most T_0 applied to itself and hence
at most epsilon times its positive supremum. This is impossible.
The lower comparison uses the same argument for
c0 f_(beta_+)-G and T_1. The boundary value at zero is included in
the finite ball; no statement at n=0 is obtained by dividing by its
vanishing stable clock.

Since Phi_t is nondecreasing and at most F,

    G(n)<=Phi_T(n)+exp(-T)F(n).

Set

    T_N=max(1,log(2C/c0)
                   +(beta_+-beta_-)log(1+N)),  N>=2.

Then for every t>=T_N and |n|<=N,

    Phi_t(n)>= (c0/2)(1+|n|)^(-beta_+).                 (RPF9)

The relevant time grows only as log N. This argument uses both
actual-time monotonicity and the full frequency-column bounds;
it does not replace a Laplace-time lower bound by a deterministic
time lower bound without paying its tail.

## RPF5. One fixed smooth product initial law

Let U be uniform on [-pi,pi]^d, and let Z be an independent variable
with a fixed nonnegative compactly supported smooth probability
density. Take X_0=U+Z. Its density f_X is smooth, compactly supported,
bounded and independent of N. Its periodization modulo 2pi is Haar.
Consequently, for EVERY positive integer M, M X_0 modulo 2pi is
Haar as well.

Let V_0 be independent of X_0 with ONE fixed smooth probability
density eta and finite p-th moment. Eta can be the fixed Student
receiver r or eta_g used in the native product-source construction;
both have the required p=1/8 moment in this dimension and order.
No concentration of the receiver with N is used. The initial
phase law

    f_X(x)dx tensor eta(v)dv                             (RPF10)

is the same for the entire family. It has the literal independent
product shape. This does not assert that the family arises from
an original classical near-bit countersequence or a conditioned
native source cohort; those extra native premises are not supplied.

Choose the positive integer

    M_N=ceil([(1+sigma)T_N]^(1/sigma)).

For 0<=t<1 define the actual kinetic row

    q_N(t,x,v,w)
      =1-epsilon cos( M_N j(M_N(1-t)w)
                                   dot [x+(1-t)v] ).    (RPF11)

For t>=1 put q_N=1. Every N has the SAME fixed lambda and Lambda.
At a fixed physical mark and time the Fourier frequencies are

    n_(N,t,w)=M_N j(M_N(1-t)w),
    m_(N,t,w)=(1-t)n_(N,t,w).

Their symmetric two-atom measure is even in w and has total mass
one; b=-1. Thus FMP gives the actual full-activity conservative
kinetic law. Every small and large physical mark is retained.
The labels depend on t, so this is again the GENERAL timewise
class rather than the fixed outgoing-label subclass.

The projected phase

    Y_t=M_N[X_t+(1-t)V_t] modulo 2pi

has exactly row q_per and operational clock

    a_N(t)=M_N^sigma int_0^t(1-s)^sigma ds.

The initial Y_0 is Haar even conditional on V_0, by the preceding
property of X_0. At t=1, Y_1=M_N X_1 modulo 2pi and

    a_N(1)=M_N^sigma/(1+sigma)>=T_N.

The actual nonkinetic identification therefore gives, for |n|<=N,

    E exp(-i M_N n dot X_1)
        =Phi_(a_N(1))(n)
        >=(c0/2)(1+|n|)^(-beta_+).                      (RPF12)

This endpoint identity has a smooth independent velocity receiver.
It is obtained from the actual projected dynamics, not from an
assumed preservation of a product after time zero.

## RPF6. Retain a physical time window and control real-space tails

The stable upper row bound and the fixed initial p-th moment give

    E sup_(0<=t<=1)|V_t|^p<=C,
    E sup_(0<=t<=1)|X_t|^p<=C,                           (RPF13)

uniformly in N. The first is the standard even-row stable maximal
estimate integrated at p<sigma; the second uses X'=V and the
fixed compact initial spatial law. Hence

    |E exp(-ik dot X_t)-E exp(-ik dot X_1)|
                       <=C [|k|(1-t)]^p.               (RPF14)

Choose a fixed sufficiently small c1>0 and put

    delta_N=c1 M_N^(-1)N^(-1-beta_+/p).

For every t in [1-delta_N,1] and every lattice frequency satisfying
N/2<=|n|<=N, RPF12--14 imply

    Re E exp(-i M_N n dot X_t)>=c2 N^(-beta_+).           (RPF15)

There are at least c N^d such integer frequencies. The common time
window is paid explicitly; terminal focusing alone is not the claim.

To obtain a statement on R^d rather than silently infer one from
torus Plancherel, choose

    R_N=C1 N^(beta_+/p)

with C1 sufficiently large. RPF13 makes the mass outside B_(R_N)
at most `(c2/2)N^(-beta_+)`, uniformly in t,N. Let

    sigma_(N,t)=1_(B_(R_N)) Law(X_t).

Then RPF15 still holds with c2/2 for its Fourier transform at
M_N n. Suppose the real spatial occupation has an L2 density
f_N(t,x); otherwise its L2 norm is already infinite. For almost
every t, periodize `1_(B_(R_N)) f_N(t,.)` modulo 2pi. At each
torus point this sum has at most C(1+R_N)^d terms, so Cauchy--Schwarz
and then Parseval give

    sum_(k in Z^d) |sigmahat_(N,t)(k)|^2
      <=C(1+R_N)^d ||f_N(t,.)||_(L2(R^d))^2.             (RPF16)

The frequencies M_N n in RPF15 form a subset of this integer lattice
because M_N is an integer. Thus RPF16 implies

    ||f_N(t,.)||_2^2
       >=c N^(d-2beta_+-d beta_+/p),
                         1-delta_N<=t<=1.                (RPF17)

Integrating on this actual interval yields

    ||f_N||_(L2([1/2,1] times R^d))^2
      >=c M_N^(-1)
               N^(d-1-2beta_+-(d+1)beta_+/p)
      >=c N^(3/16)/(log(eN))^4 ->infinity.               (RPF18)

The last exponent uses d=2, p=1/8, beta_+=1/32 exactly. Constants
are fixed once MCL's c and the fixed product source are fixed.
The tail/periodization penalty is included in the exponent; it is
not dropped through an unsupported equivalence of real and torus L2.

## RPF7. Exact consequence and limitations

There is no structural uniform global L2 spatial occupation bound
on [1/2,1] for ALL rows in FMP's general timewise class at every
strict contrast reserve, even from one fixed smooth product phase
law with a fixed full smooth Student receiver. A proposed common
column estimate of that strength is therefore too strong in this
class. This is a uniform-family obstruction; it need not be a
single row whose smooth-source occupation fails to belong to L2.

The following remain unproved and are not consequences of RPF18:

- an obstruction for fixed outgoing Fourier labels;
- a uniform LOCAL L2 obstruction on one fixed bounded spatial box;
- singularity or lack of an L^(1+delta) density;
- failure of common colored overlap under the actual native laws;
- any original bounded classical Hölder counterexample.

The construction is compatible with the proved small-contrast L2
theorem and all-contrast single-mode decay. Its activity ratio epsilon
is fixed close to one. It also remains compatible with TPD's positive
terminal concentration powers: those structural powers may be much
smaller than the fixed Mellin powers chosen here.

## Source bindings and next check

- MCL26 version 2, `fourier_mellin_cusp_and_timewise_spatial_column_limit.md`,
  blob `e2b3767e4c4cfec3710b5739866cab8428ebab0c`: only its Mellin integral,
  small-c positive sign and strict choice of epsilon are used here.
  The infinite-measure localization from MCL4 is not a premise for
  this periodic actual-law proof.
- FMP, blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, and audit
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`: actual full timewise
  Fourier-measure construction and bounded characteristic uniqueness.
- The positive pre-shift-symbol frequency orientation is reconstructed
  in RPF3; no inherited field/adjoint transposition is silently changed.

The next executable action is an independent audit of rounded-label
uniform integrability, both discrete comparison directions, the
deterministic-time extraction and the real-space tail/periodization
inequality. Until then RPF26 is a candidate result.
