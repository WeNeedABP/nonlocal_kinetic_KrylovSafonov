# A chronological pressure cap gives a linear original-profile error

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.
This is an application of SCT's actual stopping-clock identity to the
positive pair pressure itself. It keeps the full original row, original
continuous profile, and genuine velocity-exit endpoint. It does not assert
that the capped pressure is a normal subcurrent or closes communication.

## PCP1. The actual clock and its uniformly bounded future potential

Use PET1's two independent original scalar kinetic particles, binary
initial labels I,I', and ORIGINAL martingales M,M'. Put

    D=X-X', W=V-V', e=M-I, e'=M'-I',
    eta=E|e_T|, eta'=E|e'_T|.

Let tau_R be PET's genuine strict pair velocity exit and choose the same
bounded odd velocity test. Thus

    Z=psi_R(V)-psi_R(V')=N+integral a_t dt,
    |Z|<=B_R, |a|<=A_R,
    Z=W before tau_R.

For a nonnegative smooth probability density g on R define

    A_g(t)=integral_0^(t wedge tau_R) g(D_s)W_s^2 ds.
                                                            (PCP1.1)

It is a continuous adapted increasing process. The bounded primitive
F(y)=integral_(-infinity)^y g and the product F(D)Z give, at every stopping
time theta<=T,

    E[A_g(T)-A_g(theta)|F_theta^pair] <= K_R,
    K_R=2B_R+T A_R.                                  (PCP1.2)

On {theta>=tau_R} the left side is zero. On the other event apply the
bounded-test product on [theta,T wedge tau_R]. The transport term is
exactly g(D)W^2 before the exit; the two endpoint products have absolute
value at most B_R each, and the drift costs T A_R. The stochastic integral
has zero conditional expectation after localization and removal of that
localization. Its integrand is bounded and the test martingale has a
bounded bracket rate, as recorded in PET1. The endpoint at tau_R is the
actual POSTexit value of the bounded test. No velocity overshoot moment
or conditional change of the row has been used.

The bound is independent of g's width and of the initial spatial gap.
It also holds for A_g^opp=1_(I!=I')A_g, since that tag is known initially.
Integrating out the independent partner preserves the same conditional
future bound in the first-particle filtration. A bounded conditional
future potential is not a pathwise bound on the clock's terminal value.

Here is a direct uniform tail consequence, with no external embedding
theorem required. Stop successively when A_g reaches 2K_R,4K_R,... .
Continuity makes each reached level exact. Conditional Markov inequality
and PCP1.2 make the probability of another increase of 2K_R at most 1/2.
Thus, for n>=1,

    P(A_g(T)>=2n K_R)<=2^(-n).                      (PCP1.3)

Consequently the terminal clocks have a uniform exponential tail, and

    E(A_g(T)-K)_+ <= C K_R exp[-c K/K_R].            (PCP1.4)

The same statements hold for the opposite-color clock. Constants c,C
are numerical. The trivial zero-clock case K_R=0 is interpreted separately.

## PCP2. Cap before removing the observation

For a FIXED deterministic K>0 set

    C_g(t)=min{A_g(t),K},
    dC_g=1_(A_g<K) dA_g.                            (PCP2.1)

The value of the indicator at A_g=K is immaterial to its Stieltjes
integral, because A_g is continuous. This is an actual chronological
pair stopping rule. In particular C_g(T)<=K pathwise.

Conditional Jensen and SCT's continuous-clock duality give

    E integral_0^T |e_t|dC_g(t)
       <=E[|e_T| C_g(T)] <=K eta,
    E integral_0^T |e'_t|dC_g(t) <=K eta'.           (PCP2.2)

For completeness, e_t=E[e_T|F_t^pair], since adjoining an independent
particle's history preserves the original martingale. Thus
|e_t|<=E[|e_T||F_t^pair]. Integrate this inequality against the continuous
adapted clock. Sampling its inverse levels, or applying conditional
expectation first at simple predictable approximations, gives exactly

    E integral E[|e_T||F_t^pair]dC_g(t)
                         =E[|e_T| C_g(T)].

There is no compensation of a future-selected event. The cap is applied
before the observation limit and before any singular pressure restriction.
There is also no quadratic cross-bracket estimate: bounded clock mass
pays the terminal L1 error directly.

One may instead cap A_g^opp, or multiply by any initial pair tag in [0,1].
Every formula above then holds with that actual tagged clock. This option
keeps the entire cap available for opposite-color pressure.

For the sharp family, MRP/STE and SCT give

    E|M_T-I|
      <=E|clip_[0,1](M_T)-I|+E dist(M_T,[0,1])<=C_T alpha.
                                                            (PCP2.3)

The original profile overshoot is therefore included. For fixed K,T,R,
PCP2.2 is an O(alpha) bound, rather than the square-root bound obtained
by applying Cauchy--Schwarz to an uncapped pressure and PET.

## PCP3. Capped marked pressure and its exact continuous-profile trace

Let eta_epsilon be a Gaussian spatial observation density, and choose
g_epsilon=eta_epsilon*check(eta_epsilon). Define the nonnegative marked
measure through its tests by

    integral Phi dLambda_(R,epsilon)^K
      =(1/2) E integral_0^(T wedge tau_R)
          1_(A_(g_epsilon)(t)<K) W_t^2
          integral_R eta_epsilon(x-X_t)eta_epsilon(x-X'_t)
            Phi(t,x,V_t,I,M_t,V'_t,I',M'_t) dx dt.
                                                            (PCP3.1)

Its total mass is exactly (1/2)E C_(g_epsilon)(T). It is dominated by
PET's uncapped pressure measure with the same Gaussian observation.
It is generally NOT the product of two independently restricted
one-particle posteriors: the legal cap depends on the actual pair history.
No such factorization is used.

Equations PCP2.2 and the Gaussian overlap identity give

    integral [|m-i|+|m'-i'|]dLambda_(R,epsilon)^K
                                  <=(K/2)(eta+eta').          (PCP3.2)

For each fixed original continuous profile and fixed R,K, remove epsilon
first. Before the genuine exit, bounded initial position support and
bounded alive velocity place the two latent positions and velocities in
a fixed compact set. The cap only decreases the pressure measure. PET3's
uniform continuity and Gaussian overlap argument therefore replaces the
recorded m,m' by U(t,x,v),U(t,x,v'), including on every weak subsequential
limit. Consequently

    integral [|U(t,x,v)-i|+|U(t,x,v')-i'|]dLambda_R^K
                                  <=(K/2)(eta+eta').          (PCP3.3)

Every singular part of this positive capped pressure inherits the bound.
If the uncapped and capped measures are taken along one joint subsequence,
then Lambda_R^K<=Lambda_R. Their total mass deficit satisfies

    ||Lambda_R-Lambda_R^K||
       <=(1/2) limsup_epsilon E(A_(g_epsilon)(T)-K)_+
       <=C K_R exp[-c K/K_R].                       (PCP3.4)

Tightness for this global statement follows from the compact alive latent
phase region and Gaussian output localization; alternatively each claim
can be stated on a compact physical base. Jointly retaining the recorded
marks and then using continuity fixes the original U values. No arbitrary
Borel receiving trace is asserted.

The same construction for the initially tagged opposite-color clock gives
a positive submeasure carried by i!=i'. If its uncapped expected pressure
has a uniform lower bound m_*>0, choose ONE K with the right side of
PCP3.4 at most m_*/2. The capped opposite-color pressure then retains at
least m_*/2 mass while PCP3.3 costs O(K alpha). This conclusion is uniform
over the sharp family when the initial support, T,R and m_* are fixed.
No existence of that pressure lower bound is supplied by this lemma.

## PCP4. The exact small-gap consequence and the remaining geometry

At a common spatial point the normalized sharp profile satisfies
|U(t,x,v)-U(t,x,v')|<=|v-v'|^alpha. Thus

    (1-delta^alpha)
       Lambda_R^K({i!=i', |v-v'|<=delta})
                      <=(K/2)(eta+eta'),       0<delta<1.      (PCP4.1)

For the sharp family and each FIXED delta<1,

    limsup_(alpha->0)
      Lambda_R^K({i!=i', |v-v'|<=delta})
                        <= C_T K/|log delta|.       (PCP4.2)

This is a linear-error improvement over PET4. It does not itself imply
that capped pressure has a fixed amount of mass at arbitrarily tiny
velocity gaps. The existing BPT subquadratic estimate in fact makes the
TOTAL small-gap critical pressure decay like a positive power of delta.
Any proposed contradiction must compare the actual gap-dependent lower
mass with both K and the sharp logarithmic gain; neither a positive total
pressure mass nor a fixed-gap choice alone does so automatically.

Finally, capping a clock gives a legal positive measure restriction. It
does not automatically give finite boundary for the corresponding
physical or Minty current, preserve a crossing-pressure entropy identity,
or pay an inverse velocity gap. Those chronology and geometric issues
remain separate. The unconditional conclusion here is a retained positive
pressure submeasure with O(alpha) ORIGINAL-profile error whenever a fixed
uncapped pressure mass is available.

Exact dependencies: PET1--3 for the bounded actual test and Gaussian
pressure construction; SCT1--2 for actual stopping-clock duality;
PST5.1/its preceding MRP decomposition for PCP2.3. The cap and tail
arguments above are supplied in full.
