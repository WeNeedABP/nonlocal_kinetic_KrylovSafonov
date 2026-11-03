# Independent audit of the full Kato iteration and additive endpoint

Date: 3 November 2026. Auditor: /root.
Verdict: NO_GAP_FOUND at the exact proper-class scopes below.

Read completely: KIB (communication_kato_contrast_interpolation_bootstrap.md,
5c5841ffb8d09a35df417b691290083c14a2ed7b) and EHT
(communication_weak_tail_endpoint_holder.md,
4308912ef90a1fefba7e82ff06bc8e6c334bd52b).
Their QHT/KQH, QHD, VBA and KVB inputs retain their exact previously
audited classical, reference-restart, exterior and essential-data scope.

## 1. Original-row interpolation and finite iteration

For e=k-a with integral e squared nu=b, and ORIGINAL f satisfying
|delta_w^2 f|<=A|w|^beta locally, sigma/2<beta<sigma, split at radius r.
Small marks cost C A sqrt(b) r^(beta-sigma/2) by Cauchy--Schwarz.
Intermediate marks cost C A r^(beta-sigma) by bounded contrast.
The original bounded exterior pays the remaining C M. For large b,
choose r=b^(-1/sigma); for bounded b use global Cauchy--Schwarz.
The result is |(L_k-L_a)f|<=C A b^q, q=1-beta/sigma in (0,1/2).
For beta>1 the proved C^(1,beta-1) regularity cancels the linear terms.

Concavity on REFERENCE paths times normalized time gives
E_R integral_0^h b^q<=h^(1-q)kappa(h)^q<=B^q h^[1-q(1-theta)].
Stopping the nonnegative integrand only decreases it. The exact
original equation, now against the additive reference, gives local
approximation exponent delta_next=delta+theta(1-delta).
No new large-action likelihood estimate is used at this stage.

KVB supplies one strict delta_0>1/2. Selecting increments between
theta/3 and theta/2 of the remaining distance to one avoids the single
integer velocity exponent and contracts that distance geometrically.
Every asserted subendpoint exponent uses only FINITELY many buffers.
The sum of added B powers is less than 3/(2theta), validating the
coarse polynomial stated in KIB. Constants can deteriorate as alpha
approaches the endpoint; no endpoint follows from an infinite limit.

## 2. A critical derivative tail without a critical moment

For the normalized additive kinetic increment, split marks at one.
The small-mark exponent has stable coercivity up to an additive
constant. Its first derivative uses sine cancellation; higher
derivatives use finite small-mark moments. Its characteristic
function and all derivatives decay faster than powers. Thus its
density q is uniformly Schwartz even with merely measurable
additive time/mark coefficients.

The large-mark law Pi is compound Poisson. Conditional on count N=n,
a union bound gives C n^(1+sigma) R^(-sigma) for the sum's tail.
The same bound covers R/n<1 by trivial domination. Uniform Poisson
moments yield Pi(|Y|>R)<=C R^(-sigma). In p=q*Pi, splitting |Y|>R/2
and its complement gives, for EVERY derivative order m,

    integral_(|z|>R) |D^m p(z)| dz <= C_m R^(-sigma).

This is a weak tail and does not assert a finite weighted sigma
moment. EHT uses precisely the former.

## 3. The local endpoint has no omitted exterior error

In the exact dyadic identity F_h-F_(2h)=R_h e_h, the bracket is O(Ah)
only on a larger interior set and O(M) globally. An inner start
reaching the complement requires normalized displacement at least
c h^(-1/sigma). The critical derivative tail therefore costs O(h).
Both pieces have EHT's stated physical derivative scales, including
the ballistic position contribution to initial-velocity derivatives.

Position summation gives exactly alpha_*=sigma/(1+sigma), a strictly
noninteger exponent below one. Velocity summation gives C^sigma
for sigma<1, C^(1,sigma-1) for sigma>1, and a Zygmund second-difference
bound at sigma=1. No global PDE or coefficient derivative is used.

For time, choose a fixed noninteger beta<sigma with
beta>max(alpha_*,sigma alpha_*). First compare spatial noise at the
SAME final velocity; its alpha_*-moment costs O(h). Then compare
velocity at the fixed ballistic center. Its beta-moment costs
h^(beta/sigma). If beta>1, necessarily sigma>1: the exact additive
increment has finite zero mean, so its linear Taylor term cancels.
Finally the genuine ballistic spatial displacement costs h^alpha_*.
This avoids both the divergent critical moment and a false Taylor
cancellation at a random spatial location.

A fixed cutoff inside the proved regularity region changes the
reference approximation by O(Mh), via the genuine exit probability.
Thus the local and time steps retain all exterior and exit terms.

## 4. Exact theorem scope

VBA's strict velocity bootstrap makes the generator error bounded
under a uniform quadratic budget, giving the local O(h) hypothesis.
For the LINEAR reference-Kato condition, KIB interpolation and
E_R integral b^q<=B^q h give that same hypothesis. Both yield EHT's
full Euclidean endpoint. For 0<theta<1, KIB supplies every strict
subendpoint; this audit does not assert an endpoint there.

The separately audited kinetic scaling lemma SBC applies at the
endpoint once EHT supplies the unit-budget input: its forcing
exponent becomes zero. Hence the two linear-budget endpoint classes
obey C[(1+B)M+H]. The strict power-Kato classes obey
C[(1+B^[alpha(1+sigma)/(sigma theta)])M+H].

The explicit smooth fixed-row family ASX excludes every exponent
larger than alpha_*. It does not refute the original request for
some positive exponent. Neither coefficient budget is supplied by
the unrestricted target; its exact hypotheses remain unchanged.

