# Burgers graph-tube bounds retain the original bounded-jump law

Date: 2026-11-03. Author: /root/communication.
Status: new bounded-jump/small-floor extension of BGS; independent audit
requested. The only added process is an auxiliary finite tail AFTER
the exact drift straightening. The original X,V and all its futures
remain unchanged.

## SBG1. Actual small-mark floor

Let the actual conservative kinetic law satisfy X'=V, cadlag
pure-jump V, zero continuous martingale part and zero symmetric-
truncation drift. Its predictable row is increment-even and obeys

    K_t(w)<=Lambda |w|^(-d-sigma) for every w!=0,
    K_t(w)>=lambda |w|^(-d-sigma) for 0<|w|<=R_*,
    0<sigma<2, R_*>0.                               (SBG1)

The row may vanish outside that ball; hence this includes the
bounded-jump law used in the inherited whole-graph reduction.
It may read the whole actual history. No new row regularity,
moment, density or phase-Markov assumption is introduced.

Let g:R^d->R^d be globally L-Lipschitz and T>0. Put

    lambda_*=lambda exp(-d-sigma/2),
    Lambda_*=Lambda exp(d+sigma/2),
    R_0=exp(-1/2)R_*,
    q=lambda_* |S^(d-1)| R_0^(-sigma)/sigma,

    delta=min{T, [4(1+L)]^(-1), (1+q)^(-1)}.          (SBG2)

The harmless 1+q also bounds the source-free finite tail interval
when q is small. Constants below depend only on d,sigma,lambda,
Lambda; R_* enters explicitly through q and delta.

Then there are structural C,beta>0 such that

    P(|V_T-g(X_T)|<=r)
            <=min{1,C (r delta^(-1/sigma))^beta}.     (SBG3)

In particular the exact graph has zero terminal mass at every
T>0. The same conditional statement holds after a stopping-time
history for a graph fixed by that history, with a deterministic
L bound and an available interval of length delta.

## SBG2. Straighten the SAME original law first

For smooth g, run BGS's backward Burgers construction only on
[T-delta,T]. It produces the actual predictable matrix A and

    Z_t=A_t[V_t-b(t,X_t)],
    dZ_t=A_t dV_t,
    ||A_t||,||A_t^-1||<=exp(1/2).                   (SBG4)

Everything here is an exact functional of the original path.
Its transformed row is

    K^Z_t(z)=|det A_t|^-1 K_t(A_t^-1 z).

It has the global stable upper bound Lambda_* and the lower
bound lambda_* whenever |z|<=R_0, because then
|A_t^-1 z|<=R_*.

The truncation drift is still zero by increment evenness. This
is the same characteristic calculation independently checked
for BGS; it uses no tail that the original law does not have.

## SBG3. Complete only Z by an independent finite tail

Enlarge the probability space by a compound Poisson process L,
independent of the ENTIRE original history and future, whose
Levy density is

    j_tail(z)=lambda_* |z|^(-d-sigma)1_(|z|>R_0).

Start L at zero at the left endpoint. Its finite rate is exactly
q in SBG2. Define the auxiliary semimartingale

    Z^dagger=Z+L.

Its actual row in the enlarged filtration is K^Z+j_tail, which
has the complete stable lower bound lambda_* and upper bound
Lambda_*+lambda_*. It is still even and has zero symmetric-
truncation drift. Its tail need not have a first absolute moment;
the even finite Levy measure and canonical truncation convention
are sufficient.

Apply scalar projection PTC to Z^dagger over the elapsed delta.
On the no-added-tail event, Z^dagger_T=Z_T. Moreover that event
is independent of the complete original Z path and has probability
exp(-q delta). For each fixed scalar direction e,

    exp(-q delta) P(|e.Z_T|<=a)
       =P(|e.Z^dagger_T|<=a, N_tail=0)
       <=C (a delta^(-1/sigma))^beta.                (SBG5)

Since q delta<=1, its cost is at most e. Conditional on a retained
starting history the same equality holds, with the new independent
tail sampled after that history. This is FTC's multiplicative
completion idea applied to the EXACTLY STRAIGHTENED semimartingale.

No tail is added to the physical V, and no physical position is
recomputed. In particular b(t,X_t), A_t and the event
V_T=g(X_T) refer to the original process throughout.
The auxiliary Z^dagger is only a device for applying PTC.

At the terminal time,
|V_T-g(X_T)|<=r implies |e.Z_T|<=exp(1/2)r.
Equation SBG5 proves SBG3. Mollifying g as in BGS gives the
Lipschitz result with the same constants.

## SBG4. Holder graphs and measurable terminal-time families

The same argument as BGS5 applies to a globally gamma-Holder
graph with constant H. Its mollification slope and error are
unchanged. The new fixed factor q contributes only
r(1+q)^(1/sigma) to the normalized tube radius. Therefore, at each
fixed positive T,

    P(|V_T-g(X_T)|<=r)
       <=C_(T,R_*,H,gamma) r^beta_gamma,
    beta_gamma=beta[gamma(1+sigma)-1]/(gamma sigma)>0

whenever gamma>1/(1+sigma), with the trivial bound one for other
radii. At the critical exponent the same little-Holder condition
as BGS18 yields zero exact graph mass.

For a jointly Borel family g(t,x) with a uniform spatial Lipschitz
constant L, no temporal regularity is needed. On I=[t_*,T_*],

    integral_I P(|V_t-g(t,X_t)|<=r)dt
       <=C |I| min{1,
          [r(t_*^(-1)+1+q+L)^(1/sigma)]^beta}.       (SBG6)

The corresponding uniform spatial Holder and little-Holder
conclusions follow. The Lipschitz decoding slope still needs
order r^(-sigma) to have an order-one success probability,
up to the fixed t_* and R_* terms.

The constants are allowed to depend on the fixed small-mark
cutoff R_* through q. No result is claimed uniform as that
lower-floor radius is sent to zero.

## SBG5. Scope and faces

The theorem applies to an existing conservative law satisfying
SBG1. For an alive event of an existing stopped process embedded
in such an original law, its graph probability is bounded by the
unconditioned original graph probability. It does not manufacture
a conservative realization of an arbitrary killed forward
equation or delete a killing source face.

The result excludes these regular graph tubes and their countable
unions. It does not bound an arbitrary Borel graph, prove a
source-to-horizontal trace, or establish the original unrestricted
Holder theorem. The full original-row distinction is maintained:
an auxiliary independent tail is used only for scalar concentration,
with its no-jump event explicitly paid.

## Frozen dependencies

BGS: pairing_burgers_straightening_graph_tubes.md,
a935b84da29d86a1e3d7c55344cef92f1fe33aad.
Independent audit:
communication_audit_burgers_graph_tubes.md.

PTC: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
FTC: ../2026-11-02-window/current_small_mark_completion_concentration.md,
d15b87dee21c3c77af26452736516fc0854db66d.

The new step is to perform finite-tail completion after the actual
Burgers/matrix transformation. This avoids altering the original
kinetic path on which the terminal graph is evaluated.
