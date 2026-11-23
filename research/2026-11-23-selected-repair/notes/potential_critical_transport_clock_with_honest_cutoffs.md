# The critical transport clock has a polylogarithmic stopped cost

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **CTC37**.
Status: proved stopped/truncated clock estimate, following a suggestion
by `/root`; independent audit requested. Unestimated complementary costs
remain present. No selected-current domination or target conclusion.

## 1. Exact actual-law statement

Use the process, notation and full receiving convention of GTC37,
`potential_global_weighted_transport_clock.md`, frozen Git blob
`83a3e72394cc11b5dd58f8b8d8cd2961c6f4639e`. Its source and the complete
BRC36 and TPD26 antecedents were read. In particular

    h=T-t, X=Y/h^(1+1/sigma), V=W/h^(1/sigma),
    a_1(t)=h^(-1)|V|/(1+|X|)=|W|/(h^(1+1/sigma)+|Y|).

The actual physical process has `dY=W dt` and the full predictable even
stable row between fixed positive bounds. Fix a deterministic calendar
entrance `s_0<T`, an age floor `0<epsilon<T-s_0`, and `L>=1`. Define

    a_(L,epsilon)(t)
        =a_1(t) 1_(t<=T-epsilon) 1_(|X_t|<=L).              (C1)

Then, at every honest stop `S in [s_0,T]`,

    E[ int_S^T a_(L,epsilon)(t)dt | F_S ]
      <= C[(1+log L)^2+log((T-s_0)/epsilon)].                (C2)

The right side is independent of the starting phase and of any observer
or native cap parameter. An additional predictable stopping indicator
`1_(t<xi)` can only reduce the cost, for any actual phase exit `xi`.
The physical process is not killed or replaced by doing so.

## 2. High normalized velocities: sum only the necessary tubes

On the region `|V|>=2C_*(1+|X|)`, use the same dyadic decomposition as
GTC37, with `L_n=2^(n+1)`. On its nth shell the critical spatial weight
is at most `2^(-n)`. GTC's exact tube bound is

    E_S int_S^T h^(-1)|V|1_(|X|<=L_n, |V|>=C_*L_n)dt
                                      <=C L_n(1+log L_n).

Only shells with `2^n<=1+L` meet `|X|<=L`. Thus the high-velocity
contribution to C2 is at most

    C sum_(0<=n<=ceil(log_2(1+L))) (1+n)
                                      <=C(1+log L)^2.       (C3)

The harmless possible final empty shell does not change the bound.
Each tube estimate already retains the actual full stable generator,
the true stopped endpoint and its bounded corrector value. No phase
support assumption is used.

## 3. Complementary cone: the age floor pays the exact logarithm

On `|V|<2C_*(1+|X|)`, the critical clock is at most `2C_*/h`.
Consequently, pathwise, its contribution before `T-epsilon` is at most

    2C_* [log((T-S)/epsilon)]_+
                <=2C_* log((T-s_0)/epsilon).               (C4)

This is the part for which the positive soft-velocity exponent of
GTC37 degenerates at `p=1`. The deterministic age floor is declared
explicitly; no uniform zero-age bound is asserted. C3--C4 prove C2.

## 4. Honest physical localization and polynomial scales

Let `xi_B` be the actual first exit from a physical relative-position
region `|Y|<B`, with its true boundary value retained. For
`t<xi_B` and `h>=epsilon`, one has

    |X_t|<=B epsilon^(-(1+1/sigma)).                         (C5)

Thus C2 applies to the clock stopped at `xi_B` and `T-epsilon`, with

    L=max(1,B epsilon^(-(1+1/sigma))).                       (C6)

This is a bound for the declared PRE-EXIT occupation only. If a later
application uses a full unlocalized current, its cost at/after exit
and the complementary spatial region are still separate obligations.
In particular C6 does not assert that stable paths have bounded support.
The stable jump compensator has not been truncated at any receiving
velocity; the tube corrector estimates were full-tail estimates.

For an explicit asymptotic example, suppose `B_H<=C H^b` and

    epsilon_H>=c H^(-a)(1+log H)^(-r)

for fixed finite `a,b,r>=0` and `H>=2`, on a bounded calendar strip.
Then `log L_H=O(log H)` and C2 supplies

    K_H<=C(1+log H)^2.                                    (C7)

The constants in this statement depend on the DECLARED fixed exponents
and on the actual ellipticity tuple. Exponent growth with `H` or `R`
cannot be hidden in C7.

## 5. Actual gray-height consequence

Use GWC37, `potential_gray_weighted_stopped_clock.md`, frozen blob
`3ae3cb0cb90d78b5b8f84a64a04b5e801043bc72`, with its independently
audited stopping inequality. On the independent pair of the SAME RTO
physical history, let `D_pair` be the sum of the original pooled gray
heights and let `M` be its actual initial expectation plus total
nonnegative source allowance. For `BM/H<=1`, C2 gives

    E int [1-exp(-B D_pair/H)] a_(L,epsilon)(t)dt
      <= C[(1+log L)^2+log((T-s_0)/epsilon)]
                     (BM/H)[1+log(H/(BM))].                 (C8)

Here the letter `B` inside the exponential is the fixed dimensionless
height-band parameter of GWC, not the physical localization radius
`B_H` used in section 4. The literal original height and true jump
crossings are used throughout. On the polynomial scales C7 with a
bounded unscaled budget `M`, C8 is `O((log H)^3/H)`.

A potential for the DECLARED stopped/truncated clock exists on the
same actual law, is bounded by the right side of C2, and has source
minus that clock. It is not uniformly bounded as `epsilon` decreases
and `L` grows. The logarithms are part of its quantitative cost.

## 6. What is still not supplied

The critical clock without either qualification need not have a
uniform conditional cost: GTC37's constant-row ballistic-focus example
already gives a `log M` lower bound as its starting phase grows.

The present result estimates C1 and explicitly stopped versions only.
It does not turn Gaussian-posterior pair sampling into an actual pair
law; it does not compare the selected height-constrained current to
C1; and it does not remove the unestimated exit or outer-region terms.
Those are required before the polylogarithmic error in C8 can be used
in any complete first-zero or native propagation argument.
