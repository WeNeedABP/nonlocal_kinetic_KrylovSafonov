# Scoped audit of FHR35

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Source reviewed: `../notes/communication_growing_headroom_joint_reserve_and_native_tail.md`,
exact **7c13bcfc0ea53c9362eee7832fddcbc2f8e6d17f**.
Verdict: **NO_GAP_FOUND in the stated full-mark source-estimate scope**.

I read the complete source and reconstructed its scalar threshold,
conditional Gaussian radial argument, all-mark combination, growing
headroom absorption, and native bad-source estimate. This is an
independent derivation check of these new steps. I previously contributed
the FPC/RPD/JEM interfaces and the EFS Euler integration, so this review
does not claim independent origin of those antecedent ideas.

1. **Uniform positive threshold.** With n=k-1 and M<=21/20,
   k(M-1)<=kM log M<=7h/5. In the branch z<=n, the bound
   n(1-exp(-z/n))>=z/2 gives the displayed margin. In the branch
   z>=n, the worst admissible k is four and gives
   3(1-exp(-1))-1-1/5>1/2. The second SCW branch is indeed valid
   because z>=8(1+h)>h. The fixed-h limit in F4 follows separately
   from the exact branches and is not used as a finite-k proof.

2. **Threshold action and the full joint noise.** The monotonicity
   Z(Ar)>=A Z(r) implies Z(r)<=A_h r/r_h before the first threshold.
   Integrating min((A_h r/r_h)^2,1) gives F6. JNR11 and the polar
   identity then give the full conditional sigma moment. The mean
   estimate follows separately from Z(r)>=r|omega.m|. Splitting
   the positive action between these two estimates proves F7 even
   for sigma<1; no invalid concave Jensen inequality is needed.

3. **All marks and signs.** Subtracting I/2 from the actual pair
   leaves both lower bounds -A_w-Mb_w and -(C_0+1/2). The elementary
   minimum split proves F9, including the receiver tail. Stable
   integration gives the GNP mean loss and the optimized leverage
   loss with the exact powers in F10. The positive part uses the
   lower original row bound and every negative part the upper one.

4. **Square-root headroom.** For M near one, the adverse mean
   coefficient is C h^(2-sigma)/k. Its ratio to the separately
   retained threshold mean coefficient is C(1+h)^sigma
   h^(2-sigma)/k. This is O(1/k) below one and O(h^2/k) above one.
   Choosing the fixed lower k threshold and then eta_0 proves F12.
   The remaining leverage factor is C(1+h)^(1-sigma/2).

5. **Actual Euler/noise tail.** The difference between the two
   exponents of u in F13 is kp/2-1>=1. The bound log u<=-f/H
   supplies exactly exp[-(beta/2-1/H)L]. The same-prior Holder
   step leaves the four nonnegative exponents
   1-2p,p/2,p,p/2, whose sum is one. The Gaussian factor therefore
   integrates to C_c^(p/2) M, with the literal Euler factor p.
   Its exponential noise moment pays both mass and noise square
   with the same height decay. Holder gives the score sigma
   moment, and GNP8 proves F14; no receiving posterior is refitted.

The last section correctly retains the remaining limitation: an
absolute coefficient exp(-c sqrt(H)) does not make a terminal
1/(T-t) error integrable. The note proves neither a complete Gaussian
copy inequality nor the unrestricted Holder target. No edits requested.
