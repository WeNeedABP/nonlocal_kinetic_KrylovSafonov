# An actual sufficiently separated shell recursion stays spatially absolutely continuous

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
auxiliary recursion argument; independent audit requested. Input: TSR1--5
in `counterexample_probe_temporal_shell_entropy_response.md`. This is a
restriction on a proposed counterconstruction, not the general target.

## LAR1. Precise recursion and statement

Fix a physical horizon T, 0<sigma<2, and a stable ellipticity pair.
Work on T^d_x x R^d_v, with X'=V and NO OU drift. Start from uniform
position and the velocity probability pi fixed in TSR1. For every N set

    k_N(t,z,w)=a0+sum_(j=1)^N B_j(t,z,w)1_(E_j)(w),
    E_j={1/m_j<=|w|<2/m_j},
    m_(j+1)>2m_j, |B_j|<=B_*, lambda<=k_N<=Lambda.

Each B_j is bounded Borel and even in w. No continuity or derivative
bound in base variables is required for the recursion or spatial
conclusion. Arbitrarily many temporal/spatial/velocity frequencies
inside a block are allowed. Finite laws are the actual finite-proposal
constructions, with their common initial law. Additional continuity
will be stated separately ONLY when identifying a weak infinite limit
with the specified infinite coefficient, in LAR5.

There exists a recursive choice of sufficiently large m_N, made after
the OLD blocks are known and BEFORE the new bounded admissible B_N is
chosen, for which the following holds uniformly over that new choice:

    ||rho_(N,x)-rho_(N-1,x)||_(L1([0,T]xT^d))<=epsilon_N, (LAR1.1)

where (epsilon_N) is any prescribed summable positive sequence.
Consequently the actual projected occupations are Cauchy in L1. Every
weak subsequential phase-path limit has the same absolutely continuous
spatial occupation, whether or not its specified infinite-coefficient
martingale problem has separately been identified.

Moreover, since rho_(0,x)=1,

    ||rho_(infinity,x)-1||_L1<=sum_N epsilon_N.          (LAR1.2)

In particular, running two tagged recursions with the same initial
phase law and a common schedule satisfying these bounds, with total
error less than T, cannot produce mutually singular spatial
occupations. This remains true if their coefficient choices depend
on the tag and are otherwise unrelated.

This theorem does NOT say that every lacunary sequence has the required
property. The precise two payments appear below: an old-head response
modulus and a new-source entropy bound. The first is qualitative and
depends on the already chosen coefficients.

## LAR2. Adding one arbitrarily complicated fine shell converges to the old law

Fix a finite Borel old head k_old. Add any bounded admissible even
block on 1/m<=|w|<2/m, beyond its old shells. Uniformly over all such
new coefficient choices, the actual laws on [0,T] converge weakly to
the old law as m tends to infinity.

Here are the necessary details. The stable upper bound gives a uniform
finite beta moment of the velocity supremum for 0<beta<min(beta0,1,sigma).
Split jumps at size one: the small-jump compensated martingale has
uniform second-moment maximal control, and the large-jump beta-power
sum has finite expectation. The same split at a chosen increment size
gives Aldous' stopping-time increment bound. Thus velocity paths are
tight in the cadlag topology. Position paths are continuous integrals
of V, so their moduli are controlled by the tight velocity supremum.
The time marginals have no fixed-time velocity jumps, uniformly in the
approximating family, by the same increment bound.

For every smooth compactly supported phase test phi, increment evenness
and the centered Taylor bound give

    sup_(t,z)|[A_new-A_old]phi(t,z)|
       <=C B_* ||D_v^2 phi||_infinity m^(sigma-2) ->0.  (LAR2.1)

The old generator applied to such a test is bounded Borel. Its lack
of continuity is paid by an entropy bound at this FIXED number N of
shells. TSR5 gives a common bound C_N on relative occupation entropy
against the finite reference Q=dt times Haar times pi, independent of
the new shell scale and its coefficient. If mu=u Q is any such
occupation and |g|<=M, then for L>1

    int |g|dmu<=L int |g|dQ+M C_N/log L.                (LAR2.2)

Thus bounded Borel functions can be approximated by uniformly bounded
continuous functions in L1(Q), with errors small uniformly under all
these occupations. This includes A_old phi. The weak occupation limit
has the same relative-entropy bound by lower semicontinuity of relative
entropy (the positive-part version follows by the bounded negative
part), so the approximation also pays its error under the limit.

Pass martingale identities first for the continuous approximants;
their time integrals pass along cadlag convergence, and cylinder tests
are taken at the deterministic continuity times just noted. Then
remove the approximants using (LAR2.2). Bounded past cylinder factors
do not change the error estimate. This gives the OLD Borel martingale
problem. The entropy constant is allowed to depend on the fixed old
head length; no uniform-in-N assertion is made here.

The old problem is well posed. Choose a state-independent stable-
comparable Levy density equal to a0 outside the old finite shell union
and to lambda inside it. The remaining old jumps form a bounded finite
positive kernel. Interlacing that additive kinetic Levy process with
finite proposals constructs the solution. Uniqueness follows from the
bounded-perturbation Volterra formula: the difference of two measure
solutions is bounded in total variation by C_old times its time integral,
so Gronwall gives zero; conditional restarting yields the path-law
statement. This uses a finite old intensity, not an asserted uniqueness
theorem for the final infinite measurable kernel.

Every subsequential limit is consequently the old law. A contradiction
argument shows convergence is UNIFORM over choices of the bounded new
block: a violating sequence would still have the same tightness and
the same vanishing generator error (LAR2.1). In particular the phase
occupation measures converge weakly, with uniformly controlled velocity
tails, to the old occupation.

## LAR3. A fixed old shell response is compact into spatial L1

For one fixed old coefficient B_j, consider

    mu -> R_(E_j)(B_j mu),                              (LAR3.1)

where mu is a phase occupation measure on [0,T], its time marginal is
dt, and the family has a uniform finite relative-entropy bound against
Q=dt times Haar times pi. This map takes weak convergence of such mu
to strong L1([0,T]xT^d) convergence. The applicable bound is again at
the FIXED finite head length used in LAR2.

First reduce the fixed bounded Borel B_j to bounded continuous
approximants on the product of the base space with its shell. Use
the finite increment measure |w|^sigma nu(dw) on E_j. The product
reference Q times that measure is finite; approximation in its L1
norm is available by regularity. Formula (LAR2.2) on this product
reference pays the error uniformly, since the source occupation
has density u(t,z) independent of w. TSR1.2 and Minkowski bound the
corresponding output error by

    C int int_(E_j) |B_j-B_j,approx| |w|^sigma nu(dw) dmu.

Hence this reduction is legitimate before passing weak limits.
It suffices to prove compactness for the continuous approximants.

The proof uses only that E_j has finite Levy mass. In the causal kernel
TSR1.1, first discard lags 0<s<delta. The trivial centered-difference
L1 bound makes their contribution at most

    C ||B_j||_infinity nu(E_j) T delta,

uniformly in the source measure. Thus the diagonal time singularity
is harmless for this FIXED old shell. Next discard source velocities
outside a large ball. TSR1.2, integrated on the fixed shell, bounds
this contribution by a constant times their uniformly small mass.

For the remaining positive lags and compact source velocities, the
free spatial density and its translates are continuous bounded kernels.
The approximating coefficient is continuous in its base variables,
uniformly over w, so integration over the finite shell retains continuity.
Use a continuous lag cutoff near the causal diagonal s=0; the previously discarded
small-lag estimate pays their error. The resulting compact-source
kernel maps weak convergence to uniform convergence on the compact
target time-space set, by uniform continuity and a finite target net.
Removing the cutoffs proves the asserted L1 convergence.

For continuous coefficients, the positive-lag argument alone works
even for singular source occupations with uniformly tight tails. For
Borel coefficients the fixed entropy bound is what licenses the
approximation step; it must not be omitted. No convergence of entropy
values, as opposed to their boundedness, is required.

## LAR4. Exact telescoping and the frequency choice

For N and N-1, use the common free baseline Duhamel identities TSR5.2.
Their difference is EXACTLY

    rho_(N,x)-rho_(N-1,x)
       =sum_(j<N) R_(E_j)[B_j(rho_N-rho_(N-1))]
                       +R_(E_N)[B_N rho_N].             (LAR4.1)

The first term must not be omitted. By LAR2--3, with the old head
fixed, its L1 norm tends to zero uniformly in the new bounded block
as m_N tends to infinity. Denote a decreasing upper envelope for this
modulus by omega_old(m), so omega_old(m)->0. It depends on the OLD
coefficients and T, but not on the new coefficient's derivatives,
frequency count, or eventual base-variable complexity.

For the last term, EAD/TSR5 gives the actual entropy bound
E_T(rho_N)<=C_T(1+N). TSR4 therefore gives

    ||R_(E_N)[B_N rho_N]||_L1
       <=C_T[sqrt(e_sigma(m_N))+(1+N)/log m_N].         (LAR4.2)

Choose m_N larger than 2m_(N-1) and sufficiently large that

    omega_old(m_N)<=epsilon_N/2,
    C_T[sqrt(e_sigma(m_N))+(1+N)/log m_N]<=epsilon_N/2.

Both choices are possible. They precede the new B_N choice because
both estimates are uniform over all its bounded admissible values.
This proves (LAR1.1), hence L1 convergence and (LAR1.2). For example
the explicit new-source payment can always be made by a sufficiently
large constant multiple in log m_N >= (N+1)/epsilon_N; the old-head
threshold is an additional, generally nonexplicit requirement.

## LAR5. Actual infinite limits and tagged overlap

The uniform stable characteristics give tightness of the full path-law
sequence. Every such weak limit has spatial occupation equal to the
L1 limit from LAR4, because weak occupation convergence and the L1
limit agree on continuous compact tests. This conclusion needs no
final generator identification.

If, IN ADDITION, every B_j is continuous in the base variables,
uniformly on compact sets over its shell, then the specified infinite
coefficient can also be identified in a subsequential actual law.
Indeed shell separation ensures

    sum_j m_j^(sigma-2)<infinity.

On every compact smooth test, the infinite-shell generator is then a
uniform limit of the finite continuous generators, by (LAR2.1). Thus the same
martingale passage constructs at least one actual subsequential law
with the infinite multiplier. Its jump characteristics are identified
by the usual localized smooth coordinate/exponential tests for this
Levy-type martingale problem; the finite stable upper characteristic
bound supplies localization. No uniqueness of the infinite problem
is required here. For arbitrary Borel B_j, the growing entropy bound
C_N does NOT justify this last infinite-limit passage through fixed
Borel old coefficients. A separate trace/identification argument would
be needed to claim the specified k_infinity. This is distinct from
the already proved spatial L1 conclusion for every weak path limit.

The spatial conclusion applies to each tag separately.
For two tag-conditioned populations whose projected occupation densities
each differ from one by at most delta in L1,

    int min(rho_0,rho_1)
       =T-(1/2)||rho_0-rho_1||_L1 >=T-delta.

Choose the two summable error budgets with delta<T. Their limits have
positive overlap and therefore cannot carry an exact spatially visible
binary label. The same common scale can be chosen at each stage by
paying both finite old-head moduli. This rules out that particular
sufficiently separated diagonal construction even though a phase or
velocity singularity could persist.

## LAR6. Remaining construction route

The proof excludes a recursion that pays the displayed summable
spatial-change budgets. It does not exclude schedules with nonsummable
new-source costs or insufficient separation for the old-head modulus.
It supplies no uniform entropy bound as N tends to infinity. It also
does not conclude spatial absolute continuity for an arbitrary actual
infinite-shell law merely from its Fourier decay.

Thus a surviving fixed-contrast counterconstruction must explain how
its accumulated nonlinear spatial transfer avoids these two payments.
Calling frequencies "sufficiently large" at each diagonal step is no
longer enough: sufficiently large in the sense above forces spatial
L1 convergence and defeats exact projected segregation.

There is a precise admissible scale pattern that this estimate does
NOT settle. For geometrically separated fixed-width shells
m_N comparable to c^N, the entropy payment (1+N)/log m_N stays of
constant order. More generally, filling every logarithmic gap with an
order-one increment remainder makes EAD's cumulative critical budget
grow like log m_N, so that the same logarithm cancels the denominator
in TSR4. This is a failure of the available smallness estimate, not
a constructed irregular law. The favorable diagonal above uses
large baseline gaps between the active finite-width shells; it must
not be extrapolated to arbitrary full-amplitude activity at every
small increment scale.
