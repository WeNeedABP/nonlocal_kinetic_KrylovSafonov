# Independent audit of the regularized physical entropy gate

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_regularized_entropy_gate.md`,
REG1--14, inspected Git blob
`ca4d073b2cac0e4ecf062356c7d95aa736f9506a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of
perspective differentiation, physical transport/source signs, labeled
jump handling, ordered observation limits, and static heat-tail bounds.

SCOPE_CHECKED_AND_NOT_CHECKED: Conditional on the actual RDG equations,
its rational collision/source bounds and source-escape package. The
new entropy gate and finite-upper-q static rank-one gain are checked.
No tilted-terminal/current-prior heat-loss comparison is established.

VERDICT: NO_GAP_FOUND within that stated scope.

## Entropy equivalence and derivatives

For `psi(r)=(1+r)log(1+r)-r`, direct differentiation gives
`psi'=log(1+r)` and `psi-r psi'=log(1+r)-r<=0`.
Moreover

    n log(1+r)-m psi(r)=m[r-log(1+r)]>=0.

The difference from r log r obeys
`-r<=psi(r)-r log r<=1`: its sum with r is
`log(1+r)+r log(1+1/r)`, nonnegative and at most r+1.
These bounds hold continuously at zero. Thus replacing H by F_psi
preserves RDG's divergence up to bounded old/recent masses.

F_psi is the canonical logarithmic perspective of `(m,m+n)`:
`H(m,m+n)-mass(n)`. Affine subtraction changes neither common-heat
loss nor Bregman remainder. The augmented ratio lies in `[1,1+C]`.

## Physical transport and source signs

For a perspective, the two measure derivatives are psi'(r) in n and
`psi(r)-r psi'(r)` in m. Integration by parts in the two transport
equations therefore gives

    (J_n-r J_m) dot grad_x psi'(r),

which is exactly REG4. The gradient has changed to log(1+r);
there is no comparison with the old signed transport current.

The collision terms are exactly REG5. The source/death terms are
exactly REG6: the old positive source multiplies a nonpositive
coefficient and is favorable; the recent death dominates
`-F_psi/h`. This gives REG7 with the stated signs. If augmentation
is used at the equation level, its added m dynamics must recombine
into these same coefficients; no additional positive source survives.

Under the componentwise rational bounds,
`|log(1+r)c_n|<=C_R n log(1+1/h)` and
`|[log(1+r)-r]c_m|<=C_R n`. This verifies REG8 without a negative-log
exception. Source domination on E and `log(1+r)<=C_theta r^theta`
give, by Holder on the single old measure,

    integral S_tr log(1+r)
      <=C [N_h(E)]^theta [mu(E)]^(1-theta).

The same calculation on the product of clock-label, time and phase
measures uses only averaged escape. Thus REG9 needs no separate
escape statement for each clock.

## Time integration and physical non-A jumps

Integrate REG7 with initially zero recent mass. The terminal F_psi
is nonnegative and occurs with sign `-h F_psi(T)` after rearrangement,
so it can be discarded. Collision terms cost
O(h[1+log(1+1/h)]), and the recent source costs REG9. This is REG10.

With the complete non-A clock retained, the exact physical jump
increments must be added. At those events G and Z_h are unchanged
predictable weights. Their augmented weight G+Z_h remains predictable
and has uniformly bounded conditional mass. The same rational-score
SDK jump calculation used by RDG bounds its entropy variation by
C q times that mass. Since mass(Z_h) is unchanged across a non-A
event, subtracting it does not alter the jump increment of F_psi.
The finite expected sum of q thus contributes O(1) to the entropy
balance, hence O(h) to REG10. No continuous clock-range term was
implicitly added.

At fixed h the ratio cap makes psi and log(1+r) bounded continuous
functions on the relevant compact ratio interval. RDG's common
observation conditional-expectation limit and source domination
therefore justify the stated ordered removal of spatial blur.
Combining this gate with the bounded entropy difference proves
REG11 for the same source-escape package.

## Uniform full heat tail

For augmented ratios u,v in `[1,1+C]`,

    D_log(u||v)=u log u-u log v-u+v<=u log u+v.

The direct heat production integrates this divergence with old
measure m and the common Gaussian shift. Its first term is
H(m,m+n), bounded by `(M+N)log(1+C)`; the second is at most
`(1+C)M`, independently of the shifted point. This verifies REG12
for every q, direction and prior. Integrating q^(-1-alpha) over
`[Q,infinity)` gives exactly the coefficient `Q^(-alpha)/alpha`
in REG13. For C=1/h and bounded M,N, this is O_Q(1/h).

The bound is genuinely independent of spatial observation width
and of direction: it uses only the pointwise ratio interval, not
an observation shift estimate. Its lower ratio bound comes from
augmentation, not from an unstated positivity bound for the original
recent ratio.

## Static rank-one consequence and its boundary

At fixed positive observation width, OFE establishes finite original
quadratic energy for the actual bounded-ratio pair in every fixed
rank-one direction. The augmented ratio differs by a constant, so
its quadratic energy is identical. ODG's logarithmic theorem applies.
Its finite-cutoff subtraction has tail coefficient one, which is
exactly paid by REG13. This yields REG14 with blur-uniform O_Q(1/h)
coarse error; physical intensity factors and direction measures
must still be included as stated.

This is a static common-pair comparison. It does not estimate the
heat loss of a different earlier prior in a tilted terminal direction.
In the moving-clock balance, algebraic cancellation can already use
the current-pair Bregman gain. Counting that gain again to pay the
terminal heat edge would be invalid. The source correctly retains
this as the remaining obligation.

