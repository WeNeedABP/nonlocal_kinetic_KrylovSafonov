# A true large-gray-jump payment when position is retained exactly

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **RGP27**, version 1.
Status: candidate auxiliary receiving estimate; independent audit requested.
The unrestricted target remains unresolved.

The common actual receiving flows do provide a stronger estimate than
total gray mass in one precise observation interface. Observe physical
time and X EXACTLY, and add Student noise only to V, with tail exponent
d+sigma matching the original stable measure. The receiving debit of
gray jumps at least as large as the observation width is a positive
power of the actual own-color exit error. Its constant is independent
of that width.

This does not price small or continuous gray exits, does not permit
blurring X, and is not a time-current theorem for the position-resolved
Brier functional. It therefore does not close GEC's full-phase Gaussian
clock. It isolates a genuine actual-flow counterpart mechanism that
is absent from GRD's finite-measure calibration diagnostic.

## 1. Actual sender disintegration and true gray receivers

Use an actual law with immutable original bit I and a common actual
gray receiver set E_t in phase space. On the alive sender population,
the velocity row has the original bounds

    0<lambda<=q_t(w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.                 (RGP1)

Increment evenness is part of the original model, but the estimate
below uses only these upper and lower bounds. A predictable-history
row is allowed by keeping that history in the sender disintegration.

At a fixed ordinary time t, disintegrate the alive colored phase law
over its total X marginal m_t(dx). Let nu_i^(t,x)(dv,dhistory) be
the two conditional sender measures, with their masses summing to one
for m_t-almost every x. The exact position x is an observed variable.
The total probability/finite-mass normalization is absorbed into m_t.

At a gray receiver `(x,v') in E_t`, define the FULL jump densities

    k_i(t,x,v')
      =int q_t(history,v'-v)|v'-v|^(-d-sigma)
                                      dnu_i^(t,x)(v,history),

    a_i(t,x,v')
      =int_(|v'-v|>=epsilon)
          q_t(history,v'-v)|v'-v|^(-d-sigma)
                                      dnu_i^(t,x)(v,history). (RGP2)

Their actual measures are `1_E dt m_t(dx) k_i dv'` and
`1_E dt m_t(dx) a_i dv'`. The latter is the part with incoming
jump size at least epsilon. This is the literal first-gray-exit
compensator, not a reset from an arbitrarily replaced prior.

The integral over all actual gray jump exits is finite because a
path is removed at most once. The full k_i may initially be viewed
as extended nonnegative densities; all ensuing estimates apply
almost everywhere on the finite actual receiving measure. The
large-jump a_i have finite ordinary-time rate. Continuous hitting,
initial removals, and separately classified box exits are not included
in RGP2.

Let f(t,x,v') in [0,1] be the same original native field at the TRUE
receiver, and set

    e(t,x,v')=f k_0+(1-f)k_1,
    E_exit=int e 1_E dt m_t(dx)dv',
    K_large=int (a_0+a_1)1_E dt m_t(dx)dv'.                  (RGP3)

The actual stopped-endpoint own-color estimate gives
`E_exit<=C alpha+o_j(1)` when applied to the native gray population.
No future survival conditioning or normalization by K_large occurs.

## 2. The exact velocity observation

Put beta=d+sigma and use the probability kernel

    p_epsilon(z)=c_(d,sigma) epsilon^sigma
                    (epsilon^2+|z|^2)^(-beta/2).             (RGP4)

At the SAME t,x define

    P_i(y)=int p_epsilon(y-v)dnu_i^(t,x)(v,history),
    P=P_0+P_1,       u=P_1/P.                               (RGP5)

Thus u is the ordinary posterior of I given exact t,x and the
Student-observed velocity. It is not the posterior of a receiving
measure. Zero-mass color conventions are immediate; if the total
conditional mass is positive then P is positive everywhere.

The actual copied receiving debit of the large-gray-jump submeasure,
at this ordinary posterior, is

    D_large=int 1_E dt m_t(dx)dv'
         int p_epsilon(y-v')
             [a_0(v')u(y)^2+a_1(v')(1-u(y))^2]dy.            (RGP6)

This is a jump first-variation pairing. Because its X marginal is
dominated by the ordinary sender X marginal at each time, no
Lebesgue density or normal trace in x is being presumed. We do not
assert differentiability of the entire conditional-X Brier risk
under transport.

## 3. The two actual-flow kernel comparisons

The stable receiving kernel and the Student observation have matched
tails. For every gray receiver,

    k_i(v') >=c lambda epsilon^(-sigma) P_i(v'),
    a_i(v') <=C Lambda epsilon^(-sigma) P_i(v').              (RGP7)

The first inequality follows from
`|w|^(-beta)>=(epsilon^2+|w|^2)^(-beta/2)` and uses ALL marks
in the opposite receiving flow. The second uses
`|w|^(-beta)<=2^(beta/2)(epsilon^2+|w|^2)^(-beta/2)` for
`|w|>=epsilon`. Both compare actual senders at the SAME x.

For `y=v'+epsilon z`, the Student translation ratio gives

    A(z)^(-1)P_i(v')<=P_i(y)<=A(z)P_i(v'),
    A(z)=C_beta <z>^beta.                                   (RGP8)

It follows from the same two-sided kernel inequality before
integrating against nu_i. No phase density or conditional moment
assumption is used.

Combining RGP7--8 with `P_0(y)u(y)^2<=P_1(y)` yields

    a_0(v')u(y)^2
       <=min(a_0(v'), C(Lambda/lambda)A(z)^2 k_1(v')).        (RGP9)

Interchanging the colors gives

    a_1(v')(1-u(y))^2
       <=min(a_1(v'), C(Lambda/lambda)A(z)^2 k_0(v')).        (RGP10)

For example, the first chain is

    a_0 u(y)^2
      <=C Lambda epsilon^(-sigma) P_0(v')u(y)^2
      <=C Lambda epsilon^(-sigma) A(z) P_1(y)
      <=C Lambda epsilon^(-sigma) A(z)^2 P_1(v')
      <=C(Lambda/lambda)A(z)^2 k_1(v').

The opposite receiving density in RGP9 is an actual opposite-color
gray jump flow. It is not introduced as a hypothetical product
receiver or an independent spatial translation.

## 4. Interpolation pays the debit by actual receiver fidelity

Fix

    0<theta<sigma/[2(d+sigma)].                              (RGP11)

If f(v')<=1/2 then `k_1(v')<=2e(v')`. The color-one term in
RGP6 is at most k_1, hence at most 2e. For the color-zero term,
use RGP9 and `min(a,b)<=a^(1-theta)b^theta` to obtain

    a_0 u(y)^2
      <=C (Lambda/lambda)^theta
             a_0^(1-theta)e^theta A(z)^(2theta).             (RGP12)

If f(v')>=1/2 use the symmetric argument. The unit Student noise
has finite moments of every order strictly smaller than sigma.
RGP11 is exactly `2 beta theta<sigma`, so

    int p_1(z) A(z)^(2theta) dz<infinity.                    (RGP13)

Integrating RGP12 in the actual receiving noise, then integrating
over `1_E dt m_t(dx)dv'`, and applying Hölder to its two nonnegative
factors gives

    D_large <=2 E_exit
         +C_(d,sigma,theta,Lambda/lambda)
                    K_large^(1-theta) E_exit^theta.          (RGP14)

There is NO epsilon loss in this estimate. If E_exit=0 the large
jump debit is zero, by the same argument or a limit. The exponent
restriction is strict; the endpoint moment in RGP13 diverges.

For the native population, `K_large<=1` and
`E_exit<=C alpha+o_j(1)`. Therefore at each fixed alpha and epsilon,

    limsup_j D_large<=C alpha^theta.                         (RGP15)

One can retain the smaller actual gray mass in RGP14 if useful.
Since every fixed positive power of alpha beats every fixed power
of log(1/alpha), a polynomial-log observation factor would remain
payable. RGP15 itself does not assert that the needed full current
has only such a factor.

## 5. A smaller mark cutoff and the exact limitations

If the incoming cutoff is `r<epsilon`, replace a_i by the density
of gray jumps with size at least r. The upper comparison in RGP7
then has the additional factor `C(epsilon/r)^beta`. The same
interpolation proof gives

    D_(>=r) <=2 E_exit
       +C(epsilon/r)^(beta theta)
                    K_(>=r)^(1-theta) E_exit^theta.          (RGP16)

This prices any specified polynomial relation between r and epsilon.
It is not uniform as r tends to zero at a fixed positive observation
width. One cannot pass to all small jump exits using RGP16 and
claim a finite unchanged constant. Continuous gray hits are outside
its compensator formula as well.

The lemma also does NOT allow spatial noise. With exact X observed,
the opposite population in P_1 is the same-X population that supplies
k_1 through the actual velocity kernel in RGP2. If X is copied, an
ordinary opposite posterior may be supplied by senders at different
positions. Those senders do not jump to the actual receiver at x.
The first and last comparisons in the RGP9 chain then refer to
different source measures and no longer follow from the row bounds.

Finally RGP4 is a velocity Student kernel with matched stable tail,
not the full kinetic Gaussian of GEC. Gaussian translation ratios
are not uniformly moderate in the latent sender, so the proof cannot
be transferred merely by replacing p_epsilon. These are explicit
scope restrictions, not paid errors.

The next concrete action is to seek a joint small-jump/continuous
gray payment at this exact-X interface, or a valid physical-time
identity that transfers the same-X counterpart comparison through
the spatial copy. Either would be an additional theorem. The
unrestricted no-segregation and Hölder gates remain open.

## Sources and review packet

- GRD27 v1,
  `audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`,
  `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`; its exact gray
  compensator formula is RGP2's actual-law input.
- GEC27 v1,
  `audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`,
  `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`; used only for the
  native stopped-endpoint fidelity at the original same-bound law.
- GGF27 v2,
  `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  `1586efce4a48fbcfa1844ca5ee67918e88cb2065`, for the alternate
  inherited folded-law native endpoint interface at its own row bounds.

The proof of RGP7--16 is self-contained. The audit should check the
two kernel inequalities with their opposite directions, the actual
same-X disintegration, the Student moment threshold, and that no
small/continuous exit or copied-position conclusion was imported.
