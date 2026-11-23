# Independent audit of NGC36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the stated native conditional actual-pair scope.**

## 1. Exact source, dependencies, and independence

Reviewed complete candidate:
`../notes/particle_native_gated_arbitrary_gain_receiver_completion.md`,
blob **`29688d233c9a6a3a0f839ffb2cbb810f19e5c2bc`**.

I read the complete PMR36 source and DCP36 source before this review and
reconstructed every new step N7--N30. The actual independent pair, its
conservative full relative row, its original height source, and the
native own/receiving comparisons N2--N3 remain explicit inputs. This
review does not supply those traces if an application lacks them.

I authored SRP36 and its bounded-debit inequality S19. Those antecedents
are used here as previously independently audited inputs; I do not claim
to independently audit my own antecedent proof again. The new reviewed
content is the native spatial-gate estimate, the all-eta global bounded
resolvent, its exact cross-tail matching, and the completed pair source.
No edits to the candidate were requested in this review.

## 2. Native small-state split

For `delta=min(kappa/(1+sigma),nu)>0`, the spatial gate and
`|W|<=h^nu` give

    |D|^(1/(1+sigma))+|W|<=2h^delta.

The assumed native phase barrier therefore yields
`1+S>=c delta log(1/h)` for all sufficiently small structural h, with
the fixed additive logarithmic constants absorbed by shortening that
upper h range. Thus `w(S)<=C/log(1/h)` on this part of the ACTUAL source.

On the other part, `|W|>h^nu` gives `j<=c h^(-nu sigma)`. The condition
`nu<1/sigma` makes this deterministic upper bound integrable up to T.
The combined rate is `2Gamma j w(S)`, so after any honest
`tau>=T-h0` its conditional count is at most

    C K_pair/log(1/h0)
           +2c h0^(1-nu sigma)/(1-nu sigma).

The first term uses the inherited PMR stopped-tail count on the original
relative row, not a count under a height- or output-conditioned law.
The second is integrated directly. Both tend to zero uniformly in the
stopping state. The moving spatial gate is predictable thinning, not an
observable differentiated in time; no gate derivative is missing.

The native phase input is genuinely used. Without it the small-W part
would only have the bounded ungated clock, not a vanishing terminal norm.

## 3. Original filtration and conditional operator

The selected count is finite a.s. because it is dominated by the PMR
count. The operator K takes actual POST-mark values and excludes the
already observed mark at its starting time. For a bounded process Y,
the uniform conditional count gives `|K Y|<=K_pair ||Y||`.

The domain is the original pair filtration. Independent auxiliary
thinning can be averaged conditional on the complete original pair
path; the conditional future marked-value sum is then an original
optional projection. Thus every K iterate, bounded resolvent, and final
P remains original-adapted. Its value at a physical receiver is
unaffected by that jump's independent acceptance bit. This justifies the
candidate's receiving compensator without a hidden selection bias.

Restricting to the late strip `[T-h0,T]` changes the operator norm to
the just-proved epsilon(h0). Cadlag versions extend the rational-time
bounds simultaneously in time, or one can apply the conditional count
directly at honest stopping times.

## 4. The global resolvent is one process

For every finite eta, choose h0 so `eta epsilon(h0)<1/2`. On the late
strip, the bounded forcing equation `R=Y+eta K_tail R` has its usual
positive geometric-series solution and bounded uniqueness.

On the earlier strip, the forcing is EXACTLY

    F_t=Y_t+eta E[sum_(b<s<=T, selected) R_tail,s | F_t],
    b=T-h0.

This is the actual conditional cross-tail sum. Its bound follows from
the original whole-tail count; it is not an independent restarted
budget. The selected early rate is at most `2c/h0`, so iterated ordered
early marks give the stated factorial estimate, without a smallness
restriction on eta there.

At b the early future sum is empty and the cross-tail equation gives
`F_b=R_tail,b`. Hence the constructed pieces agree at their common
boundary. Any original conditional-martingale jump at b belongs to
this same process and is not a newly inserted upward height reset.
Splitting the actual selected sum at b proves `R=Y+eta K R` globally.

Uniqueness follows by first restricting a difference to the late tail,
where contraction forces zero, and then applying early factorial
uniqueness. For positive Y, the global Neumann partial sums increase
and are dominated by the positive bounded solution; monotone
conditional convergence and bounded uniqueness identify their limit.
The constant C_eta is finite but can be extremely large. The candidate
does not claim that it is numerically small or uniform in eta.

## 5. Logarithmic second potential and exact completion

The first potential obeys

    K S<=2log(1+S)+4A(T-a)+2K_pair.

The independent bounded rational debit pays the logarithmic receivers,
so `K log(1+S)<=1+2A(T-a)+K_pair`. The extra spatial/legal gate only
reduces these nonnegative selected sums. Applying K once more therefore
makes `Q1=K^2 S` uniformly bounded, as in N23.

For `R=(I-eta K)^(-1)Q1` and `P=KS+eta R`, the algebra is exact:

    K P=K^2 S+eta K R=Q1+eta K R=R,
    P=K(S+eta P).

The first logarithmic potential is integrable under the declared initial
logarithmic moment; the remaining resolvent is bounded. Thus P is a
finite cadlag class-D terminal potential. It has the claimed growth
`P<=2log(1+S)+C_eta`, and the terminal value is zero because K has no
future selected mark at T. The elementary bound on log gives
`Sbar<=(1+delta0)S+C_(eta,delta0)` for every fixed delta0>0.

For a difference of two logarithmic-growth solutions, K of that
difference is bounded. The fixed-point equation then makes the
difference itself bounded, reducing uniqueness to the already proved
bounded resolvent uniqueness. No global first moment of the original
S is inferred from its logarithmic entrance moment.

## 6. True receiving source and native companion baseline

Because `P=K Sbar`, the compensator Bbar is the actual selected sum of
the TRUE Sbar_post, including its post-potential. Its total expectation
is finite. Therefore

    dP=dM-Bbar dt,
    dSbar<=(2A-eta Bbar)dt+d(local martingale),

with the original decreasing and vertical components retained.

At a selected physical jump of one parent, the other original height is
unchanged under PMR's stated independent-product hypotheses. Hence
`Sbar_post>=Y_i+H_(1-i)`. Summing the two actual receiver channels gives
the original companion baseline S plus the two true receiving heights.
The declared native common-velocity comparison then proves

    Bbar>=Gamma j(S+L_native)/(1+S).

This is a lower bound, not an equality identifying the completed
receiving potentials of two different jump mechanisms. On the stated
region `L_native>=1` it gives `Bbar>=Gamma j`. The full relative even
row is retained in every physical scalar conjugate; no generally
non-even residual row is used.

## 7. Precisely what is and is not established

The candidate constructs one global fixed-terminal completed height for
every fixed finite eta after the native spatial gate, while retaining
only logarithmic entrance-height growth. Its source pays actual completed
receivers, and the same-time native phase gap is what removes the earlier
small-norm restriction. These new implications pass this review.

The argument is conditional on a conservative actual pair and the full
compatible native receiver carrier on the legal gate. It does not
continue a stopped native law with a full row, remove broad exterior
receivers, or prove those source/trace hypotheses itself.

No normalized pair-kernel comparison, payment of the far-spatial-gate
complement, lower bound for the soft velocity factor, or strict discount
of a complete raw copy current is proved. Large C_eta, true exits, and
all actual coarse/fine faces remain relevant. The unrestricted target
therefore remains unresolved.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
