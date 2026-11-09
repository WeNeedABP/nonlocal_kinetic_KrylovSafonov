# Independent audit: natural-Student deterministic characteristic

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Source: `notes/natural_student_all_order_deterministic_characteristic.md`
(NDC), Git blob `8051538753ced208baf029f70db0987ca50bc181`.

Verdict: **NO_GAP_FOUND in NDC's stated characteristic-legality and
native-face scope.** This does not establish the missing positive-current
estimate or a resolution of the target.

## 1. Review scope and independence

I read the complete frozen NDC source and reconstructed its Fourier,
transport, entropy, and endpoint calculations. I also inspected DCA's
complete first-source setup and Sections 2--4 at frozen blob
`e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`. I use DCA's stated FPC/OPRT
cohort energy as an inherited premise; this review is not a new audit of
the underlying Hunt-family construction.

I previously developed the GTF/FAS hidden-resolvent transport estimates
and reviewed JGR. NDC's output-shear proof was written by the receiving
agent from the parent's proposed combined-characteristic argument. I did
not write its source. The distinction from my own hidden-resolvent
calculations is essential to this review.

## 2. Exact transformed kernel and actual derivative

With `E_tau(x,v)=(x+tau v,v)`, the characteristic function of the reflected
kinetic copy is evaluated at `(xi,eta+tau xi)`. Changing the integration
variable yields exactly

    exp[-A_0 c_(d,sigma) int_0^tau |eta+r xi|^sigma dr].

The transported Student becomes a fixed vertical probability law.
Consequently the entire transformed kernel satisfies

    partial_tau ktilde_tau=A_0 L_(D_+tau)ktilde_tau,
    D_+tau w=(tau w,w).

The sign, endpoint direction, and copy amplitude agree with NDC3--4.
On every strict positive-copy strip, the L1 norm of this generator is
bounded by the mass and two phase derivatives of the genuine kinetic
kernel. Convolution with any fixed probability law preserves this bound.
Small marks use the second difference; the full large-mark tail has
finite intensity. Thus no moment of the Student is needed here.

For the actual law, differentiate a smooth bounded test of
`E_tau Z_(s+L-tau)`. Its explicit shear derivative is `v.grad_x f`;
decreasing the actual time contributes exactly its negative. These
terms cancel pointwise before any expectation. The surviving actual
generator is the negative full collision action in direction `D_+tau`,
with the original row evaluated at time `s+L-tau` and the actual source
state. No coefficient derivative or change of the physical law occurs.

A backward free-flight Dynkin test is a valid way to justify this
calculation without integrating either unbounded transport term on its
own. Its remaining collision action is bounded on a positive-copy strip.
After convolution, the actual collision measure has an L1 density with
the same second-difference/full-tail estimate. This reconstructs NDC6 as
an L1 absolutely continuous equation. The observed birth coordinate `s`
is retained throughout and is handled by Fubini, not differentiated.

## 3. Entropy sign and the full current

For the finite-measure Brier perspective, the two first variations are
`u^2` and `(1-u)^2`; both are bounded. If `n_i` are the observed colored
coefficient measures, `a=n_0+n_1`, and `c=n_1-u a`, then at an output
increment with posterior change `d`,

    sum_i n_i [loss_i(u+d)-loss_i(u)]=-2 c d+a d^2.

The actual contribution in NDC6 has a minus sign, while the constant
copy contributes `A_0 P d^2`. Their sum is therefore precisely

    2 c d-(a-A_0 P)d^2,

as stated in NDC7. The negative coefficient is at least
`(lambda-A_0)P`; it has not been discarded or evaluated under another
prior. Increment evenness pairs the linear term. Genuine-copy relative
derivatives in the corresponding physical direction make the paired
small-mark term integrable. Large marks are controlled by bounded
posteriors and the full finite tail intensity.

The determinant-one output shear sends `(0,w)` to `(tau w,w)` and
preserves Bayes risk. Undoing it gives exactly DCA8, including all signs
and the same actual prior. This is a legality extension, not a favorable
sign result.

## 4. Native faces and scope boundaries

The natural Student is dominated by a sufficiently small genuine
constant physical jump subchannel. DCA's ordinary-posterior receiving
trace therefore remains a legal candidate estimator at this receiver.
Conditioning at the incoming state eliminates the cross term. Integrating
the resulting bound against the inherited cohort energy gives exactly

    int_(L_0)^(2L_0) Risk(M_L*vertical r_H)dL
       <=4 L_0 D+D/f_H.

For the fine face, `tau W -> 0` in probability for every fixed probability
law of `W`. No first moment is needed. Genuine-copy convergence and actual
left stochastic continuity at almost every deterministic age give the
stated limsup through bounded continuous candidate estimators. NDC does
not claim continuity of the Bayes-risk functional under arbitrary weak
convergence.

For the coarse face, right continuity at the true source receiver and
L1 continuity of translated positive-copy kernels imply total-variation
convergence. Dominated convergence over `W` uses only the probability
mass of its law. The per-color source mass and tightness assumptions in
DCA, separately for almost every observed birth time, give the positive
coarse overlap. The entire characteristic satisfies `s+c<T`; no cap
atom, new exit kill, or repeated-source multiplicity is suppressed.

Finally, the regularizing Student direction is `D_-tau` before the shear
and vertical after it. The physical collision direction after the shear
is `D_+tau`. Their distinction is preserved. NDC supplies no separate
absolute L1 claim for `y_v.grad_x k_tau` at low stable orders and cannot
be used to split the hidden-Gamma prior-difference commutators in JGR or
GTR. These explicit restrictions are mathematically necessary and are
correctly present in the source.

The remaining obligation is a signed native estimate for NDC7 on the
positive-actual-age/zero-copy region. This audit does not pay it.
