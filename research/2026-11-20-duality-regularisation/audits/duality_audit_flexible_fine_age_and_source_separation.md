# Independent audit of the flexible fine-age diagonal

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Identifier: **FFD34-A**.
Verdict: **NO_GAP_FOUND in the stated native fine-face and parameter-separation scope.**

## Exact candidate and inputs

The complete candidate read and reconstructed is
`notes/root_flexible_fine_age_and_source_separation.md`, Git blob
**73931ea9295ced3453f43d54e14657756b0ed325** (9823 bytes).
The audit also uses the previously fully read and independently audited
global arithmetic pair barrier GAP34, exact
**1d0b18639888913d2b5d41dc89ba2df8a4af8664**, the original ZBU/ODP/ZDH
native realization, and the exact scalar-birth improvement in VSB34 v2,
**462a7f83638590d849d77dd1b12a590759237a51**. The latter was proved by
this auditor from the full initial feature sum; it is not a consequence
of the fine-face comparison alone.

## Reconstructed estimates

1. **Native cores.** For `rho=exp(-8m)`, `m>=max(1,c0)` and
   `alpha*m<=1/16`, the elementary exponential bounds give

       G_alpha(rho)>=8m-2c0-32alpha*m^2>=4m.

   Thus a pair of points with respective own heights at most `m`
   cannot have `d0` distance at most `rho`. The metric assertion is
   valid: subadditivity of `|x|^(1/(1+sigma))`, followed by Minkowski
   for the outer `l8` norm, gives the triangle inequality. Markov's
   inequality on the original own-height carrier gives bad mass
   `A_T/m+o_j(1)`. No velocity-core restriction or missing exterior
   receiver correction enters this argument because GAP34 is global.

2. **Actual observer tails.** Write `a=sigma/2`. The two Gaussian-clock
   marginals have characteristic exponents proportional to
   `b^a*r*|xi_v|^sigma` and
   `b^a*r^(1+sigma)*|xi_x|^sigma`, respectively. Consequently the
   two tail bounds in FFD6 have the asserted powers. In particular,
   the Laplace coefficient for `int_0^r u^2 dS_u` is
   `int_0^r u^(2a)du`, proportional to `r^(1+sigma)`; its random-variable
   scale is `r^((1+sigma)/a)`. With `r=exp(-Bm)` and `B>8sigma+2`,
   both tail terms decay exponentially in `m`. The conditional good
   output supports are disjoint. Expanding the affinity into terms
   with at least one bad factor and applying Cauchy--Schwarz gives
   `C*sqrt(bad mass)`; averaging the permitted clock then uses Jensen
   in the correct direction. This proves FFD8 without assuming a
   density for either original cohort.

3. **Feature comparison.** The own-feature loss is at most
   `p*log(1+tau*A_T)+o_j(1)`. On `H_I<=S_alpha/2`, the opposite capped
   height is bounded below by a structural multiple of `1/alpha`
   when `M>=C/alpha`; its feature is therefore at most `C*alpha^p`,
   uniformly for `0<p<=1`. The remaining event has probability
   `O(alpha)` by the same original own-height estimate. This proves
   the sum of total variation norms in FFD9 on one common physical
   carrier. The square-root continuity estimate for affinity is
   uniform because the two feature masses are bounded by one.
   It yields FFD10 after any common observation, including the
   clock-tagged Gaussian followed by averaging.

4. **Fine weight.** Under FFD11, put `L=log(1/alpha)` and `m=log L`.
   Then

       log w(epsilon_fine)
          =c_w*B*log m+o(1).

   Thus `w(epsilon_fine)=m^(c_w*B+o(1))`. The chosen
   `c_w*B<1/4` is more than sufficient to kill the leading
   `m^(-1/2)` term. The other terms are bounded by fixed powers of
   `m` times negative powers of `L` or exponentials in `-m`, so
   they vanish as well. The fixed-parameter classical limit must
   precede this diagonal, as the candidate explicitly requires.
   Coarse weight, integrated age mass and the terminal/exit
   bookkeeping are unchanged in the stated sense.

5. **Source separation.** For `p=c_p*log L/L`,

       p^2*log(1+tau*alpha^(-K)) -> 0,
       p*L -> infinity,
       p/delta_age^N -> 0

   for each fixed finite `N`. Also
   `U^(C_*p)=L^(c_p*C_*K+o(1))`. Multiplying the actual VSB34 v2
   scalar birth `O(p)+O(p*alpha^(p+1))` by
   `delta_age^(-N)*U^(C_*p)` therefore tends to zero when
   `c_p*C_*K<1`. The additional factors from the inverse age
   exponent are only powers of `log L` and `log log L`.

## Scope and remaining obligations

The proposed use of an intrinsic-potential amplitude
`epsilon_pot=c_pot*delta_age` is valid for an added base debit already
proved to have the form `C*epsilon_pot*int psi*w*E_base/r` and for
its separately identified Gaussian-action debit. It does not assign
an `epsilon_pot` factor to the original signed matrix action.

Likewise FFD15 applies only to an already matched native birth/source.
It does not allow an arbitrary mark, posterior or clock weight to be
inserted into that source. The `alpha^p` comparison error genuinely
remains on the physical fine face even though the full-initial-sum
cancellation removes it from the scalar source budget. These
distinctions are correctly retained by the candidate.

No strict residual-history inequality, positive spatial occupation
overlap, generic adjoint density estimate, or resolution of the
authoritative Hölder target follows from this audit alone.
