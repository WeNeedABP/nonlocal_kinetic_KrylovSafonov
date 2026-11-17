# Student domination of large receiving measures survives spatial observation

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **RGC27**, version 1.
Status: candidate auxiliary domination and receiving-clock theorem;
independent audit requested. No unrestricted target closure.

This extends RGP27 without changing its frozen proof. The large-jump
receiving measure, after matched Student velocity noise, is dominated
COLOR BY COLOR by the ordinary observed law. Every further common
observation channel preserves this domination. Thus independent spatial
copying is permitted for this large-jump piece, with an explicit ordinary
Brier clock. It does not price small or continuous gray exits and does
not identify the correlated kinetic Gaussian with this product channel.

## 1. Same actual law and the Student convolution inequality

Retain all RGP27 definitions. In particular physical time and X are
first retained exactly, the true gray-jump receiver keeps the actual X,
and

    p_epsilon(v)=c_(d,sigma) epsilon^sigma
                     (epsilon^2+|v|^2)^(-(d+sigma)/2),
    P_i(x,y)=int p_epsilon(y-v)dnu_i^x(v,history).            (RGC1)

The actual gray jump density a_i contains only incoming marks
`|v'-v|>=epsilon`. The RGP upper comparison is

    a_i(x,v')<=C_(d,sigma) Lambda epsilon^(-sigma)P_i(x,v').   (RGC2)

Here and below the gray receiver indicator can be retained on the
left and discarded on the right. No lower ellipticity is needed for
this particular upper comparison.

The probability kernel in RGC1 satisfies

    p_epsilon*p_epsilon <= C_(d,sigma) p_epsilon.             (RGC3)

To prove it at epsilon=1, split the convolution integral into
`|z|>=|y|/2` and `|y-z|>=|y|/2`. Their union is the whole space.
On each part the corresponding Student factor is at most C p_1(y),
while the other integrates to one. Scaling proves RGC3. This argument
uses only `d+sigma>d` and the displayed polynomial tail.

Let A=(X,Y_v), with `Y_v=V+epsilon Z` and Z of density p_1.
Convolving the actual large receiver in velocity and using RGC2--3
gives the colorwise MEASURE inequality

    kappa_(large,A)^i(dt,dA)
       <=M_epsilon mu_A^i(dt,dA),
    M_epsilon=C_(d,sigma) Lambda epsilon^(-sigma).            (RGC4)

On the right `mu_A^i(dt,dA)=dt mu_t^i` followed by the same Student
velocity observation. Thus RGC4 compares time-occupation measures,
not a hard exit measure at a single exceptional time. This is legitimate
for large jump exits because their compensator is absolutely continuous
in physical time with bounded rate and keeps X fixed. No X density is
assumed.

## 2. Every further common channel preserves the domination

Let B be any output of a Markov observation kernel Q(dB|A,t), independent
of I given A,t. Apply the SAME Q to ordinary and receiving measures.
Then RGC4 immediately gives

    kappa_(large,B)^i<=M_epsilon mu_B^i.                     (RGC5)

In particular Q may independently blur X, retain Y_v, and perform a
common deterministic change of output coordinates. More generally it
may depend on the already observed A. It cannot depend on an unobserved
latent V or on the original color.

Let u_B be the ORDINARY posterior of I given B,t, and write

    R_B(t)=int (i-u_B)^2 dmu_(t,B)^i,
    D_(large,B)=sum_i int (i-u_B)^2 d kappa_(large,B)^i.        (RGC6)

The colorwise domination proves directly

    D_(large,B)<=M_epsilon int R_B(t)dt.                     (RGC7)

Equivalently its instantaneous large-jump debit is bounded by
`C Lambda epsilon^(-sigma) R_B(t)` for almost every physical time.
This is a receiving-side bound, not an assumption that the original
hard gray stop has bounded sender killing rate at all mark sizes.

For a varying positive epsilon(t), the same proof is pointwise in t
and gives the corresponding integral with M_(epsilon(t)). If
epsilon=(T-t)^(1/sigma), the coefficient has the structural 1/(T-t)
clock scale. This observation supplies no missing current identity
for the chosen product observation.

## 3. Retaining the stronger native-error term from RGP

Let u_A be the ordinary posterior with X still exact. The ordinary
conditional-variance identity for the channel A to B is

    R_B(t)-R_A(t)
       =E_mu |u_A(A,t)-u_B(B,t)|^2 >=0.                     (RGC8)

This is valid for finite measures by homogeneity; normalization of
the alive mass is unnecessary. Under the receiving measure, the
elementary square split and RGC4 give

    D_(large,B)
      <=2D_(large,A)
         +2M_epsilon int [R_B(t)-R_A(t)]dt.                 (RGC9)

The same Q is used in the ordinary variance identity and in the
receiving comparison. In the notation of RGP, for every
`0<theta<sigma/[2(d+sigma)]`, this yields

    D_(large,B)
      <=4E_exit+C K_large^(1-theta)E_exit^theta
         +C Lambda epsilon^(-sigma)
                        int [R_B(t)-R_A(t)]dt.              (RGC10)

For a fixed noise width all terms are as displayed. With varying
widths apply the pointwise bound before time integration; the
RGP nonlinear term can then be integrated by its same Hölder argument.

Thus the previously isolated receiving-weighted spatial refit is
paid for this large-jump/product-channel interface. It becomes the
ORDINARY spatial Bayes-risk increment, multiplied by the explicit
stable rate scale. Native endpoint fidelity gives the additional
positive-power alpha term in RGC10. The simpler bound RGC7 is valid
without that native fidelity and can be stronger.

## 4. Cutoffs and the boundary of the result

If incoming jumps are only restricted by `|w|>=r<epsilon`, there is
a better direct convolution estimate than the pointwise upper bound
used in RGP. For `r<=|w|<=epsilon`, Student moderation gives
`p_epsilon(y-v-w)<=C p_epsilon(y-v)`. Integrating that part of the
stable measure costs at most `C r^(-sigma)`. The marks larger than
epsilon are already controlled by RGC2--3, at cost
`C epsilon^(-sigma)<=C r^(-sigma)`. Thus RGC4--7 hold with

    M_(epsilon,r)=C Lambda r^(-sigma),       r<epsilon.        (RGC11)

The RGP term in RGC10 instead has its smaller interpolated factor
`(epsilon/r)^((d+sigma)theta)` relative to its positive-power native
error; the two bounds price different terms. Neither is uniform as r tends
to zero at a fixed positive observation width. Continuous hitting
and initial gray atoms are not dominated by the dt occupation in
RGC4. They retain their actual exit traces and secants.

The initial Student smoothing is essential to this proof. A Gaussian
has no uniform convolution inequality of the form
`p_epsilon*p_epsilon<=C p_epsilon`; the ratio is unbounded in its
tails. A tail or kernel repair would be a separate argument.

Also, a correlated kinetic Gaussian noise is generally NOT obtained
by taking a Student-observed V and then a channel that knows only
X and that noisy V. In the physical coordinates, forming the desired
correlated spatial noise would require knowing the latent velocity
noise, hence the unobserved V. RGC5 does not authorize that use.
An independent spatial copy, or a literal further common channel
of A, is within scope.

The useful conclusion is therefore precise: the actual large-gray-
jump receiving debit has an ordinary linear clock after matched
Student velocity smoothing, and this domination survives an independent
spatial copy. A full physical/copy current for that observation,
the small/continuous receiving terms, and the final no-segregation
argument remain unresolved.

## Sources and audit packet

- RGP27 v1,
  `audit_pressure_position_resolved_large_gray_jump_payment.md`,
  `7c2fc86548341314e3c97cb9aa508c52b4736a6a`, for the exact actual
  receiving disintegration, upper/lower stable-kernel comparison,
  and native-error interpolation. Its frozen version is unchanged.
- GRD27 v1,
  `audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`,
  `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`, for the distinction
  between ordinary and receiving posteriors and literal gray exits.

RGC3--10 are proved above. The independent review should check that
the domination is colorwise and is a dt occupation comparison, that
the same post-processing Q is used on both measures, and that no
correlated-Gaussian or continuous-exit conclusion is inferred.
