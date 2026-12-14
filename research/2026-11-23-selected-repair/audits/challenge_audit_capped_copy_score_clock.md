# Independent audit of the capped-copy pointwise score clock

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: CPC37,
`../notes/root_capped_copy_pointwise_score_clock.md`, complete frozen
Git blob **8ca4704a3cc448a36695251a4299af281a84eb4e**.

**Verdict: NO_GAP_FOUND in the stated auxiliary kernel comparison and its
declared actual fixed-output clock application.** This is a written
independent reconstruction, not formal verification. The weighted product,
weighted copy, old-decision current and signed-gray completion remain open.

## 1. Sources and scope of this review

I read every part of the candidate. I previously read and independently
audited the exact GSC37 source
`ce1767a307c609feac6bdcec4697eb7304b337fa`; that separate audit is
`challenge_audit_gaussian_negative_kernel_score_clock.md`, blob
`d8ad894ad275ba2a946f26cacf4f71138077be3b`.
The complete inherited RTO and matching audit were read in this window,
as were CFC's covariance geometry and the full NFR comparison used in
the surrounding current calculation. This audit reconstructs CPC's new
scalar cap comparison instead of treating GSC's prior audit as its proof.

The scalar-block identity L^T Gamma^(-1)L=kappa^2 I is essential to the
one-variable ratio used here. It holds for the stated RTO covariance;
the note does not claim the same proof for an arbitrary anisotropic
physical noise covariance or for a source-dependent observer.

## 2. Literal variance ratio and normalization

The matrix determinant lemma gives

    det(Gamma+sLL^T)/det Gamma=(1+s kappa^2)^d.

Woodbury gives the exponent increment
s|L^T Gamma^(-1)e|^2/[2(1+s kappa^2)]. Substituting
xi=kappa^(-1)L^T Gamma^(-1)e and u=s kappa^2 proves C2 with its
positive exponent and its factor 1/2. The stable subordination change
of variables contributes kappa^(2 beta)=kappa^sigma to BOTH the full
floor integral and the capped integral. The capped tail has the literal
mass int_A^infinity u^(-1-beta)du=A^(-beta)/beta; it must not be deleted.

Near zero R_u-1=O(u) for each bounded score. At infinity R_u is bounded
for each fixed score. Since 0<beta<1, both scalar integrals exist.
The shared positive stable normalization can be kept outside all comparisons.

## 3. Uniform cap-atom domination: all three cases

The lower bound R_u>=(1+u)^(-d/2) implies I_-<=C0<infinity. Its
integrability at zero uses 1-(1+u)^(-d/2)=O(u); at infinity the
integrand is bounded by u^(-1-beta). On [1,2], R_u has the lower
bound 3^(-d/2)exp(rho^2/4), so I_+ eventually exceeds 2C0.

The derivative in C6 is exact, with the unique maximum at
u_*=rho^2/d-1 when rho^2>d. Choose the threshold above that value.

If A<=u_*/2, [A,2A] stays on the increasing branch. If A>=2u_*,
[A/2,A] stays on the decreasing branch. In either case R_u>=R_A
throughout the stated adjacent interval. Its weighted mass is at least
A^(-beta)(1-2^(-beta))/beta. Thus the atom is bounded by that interval's
positive integral whenever R_A>1; a nonpositive atom needs no estimate.

In the middle case, 1+A<=2rho^2/d and
rho^2/(1+A)<=2d. These give exactly

    R_A >= (d/(2rho^2))^(d/2) exp(rho^2/2-d).

For u in [A,2A], the determinant ratio costs at most 2^(d/2), while
the exponential factor increases. Therefore R_u>=2^(-d/2)R_A.
Once R_A>=2^(d/2+1),

    R_u-1 >= 2^(-d/2-1)(R_A-1).

Integrating this inequality proves C7 with the displayed uniform
C_atom=2^(d/2+1)/(1-2^(-beta)). The same constant covers the first
two cases because their interval estimates are stronger. None of
these bounds deteriorates as A tends to zero or infinity.

The truncated continuous part of J_A is at most I_+. Hence
J_A<=(1+C_atom)I_+. Since I_+>=2I_-, one has I>=I_+/2>0.
This proves C8. The choice c<=a0/[4(1+C_atom)] yields
a0 I-c J_A>=(a0/2)I. If J_A is negative, this lower estimate is only
easier. The high-score negative part therefore vanishes exactly.

## 4. Bounded scores, full marks, and actual clock

For rho<=R0 the derivative of C2 on 0<=u<=1 is uniformly bounded.
For u>=1, R_u<=exp(R0^2/2). These prove
|R_u-1|<=C min(u,1), uniformly in rho. The continuous integral is
bounded, and the atom is at most
C min(A^(1-beta),A^(-beta)), which is uniformly bounded for A>0.
This establishes C4 with constants independent of the cap and covariance.

For any sourcewise even residual row 0<=r(z,w)<=Q, its possible negative
contribution is bounded by Q times the full negative paired Gaussian
curvature. GSC's estimate applies to all physical marks, including the
small singular marks and the large tails. Combining it with C4 proves
C11 for each fixed source without any regularity assumption on r.

The compact-score indicator is dominated by a structural multiple of
<xi>^(-r0). Thus C11 is indeed the GSC fixed-output clock, with larger
structural constants. Choosing the observer intensity once, strictly
positive and below the displayed structural threshold, preserves the
RTO covariance moment estimates and GSC's honest-stop TPD argument.
Their constants may depend on that fixed intensity. No assertion of
uniformity as c tends to zero is needed or supplied.

The age cap b0=A_cap(T-t)^(2/sigma) is allowed because the scalar result
is uniform in b0>0. This argument uses no pointwise covariance monotonicity
of Gaussian density and no exponential inverse-covariance moment.

## 5. Reserve bookkeeping and boundary of the result

Holding back a/4 leaves lower row 3a/4, exactly the a0 used by C11.
The later choice epsilon_R b<=a/8 leaves a positive a/8 decision reserve
after the stated finite joint-to-frozen loss. This is compatible constant
bookkeeping; it is not itself a current identity for a new weighted kernel.

In the free kinetic chart, a finite realized future covariance is constant
between its boundary-removal events. The time derivative in C12 therefore
refers to the potential factor while the covariance changes are recorded
separately by the literal copy. With this convention the product has the
displayed signed cross term. That term cannot be discarded, and an
untruncated weighted calculation still requires its own justified identity.

Multiplying by a nonconstant source/output weight does not commute with
adding Gaussian covariance: w(K*G) and (wK)*G are different objects.
The candidate explicitly retains that issue. The clock estimate is for
each fixed output on a genuine physical history after independent
covariance averaging; it is not an estimate for repeatedly resampled
posterior pairs or an automatic bound for the old-decision loss weighted
by that history. No target conclusion follows from C11 alone.
