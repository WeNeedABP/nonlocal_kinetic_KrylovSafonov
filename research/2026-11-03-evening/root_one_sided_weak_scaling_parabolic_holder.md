# A direct coalescing coupling for one-sided weak-scaling equations

Date: 3 November 2026. Author: `/root`.
Status: complete auxiliary candidate; independent reconstruction requested.
Abbreviation: OSP. The application to time-dependent kinetic-radial
profiles is separate. This is a scalar theorem and is not a coupling
of the full kinetic phase process.

The decisive feature is that a simultaneous pair of positive jumps
can put two scalar states at exactly the same receiving point. Its
negative power-cost contribution stays nonzero as the power tends
to zero, while all unfavorable increments have a factor equal to
that power. Only finite-rate chains are used for the rough row.

## OSP1. Kernel class and theorem

Let nu(z) be a nonnegative, nonincreasing density on (0,infinity).
Write

    N(r)=integral_r^infinity nu(z) dz.

Assume N(1) is finite and positive, and that for fixed
0<a0<=a1<1, every r>0 and every b>=1 satisfy

    b^(-a1) <= N(br)/N(r) <= b^(-a0).                 (OSP1)

Fix 0<lambda<=Lambda and a Borel row k(t,y,z) in [lambda,Lambda].
Its scalar generator is

    L_k g(t,y)=integral_0^infinity
                         [g(t,y+z)-g(t,y)] k(t,y,z)nu(z) dz.

This is a one-sided finite-variation generator, without a compensating
linear term. Indeed OSP1 gives integral_0^1 z nu(z) dz<infinity.
Let B>0 and 0<t0<1 be fixed. Suppose g is bounded and continuous on
[0,1] x [0,infinity), is C1 in time and the scalar state on compact
subsets of (0,1] x [0,infinity) (right derivatives at zero suffice),
and satisfies POINTWISE

    |partial_t g-L_k g|<=H  on (0,1] x [0,B].          (OSP2)

Put M=||g||_infinity. No bound for the individual derivatives is
included among the constants. There are beta>0 and C<infinity,
depending only on a0,a1,lambda,Lambda,N(1),B,t0, such that

    |g(t,y)-g(t,y')|<=C(M+H)|y-y'|^beta
                  for t>=t0, y,y' in [0,B/2],          (OSP3)

    |g(t,y)-g(t',y)|<=C(M+H)|t-t'|^(beta/a1)
                  for t,t'>=t0, y in [0,B/4].          (OSP4)

One may take the following explicit exponent. Define

    c0=2^(-a1)[1-(3/2)^(-a0)]>0,
    C0=1/(1-a1)+2/a0,
    beta=min(a0/2, lambda c0/(4 Lambda C0)).            (OSP5)

In particular beta<1. The conclusion is uniform over families of
densities satisfying OSP1 with the same exponents and with N(1)
bounded above and below by positive fixed constants.

The pointwise source convention is deliberate: a finite-cutoff
one-sided chain can spend positive time at a fixed scalar state.
An essential-source PDE must first be converted to a valid pointwise
extremal/selected-row statement in its actual application. That
conversion is not inferred merely from the chain construction.

## OSP2. Exact power-cost integral

For 0<beta<=a0/2, integration by parts gives

    I_beta(delta)
      :=integral_0^infinity [(delta+z)^beta-delta^beta]nu(z) dz
       =beta integral_0^infinity (delta+z)^(beta-1)N(z) dz
       <=beta C0 delta^beta N(delta).                 (OSP6)

Both boundary terms vanish. Near zero the increment is O(z), and
zN(z) tends to zero because a1<1; at infinity beta<a0 pays the
power tail. For z<delta, OSP1 gives
N(z)<=N(delta)(z/delta)^(-a1), while
(delta+z)^(beta-1)<=delta^(beta-1). For z>=delta it gives
N(z)<=N(delta)(z/delta)^(-a0), while
(delta+z)^(beta-1)<=z^(beta-1). The resulting constants are
1/(1-a1) and 1/(a0-beta)<=2/a0, proving OSP6.

Also,

    integral_delta^(2delta) nu(z+delta) dz
       =N(2delta)-N(3delta)>=c0 N(delta).              (OSP7)

Use the upper scaling ratio from 2delta to 3delta and the lower
ratio from delta to 2delta. These two estimates are uniform over
the full class of base densities and all scales.

## OSP3. A literal finite-rate coupling

Fix a small cutoff epsilon>0 and retain only original marks z>=epsilon.
Each marginal is an ordinary pure-jump Borel chain, run backward in
physical time from a common starting time t: at elapsed time s its
row is k(t-s,Y_i,z). The dominating proposal rate Lambda N(epsilon)
is finite. One may extend k arbitrarily within the bounds outside
the comparison region; the construction below stops before using
an equation there.

At distinct states, name the lower state y_l and the upper y_h and
put delta=y_h-y_l. While delta>=epsilon, include the joint channel

    lower increment z+delta, upper increment z,
    joint density lambda nu(z+delta) 1_[delta,2delta](z) dz.
                                                               (OSP8)

Both receivers then equal y_h+z. The channel removes from the lower
marginal exactly lambda nu(u) 1_[2delta,3delta](u)du. It removes
from the upper marginal lambda nu(u+delta)1_[delta,2delta](u)du.
Both are dominated by their actual marginal kernels: the first
uses the lower row bound, and the second uses that bound together
with monotonicity of nu. All participating marks exceed the cutoff.
Run the two nonnegative residual marginal jump measures independently.

Here is an explicit finite-clock realization, rather than an
unproved measurable coupling selection. Propose the common channel
from the fixed finite density lambda nu(z)1_(z>=epsilon), accept
when z is in [delta,2delta] with probability nu(z+delta)/nu(z),
and use the two displayed increments. Independently propose each
residual marginal from Lambda nu(z)1_(z>=epsilon), accepting with
its nonnegative residual density divided by that proposal density.
The state ordering determines which marginal is lower. The ratios
are Borel; where a proposal density is zero define its acceptance
ratio as zero. On each finite time interval there are finitely many
proposals. The recursive time-inhomogeneous construction is therefore
Borel and nonexplosive. Its two predictable marginal generators are
exactly the original cutoff generators in the joint filtration.

At equal states use one synchronous copy of the common row for both
marginals. Equality is then permanent. Alternatively all arguments
below may stop on the first equality. They do not require an
infinite-activity process or uniqueness of a rough martingale problem.

## OSP4. Strict negative drift of the scalar distance power

Let F(y_l,y_h)=|y_h-y_l|^beta=delta^beta. The common channel OSP8
has action at most

    -lambda c0 delta^beta N(delta).

For a residual jump of the upper state, the positive cost increment
is [(delta+z)^beta-delta^beta]. For a lower-state jump it is

    [|delta-z|^beta-delta^beta]_+
          <=(delta+z)^beta-delta^beta.

In particular a lower-state mark z<=2delta cannot increase the
cost. Each residual marginal is bounded above by Lambda nu.
Discarding its negative increments and using OSP6 bounds the total
unfavorable action by 2 Lambda beta C0 delta^beta N(delta).
The exponent OSP5 consequently gives the EXACT cutoff inequality

    A_epsilon F <=-k0 delta^beta N(delta),
    k0=lambda c0/2>0,                    delta>=epsilon. (OSP9)

There is no small-cutoff error in this inequality. Removing a small
negative lower-state increment does not invalidate the proof because
all such increments were discarded in its upper bound from the
outset. The common reset window is retained whenever delta>=epsilon.

For later bounded Dynkin formulas, replace F by min(F,K) with
K>B^beta+1. At every pre-stop state with both coordinates in [0,B]
the departure value is unchanged and receiving values can only
decrease. Thus OSP9 also bounds the capped cost at those sources.
Finite-rate Dynkin needs no derivative at the diagonal, which will
be excluded by the positive gap stop anyway.

## OSP5. Expected coupling time and genuine ambient exits

Take two starting points in [0,B/2]. Fix 0<eta<|y-y'| and then
0<epsilon<eta. Put h0=t0/2 and stop the coupled cutoff chain at

    tau=min(h0, first gap<=eta, first max(Y_0,Y_1)>=B).

Until this actual stop both coordinates remain in [0,B], so
the gap is at most B. OSP1 implies

    inf_(0<delta<=B) delta^beta N(delta)=:m_B>0.        (OSP10)

For example apply the lower bound N(delta)>=N(B)(B/delta)^a0,
which gives delta^beta N(delta)>=B^beta N(B). The latter is bounded
below in terms of N(1),B,a0,a1. Applying bounded finite-chain Dynkin
to the capped nonnegative cost, then stopping at the stated bounded
tau, proves

    E tau <= |y-y'|^beta/(k0 m_B).                    (OSP11)

All actual overshoots remain in the terminal cost; nonnegativity
alone is used to discard that terminal cost. In particular no
geometric exit is removed from the ledger.

Choose a fixed smooth increasing 0<=phi<=1, zero on [0,B/2]
and equal to one on [B,infinity). At every pre-stop state,

    |L_k^epsilon phi|<=C Lambda integral min(z,1)nu(z)dz<=C,
                                                               (OSP12)

uniformly in epsilon. OSP1 bounds this integral by structural
constants times N(1). Each marginal's joint-filtration generator is
its actual original cutoff generator, so its own bounded test
formula remains valid at the joint stopping time. Since phi starts
at zero, summing the two formulas gives

    P(an ambient exit occurs at tau)<=C E tau.         (OSP13)

The terminal phi is evaluated at the true receiving state, including
an arbitrarily distant jump overshoot. A simultaneous coalescing
exit may harmlessly be included in this upper bound; its two g
values are in fact identical. Also

    P(tau=h0)<=E tau/h0.                              (OSP14)

This is the only time-budget cost. No independent conditional
endpoint argument or nonadapted path coupling is being used.

## OSP6. Original scalar PDE comparison and order of limits

For this fixed g, the omitted small generator part is bounded on the
comparison compact by

    e_epsilon<=Lambda ||partial_y g||_compact
                                   integral_0^epsilon z nu(z)dz,
    e_epsilon ->0.                                   (OSP15)

The compact includes a fixed receiving buffer beyond B, and physical
times [t0/2,1]. A separate bounded extension/localization gives the
same formula when the derivative assumption is only local there.
Apply the actual cutoff backward Dynkin identity for g to both
marginals up to the joint tau. Their signed backward drift has
absolute value at most H+e_epsilon before that stop, so

    |g(t,y)-g(t,y')|
       <=2(H+e_epsilon)E tau
                         +E|g(t-tau,Y_0(tau))-g(t-tau,Y_1(tau))|.
                                                               (OSP16)

On a small-gap termination that is not an ambient exit, the final
difference is at most the individual compact modulus omega_g(eta).
On all other terminations use 2M and OSP13--14. Therefore

    |g(t,y)-g(t,y')|
       <=C(M+H+e_epsilon)|y-y'|^beta+omega_g(eta).      (OSP17)

First let epsilon decrease to zero for this fixed profile, fixed
eta, and fixed comparison compact. Then let eta decrease to zero.
Continuity makes omega_g vanish. No process limit is taken in
either step. The resulting inequality is OSP3 and its constant
contains neither an individual derivative nor an individual modulus.

If g is smooth only for y>0, the same argument for two strictly
positive starts uses a compact bounded below by min(y,y') because
all jumps are positive. It proves OSP3 for positive starts with the
same structural constant. Those inequalities then provide the unique
continuous limit at y=0 whenever that extension is desired. They
do not assume a derivative or equation at a singular origin.

## OSP7. A uniform positive-increment time modulus

For completeness, the cutoff process's total increment on duration h
is dominated by the positive compound-Poisson sum with proposal
density Lambda nu(z)1_(z>=epsilon). Let that sum be S_h^epsilon.
Large-jump counting and Markov's inequality for the sum of smaller
positive marks give, uniformly in epsilon,

    P(S_h^epsilon>u)
       <=min(1,C Lambda h N(u)).                      (OSP18)

Indeed count proposals of size greater than u/2; on their complement
bound the sum of the smaller marks by its mean. OSP1 gives
integral_0^(u/2) z nu(z)dz<=C u N(u), and compares N(u/2) to N(u).

For 0<u<=1, N(u)<=N(1)u^(-a1). For u>=1,
N(u)<=N(1)u^(-a0). Integrating the probability bound at the dividing
scale h^(1/a1), with 0<h<=1 and beta<a0, gives

    E(S_h^epsilon)^beta<=C h^(beta/a1).               (OSP19)

All constants are uniform in epsilon. This proof does not require
constructing the infinite-activity dominating subordinator either.

Start a single backward cutoff chain at (t+h,y), y<=B/4, and stop
at time h or at its first exit from [0,B/2). A smooth cutoff zero
on [0,B/4] and one on [B/2,infinity) gives exit probability at most
Ch, by the same actual receiving-state argument as OSP12--13.
On the nonexit event, OSP3 at the common time t and OSP19 compare
g(t,Y_h) with g(t,y). The equation contributes at most
(H+e_epsilon)h. On exit the two bounded values cost at most 2M.
Let epsilon decrease to zero after writing this inequality. Since
beta/a1<1, the O(h) terms are absorbed by h^(beta/a1). This proves
OSP4. Larger time separations are covered directly by boundedness.

## OSP8. Scope and relevance

The theorem permits arbitrary Borel dependence of the row on time
and the scalar state, at arbitrary fixed ellipticity contrast. Its
power exponent is explicit and of order lambda/Lambda with the
weak-scaling indices fixed. It requires one-sided scalar jumps,
a nonincreasing common base density, and small-jump upper order
strictly below one. It is not a theorem for a kinetic state, a
two-sided multidimensional process, or a variable-order class
without the uniform weak-scaling comparison OSP1.

The proof is self-contained: positive-tail integration, finite
Poisson proposal clocks, bounded stopped Dynkin identities, and
two limits in estimates for one fixed classical function. It
imports no nonlocal Harnack theorem, density estimate, or rough-law
existence/uniqueness statement. Its intended kinetic application
uses a scalar radial coordinate in which the induced small order
is sigma/2<1, even when the original velocity order sigma exceeds one.
