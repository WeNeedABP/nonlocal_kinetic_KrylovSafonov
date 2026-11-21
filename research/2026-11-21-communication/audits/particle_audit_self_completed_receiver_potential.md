# Independent scoped audit of SRP36 v2

21 November 2026 UTC. Auditor: `/root/height_particles`.
**Verdict: NO_GAP_FOUND in the bounded-rate, fixed-slab scope.**

Reviewed `../notes/direct_self_completed_receiver_potential.md`,
blob `39e9e09b630260025d87780473b27827a26996c5`.
Its exact v1 `0638f5934b923b33478074f03b1ebc28b6d226e1` is preserved
by the author under `../versions/`. The v2 clarification requested
by this audit concerns original versus auxiliary-marked filtrations;
the scalar inequalities and Volterra series were unchanged.

The earlier GRC reservoir input was authored by this auditor, while
TRP's new potential argument was independently reconstructed in
`particle_audit_terminal_receiver_potential.md`,
`cbda69429800de2378b7138f3338932836a859bf`. This review independently
checks SRP's NEW completion, post-mark identity, combinatorial formula,
logarithmic-receiver estimate, uniqueness and scale restrictions.
It does not reaudit the entire inherited HSP construction.

## 1. The filtration issue is material and is now resolved explicitly

For a general process adapted only to an enlarged thinning filtration,
its value at a physical jump may depend on whether that jump was selected.
Then the compensator of its selected post-values would require that
selection conditioning; one could not simply use its unconditional
physical receiving expectation as in S12.

SRP v2 instead defines K on ORIGINAL-adapted processes. Independent
auxiliary marks are sampled on the fixed original path. Averaging the
future selected sum first over those marks yields the original future
compensator integral. Conditional on the original present, the already
revealed independent marks add no information about the original future.
Thus K preserves original adaptation. Starting from H, this induction
applies to every Q_n, their convergent sum P, and Hbar.

In particular P at the current physical jump does not depend on its
auxiliary acceptance coin. The actual physical receiving expectation
in S12 therefore is the exact selected-sum compensator, with the
declared factor j w(H_-). The selection continues to use ORIGINAL H,
not the completed height. No future physical law or row changes.

## 2. Volterra bounds and true post-values

For |Y_s|<=f(s) deterministic and nonnegative, the conditional selected
count bound gives |K Y_t|<=c0 int_t^b f(s)ds. Combined with the first
reservoir bound Q0<=C0, induction gives precisely

    Q_n(t)<=C0[c0(b-t)]^n/n!.

The series sum eta^n Q_n consequently converges uniformly on the slab
for every finite eta, is cadlag and bounded, and satisfies

    P=K H+eta K P=K(H+eta P)

by conditional monotone convergence. Iterating the same Volterra bound
on the difference proves bounded uniqueness. The exclusion of a mark
already observed at t is necessary for this strictly ordered Volterra
structure and is present in S2.

At successive selected stopping times, optional conditioning gives
one ordered tuple s1<...<s_(n+1) for each term of K^(n+1)H. A mark s
with k preceding selected marks occurs binomial(k,n) times in Q_n.
Summing eta^n binomial(k,n) gives (1+eta)^k. This reconstructs S10--S11,
including the strict-before convention. All receiving H values are
the actual post-jump values and all expectations are finite by the
already proved reservoir/Volterra bounds.

## 3. Exact completed source and native receiver scope

The fixed-point identity identifies P with the conditional future
sum of TRUE Hbar post-values. Its actual compensator Bbar is in L1,
so the potential decomposition is exactly

    dP=dM-Bbar dt,
    dHbar<=(A-eta Bbar)dt+d(local martingale),

with the original decreasing compensator retained. The complete
post-potential P' remains in Hbar' at physical jumps. Other potential
jumps and continuous martingale variation remain vertical and are
handled by the complete convex product formula.

Nonnegativity and terminal P_b=0 give Hbar>=H and Hbar_b=H_b.
Original own-height native trace and compatible native common-receiver
sum lower bounds are therefore inherited. For decreasing convex g,
the completed negative height source has the positive product sign
eta[-g'(Hbar)]K Bbar. This uses the full original row in the remaining
receiving conjugate and does not assert evenness of a subtracted channel.

## 4. The new logarithmic-receiver estimate

For a=1+h and y=1+h', the bounded rational-reservoir debit is

    D1=y/a^2-2/a+1/y=(h'-h)^2/[(1+h)^2(1+h')].

The inequality log(y/a)<=y/a-1 gives

    (log y)/a<=D1+(1+log a)/a-1/y<=D1+1.

The last step uses (1+log a)/a<=1 for a>=1. This verifies S19
globally, including small receivers and arbitrarily large overshoots.
Multiplication by the base-channel acceptance, followed by the actual
bounded rational concavity ledger and selected count, proves

    K log(1+H)<=phi_1(H)+(A+c0)(b-t).

Thus the larger logarithmic sender still pays logarithmic receiving
values without an entrance first moment. This estimate is being used
to prove integrability of the new potential; it does not create an
independent second reservoir budget in a later current calculation.

## 5. Second-potential completion and its precise growth

For the logarithmically thinned K, TRP gives
Q0<=2log(1+H)+2C(b-t), C=A+c0. Applying K and the preceding estimate,

    Q1<=2phi_1(H)+2C(b-t)+C c0(b-t)^2<=D0.

The factor in the last term follows from
2C c0 int_t^b(b-s)ds=C c0(b-t)^2. Every higher Q_n has the factorial
bound starting at this bounded Q1. Hence

    P<=2log(1+H)+2C(b-t)+eta D0 exp[eta c0(b-t)].

The tail after Q0 is uniformly convergent. The specified initial
logarithmic moment makes P_a integrable and permits the exact
completed compensator representation. On a bounded path interval,
the original finite cadlag H also makes the displayed upper bound
finite simultaneously in time.

For uniqueness within the stated deterministic logarithmic-growth
class, K of a difference is bounded by the S20/count estimates.
The fixed-point equation therefore makes the difference itself bounded;
the already verified factorial uniqueness argument applies.

## 6. Scale limits and verdict

For fixed physical scale r and slab length O(r^sigma), the factors
c0(b-a) are bounded structural quantities and the displayed bounds
have the natural scale claimed. The dependence on eta is genuinely
exponential. A new slab has a new upward potential reset, and a
discounted potential has its additional P/ell source; neither is
erased by self-completion.

This audit does NOT extend the all-eta factorial assertion to an
unbounded instantaneous diagonal rate. A bounded conditional TOTAL
clock of the newer DCP36 type provides an L-infinity operator norm;
by itself that gives a small-norm Neumann condition, not the finite
rate factorial estimate S6. Such an extension must be stated and
proved separately.

The audited result pays actual augmented receiving heights on the
unchanged law with the precise original sender weight. It does not
lower-bound normalized posterior channel mass, remove native legal
exit terms, or prove the unrestricted target.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
