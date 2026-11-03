# A bounded continuous source compensator does not pay true postvalues

Date: 2026-11-03. Author: `/root/entropy_gate`.
The explicit Poisson formulation and its intended pressure/source
interface were specified by `/root` after the initial obstruction
was identified. Status: exact diagnostic; independent audit requested.

This tests a particular proposed inference, not the target theorem.
It does not provide a phase-only classical original profile U. The
example is a genuine source-count martingale and retains the TRUE
postjump value at every source event.

## SPC1. A deterministic continuous compensator with bounded potential

Let N be a Poisson process of fixed rate lambda>0. Fix
0<epsilon<1 and I_epsilon=(0,epsilon]. Set

    H_epsilon=1_(N_epsilon>=1),
    p_epsilon=E H_epsilon=1-exp(-lambda epsilon),
    M_t=E[H_epsilon | F_t].                                    (SPC1)

On 0<=t<=epsilon the bounded nonnegative martingale is explicitly

    M_t=1_(N_t>=1)+1_(N_t=0)[1-exp(-lambda(epsilon-t))].         (SPC2)

After epsilon it equals H_epsilon. In particular E M_t=p_epsilon
at every t, M_epsilon is binary, and both its terminal L1 and
terminal squared errors against the constant label zero equal
p_epsilon=O(epsilon).

Consider the positive source-weighted jump clock and its predictable
continuous compensator:

    S_t=epsilon^(-1) integral_(0,t] 1_Iepsilon(r)dN_r,
    A_t=(lambda/epsilon)|I_epsilon intersect[0,t]|.              (SPC3)

The continuous clock A is deterministic, has total mass lambda, and
for every stopping time tau has conditional future potential

    E[A_epsilon-A_(tau wedge epsilon) | F_tau]<=lambda.         (SPC4)

Since E M_t=p_epsilon, ordinary continuous-clock error obeys exactly

    E integral M_t dA_t=lambda p_epsilon=O(epsilon).             (SPC5)

The same bound holds with M_t squared, since 0<=M<=1. Thus this
example has both a bounded total continuous clock and a uniformly
bounded conditional future potential, with vanishing continuous-
clock original martingale error.

## SPC2. The actual source POSTvalue has order-one cost

At EVERY source jump in I_epsilon, the TRUE postjump value is M_t=1.
Therefore

    E integral M_t dS_t
       =epsilon^(-1) E N_epsilon=lambda,                       (SPC6)

and the same equality holds for M_t squared. Restricting the jump
clock to its FIRST event does not remove the defect: if tau_1 is
the first jump, the contribution is

    E[epsilon^(-1)1_(tau_1<=epsilon) M_(tau_1)]
       =p_epsilon/epsilon ->lambda.                            (SPC7)

Its actual first jump has size epsilon^(-1). A rule that stops the
clock only after its cumulative value reaches a fixed cap retains
this entire overshoot. It is not a pathwise bounded source sampling
functional of the kind used in PST/OLU.

Predictable compensation instead applies to M_(t-), and gives

    E integral M_(t-) dS_t
       =E integral M_(t-) dA_t=lambda p_epsilon.                (SPC8)

There is no contradiction with compensation: replacing the actual
postvalue by this predictable prevalue is exactly the forbidden
step. The missing jump product has the precise expectation

    E sum_(t in Iepsilon) Delta M_t Delta S_t
       =(lambda/epsilon) integral_0^epsilon
             exp(-lambda t)exp(-lambda(epsilon-t))dt
       =lambda exp(-lambda epsilon).                           (SPC9)

Equations SPC8--9 sum to SPC6. The error remains order one even
though the terminal mean and continuous-compensator error vanish.

## SPC3. Which conditional-potential convention fails

The jump clock itself even has the bounded OPEN-future potential

    E[S_epsilon-S_tau | F_tau]
                =(lambda/epsilon)(epsilon-tau)_+<=lambda       (SPC10)

for every stopping time tau, with the usual convention after
epsilon. This excludes the already realized atom at tau. A bound
that includes that atom, `S_epsilon-S_(tau-)`, fails at tau_1 on
{tau_1<=epsilon}, where its size is at least epsilon^(-1).

For a continuous pressure clock these two endpoint conventions
coincide. For a source-weighted jump clock they do not. A continuous
clock cap or a post-time future-potential bound cannot silently be
used as a bound for the actual jump-including receiving functional.

## SPC4. Relation to the actual pressure/receiver gate

A finite deterministic even source channel inside a constant stable
row realizes precisely such a Poisson N in the actual marked
filtration; the remaining stable marks can be kept. The martingale
SPC1 then depends on that source count and is not asserted to be a
classical phase-only profile. Thus the example is compatible with
the source-clock mechanism while leaving the additional original-U
phase structure as a possible essential extra input.

In the pressure application the tempting source weight is a thin
tube factor g_epsilon(X-X'), possibly with a velocity weight. Its
continuous compensator can have a bounded conditional future
potential, as PCP/BCI correctly prove in their stated scopes. But
its value at a source jump can be arbitrarily large as the tube
shrinks. An argument that uses ONLY that continuous/open-future
potential to transfer a TRUE postsource receiving estimate would
also apply to SPC1--10 and is therefore invalid.

This does not refute any extra geometric estimate for the actual
tube, nor the independently paid BVT/BVW receiving trace at its
ordinary source measure. It isolates what such a transfer must add:
a jump-including bound, a genuine pathwise cap with its overshoot
paid, or a source/profile-specific cancellation. The current-atom
term SPC9 cannot simply be deleted. No target counterexample,
normal-current nonexistence, or general impossibility is claimed.
