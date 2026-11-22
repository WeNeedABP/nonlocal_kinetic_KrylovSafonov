# Independent audit of the forecast-grid natural-clock obstruction

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Source: `../notes/communication_forecast_grid_natural_stable_clock_lower_bound.md`,
exact Git blob **cc170f7583048cdc4f324f43def46a08bae7d861** (FGC35).

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** No source edit was
requested. This proves a quantitative cost of repeatedly returning to narrow
periodic forecast bands by genuine zero-drift stable excursions. It does not
prove a general contact-set overlap theorem or the target Hölder estimate.

## 1. One-sided power and its periodic cap

Fix the exponent p strictly below sigma and sufficiently close to sigma.
At a positive source the negative paired integral of the one-sided power is
uniformly bounded as p increases to sigma, whereas its positive far-tail
integral diverges like 1/(sigma-p). Hence the claimed lower inequality holds
for every row in the fixed even ellipticity class. At negative sources the
function vanishes and every receiving increment is nonnegative. The stated
choice sigma-p<1 makes the source singularity locally integrable, so positive
smooth convolution is legitimate.

The convolution argument freezes one admissible row a(w) while translating
the tested function. It does not translate the coefficient field and does
not require regularity in a source variable.

For the periodic cap h near its right zero-band edge, h and the translated
global one-sided power agree at the source and at all nearby right receivers.
Receivers beyond the left edge can only increase h relative to that power.
Every negative difference occurs a fixed positive mark distance from the
source; its stable integral is bounded uniformly in the narrow-band width.
Reflection gives the other edge. The remaining interpolation region has
uniformly bounded local second derivatives. These observations establish the
uniform negative generator bound before convolution. Convolution retains
both the exact zero sub-band and the positive lower bound beyond four band
widths. Rescaling gives precisely r^(p-sigma), with no hidden dependence on
eta. Integrating out perpendicular marks gives the same statement for any
one-dimensional projection of a multidimensional row.

## 2. Cost of one completed physical interval

The exact identity

    (X_Delta+Delta V_Delta)/Delta
      = x/Delta+2v+int_0^Delta (2-s/Delta) dJ_s

has the correct factor 2 and a stable noise of intensity comparable to
Delta. For an initial forecast at distance at least 8 ell_Delta from the
grid, a small stable increment gives payoff at least c ell_Delta^p with
fixed probability. This dominates the required Delta ell_Delta^(p-sigma)
because Delta ell_Delta^(-sigma) is bounded by the fixed choice of A.

For an initial forecast within 8 ell_Delta of a grid point, one positive
mark of size between fixed multiples 24 and 25 of ell_Delta, together with
no other large mark and a small compensated remainder, has probability at
least c Delta ell_Delta^(-sigma). Its receiver stays a fixed multiple of
ell_Delta away from every grid point. The assumption ell_Delta<=r/1000
prevents wrapping into a neighboring band. The large-mark event and the
small-mark remainder are independent under the constant stable reference;
the remainder variance and a sufficiently large A give the required
uniform lower probability. Thus the endpoint estimate is uniform over
every previous, possibly adaptively chosen, forecast phase.

## 3. Actual excursions and failure accounting

The auxiliary test is smooth, bounded, and periodic. For each fixed r,eta
its full generator is bounded, while its lower bound is uniform in eta.
Stopped Dynkin therefore applies under finite expected auxiliary duration.
A successful auxiliary return has exactly zero terminal test value. A
failed return has value at most C r^p. Since failure terminates the entire
law, summing over actual auxiliary starts charges this terminal value only
once. The resulting upper sum is FG9.

For a physical interval stopped early, extending its reference increment
after the actual stop is only a conditional calculation of the uninterrupted
stable endpoint. On a completed interval this equals the actual endpoint.
On the unique first physical failure the discrepancy is bounded by C r^p.
It does not alter a receiver in the actual law. Survival to each cycle
start has probability at least the probability of full N-cycle completion.
Consequently summing the conditional lower endpoint costs gives FG10 with
one failure debit, rather than N failure debits.

Combining the sums and dividing by r^(p-sigma) gives

    E U_aux >= c T (r/ell_Delta)^(sigma-p) P(C_N)
                              - C r^sigma P(F_N).

The power r^sigma in the failure term is correct. Initial auxiliary work
may be omitted because its duration is nonnegative; a failure there only
decreases the completion probability. Infinite expected duration makes the
claimed lower bound automatic.

## 4. Forecast-code application and exact scope

I checked the SCE35 and SNC35 receiver definitions. At each mesh reset their
first velocity coordinate lies within eta of one of the two half-offset
forecast lattices. Their union is a lattice of spacing r/2, so the same
periodic test applies without a color-dependent choice. For r=Delta,
eta=Delta^1000 and sigma<1/1000, eventually

    max(eta,A Delta^(1/sigma)) = eta.

The main cost therefore grows as
Delta^[-999(sigma-p)] times the completion probability, while the failure
debit is O(Delta^sigma). Bounded expected natural clock and positive
limiting completion probability are incompatible for these endpoint bands.

This is independent of the already audited global-source and native sharp-
modulus failures of those codes. It also has a distinct limitation: DAH35
adds a continuous auxiliary drift, whose action on the narrow cusp is not
controlled by the stable lower-generator bound when sigma<1. The source
correctly excludes that action set. Arbitrary HSC contacts need not be
periodic bands, so no unrestricted no-segregation or communication conclusion
follows from the audited theorem alone.
