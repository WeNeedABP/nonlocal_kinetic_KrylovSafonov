# A positive contact budget for the partial Legendre defect

Date: 2026-10-28. Author: /root/source_geometry.
Status: auxiliary necessary-condition theorem; independent audit requested.
No arbitrary Borel velocity graph or immutable spatial tag is excluded.

## QDC1. Statement under the whole-graph premise

Use PLD's actual finite-second-moment kinetic martingale and spatial
occupation density hypotheses. On an open time interval J suppose also
that the WHOLE law satisfies V=b(t,X) dt times probability almost
everywhere. Write Z for its position quantile, u=Z_t, and nu=-F_tt>=0,
where F(t,p)=integral_0^p Z(t,a)da. PLD gives

    u=b(t,Z),       u_t=-partial_p nu,
    nu singular with respect to dt dp.

Let A_epsilon be the Neumann heat semigroup at time epsilon on the mass
interval (0,1). Define a nonnegative measure on J by

    B_epsilon(dt)
       = integral_(0,1) partial_p(A_epsilon Z)(t,p) nu(dt,dp).
                                                        (QDC1.1)

Then, as epsilon decreases to zero,

    B_epsilon -> 0 locally weakly as measures on J.       (QDC1.2)

Consequently, for every deterministic sequence epsilon_n down to zero,

    liminf_n partial_p(A_(epsilon_n) Z)(t,p)=0
                       for nu-almost every (t,p) in Jx(0,1).
                                                        (QDC1.3)

This is stronger than merely locating nu on a dt dp-null set. It says
that the positive defect must concentrate where arbitrarily fine
regularizations of the increasing quantile have arbitrarily small
spatial slope. This conclusion uses the actual second spatial-moment
identity in addition to the first two distributional moment equations.

## QDC2. Mass smoothing preserves the needed positivity

The Neumann heat operator has kernel

    H_epsilon(p,q)=1+2 sum_(n>=1) exp(-n^2 pi^2 epsilon)
                                      cos(n pi p)cos(n pi q).

It is self-adjoint and contractive on L2(0,1), converges strongly to
the identity as epsilon->0, and maps L2 into C^k([0,1]) for every fixed
epsilon>0 and every finite k. These properties follow directly from
the displayed cosine expansion.

It also preserves monotonicity. For bounded smooth increasing input,
the p derivative of its Neumann heat evolution solves the Dirichlet
heat equation with nonnegative initial derivative, and is nonnegative
by the maximum principle. Approximate an arbitrary increasing L2 input
by bounded smooth increasing inputs; L2-to-C1 smoothing passes this
inequality to the limit. Since every Z(t,.) is increasing,

    partial_p(A_epsilon Z)(t,p)>=0.                (QDC2.1)

The L2-continuity of Z in time and the smoothing bound make this
derivative continuous in (t,p), bounded on each compact time strip.
Thus its integral against the locally finite measure nu is legitimate.
The total nu mass over a compact time strip and all p is finite: Q=-F_t
satisfies |Q(t,p)|<=E|V_t|, and Q is nondecreasing in t.

## QDC3. The mass-boundary pairing is paid

As an almost-everywhere function,

    Q(t,p)=-integral_0^p u(t,a)da,
    Q(t,0)=0,       Q(t,1)=-E V_t=-E V_0.          (QDC3.1)

The uniform L2 bound on u gives these traces uniformly at the mass
endpoints. For every C1 test f on the CLOSED mass interval, integration
by parts in p and then distributional differentiation in t yield

    partial_t integral_0^1 u(t,p)f(p)dp
       =integral_0^1 f'(p)nu(dt,dp).              (QDC3.2)

The boundary contributions in the first integration by parts are
constant in time by (QDC3.1). Therefore f need not vanish at p=0 or
p=1. This avoids an uncontrolled mass-tail cutoff.
More explicitly, first integrate u=-Q_p by parts using the W^{1,2}
mass trace of Q. To differentiate the resulting integral of Q f',
approximate the bounded test f' by f' times mass cutoffs. The Q
integrals converge uniformly in time because Q is uniformly bounded;
the nu integrals converge by its finite total mass. No derivative of
those cutoffs occurs in this second step.

Take the time-dependent test f=A_epsilon Z(t,.). The product rule in
(QDC3.2) is valid because Z is H1 in time with values in L2, while
A_epsilon maps L2 boundedly into C1. One may first smooth Z in time:
the tests then converge uniformly in C1 on compact time strips, their
time derivatives converge in L2_t C1_p, and u is L2. The nu integral
passes by the uniform convergence and its finite mass. Thus

    partial_t <u,A_epsilon Z>
       =<u,A_epsilon u>dt+B_epsilon.              (QDC3.3)

Self-adjointness gives

    E_epsilon(t)=1/2 <Z,A_epsilon Z>,
    E_epsilon''=<u,A_epsilon u>dt+B_epsilon.       (QDC3.4)

No assumption that u_t itself is a measure is used here. Its pairing
with the smooth mass test is exactly the nu pairing in (QDC3.2).

## QDC4. The original second moment leaves no positive budget

The actual martingale property of V gives

    (1/2 E X_t^2)''=E V_t^2                    (in distributions).
                                                        (QDC4.1)

This identity follows without an unproved stochastic-integral
integrability claim: write X_t=X_0+integral_0^t V_r dr, use
E[V_r V_t]=E[V_r^2] for r<=t and
E[X_0 V_t]=E[X_0 V_0], and differentiate the resulting integrals.
All terms are finite by the assumed second moments.

Quantile push-forward and the whole-graph premise identify

    1/2 E X_t^2=1/2 ||Z(t)||_2^2,
    E V_t^2=||u(t)||_2^2                         for a.e. t.

Strong convergence of A_epsilon to the identity gives
E_epsilon->||Z||_2^2/2 uniformly on compact time intervals: the image
of such an interval under the L2-continuous Z is compact in L2.
It also gives <u,A_epsilon u>->||u||_2^2 in L1 in time by contraction
and dominated convergence. Subtracting (QDC4.1) from (QDC3.4) proves
B_epsilon->0 in distributions. Since each B_epsilon is nonnegative,
this is the local weak convergence asserted in (QDC1.2).

For a compact time interval choose a nonnegative smooth time test equal
to one there. Applying Fatou to the nonnegative integrands in (QDC1.1)
gives (QDC1.3); a countable exhaustion proves it on J.

## QDC5. Strict stable production still forces a nonzero defect

If nu vanished on Jx(0,1), then u_t=-partial_p nu=0 in distributions,
so u would be independent of t there. Under the whole-graph premise,
E V_t^2=||u||_2^2 would be constant. For the original bounded-jump
stable law, however,

    partial_t E V_t^2=E integral w^2 K_t(w)dw>0.

The integral is finite and bounded below by the contribution of any
fixed annulus strictly inside the retained positive jump radius.
Hence every nonempty time subinterval must carry positive nu mass.
Together with (QDC1.3), this requires a nontrivial, fine-scale degeneracy
of the quantile slopes throughout the investigation interval.

This does not prove that such a degeneracy is impossible for a very
irregular quantile. Spatial occupation AC gives Z_p=1/rho(t,Z)>0 at
dt dp-almost every ordinary point, but nu is singular and may avoid
all those ordinary points. Replacing dt dp-almost everywhere by
nu-almost everywhere here would be precisely an unjustified trace.

If an independent argument supplied a strictly positive lower limit
for the smoothed slopes at nu-almost every point, (QDC1.3) would force
nu=0 and the stable entropy source would contradict it. QAE instead
provides another sufficient premise, finite total quantile acceleration.
Neither extra premise has been established for arbitrary kernels.

Sources: PLD and its independent audit; the original finite-second-
moment martingale identities. No velocity cutoff, conditional future
law, singular-component restriction, or replacement kernel is used.
