# Check of scalar tail transport under a shared subordination clock

Date: 2026-10-25. Author/reviewer:
`/root/rank_spread/audit_fractional_rank`.
Status: independent mathematical check of the proposed mechanism, with a
complete finite-cutoff derivation. **NO_GAP_FOUND in the algebraic generator
inequality or the finite-cutoff construction.** The full infinite-activity
construction/identification for merely measurable state coefficients is
not established here. This is not a projected-occupation or target theorem.

The proposal came from `/root/rank_spread` during the ongoing research
discussion. This note reconstructs it independently, including the exact
cutoff and conditional-independence qualifications. It is an LLM check,
not formal verification or external expert certification.

## TTS1. Exact scalar tail maps and quantitative bounds

Fix 0<sigma<2 and 0<lambda<=Lambda. At a frozen current state, let
K_i(w) be measurable, even, and satisfy

    lambda |w|^(-1-sigma)<=K_i(w)<=Lambda |w|^(-1-sigma).

Put alpha=sigma/2 and use the Gaussian mixture

    nu(dq)=c_sigma q^(-1-alpha)dq, q>0,
    gamma_q(dw)=(2 pi q)^(-1/2) exp(-w^2/(2q))dw.

Its scalar marginal is j(w)dw, where direct substitution gives

    j(w)=k_sigma |w|^(-1-sigma),
    k_sigma=c_sigma 2^(sigma/2) Gamma((1+sigma)/2)/sqrt(pi).

One may choose c_sigma so that k_sigma=1; keeping k_sigma explicit avoids
a normalization convention. Define positive tails

    H_i(y)=integral_y^infinity K_i(w)dw,
    H_0(x)=(k_sigma/sigma)x^(-sigma),
    T_i(x)=H_i^(-1)(H_0(x)), x>0,

and extend T_i oddly with T_i(0)=0. Each H_i is continuous, strictly
decreasing from infinity to zero, so this definition is unambiguous.
Comparison of its two power tails yields

    m x<=T_i(x)<=M x,
    m=(lambda/k_sigma)^(1/sigma),
    M=(Lambda/k_sigma)^(1/sigma).                      (TTS1.1)

On every compact subinterval of (0,infinity), H_i and its inverse are
absolutely continuous and locally bi-Lipschitz. Differentiating the tail
identity almost everywhere therefore gives

    T_i'(x)=k_sigma x^(-1-sigma)/K_i(T_i(x)).

Together with TTS1.1 this proves

    l<=T_i'(x)<=L almost everywhere,
    l=(k_sigma/Lambda)m^(1+sigma),
    L=(k_sigma/lambda)M^(1+sigma).                    (TTS1.2)

Integrating on intervals and then across zero proves the global
bi-Lipschitz bounds. No regularity of K_i in w was used. Tail equality
proves exactly, on both half-lines,

    (T_i)_#[j(w)dw]=K_i(w)dw.                        (TTS1.3)

If the kernels depend measurably/predictably on the state or past, the
maps can be chosen with the same measurability: their inverse-tail
definition is expressible using a countable infimum over positive
rational y. The maps are frozen at the pre-jump state for each jump.

## TTS2. A simultaneous-block Levy kernel with the required marginals

Given q, take independent standard normal variables G_1,...,G_N and set

    J_i=T_i(sqrt(q)G_i).

The proposed joint jump kernel is

    M_V(dJ)=integral_0^infinity Law(J | q,V) nu(dq).   (TTS2.1)

Its i-th scalar marginal is exactly K_i by TTS1.3. The kernel is invariant
under each individual coordinate sign reversal, hence under J -> -J.
It is a valid Levy kernel because

    integral (1 wedge |J|^2) M_V(dJ)
       <= integral [1 wedge (N L^2 q)] nu(dq)<infinity.

The displayed upper bound follows from concavity of x -> min(1,x) and
E|J|^2<=N L^2 q at fixed q. It is uniform in the current state.

For a bounded smooth test, use the standard compensated generator or,
equivalently, the even centered representation. The canonical symmetric
drift is zero. A scalar test of coordinate i has exactly the scalar
generator with K_i. Changing between joint truncation |J|<=1 and scalar
truncation |J_i|<=1 creates no drift: their difference is integrable and
odd in J_i. No large-jump first moment is being assumed.

This is a different joint coupling from the single-block-jump setting of
MFS/FRS. All coordinates generally jump at a common clock time. Its
correct scalar marginals do not justify importing an old single-block
generator calculation without redoing that calculation.

## TTS3. Heat-martingale interpolation at fixed q

Fix the state, q, and maps T_i. Let B_i be independent standard Brownian
motions and set

    M_i(s)=E[T_i(sqrt(q)B_i(1)) | B_i(s)], 0<=s<=1.

Oddness gives M_i(0)=0, and M_i(1) has exactly the law of J_i. The maps
are globally Lipschitz, so their heat extensions yield

    dM_i(s)=a_i(s)dB_i(s),
    l sqrt(q)<=a_i(s)<=L sqrt(q) almost everywhere.  (TTS3.1)

For s<1 this follows by differentiating the Gaussian convolution:
a_i(s) is sqrt(q) times an average of T_i'. The terminal time follows
by L2 convergence, or by first applying the computation on [0,1-eta].
The coordinate martingales have zero cross variation. No differentiability
of the original kernel is needed.

Let P remove the coordinate average, U_s=P(V+M(s)),
R_s=(epsilon^2+|U_s|^2)^(1/2), and Y_s=R_s^(-beta), with any beta>0.
Writing D_s=diag(a_i(s)^2), Ito's formula gives the drift

    -(beta/2) R_s^(-beta-2) tr(P D_s P)
    +(beta(beta+2)/2) R_s^(-beta-4) U_s^T D_s U_s.

Here

    tr(P D_s P)>=(N-1)l^2 q,
    U_s^T D_s U_s<=L^2 q |U_s|^2<=L^2 q R_s^2.

Consequently the drift is at most

    -(beta/2)[l^2(N-1)-(beta+2)L^2]
                         q R_s^(-beta-2).           (TTS3.2)

Thus the favorable sign holds for every beta when
N>1+(beta+2)L^2/l^2. For a convenient quantitative margin choose

    N>=2+2(beta+2)L^2/l^2.                           (TTS3.3)

Then the square bracket is at least l^2 N/2. Also

    E R_s^2<=R_0^2+N L^2 q s,

because E M(s)=0 and its quadratic variation has that bound. Jensen for
x -> x^(-(beta+2)/2), followed by integration in s, now gives

    E[Y_1]-Y_0
       <=-(beta l^2/4)N q
                 (R_0^2+N L^2 q)^(-(beta+2)/2).      (TTS3.4)

All these statements hold at fixed epsilon>0. The Ito martingale is
integrable because the derivatives of Y are bounded at fixed epsilon
and the interpolation has bounded quadratic variation. There is no
small-beta restriction and no hidden initial velocity moment.

## TTS4. Integrating the subordination scale

The averaged decrement is nonpositive for every q. On the annulus

    R_0^2/N <= q <= 2R_0^2/N

TTS3.4 is at most

    -b_beta R_0^(-beta),
    b_beta=(beta l^2/4)(1+2L^2)^(-(beta+2)/2).

The nu mass of this annulus equals

    (2c_sigma/sigma)(1-2^(-sigma/2))
                    N^(sigma/2) R_0^(-sigma).

Hence the full simultaneous-block generator satisfies

    L_joint Y_epsilon
       <=-c_* N^(sigma/2)R_epsilon^(-beta-sigma),     (TTS4.1)
    c_*=(beta l^2 c_sigma/(2sigma))
          (1+2L^2)^(-(beta+2)/2)(1-2^(-sigma/2))>0.

Near q=0 the generator of a bounded C2 test is absolutely integrable
after centering, because its expected second difference is O(q).
At infinity boundedness of the test and the finite nu tail suffice.
Thus no interchange with a divergent generator is hidden here.

For the q-cutoff kernel retaining q>=a, the same inequality holds whenever

    epsilon^2>=N a.                                 (TTS4.2)

Indeed R_epsilon^2>=Na ensures that the entire chosen annulus is retained,
and every retained scale outside it contributes nonpositively. No extra
factor L^2 is necessary because the chosen annulus is R_0^2/N, rather
than R_0^2/(NL^2).

## TTS5. Exact finite-cutoff construction and its scalar generator

For a>0 the common clock has the finite, state-independent intensity

    nu([a,infinity))=(2c_sigma/sigma)a^(-sigma/2).

Sample its event times and q marks, then at each event sample independent
G_i and apply the current maps T_i to sqrt(q)G_i. Between events use
X_i'=V_i. With measurable own-state or predictable-history rules this is
an explicit recursive compound-Poisson construction and is nonexplosive
on every bounded time interval. It does not require a new infinite-
activity martingale-problem existence theorem.

The scalar cutoff is soft. Define

    j_a(x)=integral_a^infinity c_sigma q^(-1-sigma/2)
                                  gamma_q(x)dq.

At y=T_i(x), its exact scalar density is

    K_i^a(y)=j_a(x)/T_i'(x)
            =K_i(y) j_a(T_i^(-1)(y))/j(T_i^(-1)(y)). (TTS5.1)

The ratio is

    j_a(x)/j(x)
       = [integral_0^{x^2/(2a)}
                  u^((sigma-1)/2)exp(-u)du]
           /Gamma((1+sigma)/2).

It lies in [0,1] and increases to one for every x!=0 as a decreases.
This is not K_i times an indicator of a hard velocity-jump cutoff.
For |y|>=M sqrt(a), the ratio is bounded below by a positive structural
constant, but there is no stable lower bound at arbitrarily small y for
fixed a. The finite-cutoff scalar intensity is finite and equals the
common-clock intensity.

For any scalar C_b^2 test phi, the omitted small-q generator satisfies

    |(L_i-L_i^a)phi|
       <= [c_sigma L^2/(2(1-sigma/2))]
                    ||phi''||_infinity a^(1-sigma/2). (TTS5.2)

This follows by Taylor expansion at each fixed q, E J_i=0, and
E J_i^2<=L^2q. The estimate is uniform in all current states. For a
joint C_b^2 velocity test, replace L^2 by NL^2. Only the removed q range
is expanded; no nonexistent large-jump first or second moment is used.

## TTS6. Positive-age regularized inverse moments

Let the actual finite-cutoff process above start from any initial law.
For epsilon^2>=Na, bounded-test Dynkin, TTS4.1, and Jensen give

    y'(t)<=-c_* N^(sigma/2) E[Y_epsilon^(1+sigma/beta)]
          <=-c_* N^(sigma/2)y(t)^(1+sigma/beta).

Therefore, uniformly in a and in the initial law,

    E[(epsilon^2+R_a(t)^2)^(-beta/2)]
       <=[c_* N^(sigma/2)(sigma/beta)t]^(-beta/sigma),
       t>0, epsilon^2>=Na.                          (TTS6.1)

One can in particular take epsilon=sqrt(Na). One cannot send epsilon
to zero at fixed a: with all initial velocities equal, the no-clock-
jump event has positive probability and leaves R_a(t)=0. The displayed
regularization restriction is therefore substantive, not just a proof
convenience.

If along a_n->0 the centered velocity laws at a given t converge weakly
to a law R(t), TTS6.1 implies the same unregularized inverse moment for
that limit. For example, apply the bound first to
min(B,(delta^2+R_a^2)^(-beta/2)) with Na<=delta^2, pass the weak limit,
and then let B increase and delta decrease. Identifying that limit as
an actual solution of the original measurable-coefficient generator is
a separate issue, addressed only as a limitation below.

## TTS7. Conditional iid: exact finite-cutoff claim and its limits

Suppose all coordinates use the same deterministic kernel rule depending
only on their own (t,X_i,V_i), or the same measurable functional of their
own past. Suppose their initial states are iid and independent of the
clock. Conditional on the complete finite common clock and its q marks,
each trajectory is the same recursive measurable functional of its own
initial state and its own independent Gaussian mark sequence. Thus the
trajectories are iid conditional on that clock, exactly.

This conditional product structure fails in general if the map for one
coordinate depends on other particles; the pointwise generator estimate
does not require conditional independence, but this product claim does.
Extra common environmental randomness must also be included in the
conditioning if it is present.

The inverse-moment estimate TTS6.1 averages over the clock. It is not a
uniform quenched-in-clock smoothing estimate. For example, a fixed-a
clock with no event leaves deterministic initial velocities unchanged.
Conditional iid and a deterministic conditional regularization constant
are distinct assertions.

At infinite activity, conditional iid would follow from a common-clock
construction in which each trajectory remains a measurable functional
of its own independent marks and the shared clock. Such a construction
is not proved by the finite recursion alone for arbitrary measurable
state coefficients. A subsequential weak limit of the cutoff laws also
requires care: the uniform generator error TTS5.2 does not by itself
justify passing L phi(Z^a) to L phi(Z) when L phi is merely measurable
in the state. Existence, martingale identification, and preservation of
the claimed common-clock representation need a separate argument or an
applicable established theorem with its hypotheses checked.

No negative claim about such an argument is made. The checked result is
the explicit finite-cutoff mechanism, its exact marginal generators and
conditional product structure, and its uniform regularized all-beta
inverse-spread estimate. It does not yet supply projected spatial uniform
integrability or resolve the original Holder problem.
