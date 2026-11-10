# Literal normal mismatches have a compulsory native curvature and transport cost

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **NMC**, version 2.
Status: auxiliary cost theorem and conditional bridge; independent audit
requested. No singular-occupation exclusion or target resolution is claimed.

This note tests the proposed use of WNC/WJD at the literal BTT birth
normal. It uses the actual full stable floor to obtain a divergent
small-velocity-scale cost, rather than only a finite-reset countertest.
The result explains exactly what a native approximation of that normal
would have to pay. The existing estimates for the native classical
solution do not yet provide such an approximation.

The local executor is unavailable. This argument is preserved directly
as an immutable GitHub blob; no local file write, numerical test or
runtime recovery is asserted here.

Version record: exact version 1 is preserved as
versions/native_normal_mismatch_cusp_curvature_and_literal_birth_cost_v1.md,
Git blob 9d9bccbba98e922c05f21c6d2860f2916e4b6ea0. Version 2 makes the
predictable-row occupation convention explicit; the inequalities and
limit order are unchanged.

## 1. Fixed actual law and the measurable normal premise

First work with one conservative actual kinetic law on a finite
physical horizon (0,T), with

    dX_t=V_t dt,

a predictable increment-even velocity row q satisfying the original
bounds lambda<=q<=Lambda relative to

    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,

and zero symmetric-truncation drift. Write

    M(dt,dx,dv)=m(dt,dx)rho_(t,x)(dv)

for its time occupation. If q is a predictable history-dependent row,
every generator pairing below first means the expectation of the actual
path/row integrand. Equivalently, in a pairing against M one may use
the conditional barycenter qbar(t,x,v,w) of that row given the ordinary
phase; conditional averaging preserves the stable bounds and increment
evenness. No Markov property of the projected process is inferred.
For a different weighted occupation its own conditional row must be
used, or the joint path/row record must be retained throughout. The
ordinary barycenter is not silently transplanted to that new prior.
This theorem concerns one fixed law. It does
not interchange a varying-law native prelimit with a Borel normal.

Suppose E is a Borel spacetime set contained in a compact interior
time-space box, and a Borel unit vector

    n(z)=(a(z),b(z)) in R^(d+1),       z=(t,x),

satisfies

    a(z)+b(z).v=0             M-almost everywhere over E.       (NMC1)

RMG/BTT supply this premise on the singular projected occupation under
their checked normal-matrix assumptions. The calculation below takes
NMC1 as input; it does not restrict a normal current to E or
differentiate n.

If m(E)>0, choose a finite R>=1 for which

    m_R:=M{z in E, |v|<=R}>0.                                (NMC2)

On that set the unit normalization and NMC1 give

    |b(z)| >= (1+R^2)^(-1/2).                                (NMC3)

Let chi_R be a nonnegative smooth velocity cutoff, equal to one on
B_(R+1) and zero outside B_(R+2).

## 2. A normal cusp on the ordinary null set

Fix an exponent 0<p<sigma and 0<epsilon<=1. Define the bounded Borel
phase function

    F_epsilon(z,v)
      =1_E(z) chi_R(v)
          [(epsilon^2+|a(z)+b(z).v|^2)^(p/2)-epsilon^p].       (NMC4)

For each fixed z this is smooth in velocity. It is nonnegative, and
NMC1 gives

    F_epsilon=0,       grad_v F_epsilon=0,       M-a.e.       (NMC5)

In particular its ordinary occupation integral is zero. Its literal
receiving values at the same z are not zero in general.

At an ordinary phase in E with |v|<=R, choose marks w in the cone and
annulus

    |(b/|b|).(w/|w|)|>=1/2,
    2 epsilon/|b| <= |w| <= 4 epsilon/|b|.

For epsilon<=c_R these marks have |w|<=1 and v+w is in B_(R+1).
The normal residual at the receiver is b.w, of absolute value at
least epsilon. Therefore

    F_epsilon(z,v+w)
      >=(2^(p/2)-1) epsilon^p.

The stable mass of this cone-annulus is

    c_(d,sigma) |b|^sigma epsilon^(-sigma).

At the ordinary minimum NMC5 the full generator is an absolutely
convergent nonnegative integral. The actual lower row consequently
gives

    L_q F_epsilon(z,v)
       >=c_(d,sigma,p,lambda,R) epsilon^(p-sigma)
                       1_E(z)1_(|v|<=R),                    (NMC6)

M-almost everywhere. It is nonnegative at every other ordinary
phase, because the function and its velocity gradient vanish there
and all receiving values are nonnegative.

The corresponding absolute velocity curvature is

    A_F(z,v)=int |F(z,v+w)+F(z,v-w)-2F(z,v)| nu(dw).

At the ordinary minimum,

    A_(F_epsilon)
       =2 int F_epsilon(z,v+w)nu(dw).

Hence

    int A_(F_epsilon)dM
           >=c_(d,sigma,p,R) m_R epsilon^(p-sigma).           (NMC7)

The right side diverges as epsilon decreases to zero. This is the
specific additional cost forced by the infinite stable small-mark
floor. A finite reset generator alone does not yield this divergence.

No velocity moment is needed here. The test has compact velocity
support, and its value and first two velocity derivatives have finite
global bounds for each fixed epsilon.

## 3. Legal smooth spatial approximations and the exact transport sign

The formal Borel function in NMC4 cannot be inserted directly into
the kinetic transport derivative. We now construct a legal approximation
and keep the limits in an explicit order.

Put

    B(z)=1_E(z) n(z) tensor n(z).

Choose smooth compactly supported symmetric matrix fields B_k(z),
all supported in one slightly larger interior time-space box, such that

    0<=B_k<=Id,
    B_k -> B             m-almost everywhere and in L1(m).    (NMC8)

Such a sequence exists for a finite Radon measure m: first use Lusin
approximation and continuous coordinate extensions, project continuously
onto the closed convex set of positive semidefinite contractions, and
then mollify the continuous extensions. The convex constraint survives
mollification. A fixed cutoff equal to one on the original compact box
preserves positivity and the norm bound. A subsequence gives the
pointwise m-almost-everywhere convergence. This is approximation relative
to m, not Lebesgue convolution of a Borel function supported on a null
set.

For each fixed epsilon set

    F_(epsilon,k)(z,v)
       =chi_R(v)
          [(epsilon^2+(1,v)^T B_k(z)(1,v))^(p/2)
                                             -epsilon^p].   (NMC9)

These are nonnegative smooth classical tests with compact phase/time
support. For fixed epsilon their velocity C2 norms are bounded
independently of k. Their time/space derivative norms need not be
bounded independently of k.

At m-almost every z, NMC8 gives convergence in velocity C2 on compact
sets, including the fixed cutoff. Consequently

    F_(epsilon,k) -> F_epsilon              M-a.e.,
    L_q F_(epsilon,k) -> L_q F_epsilon      M-a.e.,
    A_(F_(epsilon,k)) -> A_(F_epsilon)      M-a.e.             (NMC10)

All three convergences pass under M for fixed epsilon. For the
generators and curvature, Taylor's second-order bound on small marks
and boundedness on the whole large-mark tail give an integrable
majorant C_(epsilon,R,p). No coefficient derivative is used, and q is
the same actual row for every k.

Let Tkin=partial_t+v.grad_x. The actual weak generator identity,
with the tests compactly supported in time, is

    int (Tkin F_(epsilon,k)+L_q F_(epsilon,k))dM=0.           (NMC11)

There is no discarded initial or terminal face. The same assertion on
a stopped native box requires support strictly inside that box; then
the actual exiting receiving value of the test is zero, rather than
replaced by a fictitious cemetery value.

Taking k to infinity at fixed epsilon gives the exact sign

    lim_k int Tkin F_(epsilon,k)dM
        =-int L_q F_epsilon dM
        <=-c m_R epsilon^(p-sigma).                          (NMC12)

In particular

    liminf_k int |Tkin F_(epsilon,k)|dM
          >=c m_R epsilon^(p-sigma),                         (NMC13)

and NMC7 gives the same lower order for the limiting absolute
curvature work.

This is a quantitative failure of a proposed zero-work trace
approximation: F_(epsilon,k) tends to zero in ordinary L1(M), while
its transport work must compensate a strictly positive full stable
velocity production. One cannot infer a zero transport derivative
from that L1 convergence. The assertion is about these explicit legal
approximants, not an unproved differentiation of the Borel field.

## 4. The literal reset birth adds its own positive term

Now use the exact natural GSR law, with its genuine constant reset
rate a_*>0 and fixed full-support receiver eta. The same statements
NMC1--5 are read for that law's own occupation M. On each fixed
velocity ball, its small-mark row has a positive stable floor, and
the full natural transformed row has the small-odd and full-tail
bounds checked in DOP. Therefore NMC6--13 hold with changed fixed
constants and L_q replaced by the actual transformed velocity
generator L_g. At an ordinary minimum NMC5 the generator is still
the nonnegative receiving integral, even though the transformed row
is not increment-even.

Let nu_h be the actual seeded recent population from SRC, with its
actual complete descendants and seed, for one fixed 0<h<=1. Its phase
equation is

    (partial_t-A_g^*)nu_h=(Gamma-nu_h)/h,
    Gamma(dt,dx,dv)=m(dt,dx)eta(v)dv,                         (NMC14)

where A_g denotes the actual physical kinetic generator and the original
birth coordinates are retained. For a common deterministic state row,
NMC14 is the usual phase forward equation. For a history-dependent row,
NMC14 and all subsequent generator pairings are read on the weighted
joint path/row occupation. Projection to phase uses that occupation's
own conditional barycenter, which may depend on h. The constant reset
compensator still gives exactly Gamma=m eta; the argument never replaces
that weighted row by the ordinary M-barycenter. The seed gives

    nu_h >= exp(-T/h) M,

and nu_h is absolutely continuous with respect to M. No free-flight
substitution or exclusion of later jumps is made.

The positive constant

    j_(R,p,eta)
      :=min_(|(a,b)|=1) int chi_R(v)|a+b.v|^p eta(v)dv

is strictly positive. Indeed the integral is continuous on the unit
sphere, and a nonzero affine function cannot vanish on the open
velocity ball where chi_R eta is positive. Since p<sigma<2,

    0 <= |ell|^p-
        [(epsilon^2+ell^2)^(p/2)-epsilon^p] <= epsilon^p.

It follows, for sufficiently small epsilon, that

    int F_epsilon dGamma
           >=(j_(R,p,eta)/2) m(E).                           (NMC15)

This is the literal receiving value of the ordinary spatial normal.
It is not a canonical future representative assigned to make the
value zero.

The weak equation NMC14, with the same smooth tests, gives

    int (Tkin+L_g)F_(epsilon,k)dnu_h
       =h^(-1)int F_(epsilon,k)d(nu_h-Gamma).                 (NMC16)

For each fixed h and epsilon, NMC8 gives dominated convergence under
nu_h and Gamma. The full natural generator has a uniform
C_(epsilon,R,p) bound in k by its fixed small-odd/tail estimates.
Since F_epsilon=0 nu_h-almost everywhere, the exact limit is

    -lim_k int Tkin F_(epsilon,k)dnu_h
       =int L_g F_epsilon dnu_h
                       +h^(-1)int F_epsilon dGamma.          (NMC17)

Both right-hand terms are nonnegative. More explicitly,

    liminf_k int |Tkin F_(epsilon,k)|dnu_h
       >=c epsilon^(p-sigma)
                   nu_h{z in E,|v|<=R}
          +(j_(R,p,eta)/(2h)) m(E).                          (NMC18)

The first term diverges at fixed h when m_R>0, because of the seed
lower bound. The second is the already nonzero literal birth-normal
cost, with its exact reciprocal-age factor. No weak short-age
convergence has been used to obtain either term.

## 5. Exact bridge to the native weighted-work program

WNC/WJD prove strong bounds for the actual native classical field
f_j and its original/raw variants, on specified actual weighted laws.
NMC establishes a new criterion for using such work at the normal:

A proposed approximation of the normal mismatch by those native
fields or by operations on them must control the work of the
specific tests NMC9. If, on one fixed law with m_R>0, such a bridge
gave a bound

    limsup_k int [|Tkin F_(epsilon,k)|
                       +A_(F_(epsilon,k))]dM
                          =o(epsilon^(p-sigma))

along epsilon tending to zero, it would contradict NMC7 and NMC13.
A uniform finite bound would in particular suffice, since
epsilon^(p-sigma) diverges.

For the exact natural recent population, the analogous bridge must
also account for the literal source contribution in NMC18. It may
not change the receiving version of F or substitute the native
binary label for the independently chosen normal.

There is currently no proved estimate of this kind. A scalar native
bit estimator does not approximate the measurable matrix B merely
because both are spatial on an ordinary conditional velocity graph.
Multiplying or composing with B would introduce precisely the
unpaid spatial derivatives displayed by NMC12/NMC17. The small
native work of f_j cannot be applied to an unrelated bounded Borel
test by a generic approximation argument.

This criterion is therefore a concrete full-stable cost test for
the missing bridge, not a claim that singular occupation has been
excluded. It also does not claim that NMC1 is realized by an example
in the unrestricted native class.

## 6. Prior interfaces checked and what is new here

The following exact supporting records were read for this test:

- RMG, constant_reset_normal_moment_and_occupation_domination_gate.md,
  5188621b5668cbe3586ba082c7e684e6802cf3b1, and its written audit
  d33e79ca137d9a84df8e8b3eb84671bc9a3f9595: normal-matrix premise.
- BTT, source_birth_singular_bundle_trace_gate.md,
  a14dde8be25243e21720d33031bb01bb6acaf925: literal normal mismatch
  versus positive-age descendants.
- SRC, seeded_constant_reset_physical_refit_and_source_cancellation.md,
  0902b10295b966c4f4f785e91f00b5370c97144e: actual seeded phase equation.
- WNC, weighted_native_curvature_for_capped_seeded_source.md,
  98ac52f400b5d354e44c762121dfd24f18c3ab16, and WJD,
  weighted_changed_field_jump_clock_and_hellinger_drift.md,
  51c272e42efe6c50a3b28de6b241386ef7e26050; matching joint audit
  da1693c1c4657ab6ebeb0c449c0ebe44482b1320.
- GSR, natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4; DOP,
  natural_doob_odd_and_tail_scalar_current_payment.md,
  998d6c31f1610640cf7a01d08b6c8466d52ad052.
- SVT, research/2026-11-09-signed-current/notes/
  soft_velocity_birth_tag_and_singular_base_trace_gate.md,
  6ea4be1f32e9e44e68af078b5d2c49362b33d836: a smooth velocity tag has
  linear-age own-cohort error, but its spatial-at-birth trace SVT5
  remains separate.
- RSE, research/2026-10-30-window/
  scalar_recent_source_entropy_concentration.md: recent base entropy
  must diverge on a positive hyperplane component; it supplies no
  quantitative rate or uniform entropy bound.
- CDO, research/2026-10-28-continuation/
  source_curve_diffuse_occupation_entropy.md,
  439209e294ce370fee26fb223ebd950653583ec0: full native occupation
  annihilates sigma-finite H1 carriers; this does not cover arbitrary
  spacetime null carriers.

NMC does not reprove those statements or promote their missing
premises. Its added calculation is the explicit
epsilon^(p-sigma) native curvature/transport cost for smooth
approximations of the normal cusp, together with the exact signed
literal source term NMC17. The next executable task is to find a
native construction controlling these normal approximants, or to
continue the same-prior copied-current route without claiming that
WJD already supplies this normal-field bridge.
