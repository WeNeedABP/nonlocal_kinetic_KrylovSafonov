# Arbitrary position-dependent velocity graph returns require natural clock

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **GRC35**.
Status: constructive auxiliary clock lower bound; independent audit requested.

In one spatial dimension, a constant stable kinetic interval has two
independent parameters in a single large velocity jump: its mark and its
time. Their map to the final position and velocity has nonzero Jacobian.
Consequently an arbitrary Borel velocity graph depending on the NEW
position cannot fit all of that physical receiving mass. Returning to a
narrow tube around such a graph by a genuine full stable auxiliary
excursion has a quantitative natural-clock cost.

This differs from FGC35's forecast grid: the graph center below may be an
arbitrary function of the newly observed position. It does not have to be
predictable as a velocity target before the physical interval. The entire
graph function must, however, already be specified before that interval's
noise. No native graph-return premise is asserted.

## 1. Inputs and exact cycles

Fix d=1, 0<sigma<2, and a constant symmetric reference velocity process J
with Levy measure

    c_ref |w|^(-1-sigma) dw,       c_ref>0.

Fix positive auxiliary row bounds lambda_*<=Lambda_*. Every auxiliary
velocity law below has zero symmetric-truncation drift, no continuous
martingale part, and full predictable increment-even compensator between
these two multiples of |w|^(-1-sigma)dw du. Arbitrary adapted dependence
on its actual past is allowed. There is no additional velocity drift.

There are structural constants p in (0,sigma), A,c,C>0, with p chosen
close enough to sigma and sigma-p<1, for which the following holds.
Take h>0, N>=1, T=Nh, a band halfwidth eta>0, and an outer velocity scale
R>0. Put

    ell=max(1000 eta,A h^(1/sigma)),       ell<=R/1000.       (G1)

The numerical constants can be enlarged without changing the statement.
Consider N actual cycles. Each starts from its current live state (x,v),
runs the exact constant-reference kinetic process

    dX=V dt,       dV=dJ

for h calendar units unless the WHOLE law truly terminates earlier, then
runs a pure velocity auxiliary excursion. Calendar time and X are frozen
throughout this excursion. At the beginning of physical cycle j, an
ordinary Borel function b_j:R->R is already specified. It may depend on
the entire past at that beginning, but not on that cycle's future noise.
On every nonterminal auxiliary return at the cycle's new position X_j,
require

    |V_out,j-b_j(X_j)|<=eta.                              (G2)

Every other ending is a true termination of the whole experiment at its
actual receiver. Arbitrary height, velocity, spatial, calendar or other
honest guards are allowed. The graph can be extended arbitrarily to all
positions for the virtual calculation after a true physical exit; no
source equation is used there. An initial auxiliary excursion is allowed.

Let C_N denote completion of all N cycles, F_N its complement, and U_aux
the total actual auxiliary duration. Then

    E U_aux >= c T (R/ell)^(sigma-p) P(C_N)
                         - C R^sigma P(F_N).             (G3)

In particular, with R fixed, completion probability bounded below and
eta,h tending to zero, uniformly bounded expected auxiliary clock is
impossible. The conclusion concerns this actual graph-return scheme; it
is neither a general graph-occupation exclusion nor the target theorem.

## 2. A bounded point-well potential with uniform negative generator

There is a smooth nonnegative function g_(R,eta) such that

    0<=g<=C R^sigma,
    g(z)=0 for |z|<=eta,
    g(z)>=c R^(sigma-p) min(|z|,R)^p for |z|>=4eta,
    L_a g(z)>=-C                                           (G4)

for EVERY permitted frozen auxiliary row a. Constants are independent
of eta,R and the center of a translate of g.

This is the single-well, nonperiodic version of FGC35, Section 2,
`communication_forecast_grid_natural_stable_clock_lower_bound.md`, exact
**cc170f7583048cdc4f324f43def46a08bae7d861**, independently audited at
**bcbec173124f7733a0dfdc921ada9577285d4743**. Its one-sided power input
is PFS35, `contact_one_sided_power_barriers_and_forecast_spreading.md`,
exact **e6e7d7e7ba2016e4ef3cd54a944e960fb71bff12**, audited at
**860360fe919f9a8d5eb7054b6f79d39f67649c6c**.

For clarity, the modification requires no new generator assumption.
At R=1, use (|z|-2eta)_+^p near the two edges of its zero interval,
smoothly flatten it to a fixed positive constant before |z|=1/4, and
keep that constant all the way to infinity. Near either edge compare
with the corresponding global one-sided power. The latter has
nonnegative L_a for the chosen p; all negative discrepancy lies at a
fixed positive mark distance and has a uniformly integrable sub-sigma
tail. At a source in the zero interval every receiver contributes
nonnegatively. Away from the edges the derivatives and bounded tail
give a uniform lower generator bound. Smooth by a nonnegative compact
probability mollifier of support radius at most eta/2. Freeze the same
row inside this convolution, as in FGC. This preserves the lower bound,
the zero interval |z|<=eta, and the stated positive lower bound.

Finally set

    g_(R,eta)(z)=R^sigma g_(1,eta/R)(z/R).

Stable scaling gives the last inequality of G4. The full outer tail is
retained. Translations g(v-b) obey the same assertion for all finite b.

## 3. A one-jump rectangle below the physical joint law

Starting from any (x,v), let (X_h,V_h) be the uninterrupted reference
endpoint. For ell>=A h^(1/sigma), its law dominates Lebesgue measure
with density at least

    c ell^(-2-sigma)                                     (G5)

on the rectangle

    (X_h-x-hv)/h in [0.70 ell,0.75 ell],
    V_h-v in [1.25 ell,1.35 ell].                        (G6)

Only a fixed rectangle is claimed, not a global density estimate.

Here is a direct construction. Split J into its marks of size above
epsilon_0 ell and its independent compensated symmetric small-mark
martingale M. The number of large marks in h has mean
`C h ell^(-sigma)`, with C allowed to depend on the fixed epsilon_0.
The small process satisfies

    E sup_(s<=h)|M_s|^2 <= C h ell^(2-sigma).

Choose A so large that the event

    sup_(s<=h)|M_s|<=0.01 ell                            (G7)

has probability at least 1/2 and the probability of no unwanted large
mark is bounded below. The integrated small-position increment is then
at most 0.01 h ell in absolute value. This estimate is valid at every
stable order because only truncated marks enter this second moment.

Condition on a small-mark path satisfying G7 and require exactly one
large mark w at time s. Its (s,w) subdensity is

    exp(-h nu{|w|>epsilon_0 ell}) c_ref |w|^(-1-sigma) ds dw.

The receiving map is

    V_h=v+M_h+w,
    X_h=x+hv+int_0^h M_r dr+(h-s)w.

Its absolute Jacobian with respect to (s,w) is |w|. Every point of
G6 has a preimage with w between 1.24 ell and 1.36 ell and s/h
strictly between 1/3 and 1/2, uniformly over G7. Dividing the displayed
subdensity by |w| therefore gives G5. Averaging over G7 retains a
structural positive factor. The resulting rectangle has mass at least
`c h ell^(-sigma)`.

This proof uses both jump time and jump mark. A one-dimensional
velocity marginal lower bound alone would not justify the next step
when the target center depends on X_h.

## 4. No Borel velocity graph can fit the rectangle

For ANY Borel b:R->R, G4--G6 imply

    E g_(R,eta)(V_h-b(X_h))
                      >= c h (R/ell)^(sigma-p).          (G8)

Indeed, for each fixed X in the horizontal interval of G6, its vertical
interval has length 0.10 ell. Whatever the value b(X), a subset of
that vertical interval of length at least a fixed positive multiple of
ell has |V-b(X)|>=0.02 ell. By ell>=1000eta and ell<=R/1000, G4 bounds
the payoff there below by `c R^(sigma-p) ell^p`. This remains true if
b(X) lies arbitrarily far from the vertical interval, because the
potential has a positive plateau at scale R. Integrating G5 over those
vertical slices and the horizontal interval of length 0.05 h ell gives
G8, with no regularity of b or conditional density assumption.

Conditional on each actual physical start, the graph b_j is fixed and
the future reference noise is fresh. Hence G8 holds conditionally at
every live start. It is immaterial that the graph is evaluated at the
newly observed position, or that the previous starting state was
selected adaptively.

## 5. Auxiliary Dynkin and true-failure accounting

At an auxiliary start, its actual X_j and the value b_j(X_j) are known
and frozen. The smooth bounded test

    v -> g_(R,eta)(v-b_j(X_j))

therefore has generator at least -C throughout the actual excursion.
Stopped Dynkin gives

    E G_start <= E G_end+C E(duration).                   (G9)

For unbounded stopping times, first stop at a finite operational time.
If the expected duration is infinite the conclusion is automatic;
otherwise boundedness of the test and the lower generator bound give
G9 by the usual stopped submartingale inequality and bounded convergence.
All actual terminal receivers are retained. On a successful return,
G_end=0 by G2. On the sole failed auxiliary excursion it is at most
C R^sigma.

Let S_j indicate a live physical start of cycle j. Extend the constant
reference noise virtually for the remainder of its h interval if a
true physical exit occurs. That virtual endpoint still satisfies G8.
Its whole bounded payoff can be charged to that one physical failure.
There is at most one actual physical failure and at most one actual
auxiliary failure, and they are disjoint alternatives for the whole
experiment. Consequently, summing G8 and G9 gives

    c h (R/ell)^(sigma-p) sum_(j=1)^N P(S_j)
             <= C E U_aux+C R^sigma P(F_N).              (G10)

On C_N every one of the N starts is live, so
`sum_j P(S_j)>=N P(C_N)`. This proves G3. No conditioning on eventual
completion was used to choose a row, graph, stopping rule or reference
increment. There is no N-fold failure debit.

## 6. Soft returns, and the exact remaining interface

If G2 is not imposed, the same proof retains the nonnegative successful
return debit

    Q_return=E sum_(successful returns j)
                g_(R,eta)(V_out,j-b_j(X_j)).              (G11)

The general inequality is then

    E U_aux >= c T (R/ell)^(sigma-p) P(C_N)
                  -C Q_return-C R^sigma P(F_N).          (G12)

A mere unweighted small fraction of graph violations does not silently
remove Q_return. For example, a bound on h times their expected count
by epsilon only gives `Q_return<=C R^sigma epsilon/h`. This explicit
1/h price matters when the reference mesh is chosen after the native
classical stage. Weak graph concentration with no rate does not by
itself justify discarding this debit. Choosing R on the physical scale
can avoid a rate loss in some applications, but then the available
scale ratio R/ell must be retained in G12.

The native ranked laws constructed in RNA35/PRR35 are not asserted to
return to narrow velocity graphs. The old projected moment-matrix
singular-part conclusion is also insufficient: it concerns limiting
occupation disintegration and supplies neither G2 nor a rate that pays
G11 for the actual return measures. The recent-jump graph posterior
obstruction RJG, exact **73ebc23681a134788070df13b4397cba9743214f**, was
checked for this distinction. GRC does not import its missing uniform
integrability premise.

The theorem gives a new exact test for graph-based correction schemes
whose receiver depends on new position. To use it in the native proof,
one must first obtain a genuine graph-return description or a paid soft
return potential for the same actual law. Neither is proved here.
