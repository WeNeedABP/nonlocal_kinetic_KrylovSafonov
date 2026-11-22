# Forecast-grid clock obstruction with bounded drifts at order at least one

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **FGD35**.
Status: proved auxiliary extension; independent audit requested.

Input: FGC35, `communication_forecast_grid_natural_stable_clock_lower_bound.md`,
exact **cc170f7583048cdc4f324f43def46a08bae7d861**, independently audited in
`../audits/challenge_audit_forecast_grid_natural_clock.md`, exact
**bcbec173124f7733a0dfdc921ada9577285d4743**. The cycle geometry, exact true
receivers, completion event C_N, failure event F_N, and auxiliary duration
U_aux are those of FGC35. This note changes the velocity dynamics during
auxiliary excursions by allowing an adapted drift of fixed magnitude at
most B. It treats **1<=sigma<2** only.

The bounded-drift extension is useful for the DAH35 action set. It does not
extend FGC35's SCE/SNC application: that application has sigma<1/1000,
outside the order range of this note. Neither note establishes arbitrary-
contact communication.

## 1. Statement

Keep the auxiliary even full stable row bounds ell<=a<=M and add a
predictable velocity drift b_s with |b_s|<=B. In a higher-dimensional law,
only the chosen one-dimensional projection of this drift is relevant.
Keep the physical intervals of length Delta and T=N Delta.

For 1<sigma<2 choose one p in (1,sigma). Let

    ell_Delta=max(eta,A Delta^(1/sigma)),

with A fixed sufficiently large. When ell_Delta<=r/1000, the cycle law
satisfies

    E U_aux >=
      [c T (r/ell_Delta)^(sigma-p) P(C_N)
                                - C r^sigma P(F_N)]
                       / [1+B r^(sigma-1)].                 (D1)

Constants depend only on the fixed stable bounds, sigma and p; they do
not depend on eta, r, Delta, N, or the adapted drift policy. A negative
right side is harmless.

For sigma=1 there exists one p in (0,1), depending on ell,M and B,
such that

    E U_aux >= c_B T (r/ell_Delta)^(1-p) P(C_N)
                                      - C_B r P(F_N).       (D2)

Thus if T is bounded below, r is bounded above, B is fixed, and
eta/r and Delta^(1/sigma)/r both tend to zero, a bounded expected
auxiliary clock forces P(C_N) to tend to zero throughout 1<=sigma<2.
The statements are not uniform over drift bounds B tending to infinity.

## 2. Orders strictly above one

Use FGC35's periodic cap g_(r,eta), with 1<p<sigma. The uncapped
one-sided power z_+^p is convex, so its paired generator is nonnegative
for every nonnegative row. In particular it is an admissible choice in
FGC35's cusp construction without requiring p to approach sigma.

The derivative of the cusp is p z_+^(p-1), which vanishes at its edge
and is bounded on the fixed transition interval. The cap has a fixed
smooth interpolation away from the edge. Its positive mollification
therefore satisfies the additional uniform bound

    ||g_(r,eta)'||_infinity <= C r^(p-1),                   (D3)

including the narrow transition bands. The local generator singularity
is integrable since sigma-p<1. FGC35's lower generator bound and D3
give, at every source and for every frozen allowed pair (a,b),

    (L_a+b partial_v)g_(r,eta)
          >=-C r^(p-sigma)-C B r^(p-1)
          =-C r^(p-sigma)[1+B r^(sigma-1)].                (D4)

The auxiliary Dynkin argument uses this sourcewise inequality and hence
permits arbitrary predictable choices of a and b. Successful receivers
still have g=0; the unique failed receiver still has g<=C r^p. Only the
coefficient of E U_aux in FGC35's FG9 changes. Its physical lower bound
FG10 is unchanged. Dividing the resulting inequality proves D1.

## 3. The critical order one

For sigma=1, the cusp must have p<1, so its derivative is not uniformly
bounded as the target band narrows. It is necessary to use the positive
part of the stable generator near the cusp.

At z=1 the same positive-tail estimate as FGC35 gives

    inf_(ell<=a<=M, a even) L_a(z_+^p)(1)
                       >= c ell/(1-p)-C M,                (D5)

for p sufficiently close to one. The constants in the bounded negative
core are uniform in that range of p. Scaling to z>0 gives the lower
bound [c ell/(1-p)-CM] z^(p-1). Since the derivative at z>0 is
p z^(p-1), choose p<1 so close to one that

    c ell/(1-p)-C M >= B p.

Then for every |b|<=B,

    (L_a+b partial_v)(z_+^p) >=0,                          (D6)

at positive sources. At negative sources the derivative and the source
value vanish, while all receiving values are nonnegative. At zero the
source singularity is locally integrable in distributions because p>0.
Positive smooth convolution therefore preserves D6: the frozen row a
and frozen drift b are held fixed while translating the tested function.

Now cap and periodize this power exactly as in FGC35. Near the right
edge of the zero band, the capped h and the translated power agree at
the source, including their first derivatives. The negative part of
their receiving difference lies a fixed positive mark distance away and
has uniformly bounded stable integral. Thus D6 gives the required
lower bound there. The reflected left edge uses the same D6 with drift
-b, which is also admissible. Away from the edges both local second
derivatives and first derivatives are bounded uniformly in eta.

After positive convolution and rescaling, this proves

    (L_a+b partial_v)g_(r,eta) >=-C_B r^(p-1).              (D7)

The scale is unchanged by a fixed bounded drift when sigma=1. The
auxiliary Dynkin sum and the unchanged physical endpoint estimate now
give D2. No bounded derivative of g inside the narrow bands has been
assumed.

## 4. Bounded forces during physical intervals

The original FGC35 physical intervals have no extra force. The same
conclusion also holds for a force u_s, |u_s|<=B_phys, chosen predictably
during a physical interval, with constants depending on fixed B_phys,
provided Delta<=1 and sigma>=1.

The forecast identity acquires the additional term

    int_0^Delta (2-s/Delta) u_s ds,

whose absolute value is at most 2 B_phys Delta. Since Delta<=
Delta^(1/sigma) in this order range, choose A also larger than a fixed
multiple of B_phys. The force displacement is then at most a small
fixed fraction of ell_Delta. In the two cases of FGC35's endpoint
proof, respectively the small stable increment and the single prescribed
stable mark still leave the receiver a fixed multiple of ell_Delta
from the target grid. The force may depend on that noise: its pathwise
displacement bound suffices, so no independence of the force and the
stable increment is required. Constants such as 8,24,25 may be widened
once. The conditional endpoint cost remains

    E g_(r,eta)(next forecast/Delta)
                         >= c Delta ell_Delta^(p-sigma).

The same virtual-endpoint comparison on a true earlier physical stop
charges at most one C r^p failure debit. Thus D1--D2 retain their form.
For a force held constant from the beginning of an interval, its
forecast contribution is simply the deterministic shift
3 u Delta/2; FGC35's original arbitrary-phase lower estimate already
absorbs that shift in every order sigma. The order restriction here
concerns general adapted within-interval forces and the auxiliary
drift estimate, not that elementary constant-force identity.

## 5. Limits of the conclusion

At sigma<1, the negative drift action near a cusp has order
z^(p-1), more singular than the positive stable action z^(p-sigma).
Choosing p close to sigma cannot absorb an arbitrary fixed drift at
all sufficiently small distances. D3 is unavailable because p<sigma<1.
This proof therefore supplies no drift-robust lower clock estimate
below order one.

The theorem concerns actual return to specified narrow forecast bands.
It does not assert that every HSC or DAH contact law has such bands,
that a generic common Markov policy mixes, or that the full research
target has been resolved. Its new content is the exact order-dependent
stability of FGC35's cost under the bounded drifts allowed in DAH35.
