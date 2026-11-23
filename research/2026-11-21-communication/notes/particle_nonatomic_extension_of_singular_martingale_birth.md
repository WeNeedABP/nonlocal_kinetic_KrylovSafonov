# NPS36 — Removing spatial atoms from the purely singular martingale example

21 November 2026 UTC. Author: `/root/height_particles`.
**Exact extension of PSM36; independent audit requested.**

This note uses the actual one-jump martingale construction in
`particle_purely_singular_martingale_birth_chain_countertest.md`,
frozen blob `4796b48efbe9738e6e407789db92748c74118d2d`.
It changes only the initial position by an independent random
translation. Every deterministic-time spatial marginal then has no
atoms. The entire spacetime occupation remains singular, and the
positive quadratic chain defect remains dominated by occupation.

## 1. A compact null set admits a nonatomic singular translation law

Let N be any compact planar Lebesgue-null set. There is a compact
perfect set C of Hausdorff dimension zero such that

    N + ({0} times C) is planar Lebesgue-null.          (N1)

Here is an explicit inductive construction. Choose positive numbers
epsilon_n with epsilon_(n+1)<epsilon_n/4 and epsilon_n<2^(-n^2).
Given epsilon_1,...,epsilon_n, set

    F_n={sum_(k=1)^n a_k epsilon_k: a_k in {0,1}}.

The finite union N+({0} times F_n) is compact and null, so choose
delta_n in (0,2^(-n)) such that its Euclidean delta_n neighborhood
has planar area less than 2^(-n). When choosing the next term impose
also epsilon_(n+1)<delta_n/4. Define

    C={sum_(n>=1) a_n epsilon_n: a_n in {0,1}}.        (N2)

The geometric decay gives

    sum_(k>n) epsilon_k <= (4/3)epsilon_(n+1)<delta_n.

Thus N+({0} times C) belongs to the delta_n neighborhood of
N+({0} times F_n), for every n. Its area is at most 2^(-n) for
every n, proving N1. It is compact by continuity of addition.

The binary coding in N2 is injective because each epsilon_n exceeds
the sum of its later terms. It follows that C is perfect and the
pushforward of independent fair binary digits is a nonatomic
probability measure m_C. The level-n cover by 2^n intervals of
length at most (4/3)epsilon_(n+1), together with epsilon_n<2^(-n^2),
proves dim_H(C)=0. The dimension assertion is not needed for N1.

## 2. Translate the literal actual martingale law

Take the PSM36 process (X,V) on its fixed strip [0,T], together with
its one fixed compact planar null carrier N. Let Z have law m_C and
be independent of its exponential birth clock and fair receiving
sign. Put

    Xtilde_t=Z+X_t,           Vtilde_t=V_t.             (N3)

Reveal Z initially. Conditional on that enlarged initial sigma
field the original argument is unchanged: Vtilde is still a
bounded true martingale, the original increment compensator is
still the actual two-atom even compensator P9, and Xtilde'=Vtilde.

The whole projected occupation is supported on the compact null
set in N1. Therefore

    rhotilde(dt,dx)=dt P(Xtilde_t in dx)

is purely singular on the entire strip. For every deterministic t,
its spatial marginal has no atoms, since for every x

    P(Z+X_t=x)=E[m_C({x-X_t})]=0.                     (N4)

No assertion of absolute continuity of those marginals is made.

## 3. The positive chain defect survives exactly

All moment currents are the spatial convolution of the PSM36
currents with m_C. The exact waiting occupation submeasure is

    rho_wait=e^(-q min(t,1))dt m_C(dx).               (N5)

The word submeasure is sufficient here; no pointwise disjointness
of its spatial support from the born population is needed. For
every bounded velocity test psi, convolution of P12 gives

    Div Jtilde_psi
      =q e^(-qt)1_(0<t<1)
        [(psi(u(t))+psi(-u(t)))/2-psi(0)]dt m_C(dx),  (N6)

and hence |Div Jtilde_psi|<=2q||psi||_infinity rhotilde.
In particular

    Div Jtilde_0=Div Jtilde_1=0,
    Div Jtilde_2=Stilde_2
      =q e^(-qt)u(t)^2 1_(0<t<1)dt m_C(dx)>0.        (N7)

The positive matrix measure formed from the first three moments
is entirely singular and has zero row divergence. The same
De Philippis--Rindler rank argument as in PSM36 yields a bounded
Borel btilde with conditional velocity delta_(btilde), rhotilde-
almost everywhere. Consequently

    Jtilde_1=btilde Jtilde_0,
    Jtilde_2=btilde^2 Jtilde_0,
    Div Jtilde_0=Div(btilde Jtilde_0)=0,
    Div(btilde^2 Jtilde_0)=Stilde_2>0,
    Stilde_2<<rhotilde.                              (N8)

The waiting population has velocity zero. Since its measure is
dominated by rhotilde, monokineticity implies btilde=0 rho_wait-
almost everywhere. Thus the chain defect is again carried where
the occupation value of btilde equals zero.

This rules out repairing the false ordinary chain rule by merely
assuming that the time-slice spatial marginals are nonatomic.
The receiving law remains finite, atomic, and inactive after its
single birth; neither stable comparability premise is restored.
The source is positive on rho_wait restricted to (0,1), not uniformly
on the entire occupation. These exclusions are identical to PSM36.

## 4. Provenance and scope

The null-set translation construction is proved above rather than
imported as an unverified measure-theoretic assertion. The actual
law, projection theorem, normal-current identities, and singular
matrix rank input are exactly those verified and cited in the
frozen PSM36 source. This extension was suggested after checking
whether an atom-free cumulative-rank formulation could restore
the otherwise false singular-part chain rule.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
