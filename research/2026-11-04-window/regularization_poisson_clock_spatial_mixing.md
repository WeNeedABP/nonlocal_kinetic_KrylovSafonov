# A continuous Poisson clock destroys the Euler spatial code

Date: 2026-11-04. Author: `/root/kinetic_regularization`, following
`/root`'s suggested clock calibration.
Abbreviation: PCM. Status: complete elementary diagnostic; independent
audit requested. The lattice jump measure below is not stable-comparable
at all small marks, and this note does not resolve the target.

The distinction tested is specific: HQC's deterministic-grid conditional
means retain countable spatial carriers. An ordinary continuous Poisson
clock already removes that code in the corresponding additive lattice
martingale, with a bound uniform in its jump size.

## PCM1. Additive lattice velocity and the exact endpoint decomposition

In one dimension let N_t be Poisson of rate gamma/epsilon^2, gamma>0.
At each jump choose an independent sign xi_j in {-1,1}, with equal
probabilities, independently of the clock. Set

    V_t=epsilon sum_(j<=N_t) xi_j,
    X_t=x_0+int_0^t V_s ds.

The velocity is a martingale, has maximum jump epsilon, and has bracket
density gamma. Fix T>0 and put mu=gamma T/epsilon^2. Conditional on
N_T=n, the unordered jump times are independent uniforms on [0,T].
Their signs are independent of these times. Hence

    X_T-x_0=epsilon sum_(j=1)^n xi_j(T-U_j).              (PCM1)

Without conditioning on the terminal velocity, each summand is uniform
on [-epsilon T,epsilon T]. There is a more useful joint version. Given
N_T=n and V_T=epsilon m, exactly (n+m)/2 signs are positive. Subtract
the conditional mean (T/2)V_T from PCM1. Each signed centered uniform
has the same distribution, so

    Law(X_T-x_0-(T/2)V_T | N_T=n,V_T)
       = Law(Y_1+...+Y_n),
    Y_j iid Uniform[-epsilon T/2,epsilon T/2].            (PCM2)

The conditional law on the right is independent of the allowed value
of V_T. Thus a spatial smoothing estimate below holds for the JOINT
phase law, without discarding velocity.

## PCM2. Uniform sums and total variation

Let p_n be the density of the sum of n independent Uniform[-a,a]
variables. For all n>=1,

    ||p_n||_infinity<=C/(a sqrt(n)).                       (PCM3)

Here is an elementary proof. The characteristic function is sinc(a xi)^n.
For n>=2, Fourier inversion bounds its density by
(2 pi a)^(-1)int |sinc u|^n du. On |u|<=1 use
|sinc u|<=exp(-c u^2). On 1<=|u|<=2 use a fixed upper bound less than
one, and on |u|>=2 use |u|^(-n). The resulting integral is at most
C/sqrt(n). The case n=1 follows from its constant density.

The density p_n is symmetric and nonincreasing on [0,infinity).
Convolution preserves this property: for the next uniform convolution,
its derivative at x>0 is [p_n(x+a)-p_n(x-a)]/(2a)<=0.
Consequently, with total variation defined by sup_A |P(A)-Q(A)|,

    TV(p_n(x)dx,p_n(x-z)dx)<=|z|p_n(0)
                           <=C|z|/(a sqrt(n)).            (PCM4)

For example the first inequality follows by splitting at z/2, where
the two symmetric unimodal densities change order. It also follows by
the L1 derivative bound 2p_n(0), with the same TV convention.

## PCM3. Uniform joint-phase translation estimate

Let P_T^(x) be the law of (X_T,V_T) started from (x,0). Coupling the
same counts and terminal velocities in PCM2, and then using PCM4,
gives

    TV(P_T^(x),P_T^(x+z))
       <=e^(-mu)+C |z|/(epsilon T)
                            E[1_{N_T>=1}/sqrt(N_T)].

For a Poisson variable of mean mu,
E[1_{N>=1}/sqrt(N)]<=C/sqrt(mu). For mu>=1 this follows by separating
N>=mu/2 from the exponentially small lower tail; for mu<1 the claimed
upper bound is immediate from 1/sqrt(N)<=1 on N>=1. Therefore

    TV(P_T^(x),P_T^(x+z))
             <=e^(-gamma T/epsilon^2)
                        +C gamma^(-1/2)|z| T^(-3/2).       (PCM5)

One may also cap the right side by one. The atom in PCM5 is precisely
the possible no-jump path. The continuous component has a spatial
density; conditioning on terminal velocity does not spoil the same
mixture estimate.

For an initial independent balanced tag with positions x and x+z,
the Bayes error from the joint endpoint (X_T,V_T) is at least

    (1/2)[1-e^(-gamma T/epsilon^2)
                       -C gamma^(-1/2)|z|T^(-3/2)]_+.    (PCM6)

In particular, at T=1 and z=epsilon^3/2, it tends to 1/2. This is the
spatial carrier spacing in the deterministic-grid Euler calibration.
The continuous clock thus has an effect that cannot be read from the
bracket alone.

Independent copies in the d coordinate directions yield

    TV(P_T^(x),P_T^(x+z))
       <=d e^(-gamma T/epsilon^2)
                    +C gamma^(-1/2)|z|_1 T^(-3/2),        (PCM7)

by the product total-variation bound. The singular part is contained
in the events that at least one coordinate has no jump. This is still
an angularly atomic lattice model, not the target kernel class.

## PCM4. An exogenous clock extension and its exact independence premise

Suppose the deterministic rate is a(t)/epsilon^2 with
gamma<=a(t)<=Gamma. Split it into an independent constant baseline
gamma/epsilon^2 and the residual nonnegative deterministic intensity.
Both the kinetic position and velocity endpoints are sums of the two
independent endpoint pairs. Convolution contracts total variation, so
PCM5 continues to hold with the same baseline gamma.

The same argument applies conditionally on an exogenous random intensity
path, if that entire path is independent of the driving Poisson measures
used after conditioning. It does NOT apply by conditioning on the future
of a general predictable feedback rate. A rate depending on the already
realized baseline path need not leave the residual endpoint independent
of the baseline endpoint. This distinction is the exact limit of the
uniform additive estimate proved here.

## PCM5. What survives for arbitrary predictable even lattice rates

There is a weaker explicit bound that does not require that independence.
Let the actual jump compensator be

    [a_t/(2epsilon^2)](delta_(epsilon)+delta_(-epsilon))dt,
    lambda<=a_t<=Lambda,

with arbitrary predictable history dependence, and no other velocity
jumps or continuous martingale part. It may also depend on the initial
tag. Extend the actual jump measure to a deterministic potential clock
of rate Lambda/epsilon^2, with fair signs and uniform acceptance marks.
This is the usual causal thinning/completion construction: accepted
points have threshold a_t/Lambda, and complementary points fill the
remaining predictable intensity. Its deterministic compensator identifies
the potential Poisson driver relative to the retained causal past.

Consider exactly one potential point in [0,T], sign +, with acceptance
mark at most lambda/Lambda. This event guarantees one actual jump and
has measure

    [lambda/(2epsilon^2)]e^(-Lambda T/epsilon^2) ds

for its time s. Its endpoint is (x+epsilon(T-s),epsilon).
Thus every such actual law dominates, on that velocity slice, the
spatial measure

    [lambda/(2epsilon^3)]e^(-Lambda T/epsilon^2)
                              1_(x,x+epsilon T)(y)dy.

The analogous negative slice also holds. Two tagged laws initially at
x and x+z therefore have joint-endpoint overlap at least

    [lambda T/epsilon^2]e^(-Lambda T/epsilon^2)
                            (1-|z|/(epsilon T))_+.         (PCM8)

This is valid for two different predictable rates in the stated interval.
It is a genuine finite-clock common component, not a claim about a
deterministic marginal mimic. Its exponential loss is retained explicitly.
At T/epsilon^2 large it is far weaker than PCM5, and no uniform additive
translation estimate for arbitrary feedback has been proved here.

## PCM6. Relation to the active research problem

The ordinary-time clock and exact kinetic identity remove the explicit
HQC code in a tractable additive model. PCM8 shows which part of that
argument persists under arbitrary bounded feedback without a new theorem.
The strong estimate uses independence that is absent for general rows.

The actual target also has infinitely many smaller marks. Conditioning
on a finite number of potential lattice jumps does not freeze that
remaining dynamics, so PCM8 cannot be substituted for its finite-core
response payment. The next genuinely new step would need either a
feedback-uniform version of the continuous-clock mixing estimate or a
way to retain and charge the actual infinite small-mark component.

