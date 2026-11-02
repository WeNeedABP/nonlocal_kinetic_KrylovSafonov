# Independent audit of the nonlocal small-power coercivity probe

Date: 2026-11-02. Reviewer: /root/rank_source.
Frozen candidate: current_nonlocal_power_coercivity_probe.md,
Git blob ae444617dbe0d79e0ed1fcfa982d0d49764d3cb4.
Verdict: NO_GAP_FOUND in NPC1--6 at the stated algebraic, finite-band,
and static diagnostic scope. No original-target or chronological
current closure is certified.

## ANP1. Two-point sign and the p-1 factor

For y>=x, divide by x^p and set z=y/x-1>=0 and d=a-b. The left side
is [(1+z)^(p-1)-1](d-bz). When d-bz<=0 it is nonpositive. Otherwise
the concavity estimate [(1+z)^(p-1)-1]<=(p-1)z is multiplied only
by a positive factor. The quadratic zd-bz^2 is at most d^2/(4b),
and b>=k. This proves NPC1. Exchanging the two endpoints leaves
the product invariant and replaces x^p by min(x,y)^p as claimed.

For NPC2, split off k/2 from both a and b. The remainder coefficients
are at least k/2, so NPC1 has constant (p-1)/(2k). The removed term
has the favorable coercive sign displayed in the source.

## ANP2. Nonlocal symmetrization and finite-band scope

With a symmetric finite mark measure, an odd linear displacement,
and B_-w=B_w, translation in the observation variable gives

    d_s integral f^p
      =-(p/2) integral delta_w(f^(p-1))
                         delta_w((B_w-theta)f) dz nu(dw).

The source has the correct factor p/2 and sign. Apply NPC1 with the
two coefficients B_w-theta, whose common lower bound is
k=lambda-theta>0. This gives NPC3's p(p-1)/(8k) coefficient.
The statement assumes the displayed equation and justified integrals;
no derivative of B_w or regularity of the original mark coefficient
is used. Infinite small-mark convergence is explicitly left separate.

## ANP3. Midpoint Jensen payment and its numerical constant

For Phi(f,q)=q^2 f^(p-2), along an affine segment write A=f'/f and
B=q/f. Direct differentiation gives

    Phi''=f^p[
          p(p-1)B^2 A^2+4(p-1)B A B'+2(B')^2]
          =f^p[
          p(p-1)(BA+2B'/p)^2
                          +2(2-p)(B')^2/p].

Thus the claimed lower bound is correct for 1<p<2. On the endpoint
segment (x,xa) to (y,yb), B'=xy(b-a)/f^2 exactly.

The midpoint Green weight is min(t,1-t)/2. If y=rx and r>=1, on
0<t<1/(2r) the density is at most 3x/2. Since p-4>=-3,

    x^2 y^2 integral_0^(1/(2r)) (t/2) f^(p-4)dt
                   >=x^p r^2 (2/3)^3/(16r^2)
                    =x^p/54.

Multiplying by 2(2-p)/p gives precisely the local gap constant
(2-p)/(27p). After integration in z, the average of the two endpoint
potentials equals the original V_w by translation, so NPC4 and then
NPC5 have the stated constants. The divergence at p approaching 2
is retained, not hidden.

## ANP4. Changing-index diagnostic

The Gaussian multiplier at frequency omega_j=2pi 2^j is
exp(-omega_j^2 r^2/2). Squaring the sinusoid and integrating therefore
gives V_j(r)=a_bar^2+delta^2 exp(-omega_j^2 r^2)/2.
At r_j=omega_j^(-1), the two radii give exp(-1) and exp(-4);
their difference is a fixed positive constant independently of j.

A displacement 2^(-j-1) shifts the sine by pi, so the averaging
operator T_w removes it completely. Its potential drop is exactly
delta^2 exp(-1)/2 at r_j. Small relative neighborhoods of that mark
retain a fixed positive fraction by continuity of the sine shift.
Assigning the respective coefficients to disjoint symmetric mark
bands preserves their uniform bounds and increment evenness.

The source correctly describes this as a static obstruction to
telescoping differently indexed potentials. Uniform f=1 is not
claimed to solve the spatially varying adjoint equation. Its
instantaneous power derivative is zero because total mass derivative
is zero, so no physical nonvanishing-current conclusion follows.

## ANP5. Scope conclusion

The elementary nonlocal coercivity retains the p-1 gain. The audit
does not supply a finite common coefficient potential across the
infinitely many mark indices. The direct HPR reference is motivation;
none of its external analytic conclusions is used in the checked
algebra or diagnostic. A future common-potential estimate must
explicitly survive NPC6 and preserve its actual chronological law.

