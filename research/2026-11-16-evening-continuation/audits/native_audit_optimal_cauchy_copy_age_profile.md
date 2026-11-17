# Independent audit: the cumulative Cauchy copy-profile optimization

Date: 2026-11-17 UTC. Auditor: `/root/native_information`.
Frozen target read completely:
`../notes/root_optimal_cauchy_copy_age_profile_within_midpoint_sector.md`,
**ACP26 v1**, blob **6c5d06988ed4725fc26c3625978b38b3368e5843**.

Antecedents reconstructed in this review chain: CTE26 v1,
**768bc5c678e68fee34aa5e6cd88f17f89bc75e0e**, and ISC26 v2,
**ab9184e622f2b62cfdedd174beec4cf1219866db**. My separate full CTE
audit is **a01b7cd85723576eefa41a7ed1c890e0f9746cae**. The root
derived ACP; I did not supply its variational substitution or tangent
inequality before this review.

## Verdict

**NO GAP FOUND in the stated auxiliary variational theorem.** It
optimizes the specified CTE upper bound after discarding further
information about its physical dissipation. It is not a lower bound
on the actual current, not a general impossibility theorem, and not
a transfer to the natural ground row. These scope limitations are
correctly stated and remain essential.

## Reconstruction

1. A positive locally absolutely continuous a has a positive minimum
   on every compact positive-age interval. Thus Cauchy output kernels
   and their derivatives have uniform positive-floor bounds there,
   while a' is integrable. The actual weak chain used in ISC therefore
   remains legitimate for this profile. When a'>=0 the independent
   ballistic Cauchy copy with theta(r)=a'(r)/r has characteristic
   exponent -|xi| int_0^tau r theta(r)dr=-a(tau)|xi|.
   For a'<0 it is only a family of positive observation kernels;
   ACP explicitly does not call it an increasing copy process. The
   physical law and immutable birth-measurable label remain unchanged.

2. Let D_out be the Cauchy square energy for output shifts h, and D
   the one for physical shifts tau w. The change h=tau w gives
   D=tau D_out. Cauchy semigroup differentiation gives
   -partial_a P_2=D_out. Hence the reverse copy contribution is
   +(a'/tau)D, with precisely the factor and sign in ACP3.
   CTE's triangular estimate is J<=tau G/(2a), so the remaining
   current is

       -chi a0 D-[A-a'/tau]D
                     +R sqrt(tau G D/(2a)).

   This is valid even when the auxiliary effective row is signed;
   the original even row and each observation kernel are positive.

3. For K=A-a'/tau>0, maximizing -K x^2+
   R sqrt(tau G/(2a))x over x=sqrt(D)>=0 gives
   R^2 tau G/(8aK). Thus ACP4 is exactly the best scalar coefficient
   resulting from ACP3 if no additional D/G relation is used. The
   separately retained -chi a0 D has not been counted twice. If G=0
   the same formula follows directly with zero cross term.

4. The bound b<=1 remains valid without a'>=0. On every interval
   [epsilon,tau], integrate a'<A r. Passing epsilon down to zero
   uses the prescribed limit a(epsilon)->0 and gives
   a(tau)<=A tau^2/2. Positivity gives b>0. This argument does not
   require absolute integrability of a' down to zero: local absolute
   continuity supplies the finite-interval identity and the limit
   is taken afterward. In fact the strict derivative inequality
   gives b<1 at positive ages, but ACP only needs <=1.

5. With z=log tau and a=(A/2)tau^2 b,

       a'/tau=A[b+b_z/2],
       c_a(tau)dtau=[R^2/(4A^2)] dz /
                                [b(1-b-b_z/2)].

   Thus the factor r_chi^2 and the orientation of z in ACP5 are
   correct. Local absolute continuity passes from a to b and b^2.
   The denominator h is positive almost everywhere by ACP1.

6. The reciprocal tangent inequality follows from

       1/h-8+16h=(4h-1)^2/h>=0.

   Substituting h=b-b^2-b b_z/2 gives

       8-16h=4+16(b-1/2)^2+4(b^2)_z.

   Hence ACP6 is exact, including the derivative factor 4.
   Integration produces precisely ACP7's endpoint difference
   4r_chi^2[b(z_+)^2-b(z_-)^2]. Since 0<b<=1 this is bounded
   below by -4r_chi^2, proving ACP8. If 1/h is not integrable on
   the compact interval, the left side is infinite and the lower
   bound is valid in the extended sense; all terms on the right are
   finite by local absolute continuity and boundedness of b.

7. The constant b=1/2 has h=1/4, so equality holds in the reciprocal
   tangent inequality and in the integrated formula on every interval.
   It corresponds to a=A tau^2/4 and theta=A/2. Its clock is exactly
   4r_chi^2/tau. The nonnegative bulk square and bounded endpoint term
   prove the stated least asymptotic cumulative coefficient. They do
   not claim that a constant profile minimizes every finite interval
   with arbitrary prescribed endpoints, and ACP acknowledges that
   finite-interval distinction.

8. Fixing tau_+ and setting Z=log(tau_+/tau_-) reverses the physical
   age direction correctly. ACP8 gives M>=exp(-4r_chi^2)
   exp(4r_chi^2 Z). Thus for nonzero contrast,

       int_0^infinity M^(-1)dZ
            <=exp(4r_chi^2)/(4r_chi^2)<infinity.

   This is the orientation needed in the inherited coarse-to-fine
   Gronwall argument: a lower fine-face estimate is divided by M.
   For R=0 the clock is zero and the asserted obstruction disappears.

9. The CTE positive Stieltjes mixture applies to the same profile a
   at every mixture parameter s. Reweighting the latent base by F+s
   leaves the common physical row and birth measurability intact.
   The deterministic lower square coefficient and c_a are independent
   of s, so positive integration gives the directed D_gamma and the
   same coefficient on G_gamma. The normalized gamma down to one
   limit introduces no new small factor. No source population,
   incoming posterior, or receiving-exit measure changes during this
   scalar optimization.

## Precise remaining scope

The theorem excludes a nonconstant vanishing Cauchy age profile as
a cure INSIDE this discarded-square midpoint estimate. The exact
negative correction in CTE8, an actual relation between D and G,
live harmonic increments, another observation, or a new source/transport
estimate could all lie outside that optimization. The proof makes
no statement ruling them out. It also does not pay the literal native
source or transfer the original bounded-even theorem to the natural
ground row. No material correction is requested.
