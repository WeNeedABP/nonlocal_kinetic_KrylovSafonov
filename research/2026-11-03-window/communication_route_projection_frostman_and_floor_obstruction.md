# The martingale route can pass unconditional projection tests, but fails the conditional stable floor

Date: 2026-11-03. Author: /root/communication.
Status: new refinement and exact replacement obstruction; independent
audit requested. This is a calibration outside the target characteristics.
No full-row counterexample or communication theorem is claimed.

## MFR1. Add a curved, initially known Cantor phase

Let (Y,U) be the MRT repeated-source martingale route, started from
(Y_0,U_0)=(0,0), without its final independent spatial offset. It has
a genuine rate-lambda even source Gamma, and at ordinary times

    Y_t=q t+b,       U_t=q,      q,b in Q.

Take an independent A with the two-digit base-16 Cantor law scaled
into [0,delta], with fixed 0<delta<1/4. Write C for its compact carrier.
Its interval masses obey C r^(1/4), and C x C has a covering by at most
4^n squares of diameter O(16^(-n)).

Set

    X_t=A+t A^2+Y_t,
    V_t=A^2+U_t.                                    (MFR1)

The variable A is included in the initial history. Since A^2 is
constant in time and U is a genuine martingale, V is a genuine
martingale in the enlarged history. Also X'=V exactly.
All source increments and their compensator remain unchanged.
The routing uses only (Y,U) and its own fresh coins, never A.

The distinction from a random Galilean shift with an arbitrary
independent velocity is important: the initial position and velocity
here lie on the fixed curved map A -> (A,A^2).

## MFR2. A whole ordinary graph still exists

A route segment has total intercept A+b and total slope A^2+q:

    X_t=(A+b)+t(A^2+q),       V_t=A^2+q.             (MFR2)

For rational (q,b),(q',b'), two such lines with different slopes
can meet only at a time

    t= -[(A-A')+(b-b')]
              /[(A^2-A'^2)+(q-q')].                (MFR3)

On the compact subset of C x C where the denominator's absolute
value is at least 1/m, this ratio is Lipschitz. Its image is null:
the 4^n square cover maps to at most 4^n intervals of length
C_m 16^(-n), whose total length tends to zero. Take the countable
union over m and the rational pairs. This gives a deterministic
Borel null time set E.

If the denominator in MFR3 is zero, the two velocities are equal.
Such an overlap causes no graph ambiguity, whether or not the
intercepts also agree.

For fixed t>=0 the map A -> A+tA^2 is strictly increasing on C,
with derivative at least one on its containing interval. Thus on
each candidate carrier

    {A+tA^2+qt+b:A in C}

the corresponding A, and hence A^2+q, is unique and Borel in (t,x).
Enumerate the rational pairs and use the first eligible carrier.
Outside E their velocity values agree whenever carriers overlap.
This defines a Borel u with

    V_t=u(t,X_t)         dt dP-almost everywhere.     (MFR4)

The only pathwise exceptional points beyond E are the countable
source/route vertices. No POST-source graph value is assigned.

## MFR3. Every normalized terminal linear projection is Frostman

Fix T<infinity. For real a,b with a^2+b^2=1,

    a X_t+b V_t
      =a A+(at+b)A^2 + aY_t+bU_t.                   (MFR5)

Condition on the entire route. The last two terms are a known shift,
while A retains its original independent Cantor law. The coefficients
of the quadratic polynomial

    P(A)=a A+(at+b)A^2

satisfy |a|+|at+b|>=c_T>0 for 0<=t<=T. Uniformly over these coefficients,
a level strip |P(A)-z|<=r intersects [0,delta] in at most two intervals,
each of length at most C_T sqrt(r), for 0<r<=1.

For completeness, if the quadratic coefficient is bounded below in
absolute value, complete the square; each component of a quadratic
sublevel strip has length at most C sqrt(r). If that coefficient
is small, the linear coefficient is bounded below, and P' is bounded
away from zero on [0,delta]; then the length is O(r), which is even
smaller. These two cases cover the compact normalized coefficient set.

The Cantor interval bound therefore gives

    sup_z P(|aX_t+bV_t-z|<=r)
                           <=C_T r^(1/8),           (MFR6)

uniformly in all normalized (a,b), every deterministic t in [0,T],
and 0<r<=1. The mixture over the independent route preserves the bound.

In particular both X_t and V_t are nonatomic at every deterministic
time. The spatial bound itself is stronger, C r^(1/4), because
A -> A+tA^2 is uniformly increasing.

Thus a whole ordinary graph, actual martingale velocity and repeated
diffuse even source can coexist with a uniform positive Frostman
power for EVERY terminal linear phase projection. This is a
PTC-type UNCONDITIONAL concentration statement, not a claim that
the full target's conditional characteristic assumptions hold.

## MFR4. Both actual source cones remain singular

Before the first source the total incoming velocity is A^2<=delta^2.
Hence the original incoming core |V_pre|<=1/4 has positive source
mass on every retained positive-time interval. More generally the
fixed even source acts at every incoming state throughout the process.

Retain the same source PREconditions and absolute marks for the
positive and negative categories. Their true birth measures still
agree. For small fixed epsilon their actual descendants remain in
the separated global cones V>=3/2 and V<=-3/2 until the next source,
their fixed-age stop or their buffer exit.

The physical currents, exact boundary faces and domination by the
same ordinary base law are inherited by applying the AC chain rule
to the actual paths (X,V). MFR4 and the separated cones again make
the two ordinary descendant occupations mutually singular.

This refinement uses the SAME genuine martingale routes and futures.
It adds no conditioning, change of source, or altered continuation.

## MFR5. Conditional PTC excludes these routes at an explicit scale

The unconditional test MFR6 does not hide the failure of the original
stable floor. At an actual source time s, its entire POSThistory
includes A and the incoming route data. Let v=V_s be the known
POSTvelocity. Use MRT's rational times t_n(s), and choose the known
future age

    u_n=(t_n(s)+t_(n+1)(s))/2-s.

Then c 2^(-n)<=u_n<=C 2^(-n). On the event that no new distinguished
source occurs before s+u_n, the MRT route gives

    |V_(s+u_n)-v|<=D_n,
    D_n=C epsilon 2^(-n^2-n).                       (MFR7)

That event has conditional probability exp(-lambda u_n).
Consequently the actual calibration law satisfies

    P(|V_(s+u_n)-v|<=D_n | POSThistory)
                                  >=exp(-lambda u_n) ->1.   (MFR8)

For any genuine full stable row with fixed structural constants,
conditional PTC instead gives

    P(|V_(s+u_n)-v|<=D_n | POSThistory)
       <=C (D_n/u_n^(1/sigma))^beta
       <=C_epsilon 2^(-beta n^2+O(n)) ->0.           (MFR9)

Here the elapsed age is known at the birth. The same conditional
PTC recursion applies after disintegrating over that history; no
future event is conditioned upon. Equivalently, approximate the
known age by simple ages and use the original absence of jumps
at predictable times. For the bounded-jump inherited model,
FTC adds an independent finite tail after the birth and gives
the same bound up to a harmless factor exp(Cu_n).

Thus spreading MRT's corrections into an admissible full-floor row
cannot preserve its quantitative near-ballistic route on these
scales. The contradiction is already conditional anti-concentration;
one need not infer any ordinary phase density.

A direct coupling formulation is also useful. Couple a calibration
future and any admissible future with the SAME known POSTvelocity.
MFR8--9 imply, with constants enlarged,

    P(|V_cal(s+u_n)-V_adm(s+u_n)|>D_n | POSThistory)
       >= exp(-lambda u_n)
                  -C (2D_n/u_n^(1/sigma))^beta ->1.        (MFR10)

This concerns the super-small D_n scale, not a fixed macroscopic
distance. It does not rule out weak approximation at a coarser
scale, nor does it prove communication for an admissible row.

## MFR6. Exact mark quantization versus finite mark windows

There is also a simple one-step obstruction. A genuine dt dw jump
compensator gives zero expected number of jumps whose increment is
in a predictable singleton, or a predictable countable set.
A correction that lands EXACTLY on a prescribed rational grid
therefore cannot be implemented as one accepted jump of such a row.
Likewise the row has no jumps at a fixed predictable rational time.

For a finite approximation, let a desired nonzero increment have
size comparable to d>0 and allow a receiving window of radius
r<=d/4. The upper stable density gives, over an available time tau,

    E[number of such accepted marks]
                         <=C Lambda tau r d^(-1-sigma).    (MFR11)

The same bound holds for two such windows. It requires the windows
to stay a fixed fraction of d away from zero; it is not asserted
for a window containing the origin. The probability of at least
one accepted mark is at most the displayed expectation.

To keep that probability of order one, this estimate requires

    r >= c d^(1+sigma)/tau.                         (MFR12)

For MRT's d_n approximately e_n/Delta_n and available time of order
Delta_n, the ratio d_n^sigma/Delta_n tends to zero. Therefore
MFR12 alone does NOT prohibit very accurate finite-window rounding:
the available stable activity at the tiny correction scale can be
large. What remains impossible is the exact atomic realization,
and, under the complete lower floor, the entire ultra-small
velocity tube in MFR7. Infinite residual activity cannot be omitted
when making that passage.

This separates the three issues:

- predictable atomic corrections are outside the original
  characteristics;
- finite-window upper-rate feasibility does not preserve exact
  graph coding;
- conditional full-floor concentration excludes the actual MRT
  tube even though the polynomial refinement passes unconditional
  projection concentration.

No claim that every possible non-atomic routing scheme is excluded
has been proved. An admissible same-field communication argument
must still exploit its actual source and residual dynamics.

## Supporting versions

MRT: communication_martingale_rational_route_countermodel.md,
f5b03a34520a5aad7f8f5f201627dc3c0d89bca4.
Independent audit:
pairing_audit_martingale_rational_route.md,
79ca6e58ddebb8326adf9cd4416e9308f5f667a9.

TFC: pairing_two_cone_fertility_geometric_countermodel.md,
955105c3edf959b24dbea591bf27056f69a9e8e4.

PTC: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, conditional PTC1 and PTC5.
FTC: ../2026-11-02-window/current_small_mark_completion_concentration.md,
d15b87dee21c3c77af26452736516fc0854db66d.
