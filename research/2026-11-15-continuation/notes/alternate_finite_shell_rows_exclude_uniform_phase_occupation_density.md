# The finite-shell class already excludes a uniform phase occupation modulus

Date: 2026-11-15 UTC.
Author: /root/independent_route.
Abbreviation: **PVO**, version 1.
Status: exact scope obstruction using the inherited finite-shell invariant laws.

## 1. Statement

Even at arbitrarily small FIXED positive contrast, the finite original-row
class used in CFR does not have a uniform absolute-continuity modulus
for its FULL (t,x,v) occupation, when the allowed initial phase law is
an arbitrary probability with compact support. In particular no uniform
L^p phase-occupation density bound, p>1, can hold in this scope.

This does not contradict CFR's spatial L2 column theorem. The obstructed
output includes velocity. It is not a classical-solution counterexample
to the repository target.

## 2. Exact inherited input, with no glued row

Fix d=1, 0<sigma<2, a>0 and ANY 0<e<a, however small. The original
finite-shell construction in the 28 October AUDIT, Section 6.2--6.3,
gives integers n_j increasing sufficiently rapidly and actual smooth
finite-shell invariant circle probabilities mu_N for

    q_N(v,w)=a+e sum_(j<=N)
              1_(1/n_j<=|w|<2/n_j) cos(n_j v).                (PVO1)

The shells are even and disjoint. All other marks retain the complete
baseline a. The probabilities mu_N converge weakly on the circle of
period P=2pi to a probability mu carried by a Lebesgue-null set A.

Each q_N is exactly WPI/CFR's finite row: xi_j=0, zeta_j=n_j,
theta_j=0. Its physical perturbation has finite intensity for every N.
The structural tuple (sigma,a-e,a+e) is fixed as N increases.
The invariant circle density is smooth for every finite N; no singular
coefficient or glued infinite generator is used in the following argument.

Take real representatives of mu_N in [0,P). Start the real kinetic
law from X_0=0 and that velocity law, and let X'=V. Its actual real
finite-interlacing construction is RLO2. Periodicity gives

    Law(V_t modulo P)=mu_N,  for every deterministic t>=0.    (PVO2)

The same conclusion holds if X_0 instead has any fixed compactly
supported density independent of V_0. Thus the position atom is
unnecessary. No uniqueness or selection claim for an infinite-row
martingale problem is needed.

## 3. A direct finite-law contradiction, without a weak path limit

Fix h>0. The full even stable upper bound gives, uniformly in N,

    P(sup_(0<=t<=2h)|V_t-V_0|>R)<=C h R^(-sigma).             (PVO3)

This is the original-row maximal estimate: exclude a mark larger
than R/2, then apply the square-martingale maximal inequality to
the remaining compensated marks. Evenness cancels the annular
drift; no large-jump first moment is assumed.

Choose a fixed R sufficiently large that the right side is at most
1/8. Let K_v=[-R,P+R] and K_x=[-2h(P+R),2h(P+R)] (enlarge K_x
by the fixed initial position support if a density was chosen).
With probability at least 7/8 the entire path up to 2h lies in
K_x times K_v.

For every eta>0, choose a circle open set O_eta containing A with
circle Lebesgue measure at most eta. Since mu(O_eta)=1, weak convergence
and the open-set Portmanteau inequality imply mu_N(O_eta)>=7/8 for
all sufficiently large N, depending on eta. By PVO2, at every
h<=t<=2h,

    P(V_t modulo P in O_eta)>=7/8.

Define the measurable spacetime set

    E_eta=(h,2h) times K_x times
              [K_v intersect (O_eta+P Z)].

For all sufficiently large N, the union bound therefore gives

    E_N integral_h^(2h) 1_(E_eta)(t,X_t,V_t)dt >=3h/4.        (PVO4)

On the other hand K_v meets only a fixed finite number of circle
periods, so

    |E_eta| <= C_(h,R,P) eta ->0.                            (PVO5)

Consequently no bound of the form

    E_N integral_h^(2h) 1_E(t,X_t,V_t)dt <= omega(|E|),
    omega(r)->0 as r->0,

can hold uniformly over N, even though all the rows are finite,
smooth in the state variable, original-increment-even, and have
the same arbitrarily small contrast. In particular an L^p
phase-density bound would contradict PVO4--5 by Holder's inequality.

The initial velocity densities vary with N and are not claimed to
have a uniform L-infinity norm. This is the same arbitrary finite
initial-measure scope as CFR; no assertion about a specially fixed
Student product receiver is needed or made here.

## 4. The Fourier calculation locates the same obstruction

If a terminal velocity frequency ell is added to CFR's latent input,
the backward-age frequency becomes

    eta=b(k+S)+ell+Z-tS.

It is affine in (k,ell,t), so the convex reference construction itself
still makes sense. But the extracted long-gap factor is now

    exp[-b_K(|k+S|^sigma+|ell+Z-tS|^sigma)].

Its integral over all k,ell and a bounded time interval is a
history-uniform constant, rather than the 1/N time-slab gain of
CFR. The ell integration absorbs the motion of tS. The present
negative-volume/Hölder calculation therefore has no positive
full-phase density conclusion. PVO1--5 show that this missing
uniform conclusion is a real obstruction in the existing finite
class, rather than merely an omitted technical estimate.

## Exact sources read for this deduction

- research/2026-10-28/AUDIT.md, blob
  f86094a120c644f80c6bcbe84bd4f91f9aacf408, complete Section 6.
  Only the finite-shell invariant probabilities, their smoothness,
  and their singular weak limit are inherited here.
- research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md,
  blob 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7, especially RLO1--RLO2.
  The real finite-interlacing law and full-row maximal estimate are used.
  Its later row gluing, reset shift, and outgoing kinetic focus are not used.
- CFR v1, alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md,
  blob 2e3a9f0d9fbad985aba2f755fc876d95b40967ec, for the precise
  proposed phase-extension scope and spatial-only conclusion.

This note was created directly as a new GitHub blob after executor
access became unavailable. It is not a reconstruction of lost old bytes.
