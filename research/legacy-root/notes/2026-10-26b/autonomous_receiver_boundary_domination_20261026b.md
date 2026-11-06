# An exact boundary-law bound for an autonomous factorized receiver

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
The initial-offset formulation was proposed by `/root/entropy_flux`.
Status: auxiliary theorem, self-checked; independent audit pending.

This proves a genuine boundary-law comparison in a proper subclass. It
does not settle the full target in `launch_message.txt`. Unlike a frozen
receiver approximation, it retains the entire stable jump generator and
all microscopic jumps. It applies to a receiver independent of the source
boundaries, with an AUTONOMOUS position-independent velocity generator.

## ARB1. Precise hypotheses

Let 0<sigma<2 and let a:R->(0,infinity) be Borel measurable, with
0<a_-<=a<=a_+<infinity. The receiving velocity generator is

    L phi(u)=a(u) PV integral_R [phi(u+w)-phi(u)]|w|^(-1-sigma)dw.

Let U be its time-changed stable realization, initially distributed
with a fixed probability density H satisfying ||H||infinity<infinity.
Let a0(r)<b0(r) be absolutely continuous boundary paths, possibly random,
with a0'=-V0, b0'=-V1 and |Vi|<=R almost everywhere. The ENTIRE boundary
record is independent of U. Initial spatial offset Z is conditionally
uniform on an interval I of length l>0, independently of U, given that
record. The interval I may depend on the boundary record, and is contained
in (a0(0),b0(0)).

Put Y_r=Z-integral_0^r U_s ds. Stop on the first spatial exit, a terminal
time, or receiving velocity exit from a bounded interval J. Denote the
left and right spatial exit sublaws, retaining the full boundary record,
by nu_L and nu_R. Receiving velocity exits are separate exit channels.
Terminal/velocity stops must be genuine stopping times when this result
is combined with DRA's stopped Dynkin identity; the geometric upper
bound itself is valid under any truncation of the receiver trajectory.

The left/right spatial exit times have no atoms and, conditionally on the
boundary record, their joint time-velocity laws satisfy

    nu_L(dr,du) <= (C_H/l) (u-V0(r))_+ 1_J(u) dr du,
    nu_R(dr,du) <= (C_H/l) (V1(r)-u)_+ 1_J(u) dr du,       (ARB1.1)

where C_H=(a_+/a_-)||H||infinity. If |u|<=Umax on J, both are bounded
by C_H(Umax+R)/l times dr du. A boundary velocity jump changes its
derivative but not its position, so creates no spatial exit atom.

## ARB2. Uniform velocity density bound, with no short-time freezing

The measure m(du)=du/a(u) is invariant and reversible for the time-changed
stable process. Consequently its law p_r satisfies

    p_r(u)=(1/a(u)) P_r[a H](u),
    0<=p_r(u)<=C_H                                    (ARB2.1)

for every r>=0, almost everywhere. P_r is the Markov semigroup of U.

For completeness, reversibility can be checked directly from the time
change. Let Z_s be the symmetric stable process and

    B(s)=integral_0^s a(Z_q)^(-1)dq,  A=B^(-1),  U_r=Z_(A(r)).

The clock is strictly increasing, finite and bi-Lipschitz. For beta>0,
the time-change substitution gives the resolvent

    R_beta f(u)=E_u integral_0^infinity
       exp[-integral_0^s beta/a(Z_q)dq] f(Z_s)/a(Z_s) ds.

Write G_beta for the resolvent of the symmetric stable generator with
bounded real killing potential beta/a. Its kernel/operator is symmetric:
this follows by expanding the bounded potential perturbation in the
Duhamel series and reversing the ordered time variables in each inner
product; the free stable semigroup and multiplication by beta/a are
self-adjoint. The convergent bounded-perturbation series first applies
on finite time intervals, and the positive lower bound beta/a_+ makes
the resolvent integral finite. Thus R_beta f=G_beta(f/a), and

    integral g R_beta f dm
       =<g/a,G_beta(f/a)>_Leb
       =<f/a,G_beta(g/a)>_Leb
       =integral f R_beta g dm.

Laplace-transform uniqueness gives symmetry of P_r. Conservativity
P_r1=1 follows from the bi-Lipschitz time change of a conservative stable
process. Therefore the density with respect to m evolves from q0=a H
as q_r=P_rq0, giving ARB2.1 by positivity and the Markov L-infinity
contraction. The formulas also follow directly for truncated finite
jump generators from detailed balance. This argument does not assume
any continuity or derivative bound on a.

ARB2.1 is a bounded-density estimate, not proximity to H. The explicit
oscillatory family in `dynamic_receiving_adjoint_tube_20261026b.md`, DRA5,
has an O(1) total-variation rearrangement at times tending to zero while
still satisfying ARB2.1 with one fixed C_H.

## ARB3. Pathwise initial-offset geometry

Condition on the entire boundary paths and the entire receiver velocity
path. Write I_r=integral_0^r U_s ds and

    L(r)=a0(r)+I_r,       Q(r)=b0(r)+I_r.

The spatial condition before time r is equivalent to

    L(s)<Z<Q(s) for every 0<=s<=r.

Hence the surviving initial offsets form the interval

    I intersect (sup_(s<=r)L(s), inf_(s<=r)Q(s)),       (ARB3.1)

up to the time it is empty. Any receiving velocity stop only truncates
this evolution and can decrease its spatial exit measure. An additional
terminal stop has the same effect.

On a compact time interval L and Q are absolutely continuous, since U
is cadlag and hence pathwise bounded there. Their running maximum/minimum
are absolutely continuous. The measure of offsets removed through the
left endpoint has rate at most

    (L'(r))_+=(U_r-V0(r))_+,

and through the right endpoint at most

    (-Q'(r))_+=(V1(r)-U_r)_+.

To justify this at the last contact, intersecting with I and with the
opposite running boundary introduces only clipping of nonnegative
lengths; it cannot create a jump or increase a removal rate. The last
remaining single offset has Lebesgue mass zero. Thus for every bounded
nonnegative test Phi(r,u), the CONDITIONAL spatial exit integrals obey

    integral Phi dnu_L <= (1/l) integral
                  Phi(r,U_r)(U_r-V0(r))_+ 1_(r<tau_J) dr,

and analogously on the right. This is a pathwise Lebesgue-in-Z estimate,
not an assumption that the hitting-time map is differentiable.

The time set at which U jumps is countable and has Lebesgue measure
zero. Since spatial exit laws here are absolutely continuous in time,
using U_r or U_(r-) in this formula gives the same law. A receiving
velocity exit may of course have an overshoot, which remains in its
separate exit channel and is not estimated as a spatial exit.

## ARB4. Integrating over the velocity process

Given the boundary record, U retains its original autonomous law by
the stated independence. Drop the survival indicator in the nonnegative
bound above and apply ARB2.1 at every r. This gives exactly ARB1.1.
All tests may depend measurably on the retained boundary record, since
the inequality was first proved conditionally on that record. Therefore
the domination also holds on the FULL product record, not merely after
discarding the physical clock or source path.

The conditioning in this geometric argument does not authorize optional
martingale statements about the source paths after revealing their
future. In particular, when I depends on a full future boundary record,
original source marked-measure estimates must first be justified in the
original source filtration and only then used as inequalities of measures.
If a joint source/receiver optional calculation is needed, its initial
data and its stops must separately be shown adapted. No such joint
optional calculation is asserted by ARB.

For any bounded receiving density H_mark satisfying H_mark>=h_*>0
on J, define the marked source-boundary measures

    mu_i=E[dr H_mark(u)du delta_(boundary_record,X_i(r))].

Then

    nu_i <= [C_H(Umax+R)/(l h_*)] mu_i.                (ARB4.1)

If an existing original high-label estimate is
integral (1-f) dmu_1<=delta, the SAME-clock boundary exit law consequently
obeys integral (1-f)dnu_R<=C delta/l. The corresponding low-label
statement is identical. This is an explicit instance of DRA4's
quantitative harmonic-measure bridge with a polynomial width loss.

## Scope and missing target obligations

The result is unavailable from the target assumptions alone: a general
receiving kernel depends on its position and physical time, so U need
not be independent of Z or of the boundary record. Then the common
initial-offset interval representation ARB3.1 does not compare a family
of receiver paths sharing the same U. General radial/source dependence
also lacks ARB2's single explicit reversible reference measure.

Even in this subclass, a uniform initial spatial offset has no automatic
near-extremal low or high solution label. ARB does not assert such an
initial-gap bound or a lower bound on a specified spatial exit channel.
Those remain necessary before DRA2 can turn ARB4 into a contradiction.
The theorem supplies a boundary-law comparison, not a new full target
Holder theorem or a counterexample to it.
