# The chronological edges created by a current-clock weight

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: exact integration-by-parts identities and identification of an
unpaid terminal-start edge. This is a bookkeeping result for actual
clock laws, not a counterexample to their spatial regularity.

Inputs: OBC's continuous operational path, UFS's incoming-velocity score,
and BPR's weighted power remainder. BPR pays its stated remainder with
a current-mark weight such as `w(q)=min(q,1)`. That weight is not present
in the original unweighted forward entropy identity. Its insertion must
therefore be accompanied by the edges below.

## WCE1. A finite clock and a fixed terminal observation

First retain finitely many physical clock atoms, and fix a terminal
operational point U inside one of their intervals. In Galilean coordinates
`Z=(X-tV,V)`, the actual state is constant during the physical gaps between
clock atoms. The future Gaussian covariance

    C_u=E+integral_u^U L_r L_r^T dr

is also constant in those gaps, where E is an auxiliary positive
covariance. Consequently the observed entropy H(u) has matching right
and left values at consecutive operational intervals. Write the intervals
as `[a_j,b_j]`, truncated at U if necessary, and their constant current
weights as w_j=w(q_j). Direct summation gives

    sum_j w_j integral_(a_j)^(b_j) H'(u)du
      =w_last H(U)-w_first H(0)
         +sum_(interior endpoints c_j)(w_j-w_(j+1))H(c_j).
                                                               (WCE1)

The last sum disappears only for a constant current weight. The entropy
may have additional physical-source terms; they are carried on both
sides of its underlying equation and do not remove WCE1's weight edges.

## WCE2. The actual infinite clock gives a BV weight, not a free telescope

Condition on an actual stable clock of finite total size S_T. Define
`w(u)=w(q_j)` on each filled interval `(S_(t_j-),S_(t_j))`, and zero on
the closed range of S. If `w(q)=min(q,1)`, then

    sum_j w(q_j)<infinity,
    Var(w;[0,S_T])<=2 sum_j w(q_j)<infinity.               (WCE2)

Indeed the small marks are summable and there are only finitely many
marks at least one. At any accumulation point of filled intervals their
lengths tend to zero, and hence their weights tend to zero. Thus the
weight is the BV sum of these disjoint interval indicators; its derivative
has the actual endpoint atoms

    dw=sum_j w(q_j)(delta_(S_(t_j-))-delta_(S_(t_j))).       (WCE3)

Endpoint conventions do not affect the Lebesgue integral. At a positive
regularization for which H is continuous and its displayed integrals are
finite, Stieltjes integration by parts is exact:

    integral_0^U w dH
        =w(U)H(U)-w(0)H(0)-integral_[0,U] H dw.            (WCE4)

One may prove it first with finitely many interval indicators and pass
using their summable variations and bounded regularized H. Thus the
absence of a chronological successor for dense physical atoms creates
no ambiguity. It also creates no cancellation that would justify dropping
the last term of WCE4.

## WCE3. The decisive terminal-start edge is not Gaussian-smoothed in space

Suppose the terminal point U lies at a positive fraction inside a current
clock atom of size q_* in `[1,2]`, at physical time t_*. Let

    a_*=S_(t_*-).

At a_* the BV weight jumps from zero to `w(q_*)`, so WCE4 contains the
corresponding term

    -w(q_*) H(a_*).                                      (WCE5)

The covariance from a_* to U is a multiple of the single direction
`L_(t_*)L_(t_*)^T`. In physical terminal coordinates it is pure velocity
noise. Removing the auxiliary spatial covariance E therefore leaves
precisely the unknown fixed-coarse-velocity spatial trace at a_*.
The bound on the sum of current weights in WCE2 does not estimate this
entropy.

For an EARLIER current interval at physical time s<t_*, the covariance
contains both its direction and the terminal direction. BPR's determinant
bound can then give integrable weighted initial-edge bounds with factors
`q^(-d(p-1)/2)(t_*-s)^(-d(p-1))`. At the terminal-start edge s=t_* the
two directions coincide. Inserting that earlier-interval bound at WCE5
would replace a rank-d covariance by a full-rank one and is invalid.

Equivalently, if one stops the weighted forward integral just before
entering the terminal interval, its current weight tends to zero and
there is no positive fine-entropy coefficient. Letting the weight rise
inside the terminal interval instead puts the same unknown entropy into
the derivative of the weight. These are the same edge in two forms.

## WCE4. Remaining actual-current obligation

BPR is a valid paid remainder estimate. To turn it into a complete
weighted operational entropy argument, one must supply a signed identity
or bound for the chronological incoming-velocity terms and the weight
edges, especially WCE5, BEFORE removing the spatial regularization.
Neither summability of the current weights nor the full-rank covariance
of two distinct physical clock intervals supplies that terminal-start
trace. No new density or absolute-continuity conclusion is drawn here.
