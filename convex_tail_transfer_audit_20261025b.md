# Whole-note audit of the convex tail-transfer inequality

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for CTT1--5 in the stated product-averaged,
collision-side scope. This is an independent LLM mathematical audit,
not formal verification or external expert certification. No physical
transport estimate or original Holder conclusion is certified.

## CTA1. Frozen sources and provenance

I read the entire candidate `convex_tail_transfer_20261025b.md`, frozen
Git blob `b5fb3458775d94d1efb9260465f422541f965eb6`. Before reading it,
I independently checked the proposed convex-tangent argument from the
author's short description and reported that its inequality direction
and generator identification were valid.

The complete TTC dependency, blob
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`, and BCS dependency, blob
`5f09b5cf6176ac5491d5d2d3049eeb64496c3c48`, had already been read and
independently checked in previous tasks. I reconstructed the relevant
convexity, tangent, Gaussian-update, and weak-law chain-rule steps again
below. The exact original target was read earlier in checkpoint.md.
The review is not blind; the source and intended research use were known.
I did not modify the candidate.

## CTA2. CTT1: convexity and the mass-zero derivative

Completing the square proves the displayed Gaussian center identity.
The Laplace representation of `(epsilon^2+R^2)^(-beta/2)`, valid for
every beta>0, then expresses Phi as a positive mixture of

    (m,Q) -> m^(1-N)Q^N=m(Q/m)^N.

This is a convex perspective. Positivity of the mixture preserves
convexity, and the kernel bound gives `0<=Phi(f)<=m epsilon^(-beta)`.
This also gives continuity at the zero measure and the asserted
degree-one homogeneity.

For a signed perturbation g with zero total mass, differentiating the
N-fold numerator gives exactly

    D Phi(f)[g]=N integral psi_f(v)g(dv),
    psi_f(v)=E_(pi^(N-1))H_epsilon(v,V_2,...,V_N),
    H_epsilon(V)=(epsilon^2+|PV|^2)^(-beta/2).

No mass-factor derivative remains because g has mass zero. The derivative
needed for the segment from f to P_q f is therefore exactly CTT1.1,
including when f has atoms. At fixed epsilon all derivatives of the
regularized radial kernel are globally bounded; averaging leaves psi_f
globally bounded C2, with constants independent of f or its moments.

For comparison, the full derivative test for an arbitrary signed direction
would be `N psi_f-(N-1)E_(pi^N)H_epsilon`. Its additional term is constant
in v and is annihilated by the mass-preserving scalar generator. Thus
omitting it in the candidate introduces no tangent or generator error.

## CTA3. CTT2: the decisive tangent direction and product update

Freeze the kernel rule before defining P_q. Its source-velocity dependence
can be arbitrary measurable dependence: the resulting transition kernel
is still a linear mass-preserving Markov operator on f. Convexity gives

    Phi(P_q f)>=Phi(f)+D Phi(f)[P_q f-f].

This is precisely the direction needed for an upper bound on the
infinitesimal entropy derivative. If the finite-update entropy decrement
is negative, its tangent is at least as negative. There is no reversal
of Jensen or of the supporting-hyperplane inequality.

Draw N independent source velocities from pi. Applying independent
Gaussian marks at the same fixed q to them produces N independent draws
from P_q pi. Consequently the right side of the tangent inequality is
exactly CTT2.2. Each map is frozen at its own source velocity. The TTC
heat interpolation applies to every such configuration of maps and
requires no regularity of their dependence on that source velocity.

No claim that the target infinitesimal dynamics uses simultaneous jumps
has been made here. The simultaneous update is only the finite Markov
comparison on the right side of a convex tangent inequality.

## CTA4. CTT3: full original generator and arbitrary inverse exponent

For the left side, CTT1.1 and the definition of P_q give

    D Phi(f)[P_q f-f]
      =N integral f(dv) E[psi_f(v+T_v(sqrt(q)G))-psi_f(v)].

Integrating against the reference q measure gives
`N integral L_K psi_f df`, because the scalar tail map pushes the entire
reference stable Levy measure exactly to the prescribed K(v,w)dw.
Expanding psi_f then yields

    N integral L_K psi_f df
      =m E_(pi^N)sum_i L_i H_epsilon(V),

where each L_i changes only coordinate i. This is exactly the ORIGINAL
product-averaged independent-coordinate collision derivative.

The interchanges are justified without velocity moments. At small q,
centered Taylor expansion and the uniform Lipschitz bound on T_v give
an O(qm) bound for the absolute averaged tangent increment. The same
argument applied to the joint radial kernel gives an O(qm) bound for
the finite simultaneous entropy increment. At large q both are bounded
by fixed-epsilon constants times m and the q tail is finite. Thus both
integrals are absolutely convergent. Symmetry supplies the correct
small-jump compensation; no large-jump first moment is being used.

For the right side, TTC's heat interpolation gives a nonpositive averaged
decrement at every q. Under the displayed N condition, its integration
over the annulus `[R_epsilon^2/N,2R_epsilon^2/N]` gives the pointwise
simultaneous bound with coefficient `c_beta N^(sigma/2)`. Averaging that
bound against pi^N proves CTT3.2. The coefficient is uniform in f,
epsilon, N satisfying the condition, and measurable kernel variation;
it may depend on beta,sigma,lambda,Lambda as stated.

The right-hand Phi at exponent beta+sigma uses the same N. It only
records a higher negative moment and needs no separate generator sign
at that higher exponent. This distinction is correct.

If a spatially convolved law produces a source-conditioned kernel,
freezing that kernel at the current law is legitimate. The instantaneous
forward equation supplies a direction `L_f^*f`; differentiation of the
entropy in that direction does not differentiate the map f -> L_f.
This is the ordinary chain rule, not a linearization of the evolution
operator itself.

## CTA5. CTT4--5: weak-law product differentiation and terminal bound

For an existing scalar process with the assumed bounded-test Dynkin
formulas, one direct justification is to take N independent actual copies
and apply their product Dynkin formula to H_epsilon. Independent copies
have the product marginal f_t^N, and their expected coordinate generators
give exactly the derivative in CTT3.1. Source-conditioning the scalar
coefficient on the current velocity preserves its evenness and stable
bounds. This uses existence of the given law; it does not construct a
new raw measurable martingale problem.

The same chain rule can be justified at the level of the weak forward
equation and does not require total-variation differentiability of f_t.
Here are the relevant details. At fixed epsilon, H_epsilon has bounded
derivatives of every order. For a fixed source coordinate i, its scalar
generator applied to H_epsilon is uniformly bounded, and is uniformly
Lipschitz in the OTHER N-1 coordinates: differentiate those coordinates
inside the centered generator and use the global second-difference bounds.
The kernel K may be merely measurable in coordinate i; it is not
differentiated in this argument.

Telescope the product measures over a time partition. In each term hold
the other factors fixed and apply the scalar weak equation to coordinate i.
Replace those frozen other factors by f_r inside the resulting time
integral. Weak continuity of f_t, together with the uniform bounded-
Lipschitz bounds just described, makes the replacement errors tend to
zero as the mesh shrinks. The remaining derivative is

    d/dt integral H_epsilon df_t^N
       =E_(f_t^N)sum_i L_{t,i}H_epsilon

for almost every t, with an absolutely continuous left side. The required
weak continuity holds for the actual laws under the stated stable bounds
and Dynkin formulas; alternatively it is the usual continuity condition
on a weak forward-law solution. This establishes the chain rule without
assuming smooth densities or state-regular coefficients.

For a kinetic velocity marginal, disintegrate the current phase/history
law given the source velocity and average the original predictable
kernel. The averaged source kernel remains measurable, increment-even,
and between the same stable bounds. The scalar weak equation for f_t
has precisely this kernel. Its dependence on the current law causes no
additional coefficient-derivative term.

At mass one, Jensen gives

    Phi_(beta+sigma,epsilon)(f_t)
      =E[(H_epsilon)^(1+sigma/beta)]
      >=Phi_(beta,epsilon)(f_t)^(1+sigma/beta).

The scalar differential inequality therefore integrates to

    Phi_(beta,epsilon)(f_t)
      <=[Phi_(beta,epsilon)(f_0)^(-sigma/beta)
                    +c_beta N^(sigma/2)(sigma/beta)t]^(-beta/sigma)
      <=[c_beta N^(sigma/2)(sigma/beta)t]^(-beta/sigma).

Monotone convergence as epsilon decreases proves CTT5.1, uniformly in
the initial probability law. No initial velocity moment is required.
The allowed sample number grows with beta; this does not assert arbitrary
inverse powers for one fixed number of copies.

## CTA6. Scope and bounded-mixture consequence

The independent-coordinate generator can still have a positive
axis-collapse contribution at an individual configuration. The theorem
integrates that generator against the full iid product pi^N; convexity
controls that product average. Discarding unfavorable or favorable sampled
configurations before applying the tangent inequality would be invalid.
Likewise a rank-selected joint law is not automatically a product law.
The candidate states both limitations correctly.

Integrating CTT3.2 with BCS's positive regularization weights is legitimate
at fixed lower cutoff e. It supplies the original-law collision inequality
for any beta>0, with N chosen accordingly. The bounded H_e range still
pays removed large-increment coordinate jumps and the infinitesimal
bounded killing rate exactly as in BCS. This is a true strengthening and
simplification of that collision interface; a conditional-clock actual
law is unnecessary for the transfer itself.

The small-spread mixture singularity and the pressure interpolation depend
on sigma-kappa, so their density exponent remains
`1+(sigma-kappa)/(sigma-kappa+2)`. No signed physical transport bound is
obtained from convexity or from the terminal product inverse moment.
The original projected occupation and Holder obligations remain open.
