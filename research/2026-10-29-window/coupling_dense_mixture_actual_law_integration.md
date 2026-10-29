# Dense spatial singularities for finite actual scalar stable laws

Date: 2026-10-29. Author: /root/coupling.
Status: integration theorem proved below from the independently audited
inputs named below; independent review of the integration is requested.

## DMI1. Inputs and scope

This note combines three explicitly separate inputs:

* NSA in `coupling_nonlocal_adjoint_non_l2_stationary_density.md`, frozen
  Git blob `292227a25792001eea041490b653049cc5182ca5`: for gamma=11/4 and
  all sigma sufficiently close to two from below, an exact positive
  homogeneous stationary adjoint density mu for an autonomous scalar
  increment-even stable row a(x,v), with 0<a_*<=a<=a^*.
* NTP in `trace_nonlocal_tempering_bounded_potential.md`, frozen Git blob
  `d1211bfccf13ce382aa6177521c0f0328aa5de91`: when 2<gamma<1+sigma,
  the weight w=sqrt((1+v^2)/(1+x^2+v^2)) produces a probability density
  q=Z^(-1)w mu satisfying L_a*q=Bq, |B|<=C, and integral Bq=0.
  The independent audit is `coupling_audit_trace_nonlocal_tempering.md`,
  frozen Git blob `dc9c5f6a7109bdecea3ec528bd24119934fe70f5`.
* NSR2 in `root_nonlocal_subsolution_realization.md`, frozen Git blob
  `e0d60aaaa37b3b0b3fa403748f12b392847bdce1`: every such bounded
  potential supplies, on any finite time horizon, an actual conservative
  martingale law for the EXACT Borel coefficient a, whose marginals
  lie between e^(-Ct)q and e^(Ct)q. The theorem itself uses the explicitly
  cited nonlocal superposition theorem and a bounded inverse-survival
  martingale. The independent audit is
  `binary_nonlocal_subsolution_realization_audit.md`, frozen Git blob
  `bdb10d869d380c1dd01df7823a84e4e4bb6e6570`, verdict NO_GAP_FOUND.

The operator may contain the positive normalization 2-sigma; keep it
fixed in every occurrence. The resulting laws have full stable jumps.
No bounded-jump reduction, smooth initial density, high initial moments,
or immutable label is asserted here.

## DMI2. A small positive initial phase moment

Let p=1+sigma and 2<gamma<p. The NTP density satisfies, up to fixed
positive comparison constants,

    q(x,v) comparable to
      sqrt((1+v^2)/(1+x^2+v^2))
                   (|x|^(1/p)+|v|)^(-gamma).       (DMI2.1)

For X=|x|>=2, split the velocity integral at 1, r=X^(1/p), and X.
The intervals |v|<=1, 1<|v|<=r, r<|v|<=X, and |v|>X give respectively

    C X^(-1)r^(-gamma),
    C X^(-1)r^(2-gamma),
    C X^(-1)r^(2-gamma),
    C X^(1-gamma).

Since gamma>2 and p>1, the last term is no larger than a constant times
the middle terms. Thus the spatial marginal has the upper bound

    integral q(x,v)dv<=C X^(-1-(gamma-2)/p), X>=2. (DMI2.2)

For V=|v|>=2, NTP's three spatial regions give

    integral q(x,v)dx
               <=C V^(1-gamma)(1+log V).          (DMI2.3)

The phase origin is locally integrable. Equations DMI2.2--3 imply

    integral (|x|^beta+|v|^beta)q(x,v)dx dv<infinity
       for every 0<beta<(gamma-2)/p.              (DMI2.4)

This interval is nonempty and lies below both one and sigma. For
gamma=11/4, one may for example choose beta=1/8 uniformly for the
orders sufficiently close to two under consideration. These are small
positive moments, not an assertion of any large-moment bound.

## DMI3. Dense positive mixture and exact coefficient averaging

Enumerate a countable dense subset {xi_n:n>=1} of R. Choose positive
weights epsilon_n with sum epsilon_n=1 and

    sum epsilon_n |xi_n|^beta<infinity.            (DMI3.1)

For instance normalize 2^(-n)/(1+|xi_n|), since beta<1. If only a bounded
spatial interval is of interest, one may instead take bounded dense
centers and weights 2^(-n).

Translate only position:

    q_n(x,v)=q(x-xi_n,v),
    a_n(x,v)=a(x-xi_n,v),
    B_n(x,v)=B(x-xi_n,v).

Transport and the stable velocity operator commute with these spatial
translations, so L_(a_n)*q_n=B_n q_n and integral B_n q_n=0. The same
ellipticity and potential bounds hold for all n. Define

    qbar=sum_n epsilon_n q_n,
    abar=(sum_n epsilon_n a_n q_n)/qbar,
    Bbar=(sum_n epsilon_n B_n q_n)/qbar.           (DMI3.2)

Tonelli's theorem gives integral qbar=1 and qbar<infinity almost
everywhere. On its null exceptional set choose any admissible coefficient
and bounded potential values. Positivity of q_n elsewhere makes the
ratios well-defined, Borel, and bounded as

    a_*<=abar<=a^*,      |Bbar|<=C.                (DMI3.3)

For a compact smooth physical test, its transport term and stable
generator are globally bounded. Consequently all series can be passed
through the distributional pairing using q_n in L1 and the uniform
coefficient bounds. This proves the EXACT identities

    I_sigma(abar qbar)-v partial_x qbar=Bbar qbar,
    integral Bbar qbar=0.                         (DMI3.4)

Thus the scalar coefficient class is closed under this density-weighted
mixture, even though the coefficients of the individual translated
laws are different. This construction averages the forward fluxes;
it does not assert that a mixture of previously chosen path laws itself
has the required single state coefficient.

Because beta<=1, the inequality |x+xi_n|^beta<=|x|^beta+|xi_n|^beta,
DMI2.4 and DMI3.1 prove a finite beta moment for qbar.

## DMI4. Every open spatial interval fails L2

Write b=(gamma-1)/p. NTP gives constants c,delta>0 such that

    integral q_n(x,v)dv>=c |x-xi_n|^(-b)
                       whenever 0<|x-xi_n|<delta. (DMI4.1)

For gamma=11/4 and sigma<2 sufficiently close to two, 1/2<b<1.
Every nonempty open interval J contains some xi_n in its interior.
The marginal of qbar is at least epsilon_n times the right side of
DMI4.1 on a smaller interval around xi_n. Its square therefore has
infinite integral on J. This remains true although qbar has finite
total mass and a small positive phase moment.

Apply the audited NSR2 ONCE to qbar, abar and Bbar. It gives an actual
conservative law P with the exact autonomous Borel scalar coefficient
abar and, for every deterministic t in its finite horizon,

    e^(-Ct)qbar dz<=P_t(dz)<=e^(Ct)qbar dz.        (DMI4.2)

In particular its marginals have densities, and no spatial marginal
belongs to L2 on any nonempty open interval. The conclusion also holds
for time-integrated spatial occupation on every nondegenerate time
interval: its density dominates a positive constant times the spatial
marginal of qbar. Equivalently, no open time--space rectangle has an
L2 spatial occupation density, whether L2 is required time-slice by
time-slice or after integration in time.

## DMI5. Consequences and exact limitations

The construction rejects a universal claim that every finite actual
uniformly stable kinetic law has an open patch of L2 spatial density,
even with a small positive initial phase moment. It also rejects any
unconditional pressure estimate that would imply that claim for all
such laws. It does not decide an estimate with additional specified
initial-data hypotheses, moment requirements, or a bounded-jump
generator.

The law starts from the explicitly singular density qbar. It is not
a two-anchor law, and its initial density is not asserted smooth or
bounded. Full stable laws have their own large-jump moment restrictions.
Conditioning the initial state, deleting large jumps, or conditioning on
no large jump does not automatically preserve DMI4.2; each proposed
strengthening requires a new proof. The construction carries no binary
tag and supplies no near-binary profile or classical backward solution
violating the target estimate.

The coefficient is autonomous and scalar in d=1, a proper class for
which the repository already has Holder regularity. Hence this result
is a diagnostic that a universal forward L2 route is stronger than the
requested backward Holder theorem; it is not evidence against that
theorem.
