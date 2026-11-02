# Actual log receiving energy prevents fixed-band envelope collapse at order at least one

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact conditional scalar contact lemma; independent audit
requested. This uses QLE's retained actual receiving residual and does
not replace it by an arbitrary transport control.

## RNC1. Hypotheses

Use QLE at one fixed physical (t,x), in one velocity dimension. Write

    g(c)=sup_v {F(v)-B(v-c)^2},   B>0.

Let v_0 maximize at c_0, and let phi be an upper receiving test for g
at c_0. The QLE contact gives p=phi'(c_0)=F'(v_0). Assume
|phi''|<=K on [c_0-a,c_0+a]. Let the ACTUAL nonnegative residual be

    R(w)=exp(F(v_0)-F(v_0+w))
                         -exp(phi(c_0)-phi(c_0+w))>=0,
    E=integral R(w)K_row(w)dw<infinity,
    K_row(w)>=lambda |w|^(-1-sigma).

All attainment, source placement, and receiving-tail conditions are
those of QLE. Suppose that at the two centers c_0-d and c_0+d there
are maximizing velocities v_- and v_+ satisfying

    |v_--v_0|<=delta,    |v_+-v_0|<=delta,   d>0.             (RNC1)

Choose a>0 so that

    a<=Bd/[2(B+K/2)],
    |p|a+(K/2)a^2<=1.                                      (RNC2)

If delta>=a/2 there is already a positive compression bound. Otherwise
the following quantitative estimate applies.

## RNC2. Two elementary maximizing comparisons

For w>0 put Delta=v_+-v_0. The source maximization gives

    F(v_+)-F(v_0)<=B[(v_+-c_0)^2-(v_0-c_0)^2].

The maximization at c_0+d gives

    F(v_0+w)-F(v_+)<=B[(v_0+w-c_0-d)^2-(v_+-c_0-d)^2].

Adding and expanding, using p=2B(v_0-c_0), gives

    F(v_0+w)-F(v_0)<=p w+B w^2-2Bd(w-Delta)
                           <=p w+B w^2-2Bd(w-delta).

For w<0 use v_- and c_0-d. The identical calculation yields

    F(v_0+w)-F(v_0)<=p w+B w^2-2Bd(|w|-delta).                (RNC3)

No global concavity of F or differentiability of the maximizer map
is used. These are comparisons for the same original F.

## RNC3. A lower bound on the actual residual

Put H(w)=phi(c_0+w)-phi(c_0)-F(v_0+w)+F(v_0). Taylor's lower
bound and RNC3 give

    H(w)>=2Bd(|w|-delta)-(B+K/2)w^2.

For 2delta<=|w|<=a, RNC2 therefore gives

    H(w)>=(Bd/2)|w|.

The upper Taylor bound and RNC2 also give
exp(phi(c_0)-phi(c_0+w))>=exp(-1). Consequently

    R(w)=exp(phi(c_0)-phi(c_0+w))(exp(H(w))-1)
                                  >=(Bd/(2e))|w|.

Integrating both signs against the actual lower row yields

    E >= (lambda Bd/e) integral_(2delta)^a w^(-sigma)dw.    (RNC4)

In particular, for sigma=1,

    delta >= (a/2) exp[-e E/(lambda Bd)].                   (RNC5)

For 1<sigma<2,

    delta >= (1/2)[a^(1-sigma)
                    +(sigma-1)e E/(lambda Bd)]^(-1/(sigma-1)). (RNC6)

These formulas also hold when delta>=a/2, since their right sides
are at most a/2. At sigma<1, the integral in RNC4 stays finite as
delta decreases to zero, and this argument gives no no-collapse
conclusion in that range.

## RNC4. PDE payment and exact scope

QLE4 gives an upper bound for E whenever its ACTUAL modified transport
derivative is bounded below, its positive nonlinear test collision is
paid, and its displayed h/U source is paid. For example, LVR's global
second-difference estimate supplies a positive collision cost of
order curvature^(sigma/2). RNC4 then converts that actual source
payment into a quantitative lower bound on the span of maximizing
velocities across a fixed center interval.

This is more than the solution-dependent classical Hessian bound in
QLE4: its input is the nonlocal receiving energy at the contact, not
an a priori bound on F''. It directly detects the sharp-peak mechanism
that makes the algebraic maximizer slope degenerate.

The hypotheses are still conditional contact hypotheses. In
particular the initial/meeting-face placement, mixed spatial
Hamiltonian, and any common complementary receiving comparison
remain to be paid in an oscillation proof. RNC establishes neither
a uniform transition-density bound nor the unrestricted Holder
estimate. It gives a concrete next input for a sigma>=1 continuation
that retains the actual residual rather than an arbitrary drift.

## RNC5. Directional center compression is also excluded in every dimension

The scalar argument has a full-dimensional cone version. In velocity
dimension n>=1, fix a unit vector e and centers c_0 plus/minus d e.
Assume their maximizing velocities both lie within Euclidean distance
delta of v_0, and assume ||D^2 phi||<=K on the receiving ball. The
positive-center comparison gives

    F(v_0+w)-F(v_0)
       <=p.w+B|w|^2-2Bd(e.w-delta).

On the cone e.w>=3|w|/4 and |w|>=4delta this implies
H(w)>=Bd|w|-(B+K/2)|w|^2. The negative-center comparison gives the
same bound on the opposite cone. Under RNC2, now using Euclidean
norms, R(w)>=(Bd/(2 exp(1)))|w| on both cones for 4delta<=|w|<=a.
Radial integration against the full n-dimensional lower row gives

    E>=c_n lambda Bd integral_(4delta)^a r^(-sigma)dr,
    c_n=|{theta in S^(n-1): |theta.e|>=3/4}|/(2 exp(1))>0.    (RNC7)

Thus in every velocity dimension a bounded actual residual energy
prevents collapse of any fixed center segment into arbitrarily close
maximizing velocities when sigma>=1. The inverse bounds are those
of RNC5--6 with 2delta replaced by 4delta and lambda Bd/e replaced
by c_n lambda Bd. Here exp(1) distinguishes Euler's constant from
the unit direction e. Only a fixed positive solid-angle cone is used;
no zero-measure velocity-line integral is substituted for the actual
kernel. All contact/payment qualifications in RNC4 remain unchanged.
