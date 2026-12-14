# The exact paired power dual and its mean-preserving face

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PCD37**.
Status: exact finite-dimensional dual and conditional high-power limit.
No global current/copy comparison is asserted.

## 1. The literal IPF receiving problem

Read IPF35, `../../2026-11-22-rigorous-transfer/notes/contact_intermediate_power_base_complete_finite_current.md`,
exact `70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, and its complete
matching audit `e6c6f608ad3b0cdbf485434f654274cbfa738f37`.
This note keeps its actual backprojections and shared receiver.

At an active source put u=u_i>0, t=u^(k-r), and abbreviate

    A=phi_*(z), B=t phi_i(z),
    A_+=phi_*(z+w), A_-=phi_*(z-w),
    B_+=t phi_i(z+w), B_-=t phi_i(z-w),
    P=rA+kB, eta=delta/q in (0,1], U=1/u>=1.

Here r,k>1 and all four receiving tests are positive. For the
TRUE receivers s_+=u_i(z+w)/u, s_-=u_i(z-w)/u, IPF I8 is
`q u^r/2` times

    Phi(s_+,s_-)=F_+(s_+)+F_-(s_-)-2(A+B)
                  -P(s_++s_--2)+eta P|s_++s_--2|,     (C1)
    F_+(s)=A_+s^r+B_+s^k,
    F_-(s)=A_-s^r+B_-s^k,
    0<=s_+,s_-<=U.

The other-color receiving births stay nonnegative. They were not
included in C1 and are not being assigned to a different receiver.
The upper cap U and the original delta/q are retained throughout.

## 2. One exact scalar dual, including the cap

Let F_+^*,F_-^* be the convex conjugates with domain restricted to
[0,U]. The exact minimum of C1 is

    max_{ell in [(1-eta)P,(1+eta)P]}
        [2ell-2(A+B)-F_+^*(ell)-F_-^*(ell)].          (C2)

Indeed the absolute-value term is the maximum of
`(P-ell)(s_++s_--2)` over the displayed interval. Interchanging
minimum and maximum is legitimate on the two compact convex sets;
the summands are convex in s and affine in ell. Each minimizing
receiver for a fixed ell is exactly

    s_+(ell)=min(U,(F_+')^(-1)(ell)),
    s_-(ell)=min(U,(F_-')^(-1)(ell)).                 (C3)

The inverse takes value zero at ell=0. The dual derivative, with
one-sided interpretation at a saturation point, is
`2-s_+(ell)-s_-(ell)`. Thus C2 explicitly retains all three cases:
mean decrease at the upper endpoint, mean increase at the lower
endpoint, and the face s_++s_-=2 at an interior maximizer.

In particular, a sufficient condition for the mean-preserving
face to minimize C1 is

    |r(A_+-A)+k(B_+-B)|<=eta P,
    |r(A_--A)+k(B_--B)|<=eta P.                     (C4)

To verify it, the multiplier giving s_++s_-=2 lies between
F_+'(1) and F_-'(1). At the smaller derivative both receivers
are at most one; at the larger they are at least one, allowing
cap saturation at U=1. Continuity gives the intervening root.
C4 puts that root in the allowed dual interval. This is a
sufficient relative-Euler-test condition, not a statement that
all actual Gaussian backprojections satisfy it.

## 3. The exact pure-power central minimum

For positive B_+,B_- and k>1, ignoring the individual cap but
retaining s_++s_-=2 gives

    min [B_+s_+^k+B_-s_-^k]
      =2 sqrt(B_+B_-)
          cosh( log(B_+/B_-)/(2(k-1)) )^(-(k-1)).    (C5)

This follows from equality of the two derivatives and the sum
constraint. If its minimizer violates s_+<=U or s_-<=U, the TRUE
capped minimum is larger; no equality is asserted in that case.
Writing zeta=(1/2)log(B_+/B_-), one also has

    C5 >=2 sqrt(B_+B_-) exp(-zeta^2/[2(k-1)]).       (C6)

When A_+=A_-=A, convexity gives
`A(s_+^r+s_-^r)>=2A` on this face. Therefore C5 minus 2B is a
valid lower bound for C1 whenever C4 or the exact dual verifies
that the mean-preserving face is active. The cap can only improve
that bound. For unequal A_+,A_- the base term must remain; it is
not permissible to replace it by 2A.

## 4. High-power limit with the base asymmetry kept

The following is a conditional scalar asymptotic, not an exchange
of a native or observer limit. Suppose u<1 is fixed, k tends to
infinity, A,A_+,A_- have finite limits, and

    kB -> b>0, kB_+ -> b_+>0, kB_- -> b_->0.

Assume the mean-preserving face is the actual minimizing face,
as can be verified by C2. Its optimal receivers satisfy
`s_+=1+x_k/k, s_-=1-x_k/k`, with bounded x_k. Equality of their
derivatives shows this boundedness: an unbounded positive or
negative k(s_+-1) would make one exponential derivative diverge,
while the other derivative and the base difference stay bounded.
The individual upper cap is consequently inactive for large k.

After subtracting the LITERAL base increment A_++A_--2A,
k times the central minimum of C1 tends to

    min_x [d x+b_+ exp(x)+b_- exp(-x)-2b],
    d=r(A_+^infinity-A_-^infinity).                  (C7)

Taylor expansion on the bounded x_k interval proves C7, with
uniform convergence there; the preceding coercivity localizes
the minimizers. Put G=sqrt(b_+b_-), zeta=(1/2)log(b_+/b_-).
The minimizer and value are explicitly

    x_*=-zeta-asinh(d/(2G)),
    value=sqrt(d^2+4G^2)-d asinh(d/(2G))-d zeta-2b.   (C8)

Only when d=0 does this reduce to `2sqrt(b_+b_-)-2b`.
The limiting central multiplier is

    ell_*= [r(A_+^infinity+A_-^infinity)
                         +sqrt(d^2+4G^2)]/2.         (C9)

It must still lie between (1-eta)(rA^infinity+b) and
(1+eta)(rA^infinity+b). If it does not, a mean-changing branch
of C2 applies. The source penalty is finite; it does not impose
mean preservation without this check.

## 5. What remains for the actual observer

For one genuine Gaussian backprojection, Cauchy--Schwarz gives
`sqrt(phi_i(z+w)phi_i(z-w))>=exp(-|Gamma^(-1/2)Lw|^2/2)phi_i(z)`.
This supplies a lower geometric-mean bound, but neither an upper
bound in C4/C9 nor the complete moving-covariance copy comparison.
Large score, rare posterior and unequal-base terms remain real.

C2 is therefore an exact all-mark scalar interface for further
integration. It avoids replacing the shared receiver by two
independent minima, but does not declare the central branch on
all marks. The separate sinusoidal calculation uses receivers
whose mean is identically preserved and retains the full paired
source. Its fractional dilation gap cannot yet be promoted to
a prior-uniform or native-history theorem.
