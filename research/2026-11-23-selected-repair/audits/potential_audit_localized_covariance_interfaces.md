# Independent audit of the localized covariance endpoints and criterion

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Target: LCF37, `notes/root_localized_covariance_coarse_fine_interfaces.md`.
Exact target Git blob: `b9aa6e0f0c52ce09ce37b638e8cd2526ecbe0df2`.
Status: **NO_GAP_FOUND** in the endpoint estimates and the explicitly
conditional closing criterion. No complete current inequality is proved
or certified here.

Read the entire target, the complete NCF35 source
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, and its complete matching
audit `e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`. The actual PGC,
RTO and CFC sources were read earlier in this run. USP and PAT are
auditor-authored supporting resources; this audit independently checks
their application to the new covariance functional rather than treating
that authorship as an additional verification of them.

## 1. Active-label comparison and the exact signed packet

Disjoint cap activity and L<H give g_0+g_1<=1 globally, including
the common plateau. With c=(H+f_0-f_1)/(2H), the active indicator
chi satisfies |c-chi|=D/(2H). Substitution in U gives

    U-U_sharp=(c-chi)(g_0+g_1-1),

so its absolute value has the same bound. All four scalar fields
used in the covariance replacements lie in [0,1]. The elementary
bilinear covariance estimate therefore yields the exact constant
2m E D/H in L5. The posterior marginal used to integrate the error
is the actual one, with the same k and prior.

For a cross pair with chi(z_0)=0, chi(z_1)=1, the product of the
two field differences in the half-pair covariance identity is
g_0(z_0)+g_1(z_1)-1. The two pair orders cancel the one-half factor.
Thus L6, including its sign and ordered-pair normalization, is exact.
No uncharged globally subtracted gray term appears in that identity.

## 2. Coarse face and its parameter order

The scalar bound 1-(1-h/L)_+^2<=2h/L holds for all h>=0.
Applying it to the two own-label submarginals gives L7, with the
buffer cost O(u_0/L) and the phase-idealization cost O(M/H).

At the native entrance, the two active labels have fixed positive
masses at distinct normalized anchors in a fixed compact set. On
a positive-probability compact covariance band, their Gaussian
binary risk has a structural positive lower bound. For the universal
corrected kernel, the nonnegative risk comparison by exp(-gamma B_N)
and a sufficiently large fixed B_N event preserves a positive-probability
intersection. PAT gives the stronger annealed relative version if
used. No independence between potential size and covariance is needed.

Choosing H and L before the classical approximation keeps the native
zero-birth order legal. All constants in the coarse lower bound can
depend on fixed observer and potential parameters but not on H,L or
the later classical stage.

## 3. The fine estimate retains the native metric and all noise

Positive packet integrand forces both active cutoff features positive
and f_0+f_1+2u<L. NCF N6--N7 apply on exactly these original active
points. Its input-cap exclusion and canceled classical errors are
already incorporated in the stated native logarithmic inequality.
It follows that the same-time metric d_0 is at least
exp(-(L+C_*)/b_*), with no new uncontrolled approximation remainder.

For the physical covariance at age tau, the position and velocity
noise sizes are tau^(1+1/sigma)sqrt(Q_N) and
tau^(1/sigma)sqrt(Q_N). If A=sqrt(Q_N)(|N_0|+|N_1|), the velocity
part of d_0 is bounded by tau^(1/sigma)A and its snowflaked position
part by tau^(1/sigma)A^(1/(1+sigma)). Both are bounded by
C tau^(1/sigma)(1+Q_N+|N_0|^2+|N_1|^2). This reconstructs L10
with the exact kinetic powers, including the eighth-power gauge.

The posterior pair is not independent. Its conditional noise
exponential bound follows from Cauchy--Schwarz and the exact one-slot
marginals under k<=K. Averaging exp(cQ_N) afterward is legitimate
because CFC supplies that actual positive covariance moment. Markov's
inequality now proves L11 with exponent
`-c exp(-C_1 L) tau^(-1/sigma)`. Adding the already proved phase
replacement error gives exactly L12. No inverse covariance moment
or posterior-history action is hidden in this endpoint argument.

## 4. Conditional integration and unresolved current

On a positive component of the continuous candidate, multiplying L13
by (T-t)^(-gamma) cancels its relative clock exactly. At the declared
fine time tau_H=H^(-a), the three resulting upper terms are precisely

    C H^(-1+a gamma),
    C H^(a gamma) exp(-c H^(a/sigma-C_1 ell)),
    C H^(-delta+a(gamma+m))(log H)^b.

All tend to zero under the three strict inequalities in L14. If a
first zero occurs earlier, its age is at least tau_H and the same
integrating-factor bound applies without the fine-value term. This
is the inherited continuous/local-current setting of the candidate;
the argument does not authorize an unaccounted downward atom in a
different discontinuous functional.

The constants and clock exponents in L13 must be uniform in H and
L=ell log H, as the target expressly requires. Any adverse localized
feature product, material/source term or actual signed finite-copy
adaptation has to be included there first. The bounded Euler
objective alone neither proves L13 nor makes an older optimizer
optimal for this new functional.

The endpoint improvement is real: coarse loss is O(1/L), fine error
is O(1/H) plus the stated superalgebraic leakage, and these scales
are compatible with a genuinely small complete-current debit. The
target accurately leaves that current as the next proof obligation.
