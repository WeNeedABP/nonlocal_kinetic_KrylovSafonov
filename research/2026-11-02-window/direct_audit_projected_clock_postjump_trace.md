# Independent audit of exact postjump pairing for projected clocks

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: rank_projected_clock_postjump_trace.md,
3eb61c90a32efa5d1acb778b856aa16cab8b3d36.
Outcome: NO_GAP_FOUND in the fixed-h and finite-category scope.

## 1. The actual test has the required stopping-time increment estimate

For U_h=h T_h^f, split the product increment as

 [U_h(S+r)-U_h(S)]phi(S+r,Z_(S+r))
        +U_h(S)[phi(S+r,Z_(S+r))-phi(S,Z_S)].

The first expectation is bounded using exact exponential decay and the
bounded-intensity count increment; U_h(S)<=||f||N_S. The second uses
only deterministic global Lipschitz bounds for the smooth compact test,
conditional velocity bracket, and X'=V. This gives precisely
C_h sqrt(r)(1+N_S)(1+|V_S|), for r<=1. It is a statement about the ACTUAL
forward tag and phase, not the nonlinear posterior germ.

At inverse levels of an adapted increasing clock, the sampled time is a
genuine stopping time and an atom is sampled at its poststate. Integrating
the preceding conditional estimate over levels gives PJP6. The product
(1+N_T)(1+V_T^*) is L2: Holder uses the inherited sixth velocity moment
and finite count moments. Cauchy--Schwarz with the uniform terminal L2
clock bound therefore gives a uniform right-average error. The same
argument applies to PCA's adapted cadlag limit clock. Time buffers or a
fixed slightly larger horizon remove terminal crossing issues.

## 2. Weak clock convergence can now be tested at the postvalue

For fixed averaging width delta, the random future average is absolutely
continuous in time. Its derivative and endpoint values are L2 tests, with
fixed-delta bounds by a source count. Integration by parts thus passes
PCA's weak time/endpoint L2 convergence. The uniform right-average error
then tends to zero as delta decreases, on both sides. This proves the
exact fixed-h postvalue pairing PJP8.

This is stronger than deterministic Portmanteau. Adapted stopping-time
freezing rules out the possible loss at a genuine unpredictable phase
jump. No false claim that arbitrary cadlag tests pair continuously with
weak Stieltjes measures is made.

## 3. Ordered age limits and atom identification

RCT/SCF identify the ell limit at fixed h with the actual source temporal
germ. Only afterwards is h sent to zero. Actual finite source counts
make U_h converge to its current mark at a true source and to zero at
every other fixed time; N_T C_T is integrable. The coherent marked
entrance kernel converges in source L1. Therefore the two limits give
PJP9 as an equality of finite phase-time/mark measures.

Conditioning the actual coins on the full phase path then gives exactly

 kappa_src^A({0},dw)=p_A theta_A delta_(v-u)(dw),
                         m0^A=p_A theta_A.

Both the postphase probability p_A and the jump-characteristic fraction
theta_A are the actual ones already identified in EJC/MEL. No past row
value has been replaced by a continuous approximation. The exact equality
still permits theta_A=1 and the annular scalar optimizer m0^A=p_A.

## Scope

The constants in forward freezing depend on h. The result gives no
uniform h-dependent rate, no small-mark exhaustion bound, and no spatial
receiving derivative. It identifies the entrance-atom obstruction with
a definite part of the new clock's jump measure; it does not remove that
jump part or turn the clock limit into a continuous one.

## Addendum: full age--mark kernel equality

Revision 0a3203e99e7ad299e974b7c7f9655329772468cb adds PJP12. I checked
it separately: N_T^A C_T^B is integrable, so the actual age--mark measure
sampled by C^B has a finite conditional kernel. The already proved fixed-h
identity identifies all rational-rate Laplace/continuous-mark transforms
with the source entrance kernel. A common countable core and uniqueness
of finite measures give equality of the full kernels, not just their
zero-age atoms. This remains the C-clock past bridge, not automatically
the actual source past bridge. NO_GAP_FOUND for the addition.
