# Independent audit of the common-focal future fine-cost bound

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact source read in full:

- PCL v1, `../notes/common_focal_receiver_pair_has_a_positive_future_fine_cost.md`, blob `220cbeaefadbd7f3d512ba72298355b5877ae06d`.

Result: **PASS for the actual two-receiver future-cost lower bound,
its endpoint-sensitive scale, the zero-acceptance consequence, and
the general raw-balanced source-work lower bound.** This does not
refute the original regularity target or rule out every way of
paying its remaining reaction.

## Full actual paths and arbitrary receiving velocities

Splitting original-even marks at r/2 yields a large-mark event of
probability at most C h r^(-sigma). Until that event, the retained
truncated velocity increment is a compensated martingale with bracket
at most C h r^(2-sigma). Every annular compensation drift cancels
by increment evenness. Thus the displayed maximal probability bound
is uniform over starting phases and includes all physical tails.
It works at every 0<sigma<2.

Choose r=R tau_b^(1/sigma) and then take the structural starting
z_b sufficiently large that r<=1. The two paths jointly stay within
this increment radius with fixed positive probability. On that SAME
event, bounded relative logarithmic derivatives of g give a lower
bound on g(V_s)/g(w_i), independent of the magnitude of either w_i.
No moment or truncation of the initial receiving velocity is needed.

The exact kinetic equation gives

    F_s-f=(T-s)(V_s-w_i)+int_(t_b)^s(V_r-w_i)dr.

The two nonnegative time lengths add to tau_b. Consequently its
absolute value is at most R tau_b^(1+1/sigma), with no extra drift
and with no residual term involving the initial w_i. This is the
necessary actual-path replacement for a free-flight argument.

## Separation and the complete cost

The strict exponent inequality c_sep b_*<1+1/sigma ensures the
actual focal error is smaller than a fixed fraction of d_(z_s)
for the whole interval z_b<=z_s<=min(b_*z_b,M). The reference
increment event uses a complete positive moment and c_sep<1;
its bad probability is exponentially small uniformly on that
interval. No reference tail is discarded from the cost.

On the joint physical/reference event, the two observed outputs
are within d/4. If neither color pays a bad-level indicator and
neither pays its displacement indicator, their physical positions
are within 2d+d/4, contradicting the stipulated 3d separation of
the opposite good level sets. This is the exact four-indicator
alternative. The full displacement term is essential when w_i
is large.

Multiplying this alternative by the lower ground ratio on the
same event, then averaging the reference draws, gives PCL12.
The coupling is only a proof of a sum of two one-particle
expectations. It does not change either q continuation or assume
independence between an error and its ground factor.

Integrating ds/(T-s)=dz_s gives
c min((b_*-1)z_b,M-z_b), hence c' min(z_b,M-z_b).
The strictly positive-age [2z_b,3z_b] version is legitimate for
the actual native exponent c_sep=1/4; the proof does not claim it
for a generic exponent without the displayed condition.

## Gates and source work

An accepted MCF pair has total receiving cost at most
e_0+e_1+2epsilon. If that is below the pointwise pair lower bound,
there is no accepted pair on any common focal manifold. Therefore
the product of the two conditional acceptance probabilities is
zero. This establishes literal absence of support, not merely a
small conditional probability. Renormalizing by 1/a_i cannot
remove it.

The mean-cost bound follows directly from the already audited MCF
cost equation and its epsilon log M tolerance. Together with the
initial horizon cost integral it gives the claimed long central
zero-acceptance interval outside a horizon set of controlled measure.

Finally, disintegrating any source with identical raw focal color
marginals and coupling its two receivers permits integration of
the pointwise PCL13 inequality. This proves the source-work lower
bound PCL19. Substituting the exact RWB mass beta T_chi and then
subtracting the actual uniform-color death cost gives PCL20--21,
including their signs and the min(z,M-z) endpoint dependence.

The source correctly stops short of asserting a lower bound on
T_chi itself. Its conclusion delimits this concrete fine-cost
gate and quantifies the native selected receiving work; it does
not convert a generic stochastic carrier into a classical failure
example or settle the unresolved physical reaction by itself.

The reviewer reconstructed the proof independently from the exact
MCF cost and original-even maximal estimate, having audited MCF
`6089f1d8d659daccad4dc4132495015b6910bfac` separately. PCL was
authored by /root/repo_setup after root proposed the pair-cost test.
