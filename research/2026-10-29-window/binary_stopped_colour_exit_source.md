# Stopping at the first colour excursion preserves an exact receiving sink

Date: 2026-10-29. Author: /root/binary_current.
Status: proved original-law reduction. The scalar comparison in SCE6 is
UNPAID. No generator is replaced and no channel is subtracted.

Frozen dependencies:

- FCR, binary_flat_colour_action_reduction.md,
  3b373c391ae9df04b915687de6cb85dfba05c268.
- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
- FSR, binary_first_source_sharp_age_rate.md,
  6fb7eaad472123708ea8e09d8c73de2dd1147381.

## SCE1. The entire exceptional path event has mass O(alpha)

Retain the ORIGINAL square-integrable martingale M=U(t,Z_t), its initial
tag I in {0,1}, and the FCR1 estimates. In particular I is F_0 measurable
and E|M_T-I|<=C alpha. Thus |M-I| is a nonnegative submartingale. For a
fixed 0<eta<1/4 set

    tau=inf{t in [0,T]: |M_t-I|>=eta},

with tau=infinity if the set is empty. The usual first-exit stopping-time
version can be obtained using open levels and then increasing levels;
all inequalities below are unchanged at the threshold. Doob's weak-L1
inequality gives

    P(tau<=T) <= eta^(-1) E|M_T-I| <= C alpha/eta.       (SCE1.1)

This includes bad initial states and a jump directly to the opposite
colour. No continuity of M and no absence of a continuous martingale
part is assumed. One may equivalently use any lower threshold strictly
inside the flat intervals of FCR's clip to avoid boundary conventions.

Fix that clip F=Psi(U), with Psi=0 on (-infinity,eta] and Psi=1 on
[1-eta,infinity). On {t<tau}, F(t,Z_t)=I exactly. It remains important
that U, not this auxiliary clip, supplies the sharp modulus and the
original martingale equation.

## SCE2. Stopped Dynkin retains the full original generator

First take an original classical realization with common Borel
coefficient k(t,z,w). Write

    A phi = partial_t phi + v dot grad_x phi + L_k phi.

For each i define the surviving marginals and receiving exit measure

    mu_i(t,dz)=E[1_{I=i}1_{t<tau} delta_{Z_t}(dz)],
    nu_i(ds,dz)=E[1_{I=i}1_{tau<=T}
                          delta_(tau,Z_tau)(ds,dz)].

The exit measure includes tau=0. For a bounded smooth test with the
usual integrability for Dynkin's formula, stopped optional sampling
gives, at every deterministic t with a consistent endpoint convention,

    <mu_i(t),phi(t)> = E[1_{I=i}phi(0,Z_0)]
       + E int_0^t 1_{I=i}1_{s<tau} A phi(s,Z_s) ds
       - int_[0,t] phi(s,z) nu_i(ds,dz).                (SCE2.1)

At an exit jump the loss is evaluated at the RECEIVING state Z_tau.
This follows by splitting the terminal value phi(t wedge tau,Z_(t
wedge tau)) into survival and exit contributions. Replacing the loss
by a departure-state killing rate would not give this identity.

The full original even kernel appears in A. In particular SCE2.1 does
not delete the generally non-even channel of jumps which leave the
colour region. In forward weak notation the exact statement is

    (partial_t+v dot grad_x)mu_i = L_k^* mu_i - nu_i,

with the displayed initial law, including the possible initial atom
of nu_i. The total nonnegative loss satisfies

    sum_i ||nu_i|| <= C alpha/eta.                      (SCE2.2)

For a relaxed actual law the first, expectation-valued form of SCE2.1
remains valid with its retained predictable original compensator. A
common coefficient depending only on phase is asserted only when it
is available from the original classical law or a separately justified
projection. Stopping on a history event by itself does not establish
such a common phase coefficient.

## SCE3. The sink has a favourable binary uncertainty sign

Let a positive copy kernel Q_h act on the surviving phase measures,
write p_i=Q_h mu_i, p=p_0+p_1, b=p_1/p, and

    D_h(mu_0,mu_1)=int p_0 p_1/p.

Use zero for the integrand at p=0. For a smooth-in-time positive sink
with copied densities beta_i, its contribution to the physical-time
derivative of D_h is exactly

    - int [b^2 beta_0+(1-b)^2 beta_1].                 (SCE3.1)

Indeed the two partial derivatives of p_0 p_1/(p_0+p_1) are b^2 and
(1-b)^2. The contribution is nonpositive, and its absolute integral
is at most the total sink mass. The same finite bound survives
approximation of measure sinks: deleting a positive submeasure of
either tag changes D_h by at most its mass, since these derivatives
belong to [0,1]. A singular-time sink need not have a classical density;
no such density is used here.

Thus the stopping loss is paid by C alpha/eta in any fixed bounded
posterior-uncertainty balance. This does not bound the interior
coefficient-revelation current of the surviving law.

## SCE4. First-source cohorts keep the exact product birth source

Take the FIRST selected finite receiver event S from FSR, capped at
one event on each original path. Its full original joint birth measure
beta_i(ds,dx,dv) has the fresh-receiver product form supplied by the
unchanged thinning construction. No conditioning on survival is made
when defining beta_i.

Start the original future cohort at S. If tau<=S, kill it immediately
at its birth state; otherwise follow the SAME original future until
tau, when it is killed at Z_tau. Paths with S>T have no cohort. Every
path contributes at most one loss, and a loss occurs only on
{tau<=T}. Applying SCE2.1 between S and the later stopping time gives
the exact cohort weak equation

    (partial_t+v dot grad_x)mu_i^source
        = L_k^* mu_i^source + beta_i - nu_i^source,
    sum_i ||nu_i^source|| <= P(tau<=T)
                           <= C alpha/eta.            (SCE4.1)

Immediate loss when tau<=S is placed at (S,Z_S), so that the full
original product birth measure beta_i remains on the positive side.
The surviving cohorts lie in their flat original colour regions.
The source's positivity, exact receiver density, and lower tag masses
remain those of FSR before the explicitly bounded loss is paid.

For the first n selected births the identical argument costs at most
n P(tau<=T). It does not give the same bound for an uncapped count;
correlation between a rare excursion and a large Poisson count must
then be estimated separately.

## SCE5. The flat-state scalar inequality is still an original-law bound

For any scalar c in a fixed positive bounded interval, FCR3 and
restriction to {t<tau} give

    E int_0^T 1_{t<tau}|(c L_1-L_k)F(t,Z_t)|dt
          <= C_eta alpha.                             (SCE5.1)

There is no transition contribution in this stopped expectation.
The actual loss needed to stop the paths is already the finite
nonnegative receiving source in SCE2 or SCE4. This strengthens the
occupation-only formulation of FCR6 and keeps the entire original
martingale and two-anchor package available.

## SCE6. Exact remaining comparison obligation

SCE2 has the ORIGINAL forward operator L_k^* on all test functions.
SCE5 bounds a scalar replacement only when that operator acts on the
single auxiliary field F. It does not say

    L_k^* mu_i = L_c^* mu_i + a small measure,

nor does it control the same clipping source along a new scalar law.
Consequently the favourable sign of nu_i does not by itself allow the
scalar CWH theorem, a scalar viscosity comparison, or a scalar
occupation estimate to be applied to mu_i.

A valid next step would have to prove a comparison retaining these
original stopped measures and the exact receiving sink, or construct
a new law with its own paid source transfer. The bounded sink can be
discarded in a weak limit only after the other required compactness
and common-coefficient identities have been established. None of
those missing comparison statements is inferred from its sign.
