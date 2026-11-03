# A visible-capacity criterion gives actual-law communication

Date: 3 November 2026. Author: `/root/communication`.
Status: complete conditional auxiliary lemma; independent reconstruction
requested. Abbreviation: VCS.

This note replaces the missing occupation transfer in FVA by a genuine
one-sided drift under the NEW row. It obtains the needed energy from a
concave potential under that same law, and then couples the new law to
an additive reference through a finite rate of discrepant jumps. The
remaining condition is an explicit curvature-capacity inequality; it
is not automatic under the target hypotheses.

## VCS1. Setting and the exact visible capacities

Put nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let 0<=u<=1 be a supplied
classical profile, and let k(t,x,v,w) be measurable, increment-even,
and satisfy lambda<=k<=Lambda. Let a(t,w) be a deterministic even
additive reference in [lambda,Lambda]. Write

    g_z(w)=[u(t,x,v+w)+u(t,x,v-w)-2u(z)]/2,
    r(z)=(partial_t+v.grad_x+L_k)u(z).                    (VCS1)

The principal integrals below are absolutely convergent for this
classical bounded profile when expressed with g_z. No source-receiver
symmetry is assumed. The main zero-forcing case is r=0.

Choose 0<epsilon<1/4 and a continuous scalar flattening phi with values
in [0,1], zero on [0,epsilon] and one on [1-epsilon,1]. At sources with
u<=epsilon/2 or u>=1-epsilon/2 use the even visible set

    S_z={w: phi(u(t,x,v+w))!=phi(u(z))
                  or phi(u(t,x,v-w))!=phi(u(z))}.          (VCS2)

Every visible mark has at least one u increment of magnitude at least
epsilon/2. Define the signed invisible defect and the two nonnegative
visible capacities by

    D_in(z)=integral_(S_z^c) (a-k) g_z dnu,

    C_minus(z)=integral_(S_z)
                      [(k-lambda)(g_z)_+ +(Lambda-k)(g_z)_-] dnu,
    C_plus(z)=integral_(S_z)
                      [(Lambda-k)(g_z)_+ +(k-lambda)(g_z)_-] dnu. (VCS3)

These quantities retain the complete departure and both receiving
values. No modulus, absolute value, or energy is substituted for D_in.

Among all rows fixed to a off S_z and allowed to range in [lambda,Lambda]
on S_z, the smallest generator response is realized by

    k_minus=a off S_z;
    k_minus=lambda on S_z intersect {g_z>0};
    k_minus=Lambda on S_z intersect {g_z<0};               (VCS4)

and the largest by k_plus with lambda and Lambda interchanged.
At g_z=0 choose a. Both rows are even and measurable (Borel for Borel
input). Direct integration gives the EXACT identities

    (partial_t+v.grad_x+L_(k_minus))u = r+D_in-C_minus,
    (partial_t+v.grad_x+L_(k_plus))u  = r+D_in+C_plus.      (VCS5)

Thus the necessary and sufficient pointwise condition for a visible-only
row to make u a subgenerator-supermartingale in the lower color is

    r+D_in<=C_minus.                                     (VCS6)

The corresponding upper-color condition making 1-u a supermartingale is

    -r-D_in<=C_plus.                                     (VCS7)

Necessity here refers exactly to the class of rows fixed to a on S_z^c,
not to every possible replacement. Unlike FVA's visible row, these
extremal rows need not preserve the flattened observable's responses.
They use the available visible jumps to enforce a one-sided drift of u.

## VCS2. Finite local construction and the true stopping rule

Work on a finite slab [t_0,T] and a fixed compact kinetic region whose
position closure is strictly inside the original position domain. Assume
u is continuous on the slightly enlarged compact set of receiving points
and times, is classical before the stop, and remains in [0,1] at all
possible velocity receivers. These are hypotheses on the supplied profile,
not an a priori structural modulus.

Uniform continuity on that compact set supplies one delta>0 such that
all source/receiver u differences for |w|<delta have magnitude less than
epsilon/2. Hence S_z misses those marks at EVERY pre-stop color source.
Both extremal rows equal a below delta. Before the genuine first exit
from the selected strict color and kinetic region, the process can
therefore be constructed explicitly as follows:

* use the additive reference's small-mark noise below delta;
* for |w|>=delta use a Poisson proposal measure of intensity
  Lambda nu(dw)dt and accept by the current k_minus/Lambda or
  k_plus/Lambda;
* after the TRUE exit, including its actual post-jump state, use the
  additive row a at every mark.

The proposal rate is finite. Between its jump times the dynamics are
an additive small-jump kinetic process. Evaluation of the merely
measurable row at the current state is sufficient for this interlacing;
no existence theorem for an arbitrary rough infinite-activity row is
being invoked. The lower-color stop is at u>=epsilon/2 or the kinetic
boundary, and the upper-color stop is at u<=1-epsilon/2 or that boundary.
The first exiting jump is retained. A time endpoint is also a stop.

The argument can be applied on an earlier closed slab if the original
profile lacks the needed continuity at a remote terminal time. Passing
to that remote time would then require a separate terminal-limit argument;
it is not implicit here.

## VCS3. Energy under the NEW law, including a signed drift debt

Consider the lower-color law with row k_minus before its stop tau.
Put

    e_minus=(r+D_in-C_minus)_+,
    E_minus=E_new integral_(t_0)^tau e_minus(Z_t)dt,
    eta_minus=u(t_0,z_0)+E_minus.                         (VCS8)

If the displayed expectation is finite, stopped Dynkin identities give

    E_new u(tau,Z_tau)<=eta_minus.                       (VCS9)

For the concave potential H(u)=2u-u^2, the exact jump chain rule is

    (partial_t+v.grad_x+L_(k_minus))H(u)
       =2(1-u)(r+D_in-C_minus)-Gamma_(k_minus)u
       <=2 e_minus-Gamma_(k_minus)u.                     (VCS10)

Since 0<=H(u)<=1 at the true stopping state,

    E_new integral_(t_0)^tau Gamma_(k_minus)u dt
                                              <=2 eta_minus. (VCS11)

This is the missing energy budget obtained under the SAME new law.
No original-law occupation estimate has been transferred. Under the
exact capacity condition (VCS6), E_minus=0. Localization of the usual
classical stopped identities and monotone convergence justify the
formulas if intermediate generator integrals are not bounded; the
finite assumed positive debt and the bounded concave potential pay
the relevant expectations.

Similarly, for the upper-color row k_plus apply the same calculation
to 1-u. Define

    e_plus=(-r-D_in-C_plus)_+,
    eta_plus=1-u(t_0,z_0)+E_new integral_(t_0)^tau e_plus dt. (VCS12)

Then E_new(1-u)_tau<=eta_plus and the energy integral of u is at most
2 eta_plus. Under (VCS7) the corresponding debt is zero.

The true lower-color exit has u(tau,Z_tau)>=epsilon/2, so its probability
is at most 2 eta_minus/epsilon. The upper-color exit is bounded by
2 eta_plus/epsilon. A kinetic-region exit is a separate event, whose
probability is denoted p_minus or p_plus below. Simultaneous exits can
be charged to both events without invalidating these upper bounds.

## VCS4. Direct coupling pays the visible RATE, not a new action premise

At every pre-stop source, for either new row k_new>=lambda,

    nu(S_z)<=8 Gamma_(k_new)u(z)/(lambda epsilon^2).       (VCS13)

This follows directly from the visible increment threshold, mark
reflection, and the lower bound of the NEW row. It does not use the
original energy. Therefore the discrepancy RATE relative to a obeys

    R_new(z):=integral |k_new-a| dnu
       <=8(Lambda-lambda) Gamma_(k_new)u(z)
                                      /(lambda epsilon^2). (VCS14)

Couple the new process with the additive reference by the common
small-mark noise and the same large-mark proposals and uniform
acceptance variables. Until the first distinct acceptance they have
the same complete phase state. The discrepancy hazard at that state
is exactly R_new. After the new process stops its row is a, so no new
discrepancy can occur if none has occurred yet. Thus

    P(coupled paths ever differ by T)
       <=E_new integral_(t_0)^tau R_new(Z_t)dt
       <=16(Lambda-lambda) eta/(lambda epsilon^2),        (VCS15)

where eta is the appropriate lower- or upper-color quantity. The
expectation is legitimate under the new marginal law: before the first
discrepancy its nonnegative integrand is bounded by the same full path
integral without that additional stop.

In particular the same bound holds for total variation distance of
the complete path laws, and hence for terminal laws. This proof has
no assumed finite-action budget, likelihood step, additive freezing
of an actual future row, or transferred original-law occupation.
The individual cutoff delta is used only for construction; it does
not enter the quantitative rate bound.

## VCS5. Opposite colors and additive overlap

Take a lower-color start z_minus and an upper-color start z_plus.
The two deterministic additive references may be different, provided
their terminal phase laws Q_minus,Q_plus have an independently
established common submeasure of mass at least m>0. In the standard
compact kinetic geometry this is the additive-reference overlap
input proved in QAR; it is an input here, not an assertion about a
state-feedback row.

Extend the bounded terminal color function arbitrarily outside the
position region when necessary. Let

    A_minus={u(T)<=epsilon/2},
    A_plus={u(T)>=1-epsilon/2}.

These sets are disjoint. Under a new law, failure to belong to its
color set at T requires a color exit or a kinetic-region exit before
T. By VCS3--4 and the terminal coupling,

    Q_minus(A_minus^c)
       <=p_minus+[2/epsilon
                   +16(Lambda-lambda)/(lambda epsilon^2)] eta_minus,
    Q_plus(A_plus^c)
       <=p_plus+[2/epsilon
                   +16(Lambda-lambda)/(lambda epsilon^2)] eta_plus.

Any common submeasure of mass m assigns total mass at least m to
A_minus^c and A_plus^c because A_minus and A_plus are disjoint. Hence
the exact communication inequality is

    m<=p_minus+p_plus
       +[2/epsilon+16(Lambda-lambda)/(lambda epsilon^2)]
                                      (eta_minus+eta_plus). (VCS16)

If the kinetic exit probabilities are paid below m/2 and both
capacity conditions hold with zero debt, opposite anchor values
cannot both approach their extreme colors. Small positive debts under
the two constructed laws give the same conclusion with the displayed
errors. This is a concrete conditional oscillation-reduction criterion.

## VCS6. What is still unpaid

The target hypotheses alone do not imply (VCS6)--(VCS7). Even an exact
additive backward cosine entirely inside the lower plateau has S_z
empty; for a prescribed different additive reference its invisible
defect takes both signs. This is the exact FVA4 test. The positive
invisible drift can therefore exceed zero while the visible capacity
is zero. No estimate of its new-law positive debt follows merely from
the original bracket.

Choosing the reference from the profile, a signed time compensation,
or a different color potential could in principle repair that failure.
Those are new obligations. The criterion above isolates the payoff:
once the one-sided drift is controlled under the actual constructed
law, its own concave potential supplies the energy, and the finite
visible rate supplies communication without any additional action
or occupation-transfer assumption. No such control for the full
unrestricted class is claimed here.

## Sources

The visible set and its elementary energy bound are reconstructed
from `comm_flattened_observable_visible_action.md` (FVA), with the
new row's own energy used in VCS13. The exact plateau drift test is
FVA4. The additive compact-overlap input is
`../2026-11-03-window/communication_additive_reference_action_overlap.md`
(QAR), in its genuinely deterministic-reference scope. Every new
capacity, supermartingale, energy and coupling calculation is supplied
above and needs independent review before checked status is assigned.
