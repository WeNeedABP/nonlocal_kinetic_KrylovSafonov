# The integrated fine budget and a general amplification criterion

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **GAC**, version 2.
Version 1 is preserved at
versions/integrated_fine_budget_and_general_amplification_criterion_v1.md,
exact blob ee6c60eed952103b82c8b2f95310c1688a028459.
This version adds the independently checked scalar sharpness test.
Status: proved abstract comparison theorem applied CONDITIONALLY to the
native Brier current. Independent written audit requested. The actual
heterogeneous-current premise is still unproved.

LFB supplies a finite integral of the actual fine Brier risk over the
logarithmic copy scale. This permits a larger class of comparison clocks
than a single coefficient-one logarithm. The exact criterion is divergence
of the reciprocal amplification integral. No new current inequality is
asserted.

## 1. Keep the native population, field and errors fixed

Use the SAME fixed source-age h_0 ordinary/recent law, original immutable
bit, true stopped field, observed birth coordinate and bounded common
birth restriction as LFB version 2. The focal horizons are L in
[L_0,2L_0]. Put

    B_(alpha,L)(tau)=int P u(1-u),   u=E[F|birth, copied output],
    bar B_alpha(tau)=int_(L_0)^(2L_0) B_(alpha,L)(tau)dL.

The established statements are

    int_(z_0)^(c_*/alpha) bar B_alpha(exp(-z))dz <= C,       (GAC1)
    int_(L_0)^(2L_0) R_(alpha,L)([tau_min,L])dL
                                                    <= C sqrt(alpha),
                                                               (GAC2)
    int_(L_0)^(2L_0) B_(alpha,L)(L)dL >= b_*>0,             (GAC3)
    0<= B_(alpha,L)(L)<=C_B.                               (GAC4)

GAC1 is LFB8, not merely its weaker pointwise C/z consequence.
GAC2 is LFB21. Its nonnegative error measure includes the full actual
small-mark live-field cross, complete large-mark cross, clipped field
variation and true exits. The exact half common defect is retained in
the residual H_B=Z_B-(1/2)D_B,common. The fixed-age source contributes a
fixed bounded multiple of B. GAC3 is the genuine product-birth coarse
face. GAC4 follows from bounded cohort mass.

All four statements concern one actual native family. The source age is
fixed while the copy floor varies. There is no change of prior and no
replacement of the receiving field by its immutable bit in the current.

Choose a fixed tau_0=exp(-z_0)<L_0/2 inside LFB's fine range.

## 2. General clock and its amplification

Let Gamma>=0 be a fixed locally integrable function on (0,tau_0].
Extend it by zero for tau>tau_0; a finite nonnegative clock on that
remaining compact interval can be included in A below. Define

    G(z)=exp[int_(exp(-z))^(tau_0) Gamma(tau)dtau],
                  z>=z_0.                                (GAC5)

Then G is continuous, nondecreasing and at least one; G(z_0)=1.
Let

    H(Z)=int_(z_0)^Z dz/G(z).                              (GAC6)

The general sufficient condition is

    H(Z) tends to infinity as Z tends to infinity.         (GAC7)

The fixed Gamma assumption is convenient, not a claim of uniformity
over arbitrary alpha-dependent clocks. A chosen alpha-dependent
envelope is also admissible if every bound and divergence used below
is verified for that same family.

Suppose the actual Brier residual obeys the upper measure inequality

    H_(B,alpha,L)(tau)dtau
       <= [A_(alpha,L)(tau)+Gamma(tau)] B_(alpha,L)(tau)dtau
                                                +de_(alpha,L)(tau),
                                                               (GAC8)

where A>=0 and e is a nonnegative finite measure. Include the fixed-age
source coefficient in A. This is the unproved mathematical premise.

For tau<=tau_0 set mathcal G(tau)=G(log(1/tau)); for tau>tau_0 put
mathcal G(tau)=1. Assume, on the chosen common positive floor,

    mathfrak e_alpha
       :=int_(L_0)^(2L_0) int_[tau_min,L]
                           mathcal G(tau) de_(alpha,L)(tau)dL
                                                    tends to zero.
                                                               (GAC9)

Initially assume the total nonnegative A-clock is bounded by one fixed
constant for all horizons. Section 5 replaces this by tightness.

## 3. Choose the minimum floor before the classical limit

There exists a deterministic Z_alpha tending to infinity such that

    Z_alpha<=c_*/alpha,
    sqrt(alpha) G(Z_alpha) tends to zero.                  (GAC10)

One explicit choice, for small alpha, is as follows. Let
Z_cap=alpha^(-1/2), and let Z_cross be the first z>=z_0 for which
G(z)=alpha^(-1/4), or infinity if there is no such z. Put

    Z_alpha=min(Z_cap,Z_cross),   tau_min=exp(-Z_alpha).    (GAC11)

Continuity and monotonicity ensure G(Z_alpha)<=alpha^(-1/4).
The threshold and cap both go to infinity, so Z_alpha does too.
For small alpha, Z_cap<=c_*/alpha. Therefore the native error,
even with its full worst-case amplification, is at most C alpha^(1/4).

For EACH alpha fix tau_min before removing the original classical,
inner-cutoff and true-exit errors. All deterministic floors
exp(-z), z_0<=z<=Z_alpha, then lie in one compact positive-floor
interval on which the same-law identities hold. No rate for j(alpha)
is asserted, and no floor is chosen from a trajectory or after a
classical limiting sequence.

## 4. Average the exact comparisons with reciprocal amplification

Gronwall from each deterministic floor exp(-z), retaining the complete
native and extra errors, gives

    bar B_alpha^coarse
       <= C G(z) bar B_alpha(exp(-z))
          +C G(Z_alpha) sqrt(alpha)
          +C mathfrak e_alpha.                            (GAC12)

The bounded A-clock controls every subinterval because A>=0.
An error born at tau is amplified by at most C mathcal G(tau);
this proves the location-sensitive term GAC9. The native R is
given its full worst-case factor G(Z_alpha).

Average GAC12 over z with the probability measure

    dz/[H(Z_alpha)G(z)],       z_0<=z<=Z_alpha.

Using GAC1, one obtains

    bar B_alpha^coarse
       <= C/H(Z_alpha)
          +C G(Z_alpha) sqrt(alpha)
          +C mathfrak e_alpha
       <= C/H(Z_alpha)+C alpha^(1/4)+C mathfrak e_alpha
                                                    tends to zero.
                                                               (GAC13)

This contradicts the positive coarse face GAC3. Thus GAC7--9 are
sufficient to close the unchanged native contradiction route.

The initial endpoint z_0 is FIXED. Taking it to be a fixed power of
1/alpha is unnecessary and would discard the divergence needed for
some clocks in the examples below. Floors near z_0 need not individually
have vanishing risk: their contribution is paid by the finite integrated
budget divided by H(Z_alpha).

## 5. Uniform tightness of the remaining horizon clock suffices

Put a_(alpha,L)=int_(tau_min)^L A_(alpha,L)(tau)dtau.
It suffices that

    lim_(K->infinity) sup_alpha
       |{L in [L_0,2L_0]: a_(alpha,L)>K}|=0.               (GAC14)

For each fixed K, restrict only the FINAL integration in L to
the common good set a_(alpha,L)<=K. This same set works for every
floor in Section 4. Nonnegative fine and error integrals on it are
bounded by the whole-strip quantities already established.
On the complementary set use GAC4. The result is

    bar B_alpha^coarse
       <=C exp(K)[1/H(Z_alpha)+alpha^(1/4)+mathfrak e_alpha]
           +C_B |{L:a_(alpha,L)>K}|.                       (GAC15)

First take alpha to zero for fixed K, then let K increase.
This is a truncation of horizon integration after the same-law
identities; it does not condition or reweight the physical prior.

## 6. Critical iterated logarithms are included

Write ell(tau)=log(C_0/tau), with C_0 so large that all logarithms
displayed below are positive on (0,tau_0]. Constants in G are harmless.

For Gamma=kappa/[tau ell(tau)],

    G(z) comparable to (1+z)^kappa.

The reciprocal integral diverges precisely when kappa<=1. This
recovers LFB's coefficient-one case. For kappa=1 the explicit choice
Z_alpha=alpha^(-r), 0<r<1/2, yields the familiar
O(1/log(1/alpha))+O(alpha^(1/2-r)) comparison.

A strictly larger clock is also admitted:

    Gamma(tau)=1/[tau ell(tau)]
              +1/[tau ell(tau) log ell(tau)].             (GAC16)

Now G(z) is comparable to (1+z)log(C+z), and

    H(Z) comparable in its divergent part to log log Z.

With Z_alpha=alpha^(-r), r<1/2, the amplified native error is
O(alpha^(1/2-r)log(1/alpha)), which tends to zero; the fine term is
O(1/log log(1/alpha)). The extra error still needs its actual
mathcal G weight. No unweighted vanishing assumption is substituted.

More generally, for any fixed finite n, add the terms

    1/[tau ell(tau)],
    1/[tau ell(tau) log ell(tau)],
    1/[tau ell(tau) log ell(tau) log log ell(tau)],
    ... through n factors in the denominator.             (GAC17)

Take C_0 large enough that all iterates are defined and positive.
The amplification is the corresponding product of z and its first
n-1 logarithms, and H has the divergent n-th iterated logarithm.
A fixed power cap Z_alpha=alpha^(-r), r<1/2, still pays all the
native errors. These are finite-depth statements with fixed constants;
no limit in the number of iterates is claimed.

This enlarges the sufficient interface. It does not establish
GAC8 for any of these clocks.

## 7. A scalar sharpness test, not a native counterexample

If instead J=int_(z_0)^infinity dz/G(z)<infinity, these scalar data alone
cannot force every positive coarse face to vanish. Indeed, choose a
constant c>0 with c<=1/4 and cJ below the allowed fine-budget bound.
For tau<=tau_0 put

    E(tau)=c/G(log(1/tau)),

and set E=c for tau>=tau_0. Then

    dE/dtau=Gamma(tau)E(tau),

exactly on every positive-floor interval, and all error measures vanish.
Its coarse face is c>0, while every native-range truncation satisfies

    int_(z_0)^(c_*/alpha) E(exp(-z))dz <= cJ.

Because 1/G is nonincreasing and integrable,

    z/G(z) <=2 int_(z/2)^z du/G(u) tends to zero.

Thus this example also obeys a pointwise C/z fine bound; at z=c_*/alpha
its value is even o(alpha). Its existence concerns insufficiency of
these scalar bounds. It provides no actual kinetic law, product-birth
evolution, original pointwise PDE, or physical sender realizing this
clock. It is not a target counterexample. If a particular coarse lower
constant c_0 and budget C are prescribed numerically, this particular
example additionally needs c_0 J<=C; no universal assertion for
incompatible prescribed constants is intended.

For a single logarithmic clock, kappa>1 gives the explicit example
E comparable to z^(-kappa). For
Gamma=1/(tau ell)+b/(tau ell log ell), reciprocal amplification
converges precisely for b>1. These delimit what follows from the
integrated fine budget alone, without additional native information.

This scalar check was independently reconstructed by
/root/repository_recovery.

## 8. Scope of the criterion and remaining research

The current must still be the COMPLETE actual sender current with
half of the structural common defect retained, on the original
fixed-horizon native family. A frozen source, a refitted posterior
or a separately designed controlled law cannot be inserted into GAC8.

The comparison theorem uses the fine integral, the native error and
a clock envelope. It gives no control for a generic C/tau envelope:
then G(z) grows exponentially and its reciprocal integral converges.
Nor does it repair an unestimated ballistic birth or a missing
same-law compatibility condition.

The next mathematical task remains to derive GAC8, with a clock
satisfying GAC7 and an error satisfying GAC9, from the actual PDE,
transport and source chronology. A direct native communication or
positive-overlap theorem would be an alternative route.

Exact sources:
- LFB version 2, integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- CGO, subcritical_logarithmic_clock_and_optimized_native_floor.md,
  c803b5d3eb2d358bc4b5345ff21143fd3bada4ed, root audit
  fefa8ea41906104c726a59359e58b8173e6f621b.
- CGD, regularized_color_gradient_defect_and_floor_independent_live_payment.md,
  339b9379c796492031a1436546be9062e866fc4d, audit
  185752ba1ffbb634798906207515c049f4d294a7.
- BRCI, bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a, audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8.

Written through the functioning GitHub connector during the executor
outage. No local numerical execution or target resolution is claimed.
