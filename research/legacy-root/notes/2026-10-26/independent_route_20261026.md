# Fresh-reset terminal concentration despite small jump variation

Date: 2026-10-26. Author: /root/independent_route.
Status: written auxiliary proof, author checked; separate audit requested.
The unrestricted backward Holder target remains unresolved.

## FVT0. Question and precise scope

The proposed shortcut is that, after conditioning on a finite proposal stream,
the endpoint is affine in a fresh reset velocity on each acceptance branch,
and small total variation of the residual jumps might control the weighted
multiplicity of those branches uniformly. The result below rules out a
consequence asserting uniform terminal spatial density, uniform integrability,
or spatial translation compactness from that variation smallness alone.

It does **not** refute a positive overlap between two starting laws under the
same kernel, a solution-specific signed comparison, arbitrary-set occupation
UI in physical time, or the target Holder estimate. These are distinct
statements. In particular, the concentrating laws below may all share the same
microscopic bias and therefore still overlap strongly.

The proof builds on GSF1--3 in
geometric_shell_focus_integrability_20261025c.md, frozen Git blob
1e212dc58dc9425eef19c04ab04c1bd068d9f6f1, and the explicit uniform circle
reset component in Section 2 of invariant_measure_probe.md, frozen Git blob
f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676. Those arguments were read, including
the corrector bounds and the reset coupling. No local Brownian regularity
theorem is imported.

## FVT1. Circle data and uniform finite-time mixing

Fix 0<sigma<1 and 0<lambda<Lambda. Let

    a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/2,

and choose the fixed geometric ratio L>2, the coefficient b_J, invariant
probability nu_J, and constants b0,c0,kappa0 from GSF1--3:

    b_J(z,w)=a0+epsilon sum_(i=1)^J
                    1_(L^(-i)<=|w|<2L^(-i)) cos(L^i z),
    lambda<=b_J<=Lambda,
    S_J(z)=J^(-1) sum_(i=1)^J [-cos(L^i z)],
    F_J={z in T:S_J(z)>b0/4},
    H(F_J)<=exp(-c0 J),       nu_J(F_J)>=kappa0>0.        (FVT1.1)

Here T=R/(2pi Z), H is normalized Haar measure, and the generator M_J
integrates real increments with density b_J(z,w)|w|^(-1-sigma).
The constants and L are independent of J.

For clarity the finite-time mixing input follows directly from the kernel.
All modulated shells lie in |w|<2. For y in [0,2pi), the real increment
w=y+2pi lies in [2pi,4pi), where its density is at least
a0(4pi)^(-1-sigma). Thus the periodized kernel contains the state-independent
uniform reset operator

    gamma [int_T phi dH-phi],
    gamma=2pi a0(4pi)^(-1-sigma)>0.                       (FVT1.2)

Subtracting this component leaves a nonnegative jump kernel. Couple two
circle processes by their common first reset and identical future driving
noise. They coincide after that reset. Consequently, for every initial
probability mu and all theta>=0,

    ||mu P_theta^J-nu_J||_TV <=2 exp(-gamma theta),        (FVT1.3)

using total variation norm sup_(|phi|<=1)|int phi dmu|. In fact the
difference on each event is at most exp(-gamma theta); the weaker displayed
constant will suffice. This estimate is uniform in J and in mu.

This is an actual finite-J process. Its construction uses additive stable
jumps below L^(-J) and a finite dominating proposal process above that
cutoff. The same construction proves uniqueness needed for the reset
coupling; there is no assertion of uniqueness for an infinite-shell limit.

## FVT2. A fixed duration and arbitrarily small prescribed variation

Fix any r in (0,1/16]. Let U have, for example, the uniform distribution
on [-1/8,1/8]. Set X_0=0, V_0=U, and regard U as a fresh reset mark,
independent of all subsequent driving variables.

Choose a fixed duration T in (0,1/4], small enough that

    C_sigma Lambda T r^(-sigma)<=kappa0/4,
    C_sigma=2/sigma+2/(1-sigma).                         (FVT2.1)

Choose a fixed a>0 small enough that

    Theta=T^(1+sigma)/[(1+sigma)a^sigma],
    2 exp(-gamma Theta)<=kappa0/4.                      (FVT2.2)

Both T and a are chosen before J and remain fixed as J tends to infinity.
The freedom to make r small is permitted; no J-dependent shrinking
observation time is used in the concentration sequence.

For 0<=t<T define the real kinetic kernel

    K_J(t,x,v,v+w)
      =b_J((x+(T-t)v)/a, (T-t)w/a)|w|^(-1-sigma),       (FVT2.3)

and set its coefficient equal to a0 at t=T and outside that interval.
It is measurable, increment-even, and lies between the original lambda
and Lambda stable bounds. The process has literal transport dX_t=V_t dt.

For each fixed J, increments |w|<a/(T L^J) have constant coefficient a0
throughout [0,T]. Larger proposals have finite dominating rate. This
constructs the actual nonexplosive process with all residual jumps;
the finite proposal rate may depend on J. No residual jumps are deleted
from its law.

Because sigma<1, the small jumps have finite absolute variation. Let G_J
be the event that there is no velocity jump larger than r before T and
the sum of the absolute sizes of all jumps of size at most r is at most r.
The predictable compensator bounds give

    P(exists jump |w|>r by T)
       <=(2Lambda/sigma) T r^(-sigma),

    E sum_(t<=T,|Delta V_t|<=r)|Delta V_t|
       <=[2Lambda/(1-sigma)] T r^(1-sigma).

Markov's inequality and (FVT2.1) imply

    P(G_J^c)<=C_sigma Lambda T r^(-sigma)<=kappa0/4.     (FVT2.4)

These bounds are conditional on any initial U and uniform in J. On G_J,

    Var_[0,T](V-U)<=r,   sup_t |V_t-U|<=r,
    |X_T-TU|<=Tr.                                      (FVT2.5)

In particular every such path stays in |V|<1/4 and |X|<1/4. Thus G_J is
a subevent of survival under the ordinary first exit from that fixed
box, and the conclusion also supplies a surviving sublaw. An exit
overshoot is not ignored; such paths simply do not belong to G_J.

The variation bound can be made an arbitrarily small fraction r/(1/8)
of the fresh mark's fixed velocity range. This is a precise small-jitter
regime for the affine endpoint map U -> TU.

## FVT3. Endpoint concentration from the fresh smooth mark

Put

    M_t=X_t+(T-t)V_t.

Transport cancels in this coordinate. Each velocity increment w changes
M_t/a by (T-t)w/a. For a smooth periodic test, change variables in the
jump integral to obtain the circle generator

    ((T-t)/a)^sigma M_J.                               (FVT3.1)

Therefore the modulo law of M_t/a is the law of the fixed circle
process M_J run for the deterministic operational time

    theta(t)=int_0^t ((T-q)/a)^sigma dq.

This statement holds for any initial law: here M_0/a=TU/a modulo 2pi,
which is induced by the fresh bounded-density U. The actual projection
solves that time-changed finite-J martingale problem, whose uniqueness
follows from the same interlacing construction. Thus no independence of
M from the other kinetic coordinate is assumed.

At t=T, M_T=X_T literally, and theta(T)=Theta. By (FVT1.1),
(FVT1.3), and (FVT2.2),

    P(X_T/a modulo 2pi in F_J)>=3kappa0/4.              (FVT3.2)

Let

    A_J={x in [-1/4,1/4]: x/a modulo 2pi in F_J}.

Only finitely many periods, their number independent of J, meet this
fixed interval. Hence

    |A_J|<=C_a exp(-c0 J) ->0.                         (FVT3.3)

On G_J the endpoint lies in [-1/4,1/4]. Subtracting (FVT2.4) from
(FVT3.2) therefore gives

    P(G_J and X_T in A_J)>=kappa0/2.                   (FVT3.4)

Define the finite positive endpoint submeasure

    mu_J(B)=P(G_J and X_T in B).

It has mass at most one, is supported in the fixed bounded interval,
and satisfies mu_J(A_J)>=kappa0/2 while |A_J|->0. It is accordingly
not a uniformly integrable family relative to Lebesgue measure.
This is true for the small-total-variation sublaw itself, not only
for exceptional large-noise paths.

For every fixed J the full endpoint law is absolutely continuous:
the additive truncated-stable kinetic semigroup between finite
proposals has a density at every positive elapsed time; the finite
proposal expansion multiplies by bounded measurable acceptance
probabilities and translates velocity, preserving absolute continuity.
Equivalently use its kinetic Fourier exponent, bounded below by the
integral of c|eta+q xi|^sigma-C_J. Conditioning by 1_G_J produces a
sublaw of that absolutely continuous endpoint law. No uniform density
constant is asserted.

The same conclusion holds if the fresh U has any other law: uniform
mixing (FVT1.3) is independent of that law. A bounded smooth compactly
supported density inside [-1/8,1/8] may be used instead of the displayed
uniform density if preferred.

## FVT4. No uniform spatial translation modulus

Suppose, contrary to this example, there were a nondecreasing modulus
omega(h)->0 such that

    ||tau_h mu_J-mu_J||_TV<=omega(|h|)                  (FVT4.1)

uniformly in J. Let rho_epsilon be a nonnegative smooth spatial
probability mollifier supported in [-epsilon,epsilon]. Then

    ||mu_J-rho_epsilon*mu_J||_TV<=omega(epsilon),
    ||rho_epsilon*mu_J||_infinity<=C/epsilon.

Consequently

    kappa0/2<=mu_J(A_J)
       <=omega(epsilon)+(C/epsilon)|A_J|.

First choose epsilon so that omega(epsilon)<kappa0/4, then send J to
infinity using (FVT3.3). This is impossible. Thus no structural uniform
spatial translation modulus follows for these terminal sublaws from
a fresh reset plus a pathwise small total variation of all residual
velocity jumps.

The conclusion also excludes a uniform BV bound, any uniform L^p
bound with p>1, and a uniform superlinear density functional for this
family. It does not exclude an estimate involving additional
regularity of the actual microscopic coefficients.

## FVT5. What remains open

The example is at one fixed terminal time T, after a fixed interval
chosen once for each prescribed variation threshold. It supplies no
positive occupation mass on a shrinking physical-spacetime set.
It therefore does not refute projected spacetime occupation UI or a
small L^(1+epsilon) occupation exponent.

Nor does it separate two starting laws under one common kernel:
the uniform reset mechanism used in (FVT1.3) actually brings their
focus phases toward the same nu_J. A branch method targeting direct
common mass rather than individual density bounds must still be
tested. The potentially useful next question is whether the branch
multiplicity shared by two starts has an overlap lower bound even
when either single marginal has the concentration in FVT3.

Finally no bounded classical target solution with unbounded Holder
seminorm is constructed here. This is a scoped obstruction to one
smoothing shortcut, not a counterexample to the requested estimate.

