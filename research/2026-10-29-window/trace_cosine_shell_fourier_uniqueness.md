# The infinite cosine-shell cascade has a unique actual law

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new extension, author checked; independent reconstruction requested.
Dependency: `trace_odd_shell_dense_focal_actual_law.md` (ODF), frozen
`26f0baa47e3f371b0808a1996816069b6e59013d`.

This strengthens ODF's common-kernel realization: its infinite martingale
problem is well posed. The proof is a contraction on characteristic
functions, not a density estimate. It gives no uniform Holder or total-
variation modulus for arbitrary bounded backward data.

## CFU1. The coefficient class and precise assertion

Keep ODF's d=1, raw symmetric stable measure nu, disjoint shells E_j,
frequencies n_j, and bounded-in-time Borel phases m_j(t). Let

    k(t,x,v,w)=a_0+
       epsilon sum_(j>=1) cos(n_j x+m_j(t)v)1_(E_j)(w),
    0<epsilon<a_0,                                         (CFU1.1)

with the same uniformly elliptic bounds as ODF. The n_j need not be odd
for uniqueness; oddness is used only for the positive dual description
in CFU4 and for ODF's endpoint sign argument. The shell geometry and
phase data in ODF guarantee existence by its compactness construction
from every deterministic initial phase point and every deterministic
starting time. Its small-jump generator tail convergence is retained.

For that explicit coefficient there is exactly one conservative kinetic
martingale-problem law from each deterministic time and initial point,
and from each initial probability. Its deterministic-time transition
family is Markov and Borel in the starting point. In fact the path law
depends weakly continuously on the initial point on each fixed finite
horizon. All statements retain the literal real position, not only its
periodic projection.

## CFU2. An exact free backward plane-wave identity

Write c_sigma as in ODF, and

    ell_j(eta)=integral_(E_j)(1-cos(eta w))nu(dw)>=0.

Disjointness immediately gives

    sum_j ell_j(eta)<=c_sigma |eta|^sigma.                  (CFU2.1)

Fix a terminal (t,xi,eta), with xi,eta now arbitrary REAL frequencies,
and write, for s<=t,

    eta_s=eta+(t-s)xi,
    D(s,t)=exp[-a_0 c_sigma integral_s^t |eta_r|^sigma dr].

The bounded smooth test

    F(s,x,v)=D(s,t) exp[-i(xi x+eta_s v)]

satisfies (partial_s+v partial_x+a_0 L_0)F=0. The time derivative of its
phase cancels v partial_x BEFORE taking expectation; no first velocity
moment is required. Its remaining actual-generator drift is bounded on
the fixed interval by

    epsilon c_sigma |eta_s|^sigma D(s,t).

The series is absolutely summable by CFU2.1. The elementary bounded-test
semimartingale identity, first localized and then passed by its bounded
drift, therefore gives for EVERY actual law with initial characteristic
function f_0 the exact equation

    f(t,xi,eta)=F_0(t,xi,eta)-(T f)(t,xi,eta),               (CFU2.2)
    F_0=D(0,t) f_0(xi,eta+t xi),
    (T f)(t,xi,eta)=(epsilon/2) integral_0^t D(s,t)
       sum_j ell_j(eta_s) [
          f(s,xi-n_j,eta_s-m_j(s))
         +f(s,xi+n_j,eta_s+m_j(s))]ds.                     (CFU2.3)

Using a nonzero deterministic starting time only changes the lower
integration endpoint and the initial free characteristic.

## CFU3. A uniform contraction, including the infinitely many marks

Let B be the Banach space of bounded Borel complex functions of
(t,xi,eta) on [0,T] times R^2, with the supremum norm. The operator T is
well defined on B. Since

    partial_s D(s,t)=a_0 c_sigma |eta_s|^sigma D(s,t),

CFU2.1 gives

    |T f(t,xi,eta)|
      <=epsilon ||f||_infinity integral_0^t
                  c_sigma |eta_s|^sigma D(s,t)ds
      =(epsilon/a_0)||f||_infinity[1-D(0,t)].

Thus

    ||T||_(B->B)<=q:=epsilon/a_0<1.                         (CFU3.1)

This bound is independent of the number and locations of shells, the
phase slopes and reset counts, the Fourier frequencies, and the length
of the fixed physical horizon. It is not the divergent total-variation
bound for the original adjoint perturbation on phase measures.

Equation CFU2.2 has the unique bounded solution

    f=sum_(r>=0)(-T)^r F_0,                                (CFU3.2)

with its r-th term bounded in supremum norm by q^r. Every actual law has
this same characteristic function at every deterministic time, so all
of its one-time phase distributions are unique. Fourier uniqueness is
used for arbitrary real xi,eta; no unwrapped cell information is lost.

For the finite-head operators T_N, the same bound holds. At each fixed
(t,xi,eta), T_N f->T f for every bounded Borel f by domination with
CFU2.1. Iteration and the same domination prove pointwise convergence
T_N^r F_0->T^r F_0 for each fixed r. The uniform q^r tail then proves
pointwise convergence of the finite-head characteristic functions to
CFU3.2. No uniform convergence in all frequencies is claimed: it would
be incompatible with ODF's singular limiting endpoints.

## CFU4. Positive killed-frequency representation when n_j are odd

For the ODF frequencies set f_tilde(t,xi,eta)=exp(i pi xi)f(t,xi,eta).
This is the characteristic function after the fixed physical position
translation X->X-pi. Since every n_j is odd, each frequency shift in
CFU2.3 contributes exp(±i pi n_j)=-1. Hence

    f_tilde=F_0,tilde+T f_tilde,                            (CFU4.1)

where T is now the positive shift operator in CFU2.3. If the starting
integer-position characteristic is Haar and the velocity characteristic
is nonnegative, the relevant integer-frequency data are nonnegative.
All terms of its Neumann series are then nonnegative, which is another
form of ODF4's exact sign coherence.

There is a concrete substochastic frequency process behind this formula.
Run physical time backward. Between its interactions, xi is constant
and eta follows the free affine characteristic. At current (s,xi,eta)
put shift rates

    (epsilon/2)ell_j(eta) for
       (xi,eta)->(xi-n_j,eta-m_j(s)),
    (epsilon/2)ell_j(eta) for
       (xi,eta)->(xi+n_j,eta+m_j(s)).

Add killing rate

    a_0 c_sigma |eta|^sigma-epsilon sum_j ell_j(eta)>=0.

The total event rate is a_0 c_sigma |eta|^sigma. At an event, the
conditional probability of a genuine shift rather than killing is
at most q. Therefore the probability of surviving r genuine shifts
is at most q^r. There are almost surely only finitely many such shifts
before killing or reaching the initial time. Each fixed frequency
state has finite total rate by CFU2.1; no accumulation of infinitely
many accepted shifts is hidden in the construction. Standard exponential
hazard sampling along each affine segment constructs this killed dual.

Taking the initial characteristic as its terminal payoff gives CFU4.1.
For integer output frequencies in ODF, the payoff is in [0,1]. This
also supplies a numerically stable representation for probing higher-
order focal resonances without a total-rate expansion in physical space.
It is a frequency representation, not a coupling of the original
physical kinetic paths.

## CFU5. From one-time uniqueness to actual path-law uniqueness

ODF6's finite-head compactness and common-generator passage work from any
deterministic initial point z and deterministic starting time s. They
therefore produce at least one actual law P^(s,z). CFU3 makes its one-time
marginals unique. Repeating the compactness argument for a convergent
sequence of initial points z_l->z gives tight path laws. Every subsequential
limit solves the same martingale problem from z, because the test generator
is jointly continuous outside the same countable deterministic set of
times and its finite-head tails converge uniformly.

First obtain Borel transition kernels without presuming path uniqueness:
finite-head kernels are Borel, and their one-time measures converge weakly
to the unique marginals specified by CFU3. A pointwise weak limit of these
Borel probability kernels is Borel. Denote it P_(s,t)(z,.).

For any actual martingale-problem law, condition its future at a
deterministic time s on its original past. Outside the usual probability-
zero set, the conditional future is an actual martingale-problem solution
from the observed state Z_s at time s. This follows directly by
disintegrating a countable smooth-test/rational-time martingale core;
bounded generator tests justify the conditioning. The clock has no
deterministic velocity-jump atoms, by its absolutely continuous time
compensator. CFU3 then forces

    Law(Z_t | F_s)=P_(s,t)(Z_s,.),  s<t.                    (CFU5.1)

Successive deterministic-time conditioning uniquely determines every
finite-dimensional distribution, and hence the law on continuous-position/
cadlag-velocity path space. This proves path-law uniqueness and the
deterministic-time Markov assertion, without invoking a strong Markov
selection theorem. Mixtures over the initial point give existence and
uniqueness for arbitrary initial probabilities.

Now the earlier tightness argument with z_l->z has a unique possible
path-law limit. It proves weak continuity of P^(s,z_l) in z on each fixed
finite horizon. In particular the transitions map bounded continuous
payoffs to continuous functions. This is weak Feller continuity, with no
uniform quantitative modulus asserted.

## CFU6. What this changes about the counterexample search

ODF's dense singular endpoints do not rely on an arbitrary selection among
nonunique rough forward laws. They occur for this one well-posed explicit
infinite-shell kinetic process, from a fixed elementary initial product
law. The actual finite-shell approximations converge to it, rather than
only having useful subsequential limits.

The positive-frequency dual makes the remaining physical-time question
more concrete: finitely many accepted frequency shifts have a geometrically
small tail, but their magnitudes and focal combinations can be unbounded.
Pointwise contraction of characteristic functions is not a bound on the
total variation of their inverse Fourier measures. It cannot be used as a
Krylov estimate, a density bound, or a backward Holder theorem without a
new estimate. No such interface is paid here, and no classical counterexample
has been constructed.
