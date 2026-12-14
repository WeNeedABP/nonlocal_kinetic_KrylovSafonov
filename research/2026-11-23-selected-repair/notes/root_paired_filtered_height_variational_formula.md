# Exact paired completion for a cutoff-square height feature

Date: 23 November 2026. Author: `/root`.
Identifier: **PFV37**.
Status: **proved scalar minimization and a limited current calibration**.
This is neither a native-history obstruction nor a complete current bound.

## 1. The source-directed paired expression

Use the FBO37 feature `g(h)=(1-h/L)_+^2` at an active source h<L,
and put a=1-h/L>0. At one even mark pair, let k,k_+,k_->0 be the
observation kernel at the source and its two literal receivers, q>0
the paired row, and delta_src>=0 its source-curvature allowance. The
full source hypothesis is `A_q h+delta_src J_h<=0`, with
`J_h=(1/2)int|delta_w^2 h|nu(dw)`.

The kernel, exact convex feature remainder, and allocated source
allowance have the following combined paired integrand:

    (1/2){q[k_+g(h_+)+k_-g(h_-)-2kg(h)
                                      -kg'(h)delta_w^2 h]
                         +delta_src k|g'(h)||delta_w^2 h|}. (P1)

This combines `g L_q k+k B_q(g)+Gamma_q(k,g)` with the favorable
source term. It is not merely the smaller `Gamma_q(a)` remainder.
An additional nonnegative forcing buffer contribution can be retained
separately. The output loss multiplying P1 in FBO is nonnegative.

Set

    t_+=(1-h_+/L)/a, t_-=(1-h_-/L)/a,
    r_+=k_+/k, r_-=k_-/k, eta=delta_src/q.

After division by `qka^2/2`, expression P1 is exactly

    E(t_+,t_-)=r_+(t_+)_+^2+r_-(t_-)_+^2
                +2-2(t_++t_-)+2eta|2-t_+-t_-|.       (P2)

In particular the source-directed normalization of J supplies the
factor 2eta in P2. At an inactive source a=0 the first derivative
vanishes and the incoming feature terms are nonnegative; P2 is used
only when a>0.

## 2. Exact unconstrained minimum

Assume 0<=eta<=1 and put

    R=r_+r_-/(r_++r_-)>0.

Relax the upper bounds on the receiving t's temporarily. For fixed
s=t_++t_->=0, the minimum of the quadratic positive-part sum is
`R s^2`, attained at nonnegative t's. For s<0 it is zero, and the
remaining expression is at least its value at s=0. Thus it suffices
to minimize

    R s^2+2-2s+2eta|2-s|, s>=0.

The exact minimum is

    2-4eta-(1-eta)^2/R,   if R<=(1-eta)/2;
    4R-2,                if (1-eta)/2<=R<=(1+eta)/2;
    2+4eta-(1+eta)^2/R,   if R>=(1+eta)/2.             (P3)

The boundary values agree. On s<=2 the stationary point is
`s=(1+eta)/R`, and on s>=2 it is `s=(1-eta)/R`; this proves P3
by checking whether each point belongs to its respective interval.

## 3. Literal Gaussian ratios and the critical source strength

For a Gaussian kernel, whiten the receiving displacement and source
noise. With B=|C^(-1/2)Jw|^2/2 and an appropriate signed scalar A,

    r_+=exp(A-B), r_-=exp(-A-B),
    R=exp(-B)/(2cosh A)<=1/2.                          (P4)

If eta=1, only the middle branch of P3 is relevant. The complete
paired lower bound is therefore

    qkg(h)[exp(-B)/cosh A-1].                          (P5)

Its negative part is bounded by
`C qkg(h) min{|C^(-1/2)Jw|^2(1+|noise|^2),1}`.
Integrating this scalar majorant over the full stable mark measure
costs at most

    C q k g(h) kappa^sigma(1+|noise|)^sigma,
    kappa=||C^(-1/2)J||.                              (P6)

The usual weighted Gaussian-noise estimate turns a displayed
old-loss integral of this form into its Osgood modulus. This is a
bound for P1, not for the complete observer current.

If eta<1, the first branch of P3 instead becomes arbitrarily negative
as R decreases to zero. This is not an artifact of allowing negative
receiving heights. In that branch the minimizers are

    t_+=(1-eta)/r_+, t_-=(1-eta)/r_-.

For any fixed r_+,r_-, choose a sufficiently small positive source
amplitude so that `a t_+<=1` and `a t_-<=1`. Then both receiving
heights `h_+=L(1-a t_+)`, `h_-=L(1-a t_-)` are nonnegative and
below L. If a positive buffer u is required, use the stronger upper
bound `a t_+<=1-u/L`, and similarly for the other receiver. Thus
the ratio failure can occur arbitrarily near the filter boundary
while preserving the literal nonnegative height bounds.

This calculation pinpoints the dangerous case: the paired height
curvature is negative and the mean receiving feature amplitude is
larger than the source amplitude. Its raw feature birth can occur
where the observation kernel is much smaller than at the source.
The reserve delta_src/q<1 does not supply the eta=1 completion.

## 4. What this establishes and what it does not

P3 is a scalar exact formula. It shows why one cannot replace the
actual reserve ratio by one, or use only a receiving-square Young
inequality and declare a uniform relative Gaussian bound. Its
negative branch can be realized for a single even source pair with
the corresponding source time derivative chosen at equality.

The calculation does NOT construct a posterior decision, the second
color, the native common-velocity barrier, or a full actual history.
It therefore does not refute an integrated selected native-current
estimate. Those constraints may supply additional payment. Nor does
P5 close even the eta=1 case: it consumes the physical kernel current
inside P1. The literal removed-copy current can require precisely the
positive physical receiving tail that this minimization has consumed.
That tail cannot be used twice.

The next useful task is to combine the source-constrained optimizer,
native opposite-color receiving geometry, and the actual finite copy
BEFORE minimizing away the positive incoming mass. This note is a
calibration for that calculation, not a replacement for it.
