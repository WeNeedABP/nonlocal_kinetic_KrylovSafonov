# Scoped audit of AFG35: averaged Fenchel-gap regularization

20 November 2026. Reviewer: `/root/duality_alternative`.
Audited source: `notes/envelope_averaged_fenchel_gradient_regularization.md`,
blob 602c3d11b684f5c9049330d91a6fb6fc09c538ad.

**No gap found in the convex estimate and its stated conditional
physical-velocity application.** No carrier conversion or theorem
closure is included in this audit.

## 1. The normal finite-step estimate

Fenchel's inequality at p+h e and p-h e, combined with the gap at p,
gives each of the two signed component inequalities in F3. The two Taylor
remainders are nonnegative because g is convex. Thus bounding the absolute
component by their sum is valid.

For a smooth convex function, the integrated Taylor remainder equals an
integral of (h-s) partial_ee g(p+-s e). Every shifted ball lies inside
B_(3r/2), and the two integrals of (h-s) sum to h^2. This proves F4.
Local convex convolution and its positive Hessian measures pass that bound
to a nonsmooth convex g. The cutoff argument bounds the total Hessian mass
by C L r^(m-1); it requires only the stated slightly larger normal ball.

Optimizing F5 gives F2. If the optimal step exceeds r/2, its E/r term
controls the remaining L r^m term. If L=0, using r/2 directly gives the
same asserted inequality. No bound on a or on a pointwise Hessian is
being implicitly used.

## 2. The actual spatial receiver gap

For a sender contact x=-grad F(p,v), the defining supremum for
g(q)=F(q,v+w) gives

    q dot(-x)-g(q)<=-u(x,v+w)

for every admissible normal q. Therefore g^*(-x)<=-u(x,v+w), including
the stated restricted-conjugate convention. Substitution into the Fenchel
gap gives F10 with the ORIGINAL receiver u, exactly as claimed.
Convex differentiability holds for almost every p at each fixed (t,v);
Fubini suffices for the subsequent integrated statement.

The receiver map difference in F11 is exactly the gradient difference
controlled by F2. It does not require invertibility of a normal map or
continuity of the contact gradient.

## 3. The fractional estimate and sharpness diagnostic

After integrating the parameter estimate F5 over t and v, its bounded
curvature-mass factor is a fixed constant times h. Optimization gives
A(w)<=C[sqrt(E(w))+E(w)]. For the square-root part,

    sqrt(E(w))|w|^(-d-s)
      =sqrt(E(w)|w|^(-d-sigma))
         |w|^((-d-2s+sigma)/2).

The second factor is square integrable near zero exactly when 2s<sigma.
The remaining E(w) term is bounded by the original F12 integral because
s<sigma. Thus F14 has precisely the stated range.

For g=|p| and a=sign(p-delta), the nonzero gap is 2p on (0,delta);
its integral is delta^2, while the gradient difference has integral
2delta. The square-root loss cannot be improved to a linear estimate.

For F(p,v)=|p-v|, the genuine endpoint receiver loss for w>0 is
2(v+w-p) on v<p<v+w. Its p integral is w^2. The stable mark integral
near zero is finite for every sigma<2 although the spatial contact map
has a jump. This is a correct geometry-only diagnostic, not a field
satisfying the unrestricted target hypotheses.

The source correctly retains the distinction between ordinary dp_x dv
and full dp_x dp_v. The auxiliary F14 conclusion may only be invoked
after its exact carrier premise F12 has been paid.
