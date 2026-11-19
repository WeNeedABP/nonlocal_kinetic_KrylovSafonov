# Independent audit of robust thin-bulk collision coercivity

Date: 2026-11-19. Auditor: `/root/kinetic_mollification`.

Candidate: `../notes/challenge_thin_bulk_collision_stability.md`, frozen
Git blob `97cec9b1f93bcfebe1d796f82fc95103b50a7756`.

Verdict: **NO_GAP_FOUND in the stated fixed-prior, fixed-scale theorem.**
The decomposition is an explicit hypothesis. No evolving-law decomposition,
weak physical entropy chain rule, or unrestricted regularity theorem is
inferred by this audit.

## 1. Gaussian disintegration and the global ratio

For the declared covariance Q_p, the coordinates `(x,y)=(x,v+x/(2h))`
diagonalize each Gaussian component. Conditional on the observed x,
the y covariance is exactly `epsilon^2 I`, and the prior center is
`ell_h(X,V)=V+X/(2h)`. The good components have these centers in one
L epsilon ball; the bad component has no such restriction.

The elementary Gaussian comparison
`G_(epsilon^2+s)>= [epsilon^2/(epsilon^2+s)]^(d/2) G_(epsilon^2)`
holds at every point. Integrating the Gamma mixture and then any
positive conditional prior gives `r<=r0=phi(0)/k_epsilon(0)` for the
FULL prior. The sharp kernel comparison gives
`c<=M_epsilon r0<=C` uniformly for `m epsilon^2<=1`. Hence both
`W A0` and `F/M` have the stated uniform upper bounds. No thinness
was silently used in this step.

## 2. Denominator contamination at good sources

With `t=g_B/g_G`, positivity gives `r>=r_G/(1+t)`. Thus

    integral f_G r^a
      >=integral f_G r_G^a-a integral g_B r_G^(1+a).

The second integral equals `integral mu_B beta_G` after moving the
positive self-adjoint convolutions. The good ratio's Gaussian envelope
gives a GLOBAL bound `beta_G<=C_L A0`, including bad sources far from
the good tube. This is precisely the estimate needed for (R11); a
bound only on good sources would have been insufficient. Integrating
`(delta_w^2 alpha)_+<=2(A0-alpha)` then yields (R13), with its factor a.

## 3. Small marks: reconstruction of the wider-Gaussian argument

The lower Gaussian ratio estimate gives

    1-(r/r0)^a<=C_L a(1+s^2)+a g_B/g_G.

When the outer Gaussian is differentiated twice in a physical velocity
direction, only its conditional y factor is differentiated. Its absolute
derivative is bounded by `C epsilon^(-2) G_(3epsilon^2/2)`; the x
factor and all conditional x weights are unchanged. At a Taylor
intermediate mark of magnitude at most epsilon, the good center support
increases only from L to L+1.

The good Bessel-Gaussian denominator has a lower Gaussian bound with
quadratic exponent `-|y-u0|^2/(4epsilon^2)` up to bounded-center linear
terms and a fixed constant. The enlarged numerator has exponent
`-|y-u0|^2/(3epsilon^2)`, again up to those terms. Their quadratic
difference is `-1/(12epsilon^2)`. Completing the square therefore proves
(R16), uniformly in x; the identical positive x weights cancel.

For an envelope `C r0 exp(-|y-u0|^2/(C_L'epsilon^2))`, its J convolution
is at most `C r0 epsilon^d k_(C_L'epsilon^2/2)(0)`. Enlarging C_L' makes
the variance at least epsilon^2, and the Gamma mixture shows that this
kernel maximum is at most k_epsilon(0). The product
`r0 epsilon^d k_epsilon(0)` is the dimensional constant
`phi(0)epsilon^d`. This checks (R17), including the bounded and logarithmic
Bessel-kernel regimes.

Consequently

    integral f_tilde g_B/g_G
       =integral f_B J(f_tilde/g_G)<=C_L M_B.

This is the correctly oriented mass payment in (R18). The polynomial
part of (R14) costs C_L M_G because the enlarged conditional Gaussian
still has uniformly bounded dimensionless moments around u0. Combining
the two terms with the centered Taylor formula proves (R19) and the
full positive-part estimate (R20). No derivative of the coefficient,
the conditional prior, or the bad density is taken.

## 4. The arbitrary bad senders and the beta component

The bound `0<=alpha<=A0` and the L1 derivative norm of its outer
Gaussian give `|delta_w^2 alpha|<=C A0 min(|w|^2/epsilon^2,1)` at
EVERY source, proving (R21) after stable integration.

For beta use the exact Gaussian paired-shift comparison

    phi(y+w)+phi(y-w)
       =2 exp(-|w|^2/(2epsilon^2))
                    cosh(y.w/epsilon^2) phi(y).

Positivity of the inner function implies
`delta_w^2 beta>=-2[1-exp(-|w|^2/(2epsilon^2))] beta`.
Thus the adverse part of `-a L_k beta` uses only the upper row bound.
Its integrated mass is exactly
`integral mu beta=integral g r^(1+a)=F/W`. This verifies (R22) without
a bad-component logarithmic supremum estimate.

## 5. The negative annulus and the delta-to-the-a requirement

Subadditivity at power a in (0,1] gives
`r^a<=r_G^a+(f_B/g_G)^a`. On the annulus
`K a^(-1/2)epsilon<=|w|<=2K a^(-1/2)epsilon`, the good receiving term
has the stated exponentially small K bound by the Gaussian convolution
formula. K can be fixed uniformly for small a.

Completing the Gaussian square with a good numerator shifted by w
gives
`sup f_(G,w)/g_G<=C_L r0 exp(C_L(1+|w|^2/epsilon^2))`.
Hölder's inequality with measure `f_(G,w) dx dv` then yields

    integral f_(G,w)(f_B/g_G)^a
       <=M_G^(1-a)
          [sup(f_(G,w)/g_G) M_B]^a
       <=A0 D_K M_G^(1-a)M_B^a.

The potentially large displacement appears in an exponential raised
to a. Since `a|w|^2/epsilon^2<=4K^2`, D_K is independent of h and a.
This verifies the actual `(M_B/M_G)^a` smallness condition, rather
than replacing it by an unjustified linear mass error.

The original coefficient remains attached to its sender. Bounding
the positive receiving term by Lambda and the nonnegative sender term
below by lambda gives (R29). Increment evenness then converts this
integrated one-sided estimate into the paired original generator on
the symmetric annulus. Its stable mass is a constant times
`K^(-sigma)a^(sigma/2)epsilon^(-sigma)`, giving (R30).

All other marks are charged by their adverse positive part; no far tail
is omitted. Adding (R20), (R21), (R22) and (R30), then using the bounded
factor W A0, proves (R4). First choose small a so `a=o(a^(sigma/2))`,
then choose delta under the two displayed restrictions. The stated
factor one half in (R6), together with delta<=1/4, suffices for (R3).
This proves the negative conclusion (R5).

## 6. Reaction and scope

Radial monotonicity gives `epsilon M_epsilon'/M_epsilon<=d`, hence
`W'/W<=pd a/(2h)`. The mass bound from Section 1 checks (R31). At
`p=2/sigma`, epsilon^(-sigma) is a fixed multiple of 1/h, so the
negative a^(sigma/2) scale can exceed the positive O(a) reaction.

This is a robust extension of the thin-fiber collision theorem. Its
required contamination can indeed be exponentially small in 1/a.
Applying it to a moving good/bad decomposition would require the new
current and source terms; the candidate correctly leaves that step open.
