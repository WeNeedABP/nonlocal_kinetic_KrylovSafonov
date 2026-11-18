# Independent audit of SAC30: one-envelope saturated clock current

Date: 2026-11-18 UTC. Auditor: /root/forecast_energy.
Identifier: **FE-SAC30-A1**.
Frozen source audited: SAC30 v1,
a6c7255273ce317e5358d7fc85952b039c59ecef,
notes/communication_saturating_clock_augmented_native_current.md.

Verdict: **NO_GAP_FOUND within the declared auxiliary scope.**
The exact one-envelope current, native clock coefficient, two full-mark
Fenchel remainders, and source/receiving/static-face bounds are sound
under the explicitly stated CPB/RHI premises. The note does not prove
a favorable sign of native reserve minus auxiliary dilation, and this
audit does not upgrade that conditional status.

## 1. The particle algebra is positive and has the stated derivatives

The identity

    P_q(s,k)=s_+^q-(s-k)_+^q
            =q int_0^k(s-u)_+^(q-1)du

is exact for every real s and k>=0. Since q>=3, it is a positive mixture
of convex functions of s. Its bounds by s_+^q and qk s_+^(q-1) follow
respectively from monotonicity and the maximum of the integrand.

With C=2^(q-1)delta^(-q), the augmented loss is

    L=C[(1+b)s_+^q-b(s-zeta k)_+^q].

Its derivative in s is Cq[(1+b)s_+^(q-1)
-b(s-zeta k)_+^(q-1)], which lies between the base derivative and
(1+b) times that derivative. Its k derivative is
Cq b zeta(s-zeta k)_+^(q-1). Their sum is exactly

    Cq[(1+b)s_+^(q-1)
         +b(zeta-1)(s-zeta k)_+^(q-1)].

Thus the clock gain in SAC7 is correct and nonnegative. It is saturated:
nothing in the formula permits replacing the shifted power by the
unshifted power on histories with zeta K comparable to or above s_+.
The frozen source retains that restriction.

The k derivative can be large as zeta grows, but it is a favorable
native-clock term. The loss itself and its s derivative remain uniformly
controlled independently of zeta. These are distinct facts, and the
source keeps them distinct.

## 2. The full receiving decomposition is exact

For f_m(x)=x_+^m, m>1, its convex conjugate is
f_m^*(a)=(m-1)(a/m)^(m/(m-1)) for a>=0. Substituting
a=m x_+^(m-1)/R proves

    R f_m(x')-f_m(x)-f_m'(x)(x'-x)
       >=(m-1)f_m(x)[1-R^(-1/(m-1))]

for ALL real x,x' and R>0. For x<=0 the derivative vanishes and the
same formula is immediate. Consequently SAC8 is nonnegative at the
actual receiver without an optimization of that receiver.

At a true jump Delta K=0. Therefore the upper endpoint zeta K in the
positive mixture for P_q is identical at sender and receiver.
Integrating the m=q-1 identity in u from zero to zeta K gives SAC9--10,
including the factor q-2 and the exact coefficient P_q. The base q
remainder is separate. No second use of either remainder occurs.

The positive-mixture remainder vanishes once u exceeds both positive
sender and receiving hinge arguments, so the apparent interval length
zeta K does not introduce a raw-tail growth factor.

## 3. The current uses one decision and has the correct signs

At every live state, the immutable original color identifies H with
W or 1-W. The actual semimartingale

    dH=dN-dK+e dt

therefore yields ds=dK-dN-e dt when the current decision is held fixed.
The product formula for G L has:

- the positive coefficient (L_s+L_k)dK;
- the adverse source -G L_s e dt;
- the complete receiving product current;
- the explicit future-chart derivative -L partial_rG dt.

The future free chart Xi=(X+(T-t)V,V) cancels deterministic transport
exactly; its jump is D_r w. This fixes the negative sign of the
auxiliary dilation term in SAC18.

Applying the exact identities from section 2 to the full receiving
product gives the negative inverse-kernel term

    -(q-1)F G L_c(G^(-1/(q-1)))/G^(-1/(q-1))

and its q-1 analogue for P, plus the two positive remainders.
These are exactly SAC14--16. In particular the inverse-kernel term
is signed before its upper bound; it is not assumed nonnegative.

The optimized object in SAC11 is one convex decision problem. Its
current decision can be held fixed in the envelope derivative.
There is no subtraction of inequalities at two different optimizers.
A deterministic strict decision regularization and bounded clock/mark
localizations provide a standard fixed-classical derivation before
the stated passages. True mass removals require their actual finite
secants; SAC18 explicitly retains them.

The pointwise upper bounds in SAC19 for neighboring powers q and q-1
are sufficient to obtain SAC20. They are additional observation
hypotheses, not derived from a purely Gaussian tail. FNH/FGH or the
subsequent FLG log-fast schedule must verify both. Along FLG's q->infinity
schedule, replacing q by q-1 changes none of the strict asymptotic
conditions in its full-mark proof.

## 4. Actual stop and raw tails remain correct

The folded own-color extension agrees with the original interval hinge
at every alive sender. It may disagree at an opposite endpoint receiver.
SAC explicitly retains the folded extension there and pays its actual
growth by

    (1+b)2^(q-1)(1+eta/delta+O_*/delta)^q.

This is the correct bound because H>=-O_* and a_i<=delta+eta.
The actual probability O(alpha) of the opposite receiver, followed by
Cauchy and the inherited finite 2q-th raw moment, gives the stated
payment. No conditional receiver distribution is substituted.

At a common-middle receiver, H'>=delta+eta>=a_i; both powers vanish
literally, for all K and all zeta. This is stronger than merely assigning
a small mass to those receivers. At a true box exit, the raw power is
still q, so the fixed-alpha tail condition q alpha<beta suffices.
A simultaneous stop is counted once.

The stopped K is continuous, hence no hidden clock jump occurs at any
of these receivers. It is constant after the one original stop.
The source upper bound depends on b but not zeta, exactly as claimed.

The time-zero equality follows from K0=0. Static fine comparison follows
by testing the augmented risk at the base minimizer:

    E_base<=E_aug<= (1+b)E_base.

The source correctly states that these static inequalities do not bound
a physical or auxiliary derivative.

## 5. The KKT comparison is valid, with its stated parameter dependence

The augmented gradient is v_i=(1+b)u_i-bu_(i,zeta), so

    u_i<=v_i<=(1+b)u_i.

At an interior optimizer, the v-gradient masses balance. At constrained
endpoints they satisfy the usual one-sided inequalities. The FKG paired
power estimate therefore gives v0v1<=(1+b)^2Theta0Theta1, while the
outward endpoint gradient is at most (1+b)sqrt(Theta_i).

This proves the claimed transfer of the KKT backprojection bounds.
Constants can depend on b, and are independent of zeta. The source
does not assert independence of b.

The optional small-excess bound SAC22 tests the augmented objective at
the BASE optimizer, so its use of the original KKT estimate is legitimate.
The conditional formula SAC24 is explicitly contingent on a weighted
clock second moment. It is not falsely derived from E K=O(alpha).

## 6. Relation to the now-written FLG moment and risk interpolation

FLG30 v2, frozen at
9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a, supplies on the same stop

    E K^m<=C_m alpha g^(m-1),     g~alpha qD,

and a risk-sensitive KKT interpolation. For fixed integer m>2 and p=1,

    (q/delta) int K_t u_i(a_base)G
       <=C q^(1-1/(2m))D^(-1/(2m)) E_base^eta_m,
    eta_m=(1-2/m)(1-1/q)>0.

Thus SAC22 may be sharpened to

    E_aug-E_base
      <=C b zeta q^(1-1/(2m))D^(-1/(2m))
                                             E_base^eta_m.

This is an additional cross-source consequence, subject to FLG's
independent audit. It improves the fine-face handling because it retains
a positive risk power. It does not supply the missing dynamic sign.

For fixed b, a zeta that grows more slowly than the inverse q,D
prefactor keeps the static excess small. Neither this observation nor
SAC's saturated clock gain proves that the required native reserve is
available on the particular posterior channels where dilation occurs.

## 7. Remaining exact obligation

A complete use of SAC still requires a favorable horizon-weighted
lower bound for

    dC_(b,zeta)+(R_(b,zeta)-Dil_(b,zeta))dt,

with the same actual original law and stop, after the exact inverse
clock, both time faces, source, and removal secants are retained.
The source correctly leaves this unproved.

No issue was found in the frozen source within that declared scope.
This audit is an auxiliary-current audit, not an audit of a completed
Holder proof or a claim that the general target is solved.
